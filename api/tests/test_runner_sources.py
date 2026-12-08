from pathlib import Path


def test_runner_harness_copies_do_not_drift():
    root = Path(__file__).parents[2]
    python = (root / "python-runner/runner/main.py").read_bytes()
    assert python == (root / "cpp-runner/runner/main.py").read_bytes()
    assert python == (root / "java-runner/runner/main.py").read_bytes()
