"""Docker is the security boundary. The in-container harness is untrusted output."""

import base64
import binascii
import json
import logging
import threading
import time
from dataclasses import dataclass
from typing import Protocol

import docker
from docker.errors import DockerException, NotFound
from docker.types import LogConfig, Ulimit
from requests.exceptions import RequestException

from app.config import Settings
from app.schemas.execution import ExecutionRequest, ExecutionResponse

logger = logging.getLogger(__name__)
LABEL = "org.ml-ea.sandbox"
MAX_WIRE_BYTES = 6_000_000


@dataclass(frozen=True)
class GeneratedFile:
    filename: str
    content: bytes


@dataclass
class RunResult:
    response: ExecutionResponse
    files: list[GeneratedFile]


class ExecutionProvider(Protocol):
    def run(self, request: ExecutionRequest) -> RunResult: ...
    def ready(self) -> bool: ...
    def reap(self) -> None: ...


class DockerProvider:
    """One trusted orchestrator process per worker; no local execution path exists."""

    def __init__(self, settings: Settings, client_factory=None):
        self.settings = settings
        self.slots = threading.BoundedSemaphore(settings.concurrency)
        self.client_factory = client_factory or self._client
        self.images = {
            "python": settings.python_image,
            "cpp": settings.cpp_image,
            "java": settings.java_image,
        }

    def _client(self):
        if self.settings.docker_host:
            return docker.DockerClient(base_url=self.settings.docker_host, timeout=3)
        return docker.from_env(timeout=3)

    @staticmethod
    def _close(client):
        try:
            client.close()
        except (DockerException, RequestException):
            logger.warning("sandbox_client_close_failed")

    @staticmethod
    def _check_host(client):
        info = client.info()
        if info.get("OSType") != "linux":
            raise DockerException("Linux sandbox host required")
        if not all(info.get(key) for key in ("MemoryLimit", "PidsLimit", "CpuCfsQuota")):
            raise DockerException("Required resource controllers unavailable")
        if "name=seccomp,profile=builtin" not in info.get("SecurityOptions", []):
            raise DockerException("Docker's built-in seccomp profile is required")

    def ready(self) -> bool:
        client = None
        try:
            client = self.client_factory()
            self._check_host(client)
            for image in self.images.values():
                client.images.get(image)
            return True
        except (DockerException, RequestException):
            return False
        finally:
            if client is not None:
                self._close(client)

    def reap(self):
        """Recover abandoned containers following worker crashes, across restarts."""
        client = None
        try:
            client = self.client_factory()
            for container in client.containers.list(
                all=True, filters={"label": f"{LABEL}=v1"}, ignore_removed=True
            ):
                try:
                    expires = float(container.labels.get(f"{LABEL}.expires", "inf"))
                    if expires < time.time():
                        container.remove(force=True)
                except NotFound:
                    # The request cleanup or another supervised reaper won the race.
                    continue
        except (DockerException, RequestException, ValueError):
            logger.warning("sandbox_reaper_unavailable")
        finally:
            if client is not None:
                self._close(client)

    def options(self, request: ExecutionRequest) -> dict:
        payload = request.model_dump() | {"output_bytes": self.settings.output_bytes}
        encoded = base64.b64encode(json.dumps(payload).encode()).decode()
        chunks = [encoded[index : index + 32_000] for index in range(0, len(encoded), 32_000)]
        options = {
            "image": self.images[request.language],
            "command": ["python3", "-I", "/opt/runner/main.py", *chunks],
            "user": "10001:10001",
            "network_mode": "none",
            "network_disabled": True,
            "mem_limit": f"{self.settings.memory_mb}m",
            "memswap_limit": f"{self.settings.memory_mb}m",
            "nano_cpus": 1_000_000_000,
            "pids_limit": 64,
            "read_only": True,
            "tmpfs": {
                "/workspace": (
                    f"rw,exec,nosuid,nodev,size={self.settings.workspace_mb}m,"
                    "uid=10001,gid=10001,mode=0700"
                ),
                "/tmp": "rw,noexec,nosuid,nodev,size=16m,uid=10001,gid=10001,mode=0700",
            },
            "working_dir": "/workspace",
            "cap_drop": ["ALL"],
            "security_opt": ["no-new-privileges:true"],
            "privileged": False,
            "stdin_open": False,
            "tty": False,
            "environment": {
                "HOME": "/workspace",
                "TMPDIR": "/workspace",
                "MPLBACKEND": "Agg",
                "MPLCONFIGDIR": "/workspace/.mpl",
                "OPENBLAS_NUM_THREADS": "1",
                "OMP_NUM_THREADS": "1",
                "MKL_NUM_THREADS": "1",
                "PYTHONUNBUFFERED": "1",
            },
            "labels": {
                LABEL: "v1",
                f"{LABEL}.expires": str(time.time() + request.timeout_seconds + 20),
            },
            "ulimits": [
                Ulimit(name="nofile", soft=128, hard=128),
                Ulimit(name="core", soft=0, hard=0),
            ],
            "log_config": LogConfig(type="json-file", config={"max-size": "8m", "max-file": "1"}),
            "restart_policy": {"Name": "no"},
            "init": True,
            "detach": True,
        }
        if self.settings.sandbox_runtime:
            options["runtime"] = self.settings.sandbox_runtime
        return options

    def run(self, request: ExecutionRequest) -> RunResult:
        if not self.slots.acquire(blocking=False):
            return RunResult(
                ExecutionResponse(status="rejected", stderr="Execution capacity reached"), []
            )
        container = client = None
        started = time.monotonic()
        try:
            client = self.client_factory()
            self._check_host(client)
            # Never pull an image on a learner request. Administrators prebuild trusted images.
            client.images.get(self.images[request.language])
            container = client.containers.create(**self.options(request))
            container.start()
            deadline = started + request.timeout_seconds + 5
            while True:
                container.reload()
                if container.status in ("exited", "dead"):
                    break
                if time.monotonic() >= deadline:
                    container.kill()
                    return RunResult(
                        ExecutionResponse(
                            status="timeout",
                            stderr="Execution deadline exceeded",
                            execution_time_ms=int((time.monotonic() - started) * 1000),
                        ),
                        [],
                    )
                time.sleep(0.025)
            if container.attrs.get("State", {}).get("OOMKilled"):
                return RunResult(
                    ExecutionResponse(status="error", stderr="Memory limit exceeded"), []
                )
            raw = bytearray()
            for chunk in container.logs(stream=True, stdout=True, stderr=True):
                if len(raw) + len(chunk) > MAX_WIRE_BYTES:
                    return RunResult(
                        ExecutionResponse(status="rejected", stderr="Output limit exceeded"), []
                    )
                raw.extend(chunk)
            return self._decode(bytes(raw), request)
        except (DockerException, RequestException):
            logger.warning("execution_infrastructure_unavailable")
            return RunResult(
                ExecutionResponse(
                    status="unavailable", stderr="Execution infrastructure unavailable"
                ),
                [],
            )
        finally:
            if container is not None:
                try:
                    container.remove(force=True)
                except (DockerException, RequestException):
                    logger.error("sandbox_cleanup_failed", extra={"container_id": container.id})
            if client is not None:
                self._close(client)
            self.slots.release()

    def _decode(self, raw: bytes, request: ExecutionRequest) -> RunResult:
        try:
            body = json.loads(raw)
            files = body.pop("files", [])
            result = ExecutionResponse.model_validate(body)
            if result.artifacts or len(files) > 4:
                raise ValueError("Untrusted artifact metadata")
            if result.status not in ("completed", "timeout", "rejected", "error"):
                raise ValueError("Invalid harness status")
            if not 0 <= result.execution_time_ms <= (request.timeout_seconds + 5) * 1000:
                raise ValueError("Invalid timing")
            if (
                len(result.stdout.encode()) + len(result.stderr.encode())
                > self.settings.output_bytes
            ):
                return RunResult(
                    ExecutionResponse(status="rejected", stderr="Output limit exceeded"), []
                )
            generated = []
            for index, item in enumerate(files):
                data = base64.b64decode(item["content"], validate=True)
                if len(data) > 1_048_576:
                    raise ValueError("Artifact too large")
                generated.append(GeneratedFile(f"chart-{index + 1}.png", data))
            return RunResult(result, generated)
        except (ValueError, TypeError, KeyError, AttributeError, binascii.Error):
            return RunResult(ExecutionResponse(status="error", stderr="Invalid sandbox result"), [])
