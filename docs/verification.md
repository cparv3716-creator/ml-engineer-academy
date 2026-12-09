# Unified repository integration verification - 9 December 2026

The final full run from `integration/backend`, based on unified `academy/main`
at `8a48ccb`, passed **118 tests, zero failed, zero skipped, in 194.41 seconds**.
This includes 77 unit/contract tests and 41 live Docker/PostgreSQL/HTTP tests.
All runner images were built from the unified checkout; development and test
databases migrated to `0001 (head)`. FastAPI and the standalone reaper started
from that checkout; health/readiness returned 200 on port 8001 (8000 was occupied
by the prior backend worktree). Actual authenticated Python, C++ and Java calls
read stdin and returned stdout `42`, exit 0, completed status and execution time.

The added live cases cover CRUD and cross-owner denial for progress, quiz
results, bookmarks, notes, study sessions and goals, profile persistence, private
dataset bytes/metadata, and both 503 envelopes. Browser-facing preflight,
Authorization/Content-Type, 401 and 429/Retry-After checks also passed. Existing
compiler/runtime/timeout/artifact/output/isolation/admission/reaper checks passed.

The first run had 110 passes and eight failures: enforced compiler deadlines,
Docker SDK transport timeouts and an immediate cleanup assertion. The reapers
subsequently cleared the remaining sandboxes. The unchanged full suite passed
on the rerun; no limits were relaxed and no runtime source changed. Both reports
are retained. This records local load sensitivity rather than hiding failures.

See [integration status and exact PowerShell commands](backend/INTEGRATION_STATUS.md),
[final JUnit](backend/evidence/integration/pytest.xml),
[first JUnit](backend/evidence/integration/pytest-first.xml), and
[environment/image/migration evidence](backend/evidence/integration/environment.json).
Effective container snapshots and actual execution JSON are linked in the status
record. No Academy sandbox containers remained after verification.

The standalone reaper test was additionally repeated with all other known Academy
API/reaper processes stopped: **1 passed in 16.37 seconds**, so another reaper
could not satisfy its cleanup assertion. See
[isolated report](backend/evidence/integration/reaper-isolated.xml).
Afterward the unified worktree API/reaper replaced the prior development services
on port 8000; [final service evidence](backend/evidence/integration/final-service.json)
records healthy checks, matching live OpenAPI and zero remaining sandboxes.

Ruff lint/format (43 files), `pip check`, Compose configuration and whitespace
checks passed; OpenAPI regeneration produced no drift. Postman collection lint
passed and its real local smoke run passed all four assertions across three
requests on port 8001, exit 0. This session's local Postman run was available;
the historical policy limitation below applies only to the earlier milestone.
One Starlette/httpx deprecation warning remains. A real production identity
provider, frontend browser sign-in flow, stronger sandbox runtime and deployed
multi-host environment remain unverified. RS256 verification was exercised with
ephemeral test-only signing keys, with no verifier bypass or development tokens.
Docker shared-kernel limitations in [security](security.md) still apply.

## Historical milestone 2 verification - 8 December 2026

**Final result: 109 passed, zero failed, zero skipped, in 145.59 seconds.**
This comprises 77 unit/contract tests and 32 real integration cases, including
all 19 cases deferred from `ce1b543`. Additional integration coverage checks
Python syntax errors, all three effective container configurations, concurrency,
a stopped harness, memory/PID enforcement, authenticated HTTP execution, private
plot delivery, CORS and independent reaper cleanup.

JUnit reports (line endings/trailing whitespace normalized for Git):
[final JUnit](evidence/milestone2/pytest.xml),
[first run](evidence/milestone2/pytest-first.xml), and
[second run](evidence/milestone2/pytest-second.xml). Earlier failures are retained
to show what changed rather than reporting only the successful rerun.

## Environment and setup actually used

Docker Desktop 4.91.0 was installed under the user's local Programs directory
and stopped initially. It was started and its Linux WSL2 engine became reachable.
The engine was Docker 29.8.0, Linux amd64, cgroup v2, kernel
`6.18.33.2-microsoft-standard-WSL2`, with built-in seccomp and memory, swap, CPU
quota and PID controllers. The selected runtime was runc; host Python was 3.12.10.
Exact image IDs, flags and package versions are in
[environment.json](evidence/milestone2/environment.json).

All three runner images were built and rebuilt after the harness fix.
PostgreSQL was started through `api/compose.yaml`: PostgreSQL 17.12 on Debian.
`alembic upgrade head` succeeded for `mlea` (development) and `mlea_test`
(disposable integration database). Development `alembic current` returned
`0001 (head)`. The real PostgreSQL ownership/migration test also passed separately.

FastAPI and the standalone reaper were started. The HTTP suite starts its own
trusted child processes with an ephemeral RS256 key and unique test issuer.
It uses the actual JWT verifier, not a dependency override. It deletes only its
own issuer's rows and verifies the API is stopped before independent reaper cleanup.

After testing, development FastAPI and the standalone reaper were restarted.
The API at `http://127.0.0.1:8000` returned 200 for health and readiness, with
both database and execution ready. No Academy sandbox containers remained.
See [service-health.json](evidence/milestone2/service-health.json).
Development still requires your real identity-provider settings: no token returns
401; a Bearer probe returns 503, `Identity provider is not configured`.
The ephemeral test key/issuer was not installed into development.

## Actual execution and isolation evidence

| Check | Observed result |
| --- | --- |
| Python/C++/Java over authenticated HTTP | Stdin 41 produced stdout 42, exit 0, completed for each language |
| Scientific environment | NumPy, pandas, SciPy, scikit-learn, SymPy, seaborn and Matplotlib imported; analysis returned 3; a real PNG was generated |
| Syntax/compilation errors | Python syntax, GCC and javac failures returned nonzero exits and stderr |
| Runtime errors | Python/Java exceptions and a C++ nonzero runtime exit were returned without crashing the API |
| Timeouts | Infinite programs timed out for all languages; stopping the Python harness triggered the external deadline |
| Output cap | Overflow was rejected; combined returned text stayed <=65,536 UTF-8 bytes |
| Concurrency | Two jobs ran together; a third was rejected; HTTP capacity response was 429 with Retry-After 1 |
| Network | Effective NetworkMode none, no ports; outbound TCP failed inside the sandbox |
| Filesystem | Root mount was read-only; root writes failed; private workspace writes succeeded |
| Identity/privilege | UID 10001, zero effective capabilities, NoNewPrivs 1 and Seccomp 2 observed |
| CPU/memory/processes | One CPU quota, memory/swap ceilings 805,306,368 bytes, PID limit 64; actual cgroup values checked; allocation caused OOM and forks hit EAGAIN |
| Mounts/devices/namespaces | No host binds, anonymous volumes, device requests or privileged execution; no host PID/IPC modes; Docker socket absent |
| Cleanup | Provider cases left no Academy containers; independent reaper removed an expired container while API was stopped |
| Ownership/CORS | Owner JWT retrieved a generated PNG; anonymous/foreign retrieval was denied; allowed and disallowed origins checked |

Effective HostConfig snapshots were read from actual created containers:
[Python](evidence/milestone2/python-container.json),
[C++](evidence/milestone2/cpp-container.json),
[Java](evidence/milestone2/java-container.json).
They show `Privileged=false`, `Binds=null`, empty mounts/devices, `CapDrop=[ALL]`,
no-new-privileges, `ReadonlyRootfs=true`, private IPC, no host PID mode,
CPU/memory/PID limits, and bounded temporary filesystems. The bounded workspace
explicitly permits execution for compiled programs; `/tmp` remains noexec.

Real HTTP samples: [Python](evidence/milestone2/http-python.json),
[C++](evidence/milestone2/http-cpp.json), [Java](evidence/milestone2/http-java.json).
Evidence contains no tokens, environment secrets or private keys.

## Failures found and fixed

1. Raw Requests transport timeouts escaped Docker exception handling and killed
   reaper processes/threads during cold startup. Execution, readiness and cleanup
   now handle those errors, fail closed and keep reapers alive. Regression tests
   cover recovery and releasing capacity even when cleanup/close fails.
2. The first full run had **101 passes and seven failures**. A live mount probe
   showed Docker defaulted the workspace to `rw,nosuid,nodev,noexec`; C++ binaries
   could not start. The provider now explicitly sets exec on that bounded tmpfs,
   with no other privilege/network/mount relaxation. Mount flags and C++ execution pass.
3. Matplotlib's exit cleanup destroyed figures before the old atexit capture
   handler. Capture now runs in the bootstrap's finally block before interpreter
   cleanup. Real PNG delivery/ownership passes; all three harness copies match.
4. The second run had **107 passes and one failure**: the independent reaper
   removed a container between the observer's list and inspect calls. The observer
   now uses atomic get/404 checking. Production reapers tolerate concurrent removal
   during listing and deletion. The final full run passed.
5. Initial image builds hit external package-download timeouts; incomplete Java
   apt indexes also caused dependency failures. Trusted builds now support resumed/
   cached pip downloads and bounded apt retries, with index errors treated as fatal.
   All final builds exited successfully. Learner containers still have no network.

## Reproduction and remaining limits

From the repository root, after image builds and migration of the test database:

```powershell
$env:MLEA_TEST_DOCKER='1'
$env:MLEA_TEST_POSTGRES='1'
$env:MLEA_TEST_HTTP='1'
$env:MLEA_TEST_DATABASE_URL='postgresql+psycopg://mlea:mlea@localhost:5432/mlea_test'
$env:MLEA_TEST_EVIDENCE_DIR=Join-Path (Get-Location) 'docs/evidence/milestone2'
./.venv/Scripts/python.exe -m pytest -c api/pyproject.toml api/tests python-runner/tests cpp-runner/tests java-runner/tests -q --tb=short -ra --junitxml=docs/evidence/milestone2/pytest.xml
```

Ruff lint/formatting, `pip check`, Compose configuration validation and Git
whitespace checks passed. One dependency warning recommends migrating Starlette
TestClient from httpx to httpx2; it did not affect assertions.
Postman CLI checks were blocked by an unreadable managed Private Cloud registry
policy, which was not changed. The previous milestone's successful Postman smoke
run remains historical evidence only.

No previously pending integration case remains unverified on this local machine.
This is not a production security certification: containers share a Linux kernel.
Stronger runtimes, remote Docker TLS, production identity-provider integration,
fleet quotas/admission and multi-host deployments were not tested. See
[security boundaries](security.md), [deployment](deployment.md), and the
[complete frontend contract](frontend-integration.md).
