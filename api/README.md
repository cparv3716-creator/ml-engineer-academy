# ML Engineer Academy API

FastAPI, PostgreSQL/SQLAlchemy 2, Alembic, private artifact storage and bounded
ephemeral Docker execution. Never run the sandbox harness on your workstation.

See [deployment](../docs/deployment.md) for complete setup, test commands and
monorepo integration, [contract](../docs/api-contract.md) for route behavior,
and [security](../docs/security.md) for the actual isolation boundary.
The [unified backend integration record](../docs/backend/INTEGRATION_STATUS.md)
includes exact PowerShell commands, identity-provider requirements and fresh
Docker/PostgreSQL/HTTP verification evidence.

Quick start from this directory after installing Python 3.12 and a working Linux
Docker engine:

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e '.[dev]'
cp .env.example .env
docker compose up -d db
alembic upgrade head
docker build -t mlea-python:dev ../python-runner
docker build -t mlea-cpp:dev ../cpp-runner
docker build -t mlea-java:dev ../java-runner
uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
```

Configure the JWT public key, issuer and audience in `.env` before using private
routes. `/docs`, `/openapi.json` and `/api/v1/health` are public. Readiness checks
require both PostgreSQL and all three prebuilt runner images.
