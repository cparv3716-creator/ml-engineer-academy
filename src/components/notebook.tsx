"use client";
import { useEffect, useRef, useState } from "react";
import {
  ArrowDown,
  ArrowUp,
  Plus,
  Play,
  Trash2,
  Download,
  Save,
  Square,
} from "lucide-react";
import { PythonRunner, type ExecutionResult } from "@/lib/execution";
import { download } from "@/lib/utils";
import { PageHeading } from "./dashboard";
import { Button } from "./ui/button";
import { Output } from "./studio";
import { Markdown } from "./markdown";
interface Cell {
  id: string;
  type: "code" | "markdown";
  source: string;
  output: ExecutionResult | null;
}
const initial: Cell[] = [
  {
    id: "intro",
    type: "markdown",
    source:
      "# A notebook for your next idea\nCode cells share a Python runtime. Run them in order to preserve variables.",
    output: null,
  },
  {
    id: "setup",
    type: "code",
    source: 'values = [1, 2, 3, 4, 5]\nprint("Ready to explore.")',
    output: null,
  },
  {
    id: "mean",
    type: "code",
    source: 'mean = sum(values) / len(values)\nprint("Mean:", mean)',
    output: null,
  },
];
export function Notebook() {
  const [cells, setCells] = useState<Cell[]>(initial),
    [title, setTitle] = useState("My first experiment"),
    [busy, setBusy] = useState(""),
    [message, setMessage] = useState(""),
    [editing, setEditing] = useState<string | null>(null);
  const runner = useRef(new PythonRunner()),
    busyRef = useRef(false),
    stopped = useRef(false),
    canSave = useRef(true);
  useEffect(() => {
    const runtime = runner.current;
    let active = true;
    queueMicrotask(() => {
      if (!active) return;
      try {
        const raw = localStorage.getItem("mlea.notebook");
        if (raw) {
          const saved = JSON.parse(raw);
          if (
            typeof saved.title !== "string" ||
            !Array.isArray(saved.cells) ||
            !saved.cells.every(
              (c: Cell) =>
                typeof c.id === "string" &&
                ["code", "markdown"].includes(c.type) &&
                typeof c.source === "string",
            )
          )
            throw new Error();
          setTitle(saved.title);
          setCells(saved.cells.map((c: Cell) => ({ ...c, output: null })));
        }
      } catch {
        canSave.current = false;
        setMessage(
          "Saved notebook could not be read. Export this notebook before saving a replacement.",
        );
      }
    });
    return () => {
      active = false;
      runtime.stop();
    };
  }, []);
  const change = (id: string, source: string) =>
    setCells((cs) => cs.map((c) => (c.id === id ? { ...c, source } : c)));
  async function execute(list: Cell[]) {
    if (busyRef.current) return;
    busyRef.current = true;
    stopped.current = false;
    setMessage("Python cells execute in order.");
    try {
      for (const c of list) {
        if (c.type !== "code" || stopped.current) continue;
        setBusy(c.id);
        const result = await runner.current.run(c.source, "", setMessage);
        setCells((cs) =>
          cs.map((x) => (x.id === c.id ? { ...x, output: result } : x)),
        );
        if (result.exit_code !== 0) {
          setMessage("Stopped at a failed cell. Fix it before continuing.");
          return;
        }
      }
      setMessage(
        stopped.current
          ? "Stopped. Runtime variables were cleared."
          : "Execution completed.",
      );
    } catch (e) {
      setMessage(e instanceof Error ? e.message : "Notebook execution failed.");
    } finally {
      setBusy("");
      busyRef.current = false;
    }
  }
  function save() {
    try {
      if (!canSave.current) {
        setMessage(
          "Export first, then reload or clear the invalid mlea.notebook key in browser storage to save a replacement.",
        );
        return;
      }
      localStorage.setItem(
        "mlea.notebook",
        JSON.stringify({
          title,
          cells: cells.map((c) => ({ ...c, output: null })),
        }),
      );
      setMessage("Notebook saved on this device.");
    } catch {
      setMessage(
        "Storage is full or unavailable. Export your notebook to keep your work.",
      );
    }
  }
  function move(i: number, offset: number) {
    setCells((cs) => {
      const next = [...cs];
      [next[i], next[i + offset]] = [next[i + offset], next[i]];
      return next;
    });
  }
  function exportNotebook() {
    download(
      `${title || "notebook"}.ipynb`,
      JSON.stringify(
        {
          nbformat: 4,
          nbformat_minor: 5,
          metadata: {
            kernelspec: {
              display_name: "Python 3",
              language: "python",
              name: "python3",
            },
          },
          cells: cells.map((c) => ({
            id: c.id,
            cell_type: c.type,
            metadata: {},
            source: c.source
              .split("\n")
              .map((s, i, a) => s + (i < a.length - 1 ? "\n" : "")),
            ...(c.type === "code"
              ? {
                  execution_count: null,
                  outputs: c.output
                    ? [
                        {
                          output_type: "stream",
                          name: "stdout",
                          text: c.output.stdout,
                        },
                      ]
                    : [],
                }
              : {}),
          })),
        },
        null,
        2,
      ),
      "application/x-ipynb+json",
    );
  }
  return (
    <>
      <PageHeading
        eyebrow="EXPERIMENT, ONE CELL AT A TIME"
        title="Python notebook"
        description="A persistent Python session for connected ideas. Notebooks save locally."
      />
      <div className="notebook-heading">
        <input
          aria-label="Notebook title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <Button onClick={() => execute(cells)} disabled={!!busy}>
          <Play size={14} /> Run all
        </Button>
        <Button
          variant="outline"
          onClick={() => {
            stopped.current = true;
            runner.current.stop();
          }}
          disabled={!busy}
        >
          <Square size={14} /> Stop
        </Button>
      </div>
      <div className="tool-bar panel">
        <Button variant="outline" size="sm" onClick={save}>
          <Save size={14} /> Save notebook
        </Button>
        <Button
          variant="ghost"
          size="sm"
          onClick={() =>
            download(
              `${title || "notebook"}.py`,
              cells
                .map((c) =>
                  c.type === "code"
                    ? c.source
                    : c.source
                        .split("\n")
                        .map((l) => "# " + l)
                        .join("\n"),
                )
                .join("\n\n"),
            )
          }
        >
          <Download size={14} /> Export .py
        </Button>
        <Button variant="ghost" size="sm" onClick={exportNotebook}>
          <Download size={14} /> Export .ipynb
        </Button>
        <span className="muted" style={{ fontSize: 10 }}>
          120 second limit per cell · Stop clears variables
        </span>
      </div>
      {message && (
        <div className="notice" role="status">
          {message}
        </div>
      )}
      {cells.map((c, i) => (
        <section key={c.id} className="panel cell">
          <div className="tool-bar">
            <span className="cell-number">
              [{i + 1}] {c.type === "code" ? "Python" : "Markdown"}
            </span>
            {c.type === "code" ? (
              <Button size="sm" disabled={!!busy} onClick={() => execute([c])}>
                <Play size={12} />
                {busy === c.id ? "Running…" : "Run cell"}
              </Button>
            ) : (
              <Button
                size="sm"
                variant="outline"
                onClick={() => setEditing(editing === c.id ? null : c.id)}
              >
                {editing === c.id ? "Preview" : "Edit markdown"}
              </Button>
            )}
            <button
              className="icon-button"
              aria-label={`Move cell ${i + 1} up`}
              disabled={!!busy || i === 0}
              onClick={() => move(i, -1)}
            >
              <ArrowUp size={15} />
            </button>
            <button
              className="icon-button"
              aria-label={`Move cell ${i + 1} down`}
              disabled={!!busy || i === cells.length - 1}
              onClick={() => move(i, 1)}
            >
              <ArrowDown size={15} />
            </button>
            <button
              className="icon-button"
              aria-label={`Delete cell ${i + 1}`}
              disabled={!!busy}
              onClick={() => setCells((cs) => cs.filter((x) => x.id !== c.id))}
            >
              <Trash2 size={15} />
            </button>
          </div>
          {c.type === "code" || editing === c.id ? (
            <textarea
              aria-label={`Cell ${i + 1} source`}
              value={c.source}
              disabled={!!busy}
              onChange={(e) => change(c.id, e.target.value)}
              spellCheck={false}
            />
          ) : (
            <div className="cell-markdown">
              <Markdown>{c.source}</Markdown>
            </div>
          )}
          {c.output && (
            <div className="output-content">
              <Output result={c.output} />
            </div>
          )}
        </section>
      ))}
      <div className="progress-actions">
        {(["code", "markdown"] as const).map((type) => (
          <Button
            key={type}
            variant="outline"
            disabled={!!busy}
            onClick={() =>
              setCells((cs) => [
                ...cs,
                {
                  id: crypto.randomUUID(),
                  type,
                  source:
                    type === "code"
                      ? "# Write your next experiment"
                      : "## A new idea",
                  output: null,
                },
              ])
            }
          >
            <Plus size={15} /> Add {type} cell
          </Button>
        ))}
      </div>
    </>
  );
}
