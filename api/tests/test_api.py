import io
from unittest.mock import Mock

import pytest
from app.config import Settings
from app.core.auth import Identity, current_identity
from app.main import create_app
from app.schemas.execution import ExecutionResponse
from app.services.execution import GeneratedFile, RunResult
from fastapi.testclient import TestClient
from PIL import Image


def test_health_and_request_id(client):
    response = client.get("/api/v1/health")
    assert response.json() == {"status": "ok", "version": "0.1.0"}
    assert response.headers["x-request-id"]
    assert response.headers["x-content-type-options"] == "nosniff"
    assert client.get("/api/v1/health/ready").status_code == 200


def test_readiness_failure(client, provider):
    provider.ready.return_value = False
    assert client.get("/api/v1/health/ready").status_code == 503


@pytest.mark.parametrize(
    "changes",
    [
        {"language": "ruby"},
        {"code": ""},
        {"code": " "},
        {"code": "a" * 64_001},
        {"code": "a\x00"},
        {"stdin": "a" * 64_001},
        {"timeout_seconds": 0},
        {"timeout_seconds": 31},
        {"timeout_seconds": True},
        {"timeout_seconds": "10"},
        {"extra": "unsafe"},
    ],
)
def test_execution_validation(client, provider, changes):
    body = {"language": "python", "code": "print(2)"} | changes
    response = client.post("/api/v1/code/run", json=body)
    assert response.status_code == 422
    provider.run.assert_not_called()
    assert all("input" not in error for error in response.json()["detail"])


def test_execution_and_compatibility(client, provider):
    response = client.post("/api/v1/code/run", json={"language": "python", "code": "print(2)"})
    assert response.status_code == 200
    assert response.json()["stdout"] == "2\n"
    assert provider.run.call_args.args[0].timeout_seconds == 10
    response = client.post("/api/v1/code/python/run", json={"code": "print(2)"})
    assert response.json() == {
        "stdout": "2\n",
        "stderr": "",
        "exit_code": 0,
        "execution_time_ms": 10,
    }


@pytest.mark.parametrize(
    "status,stderr,http",
    [
        ("timeout", "deadline", 200),
        ("unavailable", "offline", 503),
        ("rejected", "Execution capacity reached", 429),
        ("error", "bad result", 200),
    ],
)
def test_execution_status_handling(client, provider, status, stderr, http):
    provider.run.return_value = RunResult(ExecutionResponse(status=status, stderr=stderr), [])
    response = client.post("/api/v1/code/run", json={"language": "cpp", "code": "bad"})
    assert response.status_code == http
    assert response.json()["status"] == status


def test_no_private_routes_without_auth(app):
    app.dependency_overrides.pop(current_identity)
    with TestClient(app) as client:
        for path in ("/users/me", "/me/notes", "/artifacts"):
            assert client.get("/api/v1" + path).status_code == 401
        assert (
            client.post("/api/v1/code/run", json={"language": "python", "code": "1"}).status_code
            == 401
        )


def test_private_learning_data(client, app):
    original = client.post("/api/v1/me/notes", json={"lesson_id": "intro", "text": "private"})
    assert original.status_code == 201
    record_id = original.json()["id"]
    assert (
        client.patch(f"/api/v1/me/notes/{record_id}", json={"text": "updated"}).json()["data"][
            "text"
        ]
        == "updated"
    )
    app.dependency_overrides[current_identity] = lambda: Identity("https://issuer.test", "bob")
    assert client.get("/api/v1/me/notes").json() == []
    for method in ("get", "patch", "delete"):
        kwargs = {"json": {"text": "stolen"}} if method == "patch" else {}
        assert getattr(client, method)(f"/api/v1/me/notes/{record_id}", **kwargs).status_code == 404


@pytest.mark.parametrize(
    "resource,body",
    [
        ("progress", {"lesson_id": "one", "status": "completed", "percent": 100}),
        ("quiz-results", {"quiz_id": "q", "score": 8, "maximum": 10}),
        ("bookmarks", {"lesson_id": "one"}),
        ("study-sessions", {"started_at": "2026-12-08T12:00:00Z", "duration_seconds": 60}),
        ("goals", {"title": "Learn ML"}),
    ],
)
def test_learning_crud(client, resource, body):
    response = client.post(f"/api/v1/me/{resource}", json=body)
    assert response.status_code == 201, response.text
    record_id = response.json()["id"]
    assert len(client.get(f"/api/v1/me/{resource}").json()) == 1
    assert client.get(f"/api/v1/me/{resource}/{record_id}").status_code == 200
    assert client.delete(f"/api/v1/me/{resource}/{record_id}").status_code == 204


def test_learning_constraints(client):
    assert (
        client.post(
            "/api/v1/me/progress", json={"lesson_id": "one", "status": "completed"}
        ).status_code
        == 422
    )
    assert (
        client.post(
            "/api/v1/me/quiz-results", json={"quiz_id": "q", "score": 11, "maximum": 10}
        ).status_code
        == 422
    )
    body = {"lesson_id": "one"}
    assert client.post("/api/v1/me/bookmarks", json=body).status_code == 201
    assert client.post("/api/v1/me/bookmarks", json=body).status_code == 409
    assert client.get("/api/v1/me/notes?limit=101").status_code == 422
    assert (
        client.post("/api/v1/me/notes", json=body | {"text": "hi", "owner_id": "bob"}).status_code
        == 422
    )


def test_profile_patch(client):
    first = client.patch("/api/v1/users/me", json={"display_name": "Alice", "bio": "ML"}).json()
    assert first["display_name"] == "Alice"
    assert (
        client.patch("/api/v1/users/me", json={"bio": "Updated"}).json()["display_name"] == "Alice"
    )


def test_private_artifacts(client, app):
    response = client.post("/api/v1/artifacts?kind=dataset&filename=data.csv", content=b"x,y\n1,2")
    assert response.status_code == 201
    artifact_id = response.json()["id"]
    assert "storage_key" not in response.json()
    assert (
        client.put(
            f"/api/v1/artifacts/{artifact_id}/dataset", json={"format": "csv", "rows": 1}
        ).status_code
        == 200
    )
    download = client.get(f"/api/v1/artifacts/{artifact_id}/content")
    assert download.content == b"x,y\n1,2"
    assert download.headers["cache-control"] == "private, no-store"
    app.dependency_overrides[current_identity] = lambda: Identity("https://issuer.test", "bob")
    assert client.get(f"/api/v1/artifacts/{artifact_id}/content").status_code == 404
    assert client.delete(f"/api/v1/artifacts/{artifact_id}").status_code == 404


def test_artifact_validation(client):
    for kind, filename, content in (
        ("dataset", "../secret", b"hi"),
        ("chart", "x.png", b"bad"),
        ("notebook", "x.ipynb", b"{}"),
        ("notebook", "x.ipynb", b"\xff"),
    ):
        assert (
            client.post(
                f"/api/v1/artifacts?kind={kind}&filename={filename}", content=content
            ).status_code
            == 422
        )
    assert (
        client.post("/api/v1/artifacts?kind=model&filename=model.bin", content=b"").status_code
        == 413
    )
    notebook = b'{"nbformat":4,"cells":[],"metadata":{}}'
    assert (
        client.post(
            "/api/v1/artifacts?kind=notebook&filename=x.ipynb", content=notebook
        ).status_code
        == 201
    )


def test_generated_chart_persisted(client, provider):
    buffer = io.BytesIO()
    Image.new("RGB", (10, 10)).save(buffer, format="PNG")
    provider.run.return_value = RunResult(
        ExecutionResponse(status="completed", exit_code=0),
        [GeneratedFile("chart-1.png", buffer.getvalue())],
    )
    response = client.post("/api/v1/code/run", json={"language": "python", "code": "plot()"})
    artifact = response.json()["artifacts"][0]
    assert client.get(f"/api/v1/artifacts/{artifact['id']}/content").content == buffer.getvalue()


def test_invalid_generated_chart_leaves_no_blob(client, provider, app):
    provider.run.return_value = RunResult(
        ExecutionResponse(status="completed"), [GeneratedFile("chart-1.png", b"not png")]
    )
    response = client.post("/api/v1/code/run", json={"language": "python", "code": "1"})
    assert response.status_code == 200
    assert response.json()["status"] == "rejected"
    assert client.get("/api/v1/artifacts").json() == []
    assert not list(app.state.storage.root.glob("*"))


def test_body_limit_including_streamed(tmp_path):
    app = create_app(
        Settings(_env_file=None, request_bytes=262_144, storage_root=tmp_path), execution=Mock()
    )
    # No credentials needed to enforce the pre-parser resource limit.
    with TestClient(app) as client:
        response = client.post("/api/v1/code/run", content=iter([b"x" * 200_000, b"x" * 100_000]))
        assert response.status_code == 413


def test_artifact_delete_removes_private_blob(client, app):
    result = client.post("/api/v1/artifacts?kind=model&filename=model.bin", content=b"model")
    assert result.status_code == 201
    artifact_id = result.json()["id"]
    assert client.delete(f"/api/v1/artifacts/{artifact_id}").status_code == 204
    assert client.get(f"/api/v1/artifacts/{artifact_id}/content").status_code == 404
    assert not list(app.state.storage.root.iterdir())


def test_upload_commit_failure_removes_staged_blob(client, app, db, monkeypatch):
    from sqlalchemy.exc import SQLAlchemyError

    # Provision before failing the upload transaction, so the failure tests blob rollback.
    assert client.get("/api/v1/users/me").status_code == 200
    monkeypatch.setattr(db, "commit", Mock(side_effect=SQLAlchemyError("offline")))
    result = client.post("/api/v1/artifacts?kind=dataset&filename=data.csv", content=b"x\n1")
    assert result.status_code == 503
    assert not list(app.state.storage.root.iterdir())


def test_partial_progress_revalidates_cross_field_rules(client):
    result = client.post("/api/v1/me/progress", json={"lesson_id": "lesson", "percent": 25})
    record_id = result.json()["id"]
    path = f"/api/v1/me/progress/{record_id}"
    assert client.patch(path, json={"status": "completed"}).status_code == 422
    assert client.patch(path, json={"status": "completed", "percent": 100}).status_code == 200
    assert client.patch(path, json={"lesson_id": None}).status_code == 422


def test_learning_openapi_exposes_typed_bodies(client):
    schema = client.get("/openapi.json").json()
    operation = schema["paths"]["/api/v1/me/progress"]["post"]
    assert operation["requestBody"]["content"]["application/json"]["schema"]["$ref"].endswith(
        "/Progress"
    )


def test_frontend_response_contracts_and_upload_schema(client):
    contract = client.get("/openapi.json").json()
    for path, methods in contract["paths"].items():
        for method, operation in methods.items():
            if method == "delete" or path.endswith("/content"):
                continue
            status = "201" if method == "post" and not path.startswith("/api/v1/code/") else "200"
            schema = operation["responses"][status]["content"]["application/json"]["schema"]
            assert schema, f"Missing response schema: {method} {path}"
    upload = contract["paths"]["/api/v1/artifacts"]["post"]["requestBody"]
    assert upload["content"]["application/octet-stream"]["schema"]["format"] == "binary"


def test_browser_can_read_integration_headers(client):
    response = client.get("/api/v1/health", headers={"Origin": "http://localhost:3000"})
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"
    exposed = {
        header.strip().lower()
        for header in response.headers["access-control-expose-headers"].split(",")
    }
    assert {"x-request-id", "retry-after", "content-disposition"} <= exposed
