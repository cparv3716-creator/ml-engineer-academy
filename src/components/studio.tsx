"use client";
import dynamic from "next/dynamic";
import { loader } from "@monaco-editor/react";
import Image from "next/image";
import { useEffect, useRef, useState } from "react";
import type { editor } from "monaco-editor";
import {
  Play,
  Square,
  RotateCcw,
  Copy,
  Maximize,
  Minimize,
  Check,
  Code2,
} from "lucide-react";
import {
  PythonRunner,
  SqlRunner,
  remoteRun,
  runScript,
  samples,
  type Language,
  type ExecutionResult,
} from "@/lib/execution";
import { useProgress } from "./providers";
import { useExecutionAccessToken } from "./execution-auth";
import { ExecutionApiError, executionStatus } from "@/lib/execution-api";
import { PageHeading } from "./dashboard";
import { Button } from "./ui/button";
loader.config({ paths: { vs: "/monaco/vs" } });
const Editor = dynamic(() => import("@monaco-editor/react"), {
  ssr: false,
  loading: () => (
    <div className="empty" role="status">
      Loading code editor…
    </div>
  ),
});
export function Output({ result }: { result: ExecutionResult | null }) {
  return (
    <>
      {!result ? (
        <p className="muted">Run your code to see the output here.</p>
      ) : (
        <>
          <pre style={{ whiteSpace: "pre-wrap", margin: 0 }}>
            {result.stdout || (!result.stderr ? "No standard output." : "")}
          </pre>
          {result.stderr && (
            <pre
              className="error-output"
              style={{ whiteSpace: "pre-wrap", color: "#c46050" }}
            >
              {result.stderr}
            </pre>
          )}
          {result.httpStatus !== undefined && (
            <p role="status" style={{ fontSize: 11, marginBottom: 15 }}>
              {executionStatus(result)} / HTTP {result.httpStatus} / Exit code{" "}
              {result.exit_code === null ? "unavailable" : result.exit_code}
              {result.retryAfter !== undefined
                ? " / Retry after " +
                  result.retryAfter +
                  " seconds (no automatic retry)"
                : ""}
              {result.requestId ? " / Request " + result.requestId : ""}
            </p>
          )}
          {!!result.remoteArtifacts?.length && (
            <div>
              <strong>Private artifacts</strong>
              <ul>
                {result.remoteArtifacts.map((a) => (
                  <li key={a.id}>
                    {a.filename} / {a.media_type} / {a.size_bytes} bytes
                  </li>
                ))}
              </ul>
              <p className="muted">
                Artifact downloads require an authenticated content request.
                These are metadata, not public URLs.
              </p>
            </div>
          )}
          {result.artifacts
            .filter((a) => a.type === "array")
            .map((a, i) => (
              <pre
                key={"array-" + i}
                aria-label="NumPy array preview"
                style={{ whiteSpace: "pre-wrap" }}
              >
                {a.data}
              </pre>
            ))}
          {result.artifacts
            .filter((a) => a.type === "table")
            .map((a, i) => (
              <DataFrame key={`table-${i}`} json={a.data} />
            ))}
          {result.artifacts
            .filter(
              (a) =>
                a.type === "image" && /^data:image\/png;base64,/.test(a.data),
            )
            .map((a, i) => (
              <Image
                key={i}
                src={a.data}
                alt={`Python plot ${i + 1}`}
                width={800}
                height={600}
                unoptimized
                style={{ width: "100%", height: "auto" }}
              />
            ))}
        </>
      )}
    </>
  );
}
function DataFrame({ json }: { json: string }) {
  let table: { columns: unknown[]; data: unknown[][] } | null = null;
  try {
    const parsed = JSON.parse(json);
    if (
      Array.isArray(parsed.columns) &&
      Array.isArray(parsed.data) &&
      parsed.data.every(Array.isArray)
    )
      table = parsed;
  } catch {
    /* The parse boundary handles malformed artifacts; rendering stays outside it. */
  }
  return table ? (
    <div className="table-scroll">
      <table>
        <caption>Python DataFrame · first 200 rows</caption>
        <thead>
          <tr>
            {table.columns.map((c, i) => (
              <th key={i}>{String(c)}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {table.data.slice(0, 200).map((row, i) => (
            <tr key={i}>
              {row.map((v, j) => (
                <td key={j}>{v === null ? "—" : String(v)}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  ) : (
    <p>DataFrame output could not be rendered.</p>
  );
}
export function Studio({
  initialLanguage = "python",
}: {
  initialLanguage?: Language;
}) {
  const [language, setLanguage] = useState<Language>(initialLanguage),
    [codes, setCodes] = useState<Record<Language, string>>(
      () =>
        Object.fromEntries(
          Object.entries(samples).map(([k, v]) => [k, v[0]]),
        ) as Record<Language, string>,
    ),
    [stdin, setStdin] = useState(""),
    [result, setResult] = useState<ExecutionResult | null>(null),
    [status, setStatus] = useState("Ready"),
    [running, setRunning] = useState(false),
    [full, setFull] = useState(false),
    [copied, setCopied] = useState(false),
    [sample, setSample] = useState(0);
  const python = useRef(new PythonRunner()),
    sql = useRef(new SqlRunner()),
    abort = useRef<AbortController | null>(null),
    edit = useRef<editor.IStandaloneCodeEditor | null>(null);
  const { theme, ready } = useProgress();
  const getAccessToken = useExecutionAccessToken();
  const [pythonMode, setPythonMode] = useState<"browser" | "server">("browser");
  const [deadline, setDeadline] = useState(10);
  const isRemote =
    language === "cpp" ||
    language === "java" ||
    (language === "python" && pythonMode === "server");
  const runningRef = useRef(false);
  const runRef = useRef<() => void>(() => {});
  useEffect(
    () => () => {
      python.current.stop();
      sql.current.dispose();
      abort.current?.abort();
    },
    [],
  );
  async function run() {
    if (runningRef.current) return;
    runningRef.current = true;
    setRunning(true);
    setStatus("Running…");
    setResult(null);
    abort.current = new AbortController();
    try {
      let r: ExecutionResult;
      if (language === "python" && pythonMode === "browser")
        r = await python.current.run(codes.python, stdin, setStatus);
      else if (language === "sql") {
        setStatus("Starting DuckDB…");
        r = await sql.current.run(codes.sql);
      } else if (language === "javascript" || language === "typescript")
        r = await runScript(codes[language], language, abort.current.signal);
      else
        r = await remoteRun(
          language,
          codes[language],
          stdin,
          abort.current.signal,
          getAccessToken,
          deadline,
        );
      setResult(r);
      setStatus(executionStatus(r));
    } catch (e) {
      setResult({
        status:
          e instanceof ExecutionApiError
            ? e.kind === "timeout"
              ? "timeout"
              : e.kind === "unavailable"
                ? "unavailable"
                : e.kind === "capacity"
                  ? "rejected"
                  : "failed"
            : "failed",
        stdout: "",
        stderr:
          e instanceof Error ? e.message : "Execution provider unavailable.",
        exit_code: isRemote ? null : 1,
        execution_time_ms: 0,
        artifacts: [],
        ...(e instanceof ExecutionApiError
          ? {
              httpStatus: e.httpStatus,
              requestId: e.requestId,
              retryAfter: e.retryAfter,
            }
          : {}),
      });
      setStatus(
        e instanceof ExecutionApiError
          ? {
              authentication: "Sign-in required",
              timeout: "Timed out",
              cancelled: "Request stopped",
              capacity: "Rejected",
              unavailable: "Service unavailable",
              validation: "Invalid request",
              transport: "Connection failed",
              protocol: "Invalid response",
            }[e.kind]
          : "Failed",
      );
    } finally {
      runningRef.current = false;
      setRunning(false);
    }
  }
  useEffect(() => {
    runRef.current = run;
  });
  useEffect(() => {
    function key(e: KeyboardEvent) {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
        e.preventDefault();
        runRef.current();
      }
      if (e.key === "Escape") setFull(false);
    }
    window.addEventListener("keydown", key);
    return () => window.removeEventListener("keydown", key);
  }, []);
  const changeLanguage = (l: Language) => {
    setLanguage(l);
    setSample(0);
    setResult(null);
    setStatus("Ready");
  };
  return (
    <>
      <PageHeading
        eyebrow="THINK. CODE. ITERATE."
        title="Coding studio"
        description="Your next idea deserves a place to run. Experiment with real code."
      />
      <section className={`panel studio ${full ? "fullscreen" : ""}`}>
        <div
          className="language-tabs"
          role="tablist"
          aria-label="Programming language"
        >
          {(
            [
              "python",
              "sql",
              "javascript",
              "typescript",
              "cpp",
              "java",
            ] as Language[]
          ).map((l) => (
            <button
              key={l}
              role="tab"
              aria-selected={language === l}
              disabled={running || !ready}
              className={language === l ? "selected" : ""}
              onClick={() => changeLanguage(l)}
            >
              {l === "cpp"
                ? "C++"
                : l === "sql"
                  ? "SQL"
                  : l === "javascript"
                    ? "JavaScript"
                    : l === "typescript"
                      ? "TypeScript"
                      : l === "python"
                        ? "Python"
                        : "Java"}
            </button>
          ))}
        </div>
        <div className="tool-bar">
          {language === "python" && (
            <select
              aria-label="Python execution provider"
              value={pythonMode}
              disabled={running || !ready}
              onChange={(e) => {
                setPythonMode(e.target.value as "browser" | "server");
                setResult(null);
                setStatus("Ready");
              }}
            >
              <option value="browser">Browser / Pyodide</option>
              <option value="server">Server / Bearer authentication</option>
            </select>
          )}
          {isRemote && (
            <label style={{ fontSize: 11 }}>
              Deadline{" "}
              <input
                aria-label="Server execution deadline"
                type="number"
                min={1}
                max={30}
                value={deadline}
                disabled={running}
                onChange={(e) => setDeadline(Number(e.target.value))}
                style={{ width: 65 }}
              />{" "}
              s
            </label>
          )}
          <Button onClick={run} disabled={running}>
            <Play size={13} />
            {running ? "Running…" : "Run code"}
          </Button>
          <Button
            variant="outline"
            disabled={!running || language === "sql"}
            onClick={() => {
              if (language === "python" && pythonMode === "browser")
                python.current.stop();
              abort.current?.abort();
            }}
          >
            <Square size={12} /> Stop
          </Button>
          <select
            aria-label="Sample program"
            value={sample}
            disabled={running}
            onChange={(e) => {
              const i = Number(e.target.value);
              setSample(i);
              setCodes((c) => ({ ...c, [language]: samples[language][i] }));
            }}
          >
            {samples[language].map((_, i) => (
              <option value={i} key={i}>
                Sample {i + 1}
                {language === "python"
                  ? [" · NumPy", " · STDIN", " · Plot", " · DataFrame"][i]
                  : ""}
              </option>
            ))}
          </select>
          <span className="spacer" />
          {["javascript", "typescript"].includes(language) && (
            <Button
              variant="ghost"
              onClick={() =>
                edit.current?.getAction("editor.action.formatDocument")?.run()
              }
            >
              Format
            </Button>
          )}
          <button
            className="icon-button"
            title="Reset code"
            aria-label="Reset code"
            disabled={running}
            onClick={() =>
              setCodes((c) => ({ ...c, [language]: samples[language][sample] }))
            }
          >
            <RotateCcw size={16} />
          </button>
          <button
            className="icon-button"
            title="Copy code"
            aria-label="Copy code"
            onClick={async () => {
              try {
                await navigator.clipboard.writeText(codes[language]);
                setCopied(true);
                setTimeout(() => setCopied(false), 2000);
              } catch {
                setStatus("Clipboard unavailable. Select code to copy.");
              }
            }}
          >
            {copied ? <Check size={16} /> : <Copy size={16} />}
          </button>
          <button
            className="icon-button"
            aria-label={full ? "Exit full screen" : "Enter full screen"}
            onClick={() => setFull(!full)}
          >
            {full ? <Minimize size={16} /> : <Maximize size={16} />}
          </button>
        </div>
        <div className="studio-panels">
          <div className="editor-pane">
            <div className="editor-header">
              <span>
                <Code2
                  size={11}
                  style={{ display: "inline", marginRight: 6 }}
                />
                main.
                {language === "python"
                  ? "py"
                  : language === "cpp"
                    ? "cpp"
                    : language === "javascript"
                      ? "js"
                      : language === "typescript"
                        ? "ts"
                        : language}
              </span>
              <span>UTF-8</span>
            </div>
            <Editor
              height="390px"
              language={language === "cpp" ? "cpp" : language}
              value={codes[language]}
              theme={theme === "dark" ? "vs-dark" : "light"}
              onChange={(v) => setCodes((c) => ({ ...c, [language]: v || "" }))}
              onMount={(e) => {
                edit.current = e;
              }}
              options={{
                fontSize: 13,
                minimap: { enabled: false },
                padding: { top: 18 },
                scrollBeyondLastLine: false,
                automaticLayout: true,
                tabSize: 4,
                readOnly: running,
                wordWrap: "on",
                ariaLabel: `${language} code editor`,
              }}
            />
          </div>
          <div className="output-pane">
            <div className="stdin">
              <label htmlFor="stdin">INPUT / STDIN</label>
              <textarea
                id="stdin"
                value={stdin}
                onChange={(e) => setStdin(e.target.value)}
                placeholder="One input per line. Used by Python and remote programs."
                disabled={running}
              />
            </div>
            <div className="output-header">
              <span>OUTPUT & ERRORS</span>
              <span aria-live="polite">{status}</span>
            </div>
            <div className="output-content" role="log" aria-label="Code output">
              <Output result={result} />
            </div>
          </div>
        </div>
        <div className="studio-status">
          <span>
            ●{" "}
            {language === "python" && !isRemote
              ? "Pyodide · Web Worker"
              : language === "sql"
                ? "DuckDB · WebAssembly"
                : isRemote
                  ? "Authenticated execution API"
                  : "Isolated script worker"}
          </span>
          <span>
            {result
              ? `${Math.round(result.execution_time_ms)} ms`
              : "Ready when you are"}
          </span>
          <span>Ctrl / ⌘ + Enter to run</span>
        </div>
        <div className="studio-note">
          {isRemote
            ? "Server execution requires an RS256 Bearer session from your identity provider. HTTP requests allow up to 65 seconds. Stop cancels this request, not the server job. No tokens are stored by this frontend."
            : language === "python"
              ? "Python packages load on demand from a public CDN. First run may take a minute. Stop clears runtime variables. 120 second runtime limit."
              : language === "sql"
                ? "SQL executes locally in DuckDB. Tables persist until you leave this page. Stop is unavailable during SQL execution."
                : "Scripts run in a disposable worker without access to the page or local storage. Avoid running code you do not trust; network requests are still possible."}
        </div>
      </section>
    </>
  );
}
