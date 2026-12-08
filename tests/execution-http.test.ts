// @vitest-environment node
import { it, expect } from "vitest";
import { createExecutionClient, executionStatus } from "@/lib/execution-api";
it.skipIf(!process.env.EXECUTION_SIMULATION_ORIGIN)(
  "uses real HTTP transport against the explicitly local contract stand-in",
  async () => {
    const origin = process.env.EXECUTION_SIMULATION_ORIGIN!;
    if (!/^http:\/\/(localhost|127\.0\.0\.1):\d+$/.test(origin))
      throw new Error(
        "Contract simulation must be local. Never send fixture credentials to a deployment.",
      );
    const execute = createExecutionClient({
      origin,
      getAccessToken: async () => "test-transport-credential",
    });
    for (const [code, status, exit] of [
      ["print(2)", "completed", 0],
      ["while True: pass", "timeout", null],
      ["# capacity fixture", "rejected", null],
      ["# unavailable fixture", "unavailable", null],
      ['raise RuntimeError("fixture")', "completed", 1],
    ] as const) {
      const result = await execute(
        "python",
        code,
        "",
        new AbortController().signal,
      );
      expect(result.status).toBe(status);
      expect(result.exit_code).toBe(exit);
      expect(result.requestId).toBe("local-contract-fixture");
      if (code === "print(2)") expect(result.stdout).toBe("2\n");
      if (code === "# capacity fixture") expect(result.retryAfter).toBe(1);
      if (exit === 1)
        expect(executionStatus(result)).toBe("Compiler or runtime error");
    }
  },
);
