"""Real HTTP, JWT, PostgreSQL, Docker and supervised reaper integration.

Set MLEA_TEST_HTTP=1, MLEA_TEST_DOCKER=1, MLEA_TEST_POSTGRES=1 and an explicit
MLEA_TEST_DATABASE_URL. The disposable database must already be migrated.
"""

import json
import os
import socket
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import uuid4

import docker
import httpx
import jwt
import pytest
from app.models import Artifact, LearningRecord, Profile
from app.services.execution import LABEL
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from sqlalchemy import create_engine, delete
from sqlalchemy.orm import Session

pytestmark = [
    pytest.mark.docker,
    pytest.mark.postgres,
    pytest.mark.skipif(
        os.environ.get("MLEA_TEST_HTTP") != "1",
        reason="Set MLEA_TEST_HTTP=1 for real HTTP integration",
    ),
]


@pytest.fixture(scope="module")
def live_api(tmp_path_factory, request):
    directory = tmp_path_factory.mktemp("live-api")
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public = (
        key.public_key()
        .public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
        .decode()
    )
    with socket.socket() as port_socket:
        port_socket.bind(("127.0.0.1", 0))
        port = port_socket.getsockname()[1]
    issuer = f"https://integration.mlea.invalid/{uuid4()}"
    url = os.environ["MLEA_TEST_DATABASE_URL"]
    assert url.startswith("postgresql+psycopg://")
    environment = os.environ.copy() | {
        "MLEA_DATABASE_URL": url,
        "MLEA_JWT_PUBLIC_KEY": public,
        "MLEA_JWT_ISSUER": issuer,
        "MLEA_JWT_AUDIENCE": "mlea-integration",
        "MLEA_STORAGE_ROOT": str(directory / "artifacts"),
        "MLEA_CONCURRENCY": "2",
        "MLEA_CORS_ORIGINS": '["http://localhost:3000"]',
    }
    failure_mode = getattr(request, "param", None)
    if failure_mode == "missing-image":
        # A missing prebuilt image must fail closed; requests must never pull it.
        environment["MLEA_PYTHON_IMAGE"] = f"mlea-missing-integration:{uuid4().hex}"
    elif failure_mode == "missing-identity":
        environment["MLEA_JWT_PUBLIC_KEY"] = ""
    processes = []
    handles = []
    api_root = Path(__file__).parents[1]
    base = f"http://127.0.0.1:{port}"

    def bearer(subject="learner"):
        now = datetime.now(UTC)
        token = jwt.encode(
            {
                "iss": issuer,
                "aud": "mlea-integration",
                "sub": subject,
                "iat": now,
                "exp": now + timedelta(minutes=30),
            },
            key,
            algorithm="RS256",
        )
        return {"Authorization": f"Bearer {token}"}

    try:
        for name, arguments in (
            (
                "api",
                [
                    "-m",
                    "uvicorn",
                    "app.main:app",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    str(port),
                    "--workers",
                    "1",
                    "--no-access-log",
                ],
            ),
            ("reaper", ["-m", "app.services.reaper"]),
        ):
            log = (directory / f"{name}.log").open("wb")
            handles.append(log)
            processes.append(
                subprocess.Popen(
                    [sys.executable, *arguments],
                    cwd=api_root,
                    env=environment,
                    stdout=log,
                    stderr=subprocess.STDOUT,
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
                )
            )
        deadline = time.monotonic() + 60
        with httpx.Client(base_url=base, timeout=65) as client:
            while True:
                assert all(process.poll() is None for process in processes), (
                    "API/reaper process exited",
                    directory,
                )
                try:
                    readiness = client.get("/api/v1/health/ready")
                    expected = 503 if failure_mode == "missing-image" else 200
                    if readiness.status_code == expected:
                        assert readiness.json()["database"] is True
                        assert readiness.json()["execution"] is (expected == 200)
                        break
                except httpx.TransportError:
                    pass
                assert time.monotonic() < deadline, f"API did not become ready; logs: {directory}"
                time.sleep(0.2)
            yield client, bearer, processes
    finally:
        for process in reversed(processes):
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)
        for handle in handles:
            handle.close()
        # Only remove rows provisioned from this test's unique, cryptographically verified issuer.
        engine = create_engine(url)
        with Session(engine) as db:
            owners = db.query(Profile.id).filter(Profile.issuer == issuer).scalar_subquery()
            db.execute(delete(Artifact).where(Artifact.owner_id.in_(owners)))
            db.execute(delete(LearningRecord).where(LearningRecord.owner_id.in_(owners)))
            db.execute(delete(Profile).where(Profile.issuer == issuer))
            db.commit()
        engine.dispose()


@pytest.mark.parametrize(
    "language,source",
    [
        ("python", "print(int(input()) + 1)"),
        ("cpp", "#include <iostream>\nint main(){int x;std::cin>>x;std::cout<<x+1;}"),
        (
            "java",
            "public class Main {public static void main(String[] a){"
            "System.out.print(new java.util.Scanner(System.in).nextInt()+1);}}",
        ),
    ],
)
def test_authenticated_http_execution(live_api, language, source):
    client, bearer, _ = live_api
    response = client.post(
        "/api/v1/code/run",
        headers=bearer(),
        json={
            "language": language,
            "code": source,
            "stdin": "41\n",
            "timeout_seconds": 20,
        },
    )
    assert response.status_code == 200, response.text
    result = response.json()
    assert result["status"] == "completed" and result["exit_code"] == 0, result
    assert result["stdout"].strip() == "42" and result["stderr"] == ""
    assert result["execution_time_ms"] >= 0 and result["artifacts"] == []
    if evidence := os.environ.get("MLEA_TEST_EVIDENCE_DIR"):
        directory = Path(evidence)
        directory.mkdir(parents=True, exist_ok=True)
        (directory / f"http-{language}.json").write_text(
            json.dumps({"http_status": response.status_code, "result": result}, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )


def test_live_auth_cors_and_artifact_ownership(live_api):
    client, bearer, _ = live_api
    browser = {"Origin": "http://localhost:3000"}
    unauthorized = client.post(
        "/api/v1/code/run", headers=browser, json={"language": "python", "code": "print(1)"}
    )
    assert unauthorized.status_code == 401
    assert unauthorized.headers["www-authenticate"] == "Bearer"
    assert unauthorized.headers["access-control-allow-origin"] == browser["Origin"]
    invalid = client.get(
        "/api/v1/users/me", headers=browser | {"Authorization": "Bearer invalid-jwt"}
    )
    assert invalid.status_code == 401
    assert (
        client.post(
            "/api/v1/code/run",
            headers=bearer(),
            json={
                "language": "ruby",
                "code": "1",
            },
        ).status_code
        == 422
    )
    preflight = client.options(
        "/api/v1/code/run",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "authorization,content-type",
        },
    )
    assert preflight.status_code == 200
    assert preflight.headers["access-control-allow-origin"] == "http://localhost:3000"
    allowed_headers = preflight.headers["access-control-allow-headers"].lower()
    assert "authorization" in allowed_headers and "content-type" in allowed_headers
    denied = client.options(
        "/api/v1/code/run",
        headers={
            "Origin": "https://untrusted.invalid",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert denied.status_code == 400
    response = client.post(
        "/api/v1/code/run",
        headers=bearer(),
        json={
            "language": "python",
            "code": "import matplotlib.pyplot as plt; plt.plot([1,2])",
            "timeout_seconds": 30,
        },
    )
    assert response.status_code == 200, response.text
    result = response.json()
    assert result["status"] == "completed" and result["exit_code"] == 0, result
    artifact = result["artifacts"][0]
    path = f"/api/v1/artifacts/{artifact['id']}/content"
    download = client.get(path, headers=bearer())
    assert download.status_code == 200 and download.content.startswith(b"\x89PNG")
    assert download.headers["cache-control"] == "private, no-store"
    assert client.get(path, headers=bearer("other-learner")).status_code == 404
    assert client.get(path).status_code == 401


def test_live_http_concurrency_and_cleanup(live_api):
    client, bearer, _ = live_api
    engine = docker.from_env(timeout=3)
    try:

        def execute():
            return client.post(
                "/api/v1/code/run",
                headers=bearer(),
                json={
                    "language": "python",
                    "code": "import time;time.sleep(6);print('done')",
                    "timeout_seconds": 20,
                },
            )

        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(execute) for _ in range(2)]
            deadline = time.monotonic() + 15
            while len(engine.containers.list(filters={"label": f"{LABEL}=v1"})) < 2:
                assert time.monotonic() < deadline
                assert not any(job.done() for job in jobs)
                time.sleep(0.05)
            rejected = client.post(
                "/api/v1/code/run",
                headers=bearer() | {"Origin": "http://localhost:3000"},
                json={
                    "language": "python",
                    "code": "print('overflow')",
                },
            )
            assert rejected.status_code == 429 and rejected.headers["retry-after"] == "1"
            assert rejected.json()["status"] == "rejected"
            assert rejected.headers["access-control-allow-origin"] == "http://localhost:3000"
            assert "retry-after" in rejected.headers["access-control-expose-headers"].lower()
            for job in jobs:
                response = job.result(timeout=40)
                assert response.status_code == 200 and response.json()["stdout"].strip() == "done"
        assert not engine.containers.list(all=True, filters={"label": f"{LABEL}=v1"})
    finally:
        engine.close()


@pytest.mark.parametrize(
    "resource,body,update",
    [
        ("progress", {"lesson_id": "intro", "percent": 25}, {"percent": 50}),
        ("quiz-results", {"quiz_id": "q", "score": 1, "maximum": 2}, {"score": 2}),
        ("bookmarks", {"lesson_id": "intro"}, {"lesson_id": "next"}),
        ("notes", {"lesson_id": "intro", "text": "private"}, {"text": "updated"}),
        (
            "study-sessions",
            {"started_at": "2026-12-09T00:00:00Z", "duration_seconds": 60},
            {"duration_seconds": 120},
        ),
        ("goals", {"title": "Learn ML"}, {"completed": True}),
    ],
)
def test_live_learning_crud_and_owner_isolation(live_api, resource, body, update):
    client, bearer, _ = live_api
    owner = bearer(f"owner-{resource}")
    foreign = bearer(f"foreign-{resource}")
    collection = f"/api/v1/me/{resource}"
    created = client.post(collection, headers=owner, json=body)
    assert created.status_code == 201, created.text
    record = created.json()
    item = f"{collection}/{record['id']}"
    assert record["resource"] == resource
    assert client.get(item, headers=owner).json() == record
    assert client.get(collection, headers=owner).json() == [record]
    assert client.get(collection, headers=foreign).json() == []
    assert client.get(item).status_code == 401
    assert client.get(item, headers=foreign).status_code == 404
    assert client.patch(item, headers=foreign, json=update).status_code == 404
    assert client.delete(item, headers=foreign).status_code == 404
    patched = client.patch(item, headers=owner, json=update)
    assert patched.status_code == 200, patched.text
    assert patched.json()["data"].items() >= update.items()
    assert client.get(item, headers=owner).json() == patched.json()
    assert client.delete(item, headers=owner).status_code == 204
    assert client.get(item, headers=owner).status_code == 404
    assert client.get(collection, headers=owner).json() == []


def test_live_profile_and_private_dataset(live_api):
    client, bearer, _ = live_api
    owner, foreign = bearer("dataset-owner"), bearer("dataset-foreign")
    profile = client.patch(
        "/api/v1/users/me", headers=owner, json={"display_name": "Learner", "bio": "ML"}
    )
    assert profile.status_code == 200
    assert client.get("/api/v1/users/me", headers=owner).json() == profile.json()
    assert client.get("/api/v1/users/me", headers=foreign).json()["id"] != profile.json()["id"]
    content = b"x,y\n1,2\n"
    upload = client.post(
        "/api/v1/artifacts?kind=dataset&filename=data.csv",
        headers=owner | {"Content-Type": "application/octet-stream"},
        content=content,
    )
    assert upload.status_code == 201, upload.text
    artifact = upload.json()
    assert "storage_key" not in artifact
    item = f"/api/v1/artifacts/{artifact['id']}"
    assert client.get(item, headers=owner).json() == artifact
    assert client.get("/api/v1/artifacts", headers=owner).json() == [artifact]
    assert client.get("/api/v1/artifacts", headers=foreign).json() == []
    for path in (item, item + "/content"):
        assert client.get(path).status_code == 401
        assert client.get(path, headers=foreign).status_code == 404
    metadata = {"format": "csv", "rows": 1, "columns": ["x", "y"]}
    assert client.put(item + "/dataset", headers=foreign, json=metadata).status_code == 404
    updated = client.put(item + "/dataset", headers=owner, json=metadata)
    assert updated.status_code == 200
    assert all(updated.json()["dataset_metadata"][key] == value for key, value in metadata.items())
    download = client.get(item + "/content", headers=owner)
    assert download.status_code == 200 and download.content == content
    assert download.headers["cache-control"] == "private, no-store"
    assert "attachment" in download.headers["content-disposition"]
    assert client.delete(item, headers=foreign).status_code == 404
    assert client.delete(item, headers=owner).status_code == 204
    assert client.get(item + "/content", headers=owner).status_code == 404


def test_supervised_reaper_removes_expired_container(live_api):
    from app.config import Settings
    from app.schemas.execution import ExecutionRequest
    from app.services.execution import DockerProvider

    client, _, processes = live_api
    assert processes[1].poll() is None
    # This is the final test using this module fixture. Stop the API so its
    # in-process reaper cannot make the independent worker's assertion pass.
    processes[0].terminate()
    processes[0].wait(timeout=10)
    with pytest.raises(httpx.TransportError):
        client.get("/api/v1/health")
    engine = docker.from_env(timeout=3)
    container = None
    try:
        provider = DockerProvider(Settings())
        options = provider.options(ExecutionRequest(language="python", code="print(1)"))
        options["labels"][f"{LABEL}.expires"] = "0"
        # An abandoned CREATED container also needs cleanup; no learner source runs here.
        container = engine.containers.create(**options)
        deadline = time.monotonic() + 20
        while True:
            try:
                engine.containers.get(container.id)
            except docker.errors.NotFound:
                break
            assert time.monotonic() < deadline, "Independent reaper failed to remove expired job"
            time.sleep(0.2)
    finally:
        if container is not None:
            try:
                container.remove(force=True)
            except docker.errors.NotFound:
                pass
        engine.close()


@pytest.mark.parametrize("live_api", ["missing-image", "missing-identity"], indirect=True)
def test_live_frontend_unavailable_responses(live_api, request):
    client, bearer, _ = live_api
    response = client.post(
        "/api/v1/code/run",
        headers=bearer() | {"Origin": "http://localhost:3000"},
        json={"language": "python", "code": "print('must not run')"},
    )
    assert response.status_code == 503, response.text
    assert response.headers["access-control-allow-origin"] == "http://localhost:3000"
    assert response.headers["content-type"].startswith("application/json")
    if request.node.callspec.params["live_api"] == "missing-image":
        body = response.json()
        assert body["status"] == "unavailable" and body["stdout"] == ""
        assert body["exit_code"] is None and body["artifacts"] == []
    else:
        assert response.json() == {"detail": "Identity provider is not configured"}
