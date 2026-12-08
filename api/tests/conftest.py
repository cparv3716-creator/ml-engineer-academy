from unittest.mock import Mock

import pytest
from app.config import Settings, get_settings
from app.core.auth import Identity, current_identity
from app.core.database import Base, get_db
from app.main import create_app
from app.schemas.execution import ExecutionResponse
from app.services.execution import RunResult
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    engine.dispose()


@pytest.fixture
def provider():
    provider = Mock()
    provider.run.return_value = RunResult(
        ExecutionResponse(status="completed", stdout="2\n", exit_code=0, execution_time_ms=10), []
    )
    provider.ready.return_value = True
    return provider


@pytest.fixture
def app(tmp_path, db, provider):
    settings = Settings(_env_file=None, storage_root=tmp_path / "blobs")
    app = create_app(settings=settings, execution=provider)
    app.dependency_overrides[get_db] = lambda: db
    app.dependency_overrides[current_identity] = lambda: Identity("https://issuer.test", "alice")
    yield app
    get_settings.cache_clear()


@pytest.fixture
def client(app):
    with TestClient(app) as client:
        yield client
