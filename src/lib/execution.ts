import type { PrivateArtifact } from "./execution-api";
import { createExecutionClient } from "./execution-api";
import type { AccessTokenProvider } from "./execution-auth";
export type Language =
  "python" | "sql" | "javascript" | "typescript" | "cpp" | "java";
export interface ExecutionResult {
  status:
    "completed" | "failed" | "timeout" | "rejected" | "unavailable" | "error";
  stdout: string;
  stderr: string;
  exit_code: number | null;
  execution_time_ms: number;
  artifacts: { type: string; data: string }[];
  remoteArtifacts?: PrivateArtifact[];
  httpStatus?: number;
  retryAfter?: number;
  requestId?: string;
}
export const samples: Record<Language, string[]> = {
  python: [
    '# Your browser is your Python lab.\nimport numpy as np\n\nx = np.array([1, 2, 3, 4, 5])\nprint("Mean:", x.mean())\nprint("Standard deviation:", round(x.std(), 3))',
    'name = input("Your name: ")\nprint(f"Hello, {name}!")',
    'import matplotlib.pyplot as plt\nplt.plot([1, 2, 3, 4], [1, 4, 9, 16], marker="o")\nplt.xlabel("x")\nplt.ylabel("x squared")\nplt.show()',
    'import pandas as pd\ndf = pd.DataFrame({"feature": [1, 2, 3], "target": [2, 4, 6]})\nprint(df.to_string(index=False))',
  ],
  sql: [
    "SELECT range AS x, range * range AS squared\nFROM range(1, 6);",
    "SELECT category, AVG(value) AS average\nFROM (VALUES ('A', 10), ('A', 20), ('B', 30)) t(category, value)\nGROUP BY category;",
  ],
  javascript: [
    'const values = [1, 2, 3, 4, 5];\nconsole.log("Mean:", values.reduce((a, b) => a + b, 0) / values.length);',
  ],
  typescript: [
    "const square = (x: number): number => x * x;\nconsole.log(square(7));",
  ],
  cpp: [
    '#include <iostream>\nint main() {\n  std::cout << "Hello, ML engineer!" << std::endl;\n  return 0;\n}',
  ],
  java: [
    'public class Main {\n  public static void main(String[] args) {\n    System.out.println("Hello, ML engineer!");\n  }\n}',
  ],
};
export class PythonRunner {
  private worker: Worker | null = null;
  private cancel: (() => void) | null = null;
  stop() {
    this.worker?.terminate();
    this.worker = null;
    this.cancel?.();
    this.cancel = null;
  }
  run(
    code: string,
    stdin = "",
    status?: (s: string) => void,
    options?: { isolated?: boolean },
  ): Promise<ExecutionResult> {
    if (this.cancel)
      return Promise.reject(new Error("A Python cell is already running."));
    if (!this.worker) this.worker = new Worker("/workers/python.js");
    return new Promise((resolve, reject) => {
      const timeout = setTimeout(() => {
        this.stop();
        reject(
          new Error(
            "Python stopped after 120 seconds. Runtime state was cleared.",
          ),
        );
      }, 120000);
      const finish = () => {
        clearTimeout(timeout);
        this.cancel = null;
      };
      this.cancel = () => {
        finish();
        reject(new Error("Execution stopped. Python variables were cleared."));
      };
      this.worker!.onmessage = (e) => {
        if (e.data.status === "loading" || e.data.status === "progress") {
          status?.(e.data.message || "Loading Python runtime…");
          return;
        }
        finish();
        resolve(e.data);
      };
      this.worker!.onerror = (e) => {
        finish();
        this.worker?.terminate();
        this.worker = null;
        reject(
          new Error(
            e.message ||
              "Python runtime unavailable. Check your connection to the runtime CDN.",
          ),
        );
      };
      this.worker!.postMessage({
        code,
        stdin,
        isolated: options?.isolated || false,
      });
    });
  }
}
export async function remoteRun(
  language: "python" | "cpp" | "java",
  code: string,
  stdin: string,
  signal: AbortSignal,
  getAccessToken?: AccessTokenProvider,
  timeoutSeconds = 10,
): Promise<ExecutionResult> {
  return createExecutionClient({ getAccessToken })(
    language,
    code,
    stdin,
    signal,
    timeoutSeconds,
  );
}
export async function runScript(
  code: string,
  language: "javascript" | "typescript",
  signal: AbortSignal,
): Promise<ExecutionResult> {
  if (language === "typescript") {
    const ts = await import("typescript");
    const result = ts.transpileModule(code, {
      compilerOptions: {
        target: ts.ScriptTarget.ES2022,
        module: ts.ModuleKind.None,
      },
      reportDiagnostics: true,
    });
    const errors = result.diagnostics?.filter(
      (d) => d.category === ts.DiagnosticCategory.Error,
    );
    if (errors?.length)
      throw new Error(
        ts.flattenDiagnosticMessageText(errors[0].messageText, "\n"),
      );
    code = result.outputText;
  }
  if (signal.aborted) throw new Error("Execution stopped.");
  const body = `const lines=[]; const start=performance.now(); console.log=(...args)=>lines.push(args.map(a=>typeof a==='object'?JSON.stringify(a):String(a)).join(' ')); console.error=console.log; try { ${code}\n;postMessage({status:'completed',stdout:lines.join('\\n'),stderr:'',exit_code:0,execution_time_ms:performance.now()-start,artifacts:[]}); } catch(e){postMessage({status:'failed',stdout:lines.join('\\n'),stderr:String(e),exit_code:1,execution_time_ms:performance.now()-start,artifacts:[]});}`;
  // A separate origin-less data worker has no document, cookies or localStorage access.
  const worker = new Worker(`data:text/javascript,${encodeURIComponent(body)}`);
  return new Promise((resolve, reject) => {
    const cleanup = () => {
      clearTimeout(timer);
      signal.removeEventListener("abort", abort);
      worker.terminate();
    };
    const abort = () => {
      cleanup();
      reject(new Error("Execution stopped."));
    };
    const timer = setTimeout(() => {
      cleanup();
      reject(new Error("Script stopped after 10 seconds."));
    }, 10000);
    signal.addEventListener("abort", abort, { once: true });
    worker.onmessage = (e) => {
      cleanup();
      resolve(e.data);
    };
    worker.onerror = (e) => {
      cleanup();
      reject(new Error(e.message));
    };
  });
}
export class SqlRunner {
  private generation = 0;
  private db: import("@duckdb/duckdb-wasm").AsyncDuckDB | null = null;
  private worker: Worker | null = null;
  async run(code: string): Promise<ExecutionResult> {
    const generation = this.generation;
    const start = performance.now();
    if (!this.db) {
      const duck = await import("@duckdb/duckdb-wasm");
      if (generation !== this.generation)
        throw Error("SQL session was disposed.");
      const bundle = await duck.selectBundle(duck.getJsDelivrBundles());
      const url = URL.createObjectURL(
        new Blob([`importScripts(${JSON.stringify(bundle.mainWorker)});`], {
          type: "text/javascript",
        }),
      );
      try {
        this.worker = new Worker(url);
        this.db = new duck.AsyncDuckDB(new duck.ConsoleLogger(), this.worker);
        await this.db.instantiate(bundle.mainModule, bundle.pthreadWorker);
        if (generation !== this.generation)
          throw Error("SQL session was disposed.");
      } catch (e) {
        this.dispose();
        throw e;
      } finally {
        URL.revokeObjectURL(url);
      }
    }
    const conn = await this.db.connect();
    try {
      const table = await conn.query(code);
      return {
        status: "completed",
        stdout: JSON.stringify(
          table
            .toArray()
            .map((row) =>
              Object.fromEntries(
                Object.entries(row.toJSON()).map(([k, v]) => [
                  k,
                  typeof v === "bigint" ? v.toString() : v,
                ]),
              ),
            ),
          null,
          2,
        ),
        stderr: "",
        exit_code: 0,
        execution_time_ms: performance.now() - start,
        artifacts: [],
      };
    } finally {
      await conn.close();
    }
  }
  dispose() {
    this.generation++;
    this.worker?.terminate();
    this.db = null;
    this.worker = null;
  }
}
