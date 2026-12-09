import { noAccessToken, type AccessTokenProvider } from "./execution-auth";
import type { ExecutionResult } from "./execution";
export type ServerLanguage = "python" | "cpp" | "java";
export interface PrivateArtifact {
  id: string;
  kind: "dataset" | "chart" | "notebook" | "model";
  filename: string;
  media_type: string;
  size_bytes: number;
  sha256: string;
  created_at: string;
  dataset_metadata: unknown;
}
export class ExecutionApiError extends Error {
  constructor(
    message: string,
    public readonly kind:
      | "authentication"
      | "capacity"
      | "unavailable"
      | "validation"
      | "transport"
      | "timeout"
      | "cancelled"
      | "protocol",
    public readonly httpStatus?: number,
    public readonly retryAfter?: number,
    public readonly requestId?: string,
  ) {
    super(message);
    this.name = "ExecutionApiError";
  }
}
const record = (v: unknown): v is Record<string, unknown> =>
  !!v && typeof v === "object" && !Array.isArray(v);
function artifact(v: unknown): v is PrivateArtifact {
  return (
    record(v) &&
    typeof v.id === "string" &&
    /^[a-zA-Z0-9-]{1,100}$/.test(v.id) &&
    ["dataset", "chart", "notebook", "model"].includes(String(v.kind)) &&
    typeof v.filename === "string" &&
    typeof v.media_type === "string" &&
    typeof v.size_bytes === "number" &&
    Number.isInteger(v.size_bytes) &&
    v.size_bytes >= 0 &&
    typeof v.sha256 === "string" &&
    typeof v.created_at === "string"
  );
}
function result(
  v: unknown,
): v is {
  status: "completed" | "timeout" | "rejected" | "unavailable" | "error";
  stdout: string;
  stderr: string;
  exit_code: number | null;
  execution_time_ms: number;
  artifacts: PrivateArtifact[];
} {
  return (
    record(v) &&
    ["completed", "timeout", "rejected", "unavailable", "error"].includes(
      String(v.status),
    ) &&
    typeof v.stdout === "string" &&
    typeof v.stderr === "string" &&
    (v.exit_code === null ||
      (typeof v.exit_code === "number" && Number.isInteger(v.exit_code))) &&
    typeof v.execution_time_ms === "number" &&
    Number.isFinite(v.execution_time_ms) &&
    v.execution_time_ms >= 0 &&
    Array.isArray(v.artifacts) &&
    v.artifacts.every(artifact)
  );
}
function apiOrigin(value: string) {
  if (!value) return "";
  const url = new URL(value);
  if (
    !["http:", "https:"].includes(url.protocol) ||
    url.username ||
    url.password ||
    url.pathname !== "/" ||
    url.search ||
    url.hash
  )
    throw new ExecutionApiError(
      "Execution API configuration must be an HTTP(S) origin without a path or credentials.",
      "validation",
    );
  return url.origin;
}
export function createExecutionClient({
  origin = process.env.NEXT_PUBLIC_EXECUTION_API_URL || "",
  getAccessToken = noAccessToken,
  fetcher = fetch,
  httpTimeoutMs = 65000,
}: {
  origin?: string;
  getAccessToken?: AccessTokenProvider;
  fetcher?: typeof fetch;
  httpTimeoutMs?: number;
} = {}) {
  return async function execute(
    language: ServerLanguage,
    code: string,
    stdin: string,
    signal: AbortSignal,
    timeoutSeconds = 10,
  ): Promise<ExecutionResult> {
    if (
      !["python", "cpp", "java"].includes(language) ||
      !code.trim() ||
      code.length > 64000 ||
      code.includes("\0") ||
      stdin.length > 64000 ||
      !Number.isInteger(timeoutSeconds) ||
      timeoutSeconds < 1 ||
      timeoutSeconds > 30
    )
      throw new ExecutionApiError(
        "Use nonblank code up to 64,000 characters, STDIN up to 64,000 characters and a 1–30 second deadline.",
        "validation",
      );
    const base = apiOrigin(origin),
      controller = new AbortController();
    let expired = false;
    const abort = () => controller.abort();
    if (signal.aborted) controller.abort();
    else signal.addEventListener("abort", abort, { once: true });
    const timer = setTimeout(() => {
      expired = true;
      controller.abort();
    }, httpTimeoutMs);
    try {
      if (controller.signal.aborted)
        throw new ExecutionApiError(
          "Request stopped. A submitted server job can continue until its deadline.",
          "cancelled",
        );
      // Bound identity retrieval too, even if an SDK ignores AbortSignal.
      const token = await new Promise<string | null>((resolve, reject) => {
        const stopped = () => {
          controller.signal.removeEventListener("abort", stopped);
          reject(new Error("Request aborted"));
        };
        controller.signal.addEventListener("abort", stopped, { once: true });
        Promise.resolve()
          .then(() => getAccessToken({ signal: controller.signal }))
          .then(resolve, reject)
          .finally(() =>
            controller.signal.removeEventListener("abort", stopped),
          );
      });
      if (!token)
        throw new ExecutionApiError(
          "Authentication required. Connect your identity provider and sign in before using server execution. Browser Python and SQL remain available.",
          "authentication",
          401,
        );
      if (/[\r\n]/.test(token))
        throw new ExecutionApiError(
          "The identity provider returned an invalid access credential.",
          "authentication",
        );
      const response = await fetcher(base + "/api/v1/code/run", {
        method: "POST",
        headers: {
          Authorization: "Bearer " + token,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          language,
          code,
          stdin,
          timeout_seconds: timeoutSeconds,
        }),
        signal: controller.signal,
        cache: "no-store",
        redirect: "error",
      });
      const retryHeader = response.headers.get("Retry-After"),
        retryAfter =
          retryHeader && /^\d+$/.test(retryHeader)
            ? Number(retryHeader)
            : undefined,
        requestId = response.headers.get("X-Request-ID") || undefined;
      let body: unknown;
      try {
        body = await response.json();
      } catch {
        body = null;
      }
      if (response.status === 401)
        throw new ExecutionApiError(
          "Your access session is missing, expired or invalid. Sign in again through the configured identity provider.",
          "authentication",
          401,
          undefined,
          requestId,
        );
      if (response.status === 429 && !result(body))
        throw new ExecutionApiError(
          "Execution capacity is full. Try again later; the request was not automatically retried.",
          "capacity",
          429,
          retryAfter,
          requestId,
        );
      if (response.status === 503 && !result(body))
        throw new ExecutionApiError(
          "Execution service unavailable. Identity verification, storage or the execution infrastructure may not be ready.",
          "unavailable",
          503,
          undefined,
          requestId,
        );
      if (response.status === 422)
        throw new ExecutionApiError(
          "The execution service rejected the request parameters. Check code size, language and deadline.",
          "validation",
          422,
          undefined,
          requestId,
        );
      if (!response.ok && response.status !== 429 && response.status !== 503)
        throw new ExecutionApiError(
          "Execution request failed (HTTP " + response.status + ").",
          "transport",
          response.status,
          undefined,
          requestId,
        );
      if (
        !result(body) ||
        (response.status === 429 && body.status !== "rejected") ||
        (response.status === 503 && body.status !== "unavailable")
      )
        throw new ExecutionApiError(
          "Execution service returned an invalid response.",
          "protocol",
          response.status,
          undefined,
          requestId,
        );
      return {
        ...body,
        artifacts: [],
        remoteArtifacts: body.artifacts,
        httpStatus: response.status,
        retryAfter,
        requestId,
      };
    } catch (error) {
      if (controller.signal.aborted)
        throw new ExecutionApiError(
          expired
            ? "The execution HTTP request timed out. The server may still be running until its deadline."
            : "Request stopped. A submitted server job can continue until its deadline.",
          expired ? "timeout" : "cancelled",
        );
      if (error instanceof ExecutionApiError) throw error;
      throw new ExecutionApiError(
        "Execution service could not be reached. Check the API origin, connection and backend CORS configuration.",
        "transport",
      );
    } finally {
      clearTimeout(timer);
      signal.removeEventListener("abort", abort);
    }
  };
}
export function executionStatus(result: ExecutionResult) {
  if (result.status === "completed")
    return result.exit_code === 0 ? "Completed" : "Compiler or runtime error";
  return {
    failed: "Failed",
    timeout: "Timed out",
    rejected: "Rejected",
    unavailable: "Service unavailable",
    error: "Execution error",
  }[result.status];
}
