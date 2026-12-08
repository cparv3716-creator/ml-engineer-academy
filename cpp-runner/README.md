# Isolated C++ compiler

Build from root: `docker build -t mlea-cpp:dev cpp-runner`.
GCC 14 compiles C++20 source as `main.cpp` with `-O0 -pipe`, then runs it from
the bounded executable workspace tmpfs. Compilation and execution share a total
deadline and output budget. Compiler errors return nonzero exit codes and stderr;
successful compilation produces no exported native binary artifact.

Only the API's Docker provider supplies the supported isolation controls. Never
invoke `runner/main.py` on a workstation. See `python-runner/README.md` for the
shared protocol and `docs/security.md` for the external isolation boundary.

From `api/`: `pytest -c pyproject.toml ../cpp-runner/tests -q`; live tests:
`MLEA_TEST_DOCKER=1 pytest tests/test_docker_integration.py -q` (PowerShell: set
`$env:MLEA_TEST_DOCKER='1'` first). All three images must be built.
