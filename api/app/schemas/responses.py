"""Stable response envelopes used by the frontend and exported OpenAPI contract."""

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel

from app.schemas.learning import DatasetMetadata


class HealthResponse(BaseModel):
    status: Literal["ok"]
    version: str


class ReadinessResponse(BaseModel):
    status: Literal["ok", "unavailable"]
    database: bool
    execution: bool


class ProfileResponse(BaseModel):
    id: str
    display_name: str
    bio: str


class LearningRecordResponse(BaseModel):
    id: str
    resource: str
    data: dict[str, Any]
    created_at: datetime


class ArtifactMetadata(BaseModel):
    id: str
    kind: Literal["dataset", "chart", "notebook", "model"]
    filename: str
    media_type: str
    size_bytes: int
    sha256: str
    created_at: datetime
    dataset_metadata: DatasetMetadata | None


class ErrorResponse(BaseModel):
    detail: str
