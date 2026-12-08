# Frontend API integration contract

This describes the implemented backend, including milestone 2 contract hardening.
The machine-readable contract is [api/openapi.json](../api/openapi.json); regenerate
it from FastAPI with `python scripts/export_openapi.py` from `api/`. Do not generate
frontend calls for the future services mentioned in architecture documentation.

## Connection and authentication

Local origin: `http://127.0.0.1:8000`. Application base path: `/api/v1`.
Requests and JSON responses use UTF-8. Except for health and documentation, every
route below requires `Authorization: Bearer <RS256 JWT>`. Tokens must come from
the configured identity provider and contain matching `iss`/`aud`, a nonempty
`sub` (at most 255 characters), `iat`, and a valid `exp`. This service does not
issue tokens or implement login/refresh/logout. A verified issuer and subject
provision the current user's private profile on first access. Never send an owner
or user ID to select another user's data.

Missing, expired or invalid tokens return 401 with `WWW-Authenticate: Bearer`.
An unconfigured or invalid verification key returns 503. Database failures also
return 503. All private record/file lookups are owner-scoped; foreign and unknown
IDs both return 404. Practice quiz scores are self-reported, not exam certification.

## Every implemented route

Paths in this table are relative to `/api/v1`. `Record<T>`, `Artifact` and the
request type names are defined below. Collection GETs take `offset=0` (integer
>=0) and `limit=50` (integer 1–100); their response is an array, not a paginated
envelope. Ordering is ascending creation timestamp and then ID.

| Method | Path | Request | Success response | Authentication |
| --- | --- | --- | --- | --- |
| GET | `/health` | none | 200 `Health` | public |
| GET | `/health/ready` | none | 200/503 `Readiness` | public |
| POST | `/code/run` | `ExecutionRequest` | 200 `ExecutionResult`; capacity 429 and Docker 503 also use this envelope | Bearer |
| POST | `/code/python/run` | `PythonRequest` | 200 `PythonResult` | Bearer |
| GET | `/users/me` | none | 200 `Profile` | Bearer |
| PATCH | `/users/me` | partial `ProfileUpdate` | 200 `Profile` | Bearer |
| GET | `/me/progress` | pagination | 200 `Record<Progress>[]` | Bearer |
| POST | `/me/progress` | `Progress` | 201 `Record<Progress>` | Bearer |
| GET | `/me/progress/{id}` | none | 200 `Record<Progress>` | Bearer |
| PATCH | `/me/progress/{id}` | partial `Progress` | 200 `Record<Progress>` | Bearer |
| DELETE | `/me/progress/{id}` | none | 204, empty body | Bearer |
| GET | `/me/quiz-results` | pagination | 200 `Record<QuizResult>[]` | Bearer |
| POST | `/me/quiz-results` | `QuizResult` | 201 `Record<QuizResult>` | Bearer |
| GET | `/me/quiz-results/{id}` | none | 200 `Record<QuizResult>` | Bearer |
| PATCH | `/me/quiz-results/{id}` | partial `QuizResult` | 200 `Record<QuizResult>` | Bearer |
| DELETE | `/me/quiz-results/{id}` | none | 204, empty body | Bearer |
| GET | `/me/bookmarks` | pagination | 200 `Record<Bookmark>[]` | Bearer |
| POST | `/me/bookmarks` | `Bookmark` | 201 `Record<Bookmark>` | Bearer |
| GET | `/me/bookmarks/{id}` | none | 200 `Record<Bookmark>` | Bearer |
| PATCH | `/me/bookmarks/{id}` | partial `Bookmark` | 200 `Record<Bookmark>` | Bearer |
| DELETE | `/me/bookmarks/{id}` | none | 204, empty body | Bearer |
| GET | `/me/notes` | pagination | 200 `Record<Note>[]` | Bearer |
| POST | `/me/notes` | `Note` | 201 `Record<Note>` | Bearer |
| GET | `/me/notes/{id}` | none | 200 `Record<Note>` | Bearer |
| PATCH | `/me/notes/{id}` | partial `Note` | 200 `Record<Note>` | Bearer |
| DELETE | `/me/notes/{id}` | none | 204, empty body | Bearer |
| GET | `/me/study-sessions` | pagination | 200 `Record<StudySession>[]` | Bearer |
| POST | `/me/study-sessions` | `StudySession` | 201 `Record<StudySession>` | Bearer |
| GET | `/me/study-sessions/{id}` | none | 200 `Record<StudySession>` | Bearer |
| PATCH | `/me/study-sessions/{id}` | partial `StudySession` | 200 `Record<StudySession>` | Bearer |
| DELETE | `/me/study-sessions/{id}` | none | 204, empty body | Bearer |
| GET | `/me/goals` | pagination | 200 `Record<Goal>[]` | Bearer |
| POST | `/me/goals` | `Goal` | 201 `Record<Goal>` | Bearer |
| GET | `/me/goals/{id}` | none | 200 `Record<Goal>` | Bearer |
| PATCH | `/me/goals/{id}` | partial `Goal` | 200 `Record<Goal>` | Bearer |
| DELETE | `/me/goals/{id}` | none | 204, empty body | Bearer |
| POST | `/artifacts?kind={kind}&filename={filename}` | raw file bytes, `Content-Type: application/octet-stream` | 201 `Artifact` | Bearer |
| GET | `/artifacts` | pagination | 200 `Artifact[]` | Bearer |
| GET | `/artifacts/{id}` | none | 200 `Artifact` | Bearer |
| GET | `/artifacts/{id}/content` | none | 200 private attachment bytes | Bearer |
| DELETE | `/artifacts/{id}` | none | 204, empty body | Bearer |
| PUT | `/artifacts/{id}/dataset` | `DatasetMetadata` | 200 updated `Artifact` | Bearer |

FastAPI also serves public `GET /openapi.json`, `GET /docs`,
`GET /docs/oauth2-redirect`, and `GET /redoc` at the origin, outside `/api/v1`.
CORS middleware handles preflight OPTIONS for allowed origins/methods.

## Request schemas

`?` means optional on creation, with the default described here. PATCH accepts
only supplied fields, merges them with stored values, and revalidates the entire
record. Omitted fields remain unchanged; null is accepted only for nullable
fields. Unknown properties are rejected with 422. Learning numeric fields use
Pydantic's standard conversions; execution inputs use strict types (e.g. a string
or boolean is not accepted as `timeout_seconds`). Nonfinite quiz scores are rejected.

```ts
type Language = "python" | "cpp" | "java";
type PythonRequest = { code: string; stdin?: string; timeout_seconds?: number };
type ExecutionRequest = PythonRequest & { language: Language };
type ProfileUpdate = { display_name?: string; bio?: string };
type Progress = {
  lesson_id: string;
  status?: "in_progress" | "completed";
  percent?: number;
};
type QuizResult = { quiz_id: string; score: number; maximum: number };
type Bookmark = { lesson_id: string };
type Note = { lesson_id: string; text: string };
type StudySession = {
  started_at: string;
  duration_seconds: number;
  lesson_id?: string | null;
};
type Goal = { title: string; target_date?: string | null; completed?: boolean };
type DatasetMetadata = {
  description?: string;
  format: "csv" | "parquet" | "json" | "other";
  rows?: number | null;
  columns?: string[];
  license?: string;
};
```

| Field | Constraints/defaults |
| --- | --- |
| `code` | required, 1–64,000 characters, nonblank, no NUL characters |
| `stdin` | default `""`, maximum 64,000 characters |
| `timeout_seconds` | default 10, integer 1–30; shared compilation/program deadline |
| `display_name`, `bio` | defaults `""`; maximum 120 / 2,000 characters |
| lesson/quiz IDs | required where shown; 1–200 characters; nullable session lesson ID max 200 |
| progress `status`, `percent` | defaults `"in_progress"`, 0; percent integer 0–100; completed requires 100 |
| quiz `score`, `maximum` | finite score >=0, maximum >0, score <=maximum |
| note `text` | 1–20,000 characters |
| session `started_at` | ISO 8601 timestamp with a timezone offset |
| `duration_seconds` | integer 1–86,400 |
| goal `title` | 1–200 characters |
| goal `target_date`, `completed` | timestamp or null, default null; boolean default false |
| dataset `description`, `license` | default `""`; maximum 4,000 / 200 characters |
| dataset `rows`, `columns` | rows integer >=0 or null (default null); up to 1,000 strings (default []) |

Progress and bookmarks are unique per owner/lesson. A duplicate POST returns 409;
update the existing record by ID. Other resources allow multiple records. Lesson
and quiz IDs are references supplied by the frontend curriculum; this separate
backend workspace does not check curriculum existence.

Artifact query `kind` is `dataset`, `chart`, `notebook`, or `model`. Filename is
1–120 ASCII characters: starts with a letter/digit, then letters/digits/dot/space/
underscore/hyphen; no paths. Send raw bytes, not multipart or base64 JSON.
Files must be nonempty and <=10 MiB by default. PNG charts must be valid PNGs with
at most 16 million pixels. Notebook storage checks nbformat=4, metadata object,
cells array, supported cell types and text sources; it does not execute notebooks
or provide a persistent kernel. Models/datasets are opaque bytes, never unpickled
or queried against the application database. Dataset metadata PUT works only on
dataset artifacts and replaces its complete metadata object.

## Response schemas

```ts
type Health = { status: "ok"; version: string };
type Readiness = {
  status: "ok" | "unavailable";
  database: boolean;
  execution: boolean;
};
type Profile = { id: string; display_name: string; bio: string };
type Record<T> = { id: string; resource: string; data: T; created_at: string };
type Artifact = {
  id: string;
  kind: "dataset" | "chart" | "notebook" | "model";
  filename: string;
  media_type: string;
  size_bytes: number;
  sha256: string;
  created_at: string;
  dataset_metadata: DatasetMetadata | null;
};
type PythonResult = {
  stdout: string;
  stderr: string;
  exit_code: number | null;
  execution_time_ms: number;
};
type ExecutionResult = PythonResult & {
  status: "completed" | "timeout" | "rejected" | "unavailable" | "error";
  artifacts: Artifact[];
};
type ErrorResult = { detail: string };
type ValidationResult = {
  detail: Array<{ loc: Array<string | number>; msg: string; type: string }>;
};
```

IDs are opaque UUID strings; timestamps are ISO 8601 strings. Record `resource`
matches its collection name. Stored data responses include defaults, even where
the creation request omitted them. Metadata never contains storage keys or host
paths. Artifacts have no public URL: fetch their content with Bearer auth and
render a frontend-created Blob URL if needed. Downloads set attachment
Content-Disposition, `Cache-Control: private, no-store`, and CSP `sandbox`.
Chart media type is `image/png`, notebooks `application/x-ipynb+json`, and opaque
datasets/models `application/octet-stream`.

Execution returns a single result after completion; there is no streaming or
client cancellation endpoint. Preserve stdout/stderr newlines: `print(2)` returns
`"2\n"`. Status `completed` includes compiler and runtime failures: check
`exit_code` and stderr as well. A negative exit code may indicate a signal.
Null exit code means no reliable program exit code is available. Output overflow
returns `rejected`; output is capped at 64 KiB combined UTF-8 bytes. At most four
generated PNGs, 1 MiB each, may be persisted. Compilation and execution share the
request deadline; an external allowance of five seconds covers sandbox startup/
transport and kills a noncooperative harness. Client HTTP deadlines should leave
room for database and Docker calls (the live suite uses 65 seconds).

For Java, submit default-package `Main` with `public static void main(String[] args)`.
C++ uses C++20. Python packages are preinstalled; network package installation is
unavailable. SQL runs in frontend DuckDB-WASM. Server Python jobs are stateless.

## Error handling

| HTTP | Body / meaning |
| --- | --- |
| 400 | CORS preflight refused (plain text), e.g. an unapproved origin |
| 401 | `ErrorResult`: missing/invalid/expired Bearer token |
| 404 | `ErrorResult`: record/artifact unknown or owned by someone else |
| 405 | method not implemented for a route |
| 409 | `ErrorResult`: duplicate progress/bookmark or database constraint conflict |
| 413 | `ErrorResult`: full body exceeds cap, or artifact empty/too large |
| 422 | `ValidationResult` for input validation; `ErrorResult` for invalid file/type metadata |
| 429 | unified execution: `ExecutionResult(status="rejected")`, `Retry-After: 1` when capacity is exhausted |
| 503 | unified execution Docker failure: `ExecutionResult(status="unavailable")`; auth/database/storage failures: `ErrorResult`; readiness: `Readiness` |
| 500 | `ErrorResult`: unexpected internal failure |

`/code/run` returns HTTP 200 for timeout, output rejection, invalid sandbox result,
and compiler/runtime errors; inspect the status and exit code. The compatibility
Python endpoint instead maps timeout to 408, rejection to 429, infrastructure to
503 and sandbox error to 500, with `ErrorResult` bodies; completed nonzero program
exits still return HTTP 200. HTTP exception/validation envelopes exclude submitted
source values, uploaded content, credentials and internal exception details.
Compiler/runtime stderr is learner output and can include source snippets; render
it as text. Handle either documented
503 envelope; do not assume every failure is an execution result.

## CORS and headers

`MLEA_CORS_ORIGINS` is a JSON array; default `["http://localhost:3000"]`. Origins
must match scheme, host and port exactly. `http://127.0.0.1:3000` must be configured
separately if used. Credentials are allowed. Allowed methods: GET, POST, PUT,
PATCH, DELETE. Allowed request headers: Authorization, Content-Type (plus standard
CORS safelisted headers). No wildcard origin is configured. Preflight max age is
the middleware default, 600 seconds.

The browser can read exposed `X-Request-ID`, `Retry-After`, and Content-Disposition.
Application middleware generates request IDs; it does not trust caller-provided
IDs. The byte-limit rejection also supplies a request ID. Do not put tokens into
URLs or local build-time public variables. Render user notes/filenames as text.

```ts
const response = await fetch(`${apiOrigin}/api/v1/code/run`, {
  method: "POST",
  headers: { Authorization: `Bearer ${accessToken}`, "Content-Type": "application/json" },
  body: JSON.stringify({ language: "python", code: "print(int(input()) + 1)", stdin: "41\n" }),
});
const body = await response.json(); // handle HTTP errors, then status and exit_code
```

## Environment variables

Read from the process environment or `.env` in the API working directory. Frontend
only needs the API origin and its identity provider's public client configuration;
backend database/engine credentials must never enter a frontend bundle.

| Variable | Default / role |
| --- | --- |
| `MLEA_VERSION` | `0.1.0`, health/OpenAPI version |
| `MLEA_DATABASE_URL` | `postgresql+psycopg://mlea:mlea@localhost:5432/mlea` (local development only) |
| `MLEA_CORS_ORIGINS` | `["http://localhost:3000"]` |
| `MLEA_JWT_PUBLIC_KEY` | empty: private routes unavailable; RS256 public PEM, literal `\n` supported |
| `MLEA_JWT_ISSUER` | empty: required exact issuer |
| `MLEA_JWT_AUDIENCE` | empty: required audience |
| `MLEA_DOCKER_HOST` | empty: use Docker SDK environment/local engine; explicit endpoint override |
| `MLEA_PYTHON_IMAGE` | `mlea-python:dev` |
| `MLEA_CPP_IMAGE` | `mlea-cpp:dev` |
| `MLEA_JAVA_IMAGE` | `mlea-java:dev` |
| `MLEA_SANDBOX_RUNTIME` | unset: engine default; optional installed stronger runtime |
| `MLEA_CONCURRENCY` | 2, range 1–32, per process |
| `MLEA_MEMORY_MB` | 768, range 256–4096 |
| `MLEA_WORKSPACE_MB` | 128, range 32–512 |
| `MLEA_OUTPUT_BYTES` | 65,536, range 1,024–65,536 |
| `MLEA_ARTIFACT_BYTES` | 10,485,760, range 1,024–10,485,760 |
| `MLEA_REQUEST_BYTES` | 12,582,912, range 262,144–16,777,216 |
| `MLEA_STORAGE_ROOT` | `.data/artifacts`, private directory outside the web root |
| `DOCKER_HOST` | Docker SDK engine endpoint if no MLEA override; SDK does not read CLI contexts |
| `DOCKER_TLS_VERIFY`, `DOCKER_CERT_PATH` | SDK TLS with the default environment-based client (leave MLEA_DOCKER_HOST empty); no learner access |
| `POSTGRES_PASSWORD` | Compose only, development default `mlea`; must match the database URL |

## Local commands (PowerShell, repository root)

```powershell
python -m venv .venv
.venv/Scripts/Activate.ps1
python -m pip install -e './api[dev]'
Copy-Item api/.env.example api/.env
# Configure the real provider PUBLIC key, issuer and audience in api/.env.
docker build -t mlea-python:dev python-runner
docker build -t mlea-cpp:dev cpp-runner
docker build -t mlea-java:dev java-runner
Set-Location api
docker compose up -d --wait db
alembic upgrade head
uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
```

From `api/` in a second activated terminal: `python -m app.services.reaper`.
Docker Desktop must be running in Linux-container mode. On Windows the SDK
normally uses `npipe:////./pipe/docker_engine`; if necessary explicitly set
`DOCKER_HOST=npipe:////./pipe/dockerDesktopLinuxEngine` for this engine. A healthy
readiness response requires PostgreSQL, the Linux engine's security controllers,
and all three prebuilt images. No learner request pulls images or falls back to
host execution. See [deployment](deployment.md) for integration into `apps/api`
and `services/*-runner`, and [verification](verification.md) for actual evidence.
