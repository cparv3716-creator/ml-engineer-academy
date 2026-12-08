// @vitest-environment node
import { describe, it, expect, vi } from "vitest";
import { createExecutionClient, executionStatus } from "@/lib/execution-api";
// Opaque transport fixture only. Never a JWT or a credential accepted by FastAPI.
const getAccessToken = async () => "test-transport-credential";
const signal = () => new AbortController().signal;
const envelope = {
  status: "completed",
  stdout: "2\n",
  stderr: "",
  exit_code: 0,
  execution_time_ms: 10,
  artifacts: [],
};
function fixture(
  body: unknown = envelope,
  status = 200,
  headers: Record<string, string> = {},
) {
  return vi
    .fn<typeof fetch>()
    .mockResolvedValue(new Response(JSON.stringify(body), { status, headers }));
}
describe("authenticated execution contract (transport fixtures, no live identity)", () => {
  it("requires an identity provider before making any request", async () => {
    const fetcher = fixture();
    await expect(
      createExecutionClient({ fetcher })("cpp", "int main(){}", "", signal()),
    ).rejects.toMatchObject({ kind: "authentication", httpStatus: 401 });
    expect(fetcher).not.toHaveBeenCalled();
  });
  it.each(["python", "cpp", "java"] as const)(
    "posts the exact %s contract with the injected bearer credential",
    async (language) => {
      const fetcher = fixture(),
        execute = createExecutionClient({
          origin: "https://api.example.test",
          getAccessToken,
          fetcher,
        });
      const result = await execute(language, "print(2)", "hello", signal(), 30);
      expect(result.stdout).toBe("2\n");
      const [url, request] = fetcher.mock.calls[0];
      expect(url).toBe("https://api.example.test/api/v1/code/run");
      expect(request?.headers).toMatchObject({
        Authorization: "Bearer test-transport-credential",
      });
      expect(JSON.parse(request!.body as string)).toEqual({
        language,
        code: "print(2)",
        stdin: "hello",
        timeout_seconds: 30,
      });
      expect(fetcher).toHaveBeenCalledTimes(1);
    },
  );
  it.each([
    [401, "authentication"],
    [429, "capacity"],
    [503, "unavailable"],
    [422, "validation"],
  ] as const)("handles HTTP %s without retrying", async (status, kind) => {
    const fetcher = fixture({ detail: "Unavailable" }, status, {
      "Retry-After": "1",
      "X-Request-ID": "request-1",
    });
    await expect(
      createExecutionClient({ getAccessToken, fetcher })(
        "java",
        "class Main{}",
        "",
        signal(),
      ),
    ).rejects.toMatchObject({
      kind,
      httpStatus: status,
      requestId: "request-1",
    });
    expect(fetcher).toHaveBeenCalledTimes(1);
  });
  it.each([
    ["timeout", 200],
    ["rejected", 429],
    ["unavailable", 503],
    ["error", 200],
  ] as const)(
    "preserves %s envelopes and null exit codes",
    async (status, httpStatus) => {
      const result = await createExecutionClient({
        getAccessToken,
        fetcher: fixture(
          { ...envelope, status, exit_code: null, stderr: "diagnostic\n" },
          httpStatus,
          { "Retry-After": "1" },
        ),
      })("python", "print(2)", "", signal());
      expect(result).toMatchObject({
        status,
        exit_code: null,
        stderr: "diagnostic\n",
        httpStatus,
        retryAfter: 1,
      });
      expect(executionStatus(result)).not.toBe("Completed");
    },
  );
  it("identifies compiler/runtime errors even when status is completed", async () => {
    const result = await createExecutionClient({
      getAccessToken,
      fetcher: fixture({
        ...envelope,
        exit_code: 1,
        stderr: "compiler error\n",
      }),
    })("cpp", "invalid code", "", signal());
    expect(executionStatus(result)).toBe("Compiler or runtime error");
    expect(result.stderr).toBe("compiler error\n");
  });
  it("keeps private artifact metadata separate from browser output data", async () => {
    const a = {
      id: "b733297e-1b18-484e-984f-6b31b0df1b83",
      kind: "chart",
      filename: "plot.png",
      media_type: "image/png",
      size_bytes: 12,
      sha256: "a".repeat(64),
      created_at: "2026-12-09T00:00:00Z",
      dataset_metadata: null,
    };
    const result = await createExecutionClient({
      getAccessToken,
      fetcher: fixture({ ...envelope, artifacts: [a] }),
    })("python", "print(2)", "", signal());
    expect(result.artifacts).toEqual([]);
    expect(result.remoteArtifacts).toEqual([a]);
  });
  it.each([
    { ...envelope, status: "invented" },
    { ...envelope, stdout: 4 },
    { ...envelope, artifacts: [{ url: "https://evil.test" }] },
  ])("rejects malformed responses", async (body) => {
    await expect(
      createExecutionClient({ getAccessToken, fetcher: fixture(body) })(
        "python",
        "print(2)",
        "",
        signal(),
      ),
    ).rejects.toMatchObject({ kind: "protocol" });
  });
  it("handles a network failure", async () => {
    const fetcher = vi
      .fn<typeof fetch>()
      .mockRejectedValue(new TypeError("network"));
    await expect(
      createExecutionClient({ getAccessToken, fetcher })(
        "python",
        "print(2)",
        "",
        signal(),
      ),
    ).rejects.toMatchObject({ kind: "transport" });
  });
  it("enforces the HTTP deadline and allows cancellation without claiming server cancellation", async () => {
    const fetcher: typeof fetch = async (_url, options) =>
      new Promise((_resolve, reject) =>
        options!.signal!.addEventListener(
          "abort",
          () => reject(new Error("aborted")),
          { once: true },
        ),
      );
    await expect(
      createExecutionClient({ getAccessToken, fetcher, httpTimeoutMs: 5 })(
        "python",
        "while True: pass",
        "",
        signal(),
      ),
    ).rejects.toMatchObject({ kind: "timeout" });
    const controller = new AbortController();
    controller.abort();
    await expect(
      createExecutionClient({ getAccessToken, fetcher })(
        "python",
        "print(2)",
        "",
        controller.signal,
      ),
    ).rejects.toMatchObject({ kind: "cancelled" });
  });
  it("rejects paths in the configured origin and invalid limits before sending", async () => {
    const fetcher = fixture();
    await expect(
      createExecutionClient({
        origin: "https://api.example.test/api",
        getAccessToken,
        fetcher,
      })("python", "print(2)", "", signal()),
    ).rejects.toMatchObject({ kind: "validation" });
    await expect(
      createExecutionClient({ getAccessToken, fetcher })(
        "python",
        "print(2)",
        "",
        signal(),
        31,
      ),
    ).rejects.toMatchObject({ kind: "validation" });
    expect(fetcher).not.toHaveBeenCalled();
  });
});
