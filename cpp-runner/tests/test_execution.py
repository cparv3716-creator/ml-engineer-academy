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


def test_cpp20_toolchain():
    result = DockerProvider(Settings()).run(
        ExecutionRequest(
            language="cpp",
            code="""
#include <iostream>
#include <ranges>
int main() {
    int sum = 0;
    for (int n : std::views::iota(1, 5)) sum += n;
    std::cout << sum;
}
""",
        )
    )
    assert result.response.exit_code == 0, result.response
    assert result.response.stdout == "10"
