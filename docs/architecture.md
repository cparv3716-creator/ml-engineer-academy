# Backend architecture

This is the Agent B staging workspace: `api/` becomes `apps/api/`; the three
`*-runner/` directories become `services/*-runner/`; these documents become
`docs/backend/`. No frontend, curriculum, root configuration or shared
architecture was changed.

## Request and execution boundaries

FastAPI exposes a versioned API. Settings are environment-driven. Middleware
bounds request bytes before parsing and produces structured JSON metadata logs
with generated request IDs. Logs exclude code, stdin, JWTs and uploaded content.
Pydantic validates source size, language, timeout and typed learning payloads.
Dependency functions isolate identity and database sessions from route handlers.

The trusted Docker provider maps only the Python/C++/Java enums to configured,
prebuilt administrator images. Learners cannot supply image names, commands,
mounts, runtime options, environment variables or Docker endpoints. Jobs are
synchronous and stateless. Docker SDK calls run in FastAPI's worker thread pool;
the asyncio loop never runs user code. A process-wide semaphore rejects excess
work immediately. Every container is force-removed in `finally`. A separate
expiry reaper repairs abandoned jobs after process crashes.

Inside each image, a bounded subprocess harness compiles/runs source, combines
stdout/stderr budgets, applies a wall-clock deadline and captures PNGs. External
Docker limits and the provider's independent deadline remain authoritative if
the learner interferes with that harness. Returned metadata is untrusted.

## Persistence and identity

PostgreSQL stores verified issuer/subject profiles, indexed learning records and
private artifact metadata. One SQLAlchemy session serves one request; Alembic
owns schema changes (there is no production `create_all`). Learning records
store schema-validated resource payloads as JSON; unique keys enforce one
progress/bookmark per owner and lesson. This keeps new learning types additive;
typed specialized tables can replace high-volume resources in later migrations.
Quiz results are self-reported practice results, not verified exam grading.

RS256 JWT validation checks signature, fixed algorithm, issuer, audience,
expiration, issued-at and nonempty subject. Provisioning occurs only after that
validation. Key issuance, login, refresh, revocation and key rotation are owned
by an external identity provider. The verifier is a dependency integration seam,
with no anonymous user substitution. Configuring provider verification is
required for every private route and execution.

BlobStore is a small storage port. LocalBlobStore writes private UUID-named
objects outside the web root; API lookups apply owner checks before reads.
Dataset uploads remain opaque files with separately validated metadata; model
uploads are never deserialized. Notebooks are validated nbformat 4 JSON and
downloaded as attachments. Plots are checked as bounded PNGs. Database rollback
deletes newly staged blobs. Crashes can leave inaccessible orphan blobs; use a
retention/reconciliation job before production. The filesystem and PostgreSQL
are not a distributed transaction. Do not back this filesystem with a public
web server.

## Growth boundaries

For horizontal execution scale, put a durable bounded queue between the API and
dedicated trusted orchestration workers. Enforce per-user quotas and global
capacity in that layer. The current semaphore is per process; run one worker
and size each replica explicitly. An external reaper must stay alive during API
outages. Use separate sandbox hosts rather than cohosting PostgreSQL/credentials.

An object-storage adapter can implement BlobStore using private bucket keys and
authenticated downloads. Dataset/model/notebook artifact IDs can later associate
with experiment records. MLflow adapters should hold tracking credentials only
in trusted workers; model registry, job dispatch, deployment, monitoring and tutor
services each need their own authenticated application service port. They are
documented integration points, with no fake endpoints in this milestone.

Notebook files and Python executions work now; persistent kernel sessions,
multi-cell state, notebook execution/export and training workloads require a
future job/session service. SQL execution stays in browser DuckDB-WASM and never
touches the application database.
