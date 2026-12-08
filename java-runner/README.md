# Isolated Java compiler

Build from root: `docker build -t mlea-java:dev java-runner`.
OpenJDK 21 compiles `Main.java` and runs class `Main`. Submit a default-package
class named `Main` with `public static void main(String[] args)`; package
declarations and multi-file projects are outside this milestone.

Compiler/runtime output and stdin are supported. The JVM uses a 256 MiB heap,
bounded stack/code cache and one active processor within the external 768 MiB
container limit. Compilation and execution share the request's total deadline.
No Maven, Gradle, dependency downloads or exported class files.

Only the API's Docker provider supplies the supported isolation controls. Never
invoke `runner/main.py` on a workstation. See `python-runner/README.md` for the
shared protocol and `docs/security.md` for the external isolation boundary.

From `api/`: `pytest -c pyproject.toml ../java-runner/tests -q`; live tests:
`MLEA_TEST_DOCKER=1 pytest tests/test_docker_integration.py -q` (PowerShell: set
`$env:MLEA_TEST_DOCKER='1'` first). All three images must be built.
