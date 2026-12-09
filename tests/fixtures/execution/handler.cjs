// Local contract stand-in ONLY. It does not execute code or validate JWTs.
// Sources: docs/frontend-integration.md and api/openapi.json at academy/main.
// Postman loads handlers as CommonJS, including in ESM repositories.
// eslint-disable-next-line @typescript-eslint/no-require-imports
const http = require("node:http");
http
  .createServer(async (req, res) => {
    const send = (status, body, headers = {}) => {
      res.writeHead(status, {
        "Content-Type": "application/json",
        "X-Request-ID": "local-contract-fixture",
        ...headers,
      });
      res.end(JSON.stringify(body));
    };
    if (
      req.method !== "POST" ||
      !["/api/v1/code/run", "/v1/code/run"].includes(req.url)
    )
      return send(501, { detail: "Unmodeled fixture route" });
    // Opaque test transport credential: deliberately not a real JWT.
    if (req.headers.authorization !== "Bearer test-transport-credential")
      return send(401, { detail: "Not authenticated" });
    let body;
    try {
      let raw = "";
      for await (const chunk of req) raw += chunk;
      body = JSON.parse(raw);
    } catch {
      return send(422, { detail: [] });
    }
    if (
      !["python", "cpp", "java"].includes(body.language) ||
      typeof body.code !== "string" ||
      !body.code.trim() ||
      typeof body.stdin !== "string" ||
      !Number.isInteger(body.timeout_seconds)
    )
      return send(422, { detail: [] });
    const result = {
      status: "completed",
      stdout: "2\n",
      stderr: "",
      exit_code: 0,
      execution_time_ms: 10,
      artifacts: [],
    };
    // Named fixture programs choose contract responses; no interpreter is present.
    switch (body.code) {
      case "print(2)":
        return send(200, result);
      case "while True: pass":
        return send(200, {
          ...result,
          status: "timeout",
          stdout: "",
          stderr: "Execution deadline exceeded\n",
          exit_code: null,
        });
      case "# capacity fixture":
        return send(
          429,
          {
            ...result,
            status: "rejected",
            stdout: "",
            stderr: "Execution capacity reached\n",
            exit_code: null,
          },
          { "Retry-After": "1" },
        );
      case "# unavailable fixture":
        return send(503, {
          ...result,
          status: "unavailable",
          stdout: "",
          stderr: "Runner unavailable\n",
          exit_code: null,
        });
      case 'raise RuntimeError("fixture")':
        return send(200, {
          ...result,
          stdout: "",
          stderr: "RuntimeError: fixture\n",
          exit_code: 1,
        });
      default:
        return send(501, { detail: "Unmodeled fixture program" });
    }
  })
  .listen(process.env.PORT);
