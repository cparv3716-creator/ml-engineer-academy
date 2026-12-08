from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, create_model, model_validator


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)


class ProfileUpdate(Input):
    display_name: str = Field(default="", max_length=120)
    bio: str = Field(default="", max_length=2000)


class Progress(Input):
    lesson_id: str = Field(min_length=1, max_length=200)
    status: Literal["in_progress", "completed"] = "in_progress"
    percent: int = Field(default=0, ge=0, le=100)

    @model_validator(mode="after")
    def completion(self):
        if self.status == "completed" and self.percent != 100:
            raise ValueError("Completed lessons must have percent=100")
        return self


class QuizResult(Input):
    quiz_id: str = Field(min_length=1, max_length=200)
    score: float = Field(ge=0)
    maximum: float = Field(gt=0)

    @model_validator(mode="after")
    def score_range(self):
        if self.score > self.maximum:
            raise ValueError("Score exceeds maximum")
        return self


class Bookmark(Input):
    lesson_id: str = Field(min_length=1, max_length=200)


class Note(Input):
    lesson_id: str = Field(min_length=1, max_length=200)
    text: str = Field(min_length=1, max_length=20_000)


class StudySession(Input):
    started_at: datetime
    duration_seconds: int = Field(ge=1, le=86_400)
    lesson_id: str | None = Field(default=None, max_length=200)

    @model_validator(mode="after")
    def timezone_required(self):
        if self.started_at.tzinfo is None:
            raise ValueError("started_at requires timezone")
        return self


class Goal(Input):
    title: str = Field(min_length=1, max_length=200)
    target_date: datetime | None = None
    completed: bool = False


class DatasetMetadata(Input):
    description: str = Field(default="", max_length=4000)
    format: Literal["csv", "parquet", "json", "other"]
    rows: int | None = Field(default=None, ge=0)
    columns: list[str] = Field(default_factory=list, max_length=1000)
    license: str = Field(default="", max_length=200)


RESOURCES = {
    "progress": Progress,
    "quiz-results": QuizResult,
    "bookmarks": Bookmark,
    "notes": Note,
    "study-sessions": StudySession,
    "goals": Goal,
}


def patch_schema(schema: type[BaseModel]) -> type[BaseModel]:
    """Preserve constraints; cross-field rules run after merging stored data."""
    fields = {}
    for name, field in schema.model_fields.items():
        definition = field.asdict()
        annotation = Annotated[
            field.annotation | None, *definition["metadata"], Field(**definition["attributes"])
        ]
        fields[name] = (annotation, None)
    return create_model(f"{schema.__name__}Patch", __config__=schema.model_config, **fields)
