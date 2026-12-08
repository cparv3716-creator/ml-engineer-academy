"""Opt-in live evidence. No test invokes untrusted code on the pytest host."""

import json
import os
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from app.config import Settings
from app.schemas.execution import ExecutionRequest
from app.services.execution import LABEL, DockerProvider

pytestmark = [
    pytest.mark.docker,
    pytest.mark.skipif(
        os.environ.get("MLEA_TEST_DOCKER") != "1",
        reason="Set MLEA_TEST_DOCKER=1 for real sandbox tests",
    ),
]


@pytest.fixture
def live_provider():
    provider = DockerProvider(Settings())
    # Explicit opt-in fails if images/daemon/controllers are absent; never silently skip.
    assert provider.ready(), "Docker/images/security prerequisites unavailable"
    yield provider
    client = provider.client_factory()
    try:
        assert not client.containers.list(all=True, filters={"label": f"{LABEL}=v1"})
    finally:
        client.close()


def run(provider, language, code, stdin="", timeout=10):
    return provider.run(
        ExecutionRequest(language=language, code=code, stdin=stdin, timeout_seconds=timeout)
    )


@pytest.mark.parametrize(
    "language,code",
    [
        ("python", "print(int(input()) + 1)"),
        ("cpp", '#include <iostream>\nint main(){int x;std::cin>>x;std::cout<<x+1<<"\\n";}'),
        (
            "java",
            "public class Main {public static void main(String[] a){"
            "System.out.println(new java.util.Scanner(System.in).nextInt()+1);}}",
        ),
    ],
)
def test_stdin_stdout(live_provider, language, code):
    result = run(live_provider, language, code, "41\n").response
    assert result.status == "completed" and result.exit_code == 0, result
    assert result.stdout.strip() == "42"


@pytest.mark.parametrize(
    "language,code",
    [
        ("cpp", "int main( {"),
        ("python", "def broken(:"),
        ("java", "public class Main { invalid }"),
        ("python", "raise RuntimeError('expected error')"),
        ("cpp", "int main(){return 7;}"),
        (
            "java",
            "public class Main {public static void main(String[] a){"
            'throw new RuntimeException("expected");}}',
        ),
    ],
)
def test_compiler_and_runtime_errors(live_provider, language, code):
    result = run(live_provider, language, code).response
    assert result.status == "completed" and result.exit_code != 0
    if language != "cpp" or "return" not in code:
        assert result.stderr


@pytest.mark.parametrize(
    "language,code",
    [
        ("python", "while True: pass"),
        ("cpp", "int main(){while(true){}}"),
        ("java", "public class Main {public static void main(String[] a){while(true){}}}"),
    ],
)
def test_timeout_cleanup(live_provider, language, code):
    assert run(live_provider, language, code, timeout=3).response.status == "timeout"


def test_output_limit(live_provider):
    result = run(live_provider, "python", "while True: print('x' * 10000)").response
    assert result.status == "rejected"
    assert len(result.stdout.encode()) + len(result.stderr.encode()) <= 65_536


def test_scientific_environment_and_plot(live_provider):
    result = run(
        live_provider,
        "python",
        """
import numpy as np
import pandas as pd
import scipy
import sklearn
import sympy
import seaborn
import matplotlib.pyplot as plt
print(pd.Series(np.arange(3)).sum())
plt.plot([1, 2], [3, 4])
""",
        timeout=30,
    )
    assert result.response.exit_code == 0, result.response
    assert result.response.stdout.strip() == "3"
    assert result.files and result.files[0].content.startswith(b"\x89PNG")


def test_isolation_observed_inside_container(live_provider):
    result = run(
        live_provider,
        "python",
        """
import os, socket
from pathlib import Path
assert os.getuid() == 10001
assert not os.path.exists('/var/run/docker.sock')
assert os.statvfs('/').f_flag & os.ST_RDONLY
assert not (os.statvfs('/workspace').f_flag & os.ST_NOEXEC)
Path('/workspace/probe.txt').write_text('private temporary workspace')
if Path('/sys/fs/cgroup/memory.max').exists():
    assert int(Path('/sys/fs/cgroup/memory.max').read_text()) == 768 * 1024 * 1024
    assert int(Path('/sys/fs/cgroup/pids.max').read_text()) == 64
    quota, period = Path('/sys/fs/cgroup/cpu.max').read_text().split()
    assert int(quota) == int(period)
status = open('/proc/self/status').read()
assert 'NoNewPrivs:\\t1' in status
assert 'Seccomp:\\t2' in status
assert 'CapEff:\\t0000000000000000' in status
for path in ['/root/escape', '/etc/escape']:
    try:
        open(path, 'w').write('bad')
    except OSError:
        pass
    else:
        raise AssertionError('root filesystem writable')
try:
    socket.create_connection(('1.1.1.1', 80), timeout=0.2)
except OSError:
    pass
else:
    raise AssertionError('network available')
assert not any(k.startswith('MLEA_') for k in os.environ)
print('isolated')
""",
    )
    assert result.response.exit_code == 0 and result.response.stdout.strip() == "isolated", result


@pytest.mark.parametrize("language", ["python", "cpp", "java"])
def test_effective_docker_controls(live_provider, language):
    request = ExecutionRequest(language=language, code="invalid source")
    client = live_provider.client_factory()
    container = None
    try:
        container = client.containers.create(**live_provider.options(request))
        container.start()
        container.reload()
        config = container.attrs["HostConfig"]
        assert config["Memory"] == 768 * 1024 * 1024
        assert config["NanoCpus"] == 1_000_000_000
        assert config["PidsLimit"] == 64
        assert config["ReadonlyRootfs"]
        assert config["NetworkMode"] == "none"
        assert config["CapDrop"] == ["ALL"]
        assert not config.get("Binds") and not config["Privileged"]
        assert container.attrs["Config"]["User"] == "10001:10001"
        assert config["MemorySwap"] == config["Memory"]
        assert any(option.split(":")[0] == "no-new-privileges" for option in config["SecurityOpt"])
        assert config.get("PidMode", "") != "host"
        assert config.get("IpcMode", "") != "host"
        assert not config.get("Devices") and not config.get("DeviceRequests")
        assert not config.get("PortBindings")
        assert not any(
            mount["Type"] in ("bind", "volume") for mount in container.attrs.get("Mounts", [])
        )
        assert set(config["Tmpfs"]) == {"/tmp", "/workspace"}
        assert "noexec" in config["Tmpfs"]["/tmp"]
        assert "nodev" in config["Tmpfs"]["/workspace"]
        assert "exec" in config["Tmpfs"]["/workspace"].split(",")
        evidence = os.environ.get("MLEA_TEST_EVIDENCE_DIR")
        if evidence:
            directory = Path(evidence)
            directory.mkdir(parents=True, exist_ok=True)
            snapshot = {
                "container_id": container.id,
                "image_id": container.attrs["Image"],
                "user": container.attrs["Config"]["User"],
                "host_config": {
                    key: config.get(key)
                    for key in (
                        "NetworkMode",
                        "Privileged",
                        "Binds",
                        "CapDrop",
                        "SecurityOpt",
                        "Memory",
                        "MemorySwap",
                        "NanoCpus",
                        "PidsLimit",
                        "ReadonlyRootfs",
                        "Tmpfs",
                        "PidMode",
                        "IpcMode",
                        "Devices",
                        "DeviceRequests",
                        "PortBindings",
                    )
                },
                "mounts": container.attrs.get("Mounts", []),
            }
            (directory / f"{language}-container.json").write_text(
                json.dumps(snapshot, indent=2) + "\n", encoding="utf-8", newline="\n"
            )
    finally:
        if container:
            container.remove(force=True)
        client.close()


def test_concurrent_jobs_and_capacity(live_provider):
    client = live_provider.client_factory()
    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [
                pool.submit(
                    run, live_provider, "python", "import time; time.sleep(4); print('done')"
                )
                for _ in range(2)
            ]
            deadline = time.monotonic() + 15
            while len(client.containers.list(filters={"label": f"{LABEL}=v1"})) < 2:
                assert time.monotonic() < deadline, "Two jobs did not run concurrently"
                assert not any(job.done() for job in jobs), "A concurrent job finished too early"
                time.sleep(0.05)
            rejected = run(live_provider, "python", "print('overflow')").response
            assert rejected.status == "rejected" and rejected.stderr == "Execution capacity reached"
            for job in jobs:
                result = job.result(timeout=30).response
                assert result.status == "completed" and result.stdout.strip() == "done", result
    finally:
        client.close()


def test_external_deadline_when_harness_is_stopped(live_provider):
    started = time.monotonic()
    result = run(
        live_provider,
        "python",
        """
import os, signal
os.kill(os.getppid(), signal.SIGSTOP)
while True: pass
""",
        timeout=1,
    ).response
    assert result.status == "timeout", result
    assert "Execution deadline" in result.stderr
    assert time.monotonic() - started < 15


def test_process_limit_enforced(live_provider):
    result = run(
        live_provider,
        "python",
        """
import errno, os, signal, time
children = []
try:
    for _ in range(80):
        try:
            pid = os.fork()
        except OSError as exc:
            assert exc.errno == errno.EAGAIN
            print('limited', len(children))
            break
        if pid == 0:
            time.sleep(20)
            os._exit(0)
        children.append(pid)
    else:
        raise AssertionError('PID limit not enforced')
finally:
    for pid in children:
        os.kill(pid, signal.SIGKILL)
        os.waitpid(pid, 0)
""",
    ).response
    assert result.status == "completed" and result.exit_code == 0, result
    word, count = result.stdout.strip().split()
    assert word == "limited" and 0 < int(count) < 64


def test_memory_limit_enforced(live_provider):
    result = run(
        live_provider,
        "python",
        """
blocks = []
for _ in range(100):
    blocks.append(bytearray(16 * 1024 * 1024))
print('unexpected success')
""",
    ).response
    assert (result.status == "error" and result.stderr == "Memory limit exceeded") or (
        result.status == "completed" and result.exit_code in (-9, 137)
    ), result
    assert "unexpected success" not in result.stdout
