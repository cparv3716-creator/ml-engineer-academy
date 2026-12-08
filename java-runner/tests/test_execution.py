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


def test_java21_record():
    result = DockerProvider(Settings()).run(
        ExecutionRequest(
            language="java",
            code="""
public class Main {
    record Point(int x, int y) {}
    public static void main(String[] args) {
        var p = new Point(20, 22);
        System.out.println(p.x() + p.y());
    }
}
""",
        )
    )
    assert result.response.exit_code == 0, result.response
    assert result.response.stdout.strip() == "42"
