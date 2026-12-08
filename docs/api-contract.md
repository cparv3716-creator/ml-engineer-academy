# API contract

For the complete frontend endpoint/method matrix, request/response types, auth,
error handling, CORS and environment setup, see
[the frontend integration contract](frontend-integration.md). Milestone 2 adds
explicit OpenAPI success models and browser-readable integration headers without
changing the route architecture.

The authoritative machine-readable contract is `api/openapi.json`, exported from
FastAPI. All routes use `/api/v1`. JSON requests forbid unknown fields.

* `GET /health`: public liveness and version. `GET /health/ready`: database and
  Docker readiness, 503 if either is unavailable.
* `POST /code/run`: authenticated Python, C++ or Java execution. Request fields:
  `language`, `code`, `stdin` (default empty), `timeout_seconds` (1–30, default 10).
  Returns `status`, `stdout`, `stderr`, `exit_code`, `execution_time_ms`, `artifacts`.
  Status is completed, timeout, rejected, unavailable or error. Completed includes
  nonzero compiler/runtime exits. Transport 422 means validation failed; 503 means
  infrastructure unavailable; 429 means capacity exhausted. Output overflow is
  rejected. Total timeout includes compilation and program runtime; a separate
  bounded infrastructure allowance covers container startup and result transport.
* `POST /code/python/run`: compatibility endpoint with the original request and
  four-field execution response. Infrastructure/timeout/output failures use
  non-2xx HTTP status codes.
* `GET/PATCH /users/me`: authenticated profile, provisioned from verified issuer
  and subject on first access. No registration, password or token issuing API.
* `GET/POST /me/{progress,quiz-results,bookmarks,notes,study-sessions,goals}` and
  `GET/PATCH/DELETE /me/{resource}/{id}`: owner-scoped learning data. Lists support
  `offset` and `limit` (maximum 100). Progress/bookmarks have one row per lesson.
* `POST /artifacts`: authenticated raw-body upload; query `kind` and `filename`.
  `GET /artifacts`, `GET/DELETE /artifacts/{id}` and
  `GET /artifacts/{id}/content`: private owner-scoped metadata/content. Dataset,
  notebook, chart and model kinds; datasets can receive structured metadata via
  `PUT /artifacts/{id}/dataset`. No public storage URLs or filesystem paths.

Identity uses RS256 Bearer JWTs with configured public key, issuer, audience,
expiration and subject. Missing credentials return 401; an unconfigured identity
provider returns 503. All mutation, learning, artifact and execution routes require
authentication. Health and OpenAPI require none. No development identity bypass.

Code <= 64,000 characters, stdin <= 64,000 characters. Aggregate request-body cap
is configurable (default 12 MiB), artifact cap 10 MiB. Execution output is bounded
to 64 KiB combined UTF-8 bytes; at most four generated PNGs, 1 MiB each. Execution
artifact persistence is transactional at the database boundary, with blob cleanup
on failure. Anonymous/foreign IDs are never accepted as an ownership claim.

SQL runs in frontend DuckDB-WASM. Notebook storage supports valid nbformat 4 JSON;
Python execution is stateless and does not provide a persistent notebook kernel.
MLflow, training, deployments, monitoring and tutor endpoints are intentionally
absent; see architecture integration boundaries.
