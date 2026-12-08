"""Container-only harness. Do not invoke on a developer or application host.

This process does not provide isolation. Docker's external controls do.
All responses from this process must be treated as attacker-controlled.
"""

import base64
import json
import os
import resource
import selectors
import signal
import stat
import subprocess
import sys
import time
from pathlib import Path

WORKSPACE = Path("/workspace")
PYTHON_BOOTSTRAP = """
import runpy
import sys

def charts():
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is not None:
        for index, number in enumerate(plt.get_fignums()[:4]):
            plt.figure(number).savefig("/workspace/chart-%s.png" % index)

try:
    runpy.run_path("/workspace/main.py", run_name="__main__")
finally:
    # Matplotlib registers an atexit handler that closes figures. Capture first.
    charts()
"""


def kill_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.wait()


def capture(command, stdin_path, deadline, remaining):
    output = {"stdout": bytearray(), "stderr": bytearray()}
    status = "completed"
    with stdin_path.open("rb") as stdin:
        process = subprocess.Popen(
            command,
            stdin=stdin,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=WORKSPACE,
            start_new_session=True,
        )
    try:
        with selectors.DefaultSelector() as selector:
            for name, stream in (("stdout", process.stdout), ("stderr", process.stderr)):
                os.set_blocking(stream.fileno(), False)
                selector.register(stream, selectors.EVENT_READ, name)
            while selector.get_map():
                if time.monotonic() >= deadline:
                    status = "timeout"
                    break
                for key, _ in selector.select(
                    timeout=min(0.05, max(0, deadline - time.monotonic()))
                ):
                    chunk = os.read(key.fileobj.fileno(), 8192)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        continue
                    if len(chunk) > remaining:
                        output[key.data].extend(chunk[:remaining])
                        remaining = 0
                        status = "rejected"
                        break
                    output[key.data].extend(chunk)
                    remaining -= len(chunk)
                if status != "completed":
                    break
        if status == "completed":
            try:
                process.wait(timeout=max(0.001, deadline - time.monotonic()))
            except subprocess.TimeoutExpired:
                status = "timeout"
    finally:
        # Also terminate descendants after the primary program exits.
        kill_group(process)
        process.stdout.close()
        process.stderr.close()
    return status, process.returncode, output, remaining


def artifacts():
    files = []
    for path in sorted(WORKSPACE.glob("*.png"))[:4]:
        try:
            descriptor = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
            with os.fdopen(descriptor, "rb") as source:
                info = os.fstat(source.fileno())
                if not stat.S_ISREG(info.st_mode) or info.st_size > 1_048_576:
                    continue
                content = source.read(1_048_577)
                if len(content) > 1_048_576:
                    continue
                files.append({"content": base64.b64encode(content).decode()})
        except OSError:
            continue
    return files


def execute(payload):
    language = os.environ["RUNNER_LANGUAGE"]
    if payload["language"] != language:
        raise ValueError("Language mismatch")
    started = time.monotonic()
    deadline = started + payload["timeout_seconds"]
    remaining = payload["output_bytes"]
    stdin = WORKSPACE / "stdin.txt"
    stdin.write_text(payload["stdin"], encoding="utf-8")
    if language == "python":
        (WORKSPACE / "main.py").write_text(payload["code"], encoding="utf-8")
        (WORKSPACE / "bootstrap.py").write_text(PYTHON_BOOTSTRAP, encoding="utf-8")
        commands = [["python3", "-I", "-u", "/workspace/bootstrap.py"]]
    elif language == "cpp":
        (WORKSPACE / "main.cpp").write_text(payload["code"], encoding="utf-8")
        commands = [
            [
                "g++",
                "-std=c++20",
                "-O0",
                "-pipe",
                "/workspace/main.cpp",
                "-o",
                "/workspace/program",
            ],
            ["/workspace/program"],
        ]
    else:
        (WORKSPACE / "Main.java").write_text(payload["code"], encoding="utf-8")
        commands = [
            ["javac", "-J-Xmx256m", "-J-XX:ActiveProcessorCount=1", "/workspace/Main.java"],
            [
                "java",
                "-Xmx256m",
                "-Xss512k",
                "-XX:ActiveProcessorCount=1",
                "-XX:ReservedCodeCacheSize=64m",
                "-cp",
                "/workspace",
                "Main",
            ],
        ]
    buffers = {"stdout": bytearray(), "stderr": bytearray()}
    for command in commands:
        status, exit_code, output, remaining = capture(command, stdin, deadline, remaining)
        for key in buffers:
            buffers[key].extend(output[key])
        if status != "completed" or exit_code != 0:
            break
    # Replacement decoding can expand invalid bytes: trim the final UTF-8 representation.
    budget = payload["output_bytes"]
    text = {}
    for name, content in buffers.items():
        encoded = bytes(content).decode("utf-8", errors="replace").encode("utf-8")[:budget]
        text[name] = encoded.decode("utf-8", errors="ignore")
        budget -= len(text[name].encode("utf-8"))
    return {
        "status": status,
        **text,
        "exit_code": exit_code,
        "execution_time_ms": int((time.monotonic() - started) * 1000),
        "artifacts": [],
        "files": artifacts() if language == "python" else [],
    }


def main():
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    resource.setrlimit(resource.RLIMIT_FSIZE, (8_388_608, 8_388_608))
    try:
        payload = json.loads(base64.b64decode("".join(sys.argv[1:]), validate=True))
        result = execute(payload)
    except Exception:
        result = {
            "status": "error",
            "stdout": "",
            "stderr": "Sandbox harness failed",
            "exit_code": None,
            "execution_time_ms": 0,
            "artifacts": [],
            "files": [],
        }
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
