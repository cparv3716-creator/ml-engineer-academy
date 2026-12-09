"use client";
import dynamic from "next/dynamic";
import { loader } from "@monaco-editor/react";
import { useEffect, useRef, useState, type ReactNode } from "react";
import { useLessonRuntime } from "./lesson-runtime";
import { codeCompatibility } from "@/lib/code-compatibility";
import type { ExecutionResult } from "@/lib/execution";
import { useProgress } from "../providers";
import type { InteractionBlock } from "@/lib/interactive-contract";
import { CodeWalkthrough } from "./code-walkthrough";
import { Output } from "../studio";
loader.config({ paths: { vs: "/monaco/vs" } });
const Editor = dynamic(() => import("@monaco-editor/react"), {
  ssr: false,
  loading: () => <p role="status">Loading syntax editor…</p>,
});
export function InlineCode({
  id,
  source,
  language,
  children,
  walkthrough,
  checks,
  onChecked,
}: {
  id: string;
  source: string;
  language: string;
  children?: ReactNode;
  walkthrough?: Extract<InteractionBlock, { kind: "codeWalkthrough" }>;
  checks?: string;
  onChecked?: (success: boolean) => void;
}) {
  const runtime = useLessonRuntime(),
    { theme, ready } = useProgress();
  const alive = useRef(true),
    runRef = useRef<() => void>(() => {});
  const [code, setCode] = useState(source),
    [stdin, setStdin] = useState(""),
    [result, setResult] = useState<ExecutionResult | null>(null),
    [status, setStatus] = useState("Ready — not run"),
    [expanded, setExpanded] = useState(false),
    [copied, setCopied] = useState(false);
  const compatibility = codeCompatibility(language, code),
    originalCompatibility = codeCompatibility(language, source),
    editing = runtime.activeEditor === id,
    running = runtime.busy === id;
  useEffect(() => {
    alive.current = true;
    return () => {
      alive.current = false;
    };
  }, []);
  async function run() {
    if (!ready || runtime.busy || !compatibility.runnable) return;
    setResult(null);
    setStatus("Starting…");
    try {
      const r = await runtime.run(
        id,
        language === "sql" ? "sql" : "python",
        code + (checks ? "\n" + checks : ""),
        stdin,
        (message) => {
          if (alive.current) setStatus(message);
        },
      );
      if (!alive.current) return;
      setResult(r);
      setStatus(r.exit_code === 0 ? "Completed" : "Execution error");
      onChecked?.(r.exit_code === 0);
    } catch (error) {
      if (!alive.current) return;
      setStatus(
        error instanceof Error ? error.message : "Runtime unavailable.",
      );
      onChecked?.(false);
    }
  }
  useEffect(() => {
    runRef.current = run;
  });
  return (
    <section
      className="inline-playground"
      aria-label={`Code playground ${id}`}
      data-fence-id={id}
    >
      <div className="interactive-controls">
        <strong>
          {language} · {id.replace("fence-", "Example ")}
        </strong>
        <button
          onClick={() => runtime.selectEditor(editing ? null : id)}
          disabled={!!runtime.busy || !ready}
        >
          {editing ? "Close editor" : "Edit code"}
        </button>
        <button
          onClick={() => {
            runtime.selectEditor(id);
            setExpanded(!expanded);
          }}
          disabled={!!runtime.busy || !ready}
        >
          {expanded ? "Collapse editor" : "Expand editor"}
        </button>
        <button
          onClick={async () => {
            try {
              await navigator.clipboard.writeText(code);
              setCopied(true);
            } catch {
              setStatus("Clipboard unavailable; select source to copy.");
            }
          }}
        >
          {copied ? "Copied" : "Copy code"}
        </button>
      </div>
      {editing ? (
        <Editor
          height={expanded ? 520 : 240}
          language={language === "py" ? "python" : language}
          value={code}
          theme={theme === "dark" ? "vs-dark" : "vs-light"}
          onChange={(v) => setCode(v || "")}
          onMount={(editor, monaco) => {
            editor.addCommand(
              monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter,
              () => runRef.current(),
            );
          }}
          options={{
            minimap: { enabled: false },
            fontSize: 13,
            scrollBeyondLastLine: false,
            automaticLayout: true,
            wordWrap: "on",
            ariaLabel: `Editable source ${id}`,
            readOnly: !!runtime.busy,
          }}
        />
      ) : (
        <pre className="inline-source">
          {code === source && children ? children : <code>{code}</code>}
        </pre>
      )}
      <p
        className={
          compatibility.runnable ? "runtime-note" : "runtime-note unavailable"
        }
      >
        {compatibility.reason}
      </p>
      {originalCompatibility.runnable ||
      ["python", "py", "sql"].includes(language) ? (
        <>
          {language !== "sql" && (
            <details>
              <summary>Standard input</summary>
              <textarea
                aria-label={`Standard input ${id}`}
                value={stdin}
                onChange={(e) => setStdin(e.target.value)}
                disabled={!!runtime.busy || !compatibility.runnable}
                rows={2}
              />
            </details>
          )}
          <div className="interactive-controls">
            <button
              onClick={run}
              disabled={!ready || !!runtime.busy || !compatibility.runnable}
            >
              {checks
                ? "Run deterministic checks"
                : `Run ${language === "sql" ? "SQL" : "Python"}`}
            </button>
            <button
              onClick={runtime.stop}
              disabled={!running || language === "sql"}
            >
              Stop
            </button>
            <button
              disabled={!!runtime.busy}
              onClick={() => {
                setCode(source);
                setStdin("");
                setResult(null);
                setStatus("Reset to original source");
                onChecked?.(false);
              }}
            >
              Reset code
            </button>
            <span role="status" title="Ctrl/Cmd + Enter runs the active editor">
              {running
                ? status
                : result
                  ? `${status} · ${Math.round(result.execution_time_ms)} ms`
                  : status}
            </span>
          </div>
          {language === "sql" && (
            <small>
              DuckDB dialect; independent database per run. Stop is unavailable
              during SQL execution.
            </small>
          )}
          <div role="log" aria-label={`Output ${id}`} className="inline-output">
            <Output result={result} />
          </div>
        </>
      ) : null}
      {walkthrough && (
        <CodeWalkthrough
          title={walkthrough.title}
          source={source}
          steps={walkthrough.steps}
        />
      )}
    </section>
  );
}
