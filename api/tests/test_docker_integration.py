"""Opt-in live evidence. No test invokes untrusted code on the pytest host."""

import os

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
assert os.getuid() == 10001
assert not os.path.exists('/var/run/docker.sock')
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


def test_effective_docker_controls(live_provider):
    request = ExecutionRequest(language="python", code="import time;time.sleep(1)")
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
    finally:
        if container:
            container.remove(force=True)
        client.close()
