# Verification record — 8 December 2026

Agent B verified the implementation on Windows with Python 3.12.10. This records
what ran, not an assertion that the untested sandbox environment is production
ready.

* `python -m pytest -c api/pyproject.toml api/tests python-runner/tests cpp-runner/tests java-runner/tests -q`:
  **69 passed, 19 skipped**. The skips are 18 opt-in Docker tests and one opt-in
  PostgreSQL test. Unit database and migration tests used SQLite. One dependency
  deprecation warning recommends migrating Starlette TestClient from httpx to
  httpx2; it did not affect the tests.
* `ruff check --config api/pyproject.toml ...`: passed across application,
  migrations, tests, scripts and all runner code.
* `ruff format --config api/pyproject.toml --check ...`: 41 files already formatted.
* `python -m pip check`: no broken requirements.
* `docker compose -f api/compose.yaml config --quiet`: passed configuration validation.
* `postman collection lint postman/collections/smoke`: three requests, no errors or warnings.
* `postman spec lint openapi.json --issueType=syntax`: OpenAPI 3.1, no issues.
* Postman smoke against a real local Uvicorn process: **3 requests, 4 assertions
  passed**. This exercised health and unauthenticated denial on profile/execution
  routes, with cloud event reporting disabled.
* A real DockerProvider invocation with the stopped engine returned `unavailable`
  and no output/artifacts. There was no local execution fallback.

The Docker CLI could not connect to the local Linux engine pipe. Therefore image
builds, live Python/scientific imports, GCC, Java, effective resource enforcement
and real-container cleanup remain unverified here. No PostgreSQL server was
started; its integration test also remains unverified. Run the opt-in suites on
the target Linux sandbox host and a disposable PostgreSQL database before release.

Postman artifacts are local, with no cloud workspace binding or published data.
Collection checks and syntax lint work signed out. Governance lint requires
sign-in; workspace lint requires a real cloud workspace ID, so neither is claimed
as passed. The temporary init-generated empty workspace manifest was removed
rather than supplying an invented workspace identity.

See [deployment](deployment.md) for exact reproducible commands and
[security](security.md) for controls and residual limitations.
