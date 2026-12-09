# Backend integration status

Verification date: 9 December 2026. Branch: `integration/backend`, based on unified
`academy/main` at `8a48ccb`. The branch already existed in the clean worktree
`C:\Users\hp\projects\ml-ea-int-backend`; it was reused without resets or branch
deletion. It contains the complete unified frontend, backend and curriculum.

## Integration contract

The existing implementation remains the integration target:

- `POST /api/v1/code/run` supports `python`, `cpp` and `java`. The Python-only
  endpoint remains a compatibility route. No frontend or curriculum files changed.
- [Frontend contract](../frontend-integration.md) lists every endpoint, request,
  response, authentication requirement, error envelope, limit and environment
  variable. [OpenAPI](../../api/openapi.json) is generated from FastAPI.
- Configure frontend `NEXT_PUBLIC_EXECUTION_API_URL=http://127.0.0.1:8000` as the
  **origin**, then call `/api/v1/code/run` with JSON and a Bearer access token.
  Java requires default-package `Main`; C++ uses C++20. Preserve stdout newlines.
- CORS permits `http://localhost:3000`, POST preflight, Authorization and
  Content-Type. Configure additional exact origins through `MLEA_CORS_ORIGINS`.
- Inspect both HTTP status and execution status/exit code. Compilation/runtime
  failures can return HTTP 200 with `status=completed` and nonzero exit code.
  Timeouts and output overflow also return HTTP 200 with their execution status.
  Capacity exhaustion is 429 with `Retry-After: 1`. A 503 can contain either an
  execution result or `{detail: string}`. Missing/invalid credentials return 401.
- All six learning resources and artifact metadata/content require authenticated
  ownership. Foreign and unknown IDs return 404. There are no public file URLs.

## Identity provider required

Use your actual provider's RS256 **public** PEM key, exact issuer and API audience:
`MLEA_JWT_PUBLIC_KEY`, `MLEA_JWT_ISSUER`, `MLEA_JWT_AUDIENCE`. Public PEM can be read
from a provider-supplied file into an environment variable; literal `\n` is also
supported in `.env`. Never configure a private signing key in the API.

The frontend must obtain/refresh an access token through that provider's supported
client flow and pass `Authorization: Bearer <access token>`. Required claims are
`iss`, `aud`, nonempty `sub` (at most 255 characters), `iat`, and valid `exp`.
No login/token issuer, identity bypass or development token is provided. Keys use
static configuration; coordinate rotation with deployments. Health/docs remain
public; private routes fail closed until identity is configured. Local progress
must not be described as cloud-synchronized until the real client identity flow
and persistence are connected.

## Exact PowerShell startup from the unified repository

Use the unified checkout after this branch is integrated, or this integration
worktree for review. Paths below use the current unified layout (`api/` and root
runner directories); no move into `apps/` or shared root config change is needed.

```powershell
Set-Location C:\Users\hp\projects\ml-engineer-academy
# For this branch before merging, use C:\Users\hp\projects\ml-ea-int-backend instead.
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e './api[dev]'
# Start Docker Desktop in Linux-container mode, then verify its engine:
docker version
docker info
docker build -t mlea-python:dev python-runner
docker build -t mlea-cpp:dev cpp-runner
docker build -t mlea-java:dev java-runner
# Preserve an existing .env rather than overwriting it.
if (-not (Test-Path api/.env)) { Copy-Item api/.env.example api/.env }
# Edit api/.env with real provider public key, issuer and audience.
# Default local database credentials are development-only.
Set-Location api
docker compose up -d --wait db
..\.venv\Scripts\python.exe -m alembic upgrade head
..\.venv\Scripts\python.exe -m alembic current
..\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
```

Second PowerShell terminal (same checkout):

```powershell
Set-Location C:\Users\hp\projects\ml-engineer-academy\api
..\.venv\Scripts\python.exe -m app.services.reaper
```

Third terminal:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health
Invoke-RestMethod http://127.0.0.1:8000/api/v1/health/ready
Start-Process http://127.0.0.1:8000/docs
```

If Windows Docker SDK cannot reach the default pipe, set this in **each backend
terminal** before starting Python:
`$env:DOCKER_HOST='npipe:////./pipe/dockerDesktopLinuxEngine'`.
The SDK does not read Docker CLI contexts. Remote production daemons require
authenticated TLS; never mount the daemon socket into learner containers.
Stop API/reaper with Ctrl+C; `docker compose down` from `api/` preserves DB data.

## Repeat the verification

Use a disposable `mlea_test` database. This command creates it only if absent:

```powershell
# From the checkout root, with Docker/runner images and PostgreSQL ready:
$exists = docker compose -f api/compose.yaml exec -T db psql -U mlea -d postgres -tAc "SELECT 1 FROM pg_database WHERE datname='mlea_test'"
if ($LASTEXITCODE -ne 0) { throw 'Cannot inspect PostgreSQL' }
if ("$exists".Trim() -ne '1') {
  docker compose -f api/compose.yaml exec -T db createdb -U mlea mlea_test
  if ($LASTEXITCODE -ne 0) { throw 'Cannot create test database' }
}
$env:MLEA_DATABASE_URL='postgresql+psycopg://mlea:mlea@localhost:5432/mlea_test'
.\.venv\Scripts\python.exe -m alembic -c api/alembic.ini upgrade head
Remove-Item Env:MLEA_DATABASE_URL
$env:MLEA_TEST_DOCKER='1'
$env:MLEA_TEST_POSTGRES='1'
$env:MLEA_TEST_HTTP='1'
$env:MLEA_TEST_DATABASE_URL='postgresql+psycopg://mlea:mlea@localhost:5432/mlea_test'
$env:MLEA_TEST_EVIDENCE_DIR=Join-Path (Get-Location) 'docs/backend/evidence/integration'
.\.venv\Scripts\python.exe -m pytest -c api/pyproject.toml api/tests python-runner/tests cpp-runner/tests java-runner/tests -q --tb=short -ra --junitxml=docs/backend/evidence/integration/pytest.xml
.\.venv\Scripts\python.exe -m ruff check --config api/pyproject.toml api/app api/tests api/migrations api/scripts python-runner cpp-runner java-runner
.\.venv\Scripts\python.exe -m ruff format --check --config api/pyproject.toml api/app api/tests api/migrations api/scripts python-runner cpp-runner java-runner
.\.venv\Scripts\python.exe -m pip check
```

These tests run serially; avoid other Academy executions during cleanup/admission
assertions. They use actual PostgreSQL, Docker, HTTP and RS256 verification. Test
signing keys exist only in memory and are never configured for development or
saved in evidence. Unit tests use provider/auth doubles separately and do not
attest live isolation. For unit-only checks omit the opt-ins and select
`-m 'not docker and not postgres'`.

## Verification evidence

**118 passed, zero failed, zero skipped, in 194.41 seconds** on the final full
run: 77 unit/contract cases and 41 live Docker/PostgreSQL/HTTP cases. Nine new
live cases verify all six learning resource CRUD/ownership boundaries, profiles
and private datasets, and both frontend-facing 503 envelopes. Existing tests now
also assert browser-readable 401/429 responses and preflight request headers.

- [Final JUnit](evidence/integration/pytest.xml) and
  [first JUnit](evidence/integration/pytest-first.xml). The first run had 110 passes
  and eight failures in 364.31 seconds: compiler deadlines, Docker transport
  unavailability and a cleanup assertion after delayed removal. The reapers
  subsequently cleared the orphan sandboxes. The unchanged full suite then passed;
  no timeout/security relaxation, automatic test retry or runtime source change
  was applied. Keep this first-run evidence when assessing local load sensitivity.
- [Environment](evidence/integration/environment.json): Python 3.12.10, Docker
  Desktop 4.91.0 / Engine 29.8.0, WSL2 Linux/cgroup v2, PostgreSQL 17.12, package
  versions, rebuilt image IDs and both databases at migration `0001`.
- Effective configuration inspected on actual containers:
  [Python](evidence/integration/python-container.json),
  [C++](evidence/integration/cpp-container.json),
  [Java](evidence/integration/java-container.json). All use network `none`,
  UID/GID 10001, no privileged mode/host mounts/devices/socket, dropped ALL
  capabilities, no-new-privileges, read-only rootfs, one CPU, 768 MiB memory/swap,
  PID limit 64 and restricted tmpfs. Inside-container checks confirm seccomp,
  blocked outbound network, filesystem restrictions, PID and memory enforcement.
- Actual authenticated HTTP stdin/execution results:
  [Python](evidence/integration/http-python.json),
  [C++](evidence/integration/http-cpp.json),
  [Java](evidence/integration/http-java.json); all returned stdout `42`, exit 0,
  completed status and measured execution time. Full tests also cover scientific
  imports, real PNG persistence/private retrieval, compilation/syntax/runtime
  errors, all-language timeouts, output caps, concurrent admission and cleanup.
- All three images built successfully from this checkout (cached trusted layers).
  Compose startup/health and configuration validation passed; Alembic upgrade/head
  succeeded for development and test databases. No Academy sandboxes remained
  after the final run. The independent reaper test stops its API first.
- Ruff lint and formatting passed (43 files); `pip check` passed. Regenerating
  `api/openapi.json` produced no contract drift. Git whitespace checks passed.
- Postman 1.85.0: saved collection lint passed, 3 requests / **4 assertions passed**
  against this branch's standalone API on `http://127.0.0.1:8001`, exit 0. See
  [local run output](evidence/integration/postman.txt). Repeat from `api/`:
  `postman collection run postman/collections/smoke --env-var base_url=http://127.0.0.1:8001/api/v1 --report-events=false`.
  No cloud workspace/login was used. This smoke collection verifies health and
  auth requirements; the pytest HTTP suite verifies authenticated execution/CRUD.

The standalone API initially used port 8001 because port 8000 served the earlier
backend worktree. After the full run, all known Academy development API/reaper
processes were stopped and the standalone reaper case repeated without competing
reapers: **1 passed in 16.37 seconds**, with its API stopped before the orphan was
created. See [isolated reaper JUnit](evidence/integration/reaper-isolated.xml).
The unified worktree API and reaper were then restarted and left running on
**port 8000**, replacing those earlier development processes. Final health and
readiness returned 200; live OpenAPI matched the committed contract and no Academy
sandboxes remained. See [final service evidence](evidence/integration/final-service.json).
HTTP tests use automatically allocated separate ports. One Starlette TestClient
httpx deprecation warning remains; no assertion was affected. Reports were
normalized to UTF-8, LF and no trailing whitespace without changing results.

## Operational limitations

[Security](../security.md) documents the enforced controls and trust boundaries.
Docker shares the host kernel; this is not a claim of production sandbox escape
resistance. Public hostile multi-tenant deployment needs a dedicated maintained
sandbox host, reviewed stronger isolation, gateway rate limits/tenant quotas,
distributed admission, storage quotas/retention/scanning and operational review.
The semaphore is per process. No real identity provider/client login has been
configured in this checkout. No cloud synchronization or public deployment was
verified. Generated charts are private attachments; server Python is stateless,
without a persistent notebook kernel. SQL remains browser DuckDB-WASM.
