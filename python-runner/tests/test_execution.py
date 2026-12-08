import os

import pytest
from app.config import Settings
from app.schemas.execution import ExecutionRequest
from app.services.execution import DockerProvider

pytestmark = [
    pytest.mark.docker,
    pytest.mark.skipif(
        os.environ.get("MLEA_TEST_DOCKER") != "1", reason="Requires Linux Docker and runner image"
    ),
]


def test_python_utf8_and_input():
    provider = DockerProvider(Settings())
    result = provider.run(
        ExecutionRequest(language="python", code="print(input().upper())", stdin="café\n")
    )
    assert result.response.status == "completed"
    assert result.response.stdout.strip() == "CAFÉ"
