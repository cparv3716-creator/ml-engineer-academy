# Installation, testing and integration

## Local development

Requirements: Python 3.12+, Docker with Linux containers and memory/CPU/PID
controllers plus built-in seccomp; PostgreSQL 17 (Compose supplied). Build the
runner images on that engine, not on a separate inaccessible image store.

From the repository root (POSIX shell):

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -e './api[dev]'
cp api/.env.example api/.env
docker build -t mlea-python:dev python-runner
docker build -t mlea-cpp:dev cpp-runner
docker build -t mlea-java:dev java-runner
cd api
docker compose up -d db
alembic upgrade head
uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
```

PowerShell: use `.venv\Scripts\Activate.ps1` for activation and
`Copy-Item api/.env.example api/.env` for copying. All remaining commands match.
`.env` is read relative to the current directory, so start the API from `api/`.
The Compose password defaults to `mlea` for localhost development only. A custom
`POSTGRES_PASSWORD` must match `MLEA_DATABASE_URL`; never use this default in a
deployed environment. The port binds only 127.0.0.1.

Configure `MLEA_JWT_PUBLIC_KEY`, `MLEA_JWT_ISSUER`, `MLEA_JWT_AUDIENCE` using your
real RS256 identity provider. Use a token with correct audience, issuer, subject,
iat and exp in `Authorization: Bearer <token>`. No token minting/password endpoint
or identity bypass is supplied. JWT subject is scoped by issuer when provisioning.
Public health/docs work before auth setup; private routes fail closed.

Open `http://127.0.0.1:8000/docs`. Liveness:
`curl http://127.0.0.1:8000/api/v1/health`. Readiness:
`curl http://127.0.0.1:8000/api/v1/health/ready`. The latter checks the database,
required engine security controls and all three images, returning 503 on failure.
Source output retains its exact newlines; `print(2)` normally returns `"2\n"`.

Start the independent cleanup process on the same trusted orchestration host
in another activated terminal from `api/`:

```sh
python -m app.services.reaper
```

Stop local services using `docker compose down` from `api/`. Database data lives
in its named volume; this command preserves it. Sandboxes are ephemeral.

## Checks

From `api/`, after installing `.[dev]`:

```sh
pytest tests -m 'not docker and not postgres' -q
ruff check --config pyproject.toml app tests migrations scripts ../python-runner ../cpp-runner ../java-runner
ruff format --config pyproject.toml --check app tests migrations scripts ../python-runner ../cpp-runner ../java-runner
python scripts/export_openapi.py
postman collection lint postman/collections/smoke
postman collection run postman/collections/smoke --report-events=false
```

The Postman smoke suite targets the running actual API: liveness plus auth
requirements. It contains no credentials. API pytest tests use a SQLite database
and a test-only provider double; they check validation, owner checks and status
handling without executing learner source. Provider unit tests assert Docker
configuration, output bounds, independent timeout and all cleanup paths.

Real Docker checks (build all images first):

```sh
MLEA_TEST_DOCKER=1 pytest tests ../python-runner/tests ../cpp-runner/tests ../java-runner/tests -m docker -q
```

PowerShell: `$env:MLEA_TEST_DOCKER='1'`, then the pytest command without the prefix.
Opting in makes missing images, engine or security controllers failures. No
tests ever run learner code on the pytest host. Do not set this against an engine
with unrelated Academy jobs: cleanup assertions expect no concurrent Academy
containers. Tests take longer than unit checks because compilers and timeouts run.

Real PostgreSQL checks require an explicitly disposable test database:

```sh
MLEA_TEST_POSTGRES=1 MLEA_TEST_DATABASE_URL=postgresql+psycopg://mlea:mlea@localhost:5432/mlea_test pytest tests -m postgres -q
```

Create `mlea_test` first with an administrator tool; the test applies migrations
and creates/deletes only its own uniquely identified data. PowerShell uses
`$env:MLEA_TEST_POSTGRES='1'` and `$env:MLEA_TEST_DATABASE_URL='...'` first.
The default suite does not substitute SQLite evidence for PostgreSQL testing.

The milestone 2 HTTP integration suite starts real FastAPI and reaper child
processes with an ephemeral RS256 key and a unique test issuer (no auth bypass).
It needs the explicitly disposable PostgreSQL database migrated first. From
`api/`, in PowerShell (create the test database once; retain it on reruns):

```powershell
docker compose exec -T db createdb -U mlea mlea_test
$env:MLEA_DATABASE_URL='postgresql+psycopg://mlea:mlea@localhost:5432/mlea_test'
alembic upgrade head
$env:MLEA_DATABASE_URL='postgresql+psycopg://mlea:mlea@localhost:5432/mlea'
$env:MLEA_TEST_DOCKER='1'
$env:MLEA_TEST_POSTGRES='1'
$env:MLEA_TEST_HTTP='1'
$env:MLEA_TEST_DATABASE_URL='postgresql+psycopg://mlea:mlea@localhost:5432/mlea_test'
$env:MLEA_TEST_EVIDENCE_DIR='../docs/evidence/milestone2'
pytest -c pyproject.toml tests ../python-runner/tests ../cpp-runner/tests ../java-runner/tests -q
```

The suite verifies real authenticated executions, private plot retrieval, CORS,
concurrent requests/capacity rejection and independent reaper cleanup. It stops
its own trusted child processes and removes only rows from its unique test
issuer. No private keys/tokens are written to evidence. Docker control snapshots
contain selected effective HostConfig fields, image IDs and private user settings;
they omit environment variables, submitted source and mount source paths except
the mount metadata being explicitly checked. The API tests and direct provider
tests must run serially, without unrelated Academy jobs on the same engine.

See [the verification record](verification.md) for the checks actually run in
this workspace, including skipped live tests. Local Postman artifacts have no
cloud binding; cloud governance/workspace checks need a real signed-in workspace.

## Production deployment

The Python runner's trusted image build pins pip 26.3 and enables bounded
[download resumption](https://pip.pypa.io/en/stable/cli/pip/#cmdoption-resume-retries)
with a dedicated BuildKit package cache; that cache is not a runtime mount. Java
image builds retry apt fetches and fail if any package index is unavailable.
These settings address failures observed during milestone 2; learner execution
containers retain disabled networking.

Build the API: `docker build -t mlea-api:0.1.0 api`. Run migrations once as a
release step with `alembic upgrade head`. Run one API worker per replica and the
independent reaper under supervision, injecting real database/JWT/storage config.
Keep blob storage persistent and private; the API image runs as UID 10000. Supply
a writable private storage directory/volume only to the trusted API. Never pass
that volume to execution containers. Docker SDK supports authenticated remote
engine access using `DOCKER_HOST`, `DOCKER_TLS_VERIFY=1`, `DOCKER_CERT_PATH`; a
dedicated sandbox host must have no database or application secret material.
The API image does not mount a Docker socket or configure remote credentials.

Use TLS/ingress auth and per-identity quotas. Give the trusted reaper the same
remote engine credentials. Size replicas explicitly: total execution capacity
is replicas times `MLEA_CONCURRENCY`. There is no cross-replica semaphore. Ensure
host capacity accounts for memory + tmpfs + compiler overhead and bounded logs.
Enable a stronger reviewed runtime with `MLEA_SANDBOX_RUNTIME=runsc` if installed.
Do not enable unconfined seccomp. See the security document for residual risks.

Pin tested dependencies and base images to reviewed versions/digests in a release
pipeline, scan them, and rebuild for security updates. The checked-in Docker tags
are development defaults, not immutable release digests. Back up PostgreSQL and
private storage coherently, reconcile orphan blobs, and define retention/quotas.
Observe structured request logs and sandbox cleanup failures without storing
learner programs or tokens. Disable access logs or redact query strings at ingress
where necessary; authentication tokens must be sent only in headers.

## Monorepo integration

Move `api/` to `apps/api/` and each runner to `services/<language>-runner/`.
Move these documents to `docs/backend/`. Update only the build-context commands,
README links, runner-source consistency test paths and sibling runner test paths.
The API runtime uses image names, not repository-relative runner paths. PostgreSQL
migrations and `/api/v1` stay unchanged. Ask the coordinator to wire shared CI,
root Compose, ingress and frontend CORS origin; do not overwrite shared config.

Frontend should send verified Bearer tokens, use `/code/run` for all languages,
interpret status independently of exit code, and retrieve generated artifacts by
authenticated `/artifacts/{id}/content`. `/code/python/run` remains compatible.
Use lesson IDs from curriculum metadata; the backend stores IDs but does not
validate them against curriculum files in this separate workspace.
