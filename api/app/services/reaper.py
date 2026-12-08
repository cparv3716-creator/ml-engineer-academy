"""Run independently on the trusted orchestrator to reap after an API outage."""

import signal
import threading

from app.config import get_settings
from app.services.execution import DockerProvider


def main():
    stop = threading.Event()
    signal.signal(signal.SIGTERM, lambda *_: stop.set())
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    provider = DockerProvider(get_settings())
    while not stop.is_set():
        provider.reap()
        stop.wait(10)


if __name__ == "__main__":
    main()
