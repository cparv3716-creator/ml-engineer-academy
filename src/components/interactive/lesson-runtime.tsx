"use client";
import {
  createContext,
  useContext,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from "react";
import { PythonRunner, SqlRunner, type ExecutionResult } from "@/lib/execution";
interface RuntimeContext {
  busy: string | null;
  activeEditor: string | null;
  selectEditor: (id: string | null) => void;
  shared: boolean;
  setShared: (value: boolean) => void;
  run: (
    id: string,
    language: "python" | "sql",
    code: string,
    stdin: string,
    status: (s: string) => void,
  ) => Promise<ExecutionResult>;
  stop: () => void;
}
const Context = createContext<RuntimeContext | null>(null);
export function LessonRuntimeProvider({ children }: { children: ReactNode }) {
  const python = useRef<PythonRunner | null>(null),
    sql = useRef<SqlRunner | null>(null),
    idle = useRef<ReturnType<typeof setTimeout> | null>(null),
    running = useRef(false),
    alive = useRef(true),
    sharedRef = useRef(false);
  const [busy, setBusy] = useState<string | null>(null),
    [activeEditor, selectEditor] = useState<string | null>(null),
    [shared, setSharedState] = useState(false);
  function dispose() {
    python.current?.stop();
    python.current = null;
    sql.current?.dispose();
    sql.current = null;
    if (idle.current) clearTimeout(idle.current);
  }
  useEffect(() => {
    alive.current = true;
    return () => {
      alive.current = false;
      dispose();
    };
  }, []);
  function setShared(value: boolean) {
    if (running.current) return;
    dispose();
    sharedRef.current = value;
    setSharedState(value);
  }
  async function run(
    id: string,
    language: "python" | "sql",
    code: string,
    stdin: string,
    status: (s: string) => void,
  ) {
    if (running.current)
      throw Error(
        "Another lesson cell is running. Stop it or wait for completion.",
      );
    running.current = true;
    setBusy(id);
    if (idle.current) clearTimeout(idle.current);
    try {
      if (language === "python") {
        python.current ??= new PythonRunner();
        return await python.current.run(code, stdin, status, {
          isolated: !sharedRef.current,
        });
      }
      status("Loading DuckDB and executing SQL…");
      sql.current ??= new SqlRunner();
      let deadline: ReturnType<typeof setTimeout> | undefined;
      try {
        return await Promise.race([
          sql.current.run(code),
          new Promise<never>((_, reject) => {
            deadline = setTimeout(() => {
              sql.current?.dispose();
              reject(
                Error(
                  "SQL stopped after 120 seconds. Its independent database was cleared.",
                ),
              );
            }, 120000);
          }),
        ]);
      } finally {
        if (deadline) clearTimeout(deadline);
      }
    } finally {
      if (language === "sql") {
        sql.current?.dispose();
        sql.current = null;
      }
      running.current = false;
      if (alive.current) {
        setBusy(null);
        idle.current = setTimeout(dispose, 90000);
      }
    }
  }
  return (
    <Context.Provider
      value={{
        busy,
        activeEditor,
        selectEditor,
        shared,
        setShared,
        run,
        stop: () => python.current?.stop(),
      }}
    >
      {children}
    </Context.Provider>
  );
}
export function useLessonRuntime() {
  const value = useContext(Context);
  if (!value)
    throw Error("Inline execution requires a lesson runtime provider.");
  return value;
}
export function SessionControls() {
  const r = useLessonRuntime();
  return (
    <div className="lesson-session">
      <label>
        <input
          type="checkbox"
          checked={r.shared}
          disabled={!!r.busy}
          onChange={(e) => r.setShared(e.target.checked)}
        />{" "}
        Share Python variables between cells (explicit notebook session)
      </label>
      <p>
        Default: independent namespaces. Shared variables clear on Stop, mode
        change, leaving this lesson, or 90 seconds of idle time. SQL runs
        independently. Nothing runs on page load.
      </p>
    </div>
  );
}
