import json
from unittest.mock import Mock

import pytest
from app.config import Settings
from app.schemas.execution import ExecutionRequest
from app.services.execution import LABEL, DockerProvider
from docker.errors import DockerException, NotFound
from requests.exceptions import ConnectionError, ReadTimeout


@pytest.fixture
def docker_pair():
    client = Mock()
    client.info.return_value = {
        "OSType": "linux",
        "MemoryLimit": True,
        "PidsLimit": True,
        "CpuCfsQuota": True,
        "SecurityOptions": ["name=seccomp,profile=builtin"],
    }
    container = client.containers.create.return_value
    container.status = "exited"
    container.attrs = {"State": {"OOMKilled": False}}
    container.logs.return_value = [
        json.dumps(
            {
                "status": "completed",
                "stdout": "2\n",
                "stderr": "",
                "exit_code": 0,
                "execution_time_ms": 1,
                "artifacts": [],
                "files": [],
            }
        ).encode()
    ]
    return client, container


def request(language="python"):
    return ExecutionRequest(language=language, code="print(2)", timeout_seconds=1)


def test_actual_isolation_configuration(docker_pair):
    client, container = docker_pair
    provider = DockerProvider(Settings(_env_file=None), lambda: client)
    result = provider.run(request())
    assert result.response.stdout == "2\n"
    options = client.containers.create.call_args.kwargs
    assert options["user"] == "10001:10001"
    assert options["network_disabled"] and options["network_mode"] == "none"
    assert options["read_only"] and not options["privileged"]
    assert options["cap_drop"] == ["ALL"]
    assert options["security_opt"] == ["no-new-privileges:true"]
    assert options["nano_cpus"] == 1_000_000_000
    assert options["mem_limit"] == options["memswap_limit"] == "768m"
    assert options["pids_limit"] == 64
    assert options["tmpfs"]["/workspace"].startswith("rw,exec,nosuid,nodev,size=128m")
    assert "noexec" in options["tmpfs"]["/tmp"]
    assert "volumes" not in options and "mounts" not in options
    assert "pid_mode" not in options and "ipc_mode" not in options
    assert options["restart_policy"] == {"Name": "no"}
    assert options["log_config"]["Config"]["max-size"] == "8m"
    assert not any(
        "SECRET" in name or "JWT" in name or "DATABASE" in name for name in options["environment"]
    )
    assert options["labels"][LABEL] == "v1"
    container.remove.assert_called_once_with(force=True)
    client.close.assert_called_once()


def test_no_docker_fails_closed():
    provider = DockerProvider(Settings(_env_file=None), Mock(side_effect=DockerException("down")))
    assert provider.run(request()).response.status == "unavailable"
    assert not provider.ready()


@pytest.mark.parametrize("failure", ["start", "reload", "logs"])
def test_cleanup_on_infrastructure_errors(docker_pair, failure):
    client, container = docker_pair
    getattr(container, failure).side_effect = DockerException("daemon error")
    provider = DockerProvider(Settings(_env_file=None), lambda: client)
    assert provider.run(request()).response.status == "unavailable"
    container.remove.assert_called_once_with(force=True)
    assert provider.slots.acquire(blocking=False)


def test_external_deadline_kills_and_removes(docker_pair, monkeypatch):
    client, container = docker_pair
    container.status = "running"
    now = [0.0]
    monkeypatch.setattr("app.services.execution.time.monotonic", lambda: now[0])
    monkeypatch.setattr(
        "app.services.execution.time.sleep", lambda _: now.__setitem__(0, now[0] + 1)
    )
    result = DockerProvider(Settings(_env_file=None), lambda: client).run(request())
    assert result.response.status == "timeout"
    container.kill.assert_called_once()
    container.remove.assert_called_once_with(force=True)


def test_wire_output_limit(docker_pair):
    client, container = docker_pair
    container.logs.return_value = [b"x" * 6_000_001]
    result = DockerProvider(Settings(_env_file=None), lambda: client).run(request())
    assert result.response.status == "rejected"
    container.remove.assert_called_once_with(force=True)


@pytest.mark.parametrize(
    "body,status",
    [
        ({"stdout": "x" * 65_537}, "rejected"),
        ({"artifacts": [{"url": "/etc/passwd"}]}, "error"),
        ({"files": [{"content": "invalid!"}]}, "error"),
        ({"execution_time_ms": -1}, "error"),
        ({"files": [{}] * 5}, "error"),
        ({"status": "unavailable"}, "error"),
    ],
)
def test_untrusted_harness_result(docker_pair, body, status):
    client, container = docker_pair
    data = json.loads(container.logs.return_value[0]) | body
    container.logs.return_value = [json.dumps(data).encode()]
    assert (
        DockerProvider(Settings(_env_file=None), lambda: client).run(request()).response.status
        == status
    )


def test_capacity_limit(docker_pair):
    client, _ = docker_pair
    provider = DockerProvider(Settings(_env_file=None, concurrency=1), lambda: client)
    provider.slots.acquire()
    assert provider.run(request()).response.status == "rejected"
    client.containers.create.assert_not_called()


@pytest.mark.parametrize(
    "change",
    [
        {"OSType": "windows"},
        {"MemoryLimit": False},
        {"PidsLimit": False},
        {"CpuCfsQuota": False},
        {"SecurityOptions": []},
    ],
)
def test_unsupported_security_host_rejected(docker_pair, change):
    client, _ = docker_pair
    client.info.return_value.update(change)
    assert (
        DockerProvider(Settings(_env_file=None), lambda: client).run(request()).response.status
        == "unavailable"
    )
    client.containers.create.assert_not_called()


def test_oom_response(docker_pair):
    client, container = docker_pair
    container.attrs["State"]["OOMKilled"] = True
    assert (
        DockerProvider(Settings(_env_file=None), lambda: client).run(request()).response.status
        == "error"
    )


def test_reaper_scoped_and_expiry_checked(docker_pair):
    client, _ = docker_pair
    expired, active = Mock(), Mock()
    expired.labels = {f"{LABEL}.expires": "0"}
    active.labels = {f"{LABEL}.expires": "9999999999999"}
    client.containers.list.return_value = [expired, active]
    DockerProvider(Settings(_env_file=None), lambda: client).reap()
    expired.remove.assert_called_once_with(force=True)
    active.remove.assert_not_called()
    client.containers.list.assert_called_once_with(
        all=True, filters={"label": f"{LABEL}=v1"}, ignore_removed=True
    )


@pytest.mark.parametrize("error_type", [ReadTimeout, ConnectionError])
def test_transport_errors_fail_closed_and_release_capacity(docker_pair, error_type):
    client, container = docker_pair
    container.reload.side_effect = error_type("engine overloaded")
    provider = DockerProvider(Settings(_env_file=None, concurrency=1), lambda: client)
    assert provider.run(request()).response.status == "unavailable"
    container.remove.assert_called_once_with(force=True)
    assert provider.slots.acquire(blocking=False)


def test_reaper_survives_transport_timeout_and_recovers(docker_pair):
    client, _ = docker_pair
    provider = DockerProvider(Settings(_env_file=None), lambda: client)
    client.containers.list.side_effect = ReadTimeout("engine overloaded")
    provider.reap()  # Must not terminate the independent process or lifespan worker.
    client.containers.list.side_effect = None
    client.containers.list.return_value = []
    provider.reap()
    assert client.containers.list.call_count == 2


def test_readiness_transport_timeout_is_unavailable(docker_pair):
    client, _ = docker_pair
    client.info.side_effect = ReadTimeout("engine overloaded")
    assert not DockerProvider(Settings(_env_file=None), lambda: client).ready()


def test_transport_failure_during_cleanup_does_not_leak_slot(docker_pair):
    client, container = docker_pair
    container.remove.side_effect = ReadTimeout("engine overloaded")
    client.close.side_effect = ConnectionError("close failed")
    provider = DockerProvider(Settings(_env_file=None, concurrency=1), lambda: client)
    assert provider.run(request()).response.status == "completed"
    assert provider.slots.acquire(blocking=False)


def test_reaper_continues_when_another_worker_removed_a_container(docker_pair):
    client, _ = docker_pair
    removed, expired = Mock(), Mock()
    removed.labels = expired.labels = {f"{LABEL}.expires": "0"}
    removed.remove.side_effect = NotFound("removed by request cleanup")
    client.containers.list.return_value = [removed, expired]
    DockerProvider(Settings(_env_file=None), lambda: client).reap()
    expired.remove.assert_called_once_with(force=True)
