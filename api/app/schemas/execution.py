from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.schemas.responses import ArtifactMetadata

Language = Literal["python", "cpp", "java"]
Status = Literal["completed", "timeout", "rejected", "unavailable", "error"]


class PythonRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    code: str = Field(min_length=1, max_length=64_000)
    stdin: str = Field(default="", max_length=64_000)
    timeout_seconds: int = Field(default=10, ge=1, le=30)

    @field_validator("code")
    @classmethod
    def source_not_blank(cls, value: str) -> str:
        if not value.strip() or "\x00" in value:
            raise ValueError("Code must contain source text without NUL characters")
        return value


class ExecutionRequest(PythonRequest):
    language: Language


class PythonResponse(BaseModel):
    stdout: str = ""
    stderr: str = ""
    exit_code: int | None = None
    execution_time_ms: int = 0


class ExecutionResponse(PythonResponse):
    status: Status
    artifacts: list[ArtifactMetadata] = Field(default_factory=list)
