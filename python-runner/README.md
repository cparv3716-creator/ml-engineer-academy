# Isolated Python runner

Build: `docker build -t mlea-python:dev python-runner` from the repository root.
The API provider starts this image with all required controls; a bare `docker run`
does **not** establish the supported security configuration.

Python 3.12 with NumPy, pandas, Matplotlib, SciPy, scikit-learn, SymPy and seaborn.
Programs receive UTF-8 stdin and return bounded stdout/stderr. Figures open in
Matplotlib at process exit are saved as up to four PNGs; explicit PNGs in
`/workspace` can also be collected. No display server or network is available.
No persistent notebook kernel or on-demand package installation is provided.

The harness decodes API-created base64 JSON arguments, writes source on an
ephemeral tmpfs, and launches subprocesses **inside the sandbox only**. The API
independently enforces deadlines, bounds logs and validates PNGs. The harness and
its output are not trusted isolation boundaries.

Run tests from `api/` with its dev dependencies installed:

```sh
pytest -c pyproject.toml ../python-runner/tests -q
MLEA_TEST_DOCKER=1 pytest tests/test_docker_integration.py -q
```

PowerShell: `$env:MLEA_TEST_DOCKER='1'` before invoking pytest. Keep all three
`runner/main.py` copies identical; `api/tests/test_runner_sources.py` enforces it.
See `docs/security.md` and `docs/deployment.md` before production use.
