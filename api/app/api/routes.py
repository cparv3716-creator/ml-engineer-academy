from typing import Annotated, Literal

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError
from sqlalchemy import select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from app.config import get_settings
from app.core.auth import Identity, current_identity
from app.core.database import get_db
from app.models import Artifact, LearningRecord, Profile
from app.repositories.learning import commit, owned_record, profile_for
from app.schemas.execution import (
    ExecutionRequest,
    ExecutionResponse,
    PythonRequest,
    PythonResponse,
)
from app.schemas.learning import RESOURCES, DatasetMetadata, ProfileUpdate, patch_schema
from app.schemas.responses import (
    ArtifactMetadata,
    ErrorResponse,
    HealthResponse,
    LearningRecordResponse,
    ProfileResponse,
    ReadinessResponse,
)
from app.services.storage import artifact_view, stage_artifact

router = APIRouter(prefix="/api/v1")
DB = Annotated[Session, Depends(get_db)]
Auth = Annotated[Identity, Depends(current_identity)]
Offset = Annotated[int, Query(ge=0)]
Limit = Annotated[int, Query(ge=1, le=100)]
Resource = Literal["progress", "quiz-results", "bookmarks", "notes", "study-sessions", "goals"]
Kind = Literal["dataset", "chart", "notebook", "model"]


def me(identity: Auth, db: DB) -> Profile:
    return profile_for(db, identity)


Owner = Annotated[Profile, Depends(me)]


@router.get("/health", response_model=HealthResponse, tags=["health"])
def health():
    return {"status": "ok", "version": get_settings().version}


@router.get(
    "/health/ready",
    response_model=ReadinessResponse,
    tags=["health"],
    responses={503: {"model": ReadinessResponse}},
)
def ready(request: Request, response: Response, db: DB):
    database = False
    try:
        db.execute(text("SELECT 1"))
        database = True
    except SQLAlchemyError:
        db.rollback()
    execution = request.app.state.execution.ready()
    if not (database and execution):
        response.status_code = 503
    return {
        "status": "ok" if database and execution else "unavailable",
        "database": database,
        "execution": execution,
    }


def run_and_store(body: ExecutionRequest, request: Request, owner: Profile, db: Session):
    result = request.app.state.execution.run(body)
    store = request.app.state.storage
    staged = []
    try:
        for file in result.files:
            staged.append(stage_artifact(db, store, owner.id, "chart", file.filename, file.content))
        db.flush()
        result.response.artifacts = [
            ArtifactMetadata.model_validate(artifact_view(artifact)) for artifact in staged
        ]
        db.commit()
    except HTTPException as exc:
        db.rollback()
        for artifact in staged:
            store.delete(artifact.storage_key)
        if exc.status_code == 422:
            return ExecutionResponse(status="rejected", stderr="Invalid generated artifact")
        raise
    except BaseException:
        db.rollback()
        for artifact in staged:
            store.delete(artifact.storage_key)
        raise
    return result.response


@router.post(
    "/code/run",
    response_model=ExecutionResponse,
    tags=["execution"],
    responses={
        429: {"model": ExecutionResponse, "description": "Capacity reached"},
        401: {"model": ErrorResponse, "description": "Bearer authentication required"},
        503: {
            "model": ExecutionResponse | ErrorResponse,
            "description": "Execution, database or identity infrastructure unavailable",
        },
    },
)
def execute(body: ExecutionRequest, request: Request, response: Response, owner: Owner, db: DB):
    result = run_and_store(body, request, owner, db)
    if result.status == "unavailable":
        response.status_code = 503
    elif result.status == "rejected" and result.stderr == "Execution capacity reached":
        response.status_code = 429
        response.headers["Retry-After"] = "1"
    return result


@router.post("/code/python/run", response_model=PythonResponse, tags=["execution"])
def execute_python(body: PythonRequest, request: Request, owner: Owner, db: DB):
    result = run_and_store(
        ExecutionRequest(language="python", **body.model_dump()), request, owner, db
    )
    if result.status != "completed":
        status = {"unavailable": 503, "timeout": 408, "rejected": 429, "error": 500}[result.status]
        raise HTTPException(status, result.stderr)
    return PythonResponse(**result.model_dump(exclude={"status", "artifacts"}))


def profile_view(profile: Profile):
    return {"id": profile.id, "display_name": profile.display_name, "bio": profile.bio}


@router.get("/users/me", response_model=ProfileResponse, tags=["learning"])
def get_profile(owner: Owner):
    return profile_view(owner)


@router.patch("/users/me", response_model=ProfileResponse, tags=["learning"])
def update_profile(body: ProfileUpdate, owner: Owner, db: DB):
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(owner, key, value)
    commit(db)
    return profile_view(owner)


def record_view(record: LearningRecord):
    return {
        "id": record.id,
        "resource": record.resource,
        "data": record.data,
        "created_at": record.created_at,
    }


def validated(resource: str, data: dict, original: dict | None = None) -> dict:
    try:
        return RESOURCES[resource].model_validate((original or {}) | data).model_dump(mode="json")
    except ValidationError as exc:
        errors = [{**error, "loc": ("body", *error["loc"])} for error in exc.errors()]
        raise RequestValidationError(errors) from exc


@router.get("/me/{resource}", response_model=list[LearningRecordResponse], tags=["learning"])
def list_records(resource: Resource, owner: Owner, db: DB, offset: Offset = 0, limit: Limit = 50):
    records = db.scalars(
        select(LearningRecord)
        .where(
            LearningRecord.owner_id == owner.id,
            LearningRecord.resource == resource,
        )
        .order_by(LearningRecord.created_at, LearningRecord.id)
        .offset(offset)
        .limit(limit)
    )
    return [record_view(record) for record in records]


def create_record(resource: Resource, body: dict, owner: Owner, db: DB):
    data = validated(resource, body)
    record = LearningRecord(
        owner_id=owner.id,
        resource=resource,
        data=data,
        natural_key=data["lesson_id"] if resource in ("progress", "bookmarks") else None,
    )
    db.add(record)
    commit(db)
    return record_view(record)


@router.get("/me/{resource}/{record_id}", response_model=LearningRecordResponse, tags=["learning"])
def get_record(resource: Resource, record_id: str, owner: Owner, db: DB):
    return record_view(owned_record(db, owner.id, resource, record_id))


def update_record(resource: Resource, record_id: str, body: dict, owner: Owner, db: DB):
    record = owned_record(db, owner.id, resource, record_id)
    record.data = validated(resource, body, record.data)
    if resource in ("progress", "bookmarks"):
        record.natural_key = record.data["lesson_id"]
    commit(db)
    return record_view(record)


@router.delete("/me/{resource}/{record_id}", status_code=204, tags=["learning"])
def delete_record(resource: Resource, record_id: str, owner: Owner, db: DB):
    db.delete(owned_record(db, owner.id, resource, record_id))
    commit(db)


def register_learning_writes(resource, schema):
    partial = patch_schema(schema)

    def create(body: schema, owner: Owner, db: DB):
        return create_record(resource, body.model_dump(mode="json"), owner, db)

    def patch(record_id: str, body: partial, owner: Owner, db: DB):
        return update_record(
            resource, record_id, body.model_dump(mode="json", exclude_unset=True), owner, db
        )

    router.add_api_route(
        f"/me/{resource}",
        create,
        methods=["POST"],
        status_code=201,
        response_model=LearningRecordResponse,
        name=f"create_{resource}",
        tags=["learning"],
    )
    router.add_api_route(
        f"/me/{resource}/{{record_id}}",
        patch,
        methods=["PATCH"],
        response_model=LearningRecordResponse,
        name=f"update_{resource}",
        tags=["learning"],
    )


for resource_name, resource_schema in RESOURCES.items():
    register_learning_writes(resource_name, resource_schema)


def owned_artifact(db: Session, owner: str, artifact_id: str) -> Artifact:
    artifact = db.scalar(
        select(Artifact).where(Artifact.id == artifact_id, Artifact.owner_id == owner)
    )
    if artifact is None:
        raise HTTPException(404, "Artifact not found")
    return artifact


@router.post(
    "/artifacts",
    status_code=201,
    response_model=ArtifactMetadata,
    tags=["artifacts"],
    openapi_extra={
        "requestBody": {
            "required": True,
            "content": {
                "application/octet-stream": {"schema": {"type": "string", "format": "binary"}}
            },
        }
    },
)
async def upload_artifact(request: Request, kind: Kind, filename: str, owner: Owner, db: DB):
    # Middleware already caps the full body including chunked requests.
    content = await request.body()
    if not content or len(content) > get_settings().artifact_bytes:
        raise HTTPException(413, "Artifact is empty or exceeds upload limit")
    return await run_in_threadpool(
        persist_upload, db, request.app.state.storage, owner.id, kind, filename, content
    )


def persist_upload(db, store, owner_id, kind, filename, content):
    artifact = stage_artifact(db, store, owner_id, kind, filename, content)
    try:
        db.commit()
    except BaseException:
        db.rollback()
        store.delete(artifact.storage_key)
        raise
    return artifact_view(artifact)


@router.get("/artifacts", response_model=list[ArtifactMetadata], tags=["artifacts"])
def list_artifacts(owner: Owner, db: DB, offset: Offset = 0, limit: Limit = 50):
    records = db.scalars(
        select(Artifact)
        .where(Artifact.owner_id == owner.id)
        .order_by(Artifact.created_at, Artifact.id)
        .offset(offset)
        .limit(limit)
    )
    return [artifact_view(artifact) for artifact in records]


@router.get("/artifacts/{artifact_id}", response_model=ArtifactMetadata, tags=["artifacts"])
def get_artifact(artifact_id: str, owner: Owner, db: DB):
    return artifact_view(owned_artifact(db, owner.id, artifact_id))


@router.get(
    "/artifacts/{artifact_id}/content",
    response_class=Response,
    tags=["artifacts"],
    responses={
        200: {
            "description": "Private attachment; media type comes from metadata",
            "content": {
                "application/octet-stream": {"schema": {"type": "string", "format": "binary"}}
            },
        }
    },
)
def download_artifact(artifact_id: str, request: Request, owner: Owner, db: DB):
    artifact = owned_artifact(db, owner.id, artifact_id)
    try:
        content = request.app.state.storage.get(artifact.storage_key)
    except FileNotFoundError as exc:
        raise HTTPException(503, "Artifact storage unavailable") from exc
    return Response(
        content,
        media_type=artifact.media_type,
        headers={
            "Content-Disposition": f'attachment; filename="{artifact.filename}"',
            "Cache-Control": "private, no-store",
            "Content-Security-Policy": "sandbox",
        },
    )


@router.delete("/artifacts/{artifact_id}", status_code=204, tags=["artifacts"])
def delete_artifact(artifact_id: str, request: Request, owner: Owner, db: DB):
    artifact = owned_artifact(db, owner.id, artifact_id)
    key = artifact.storage_key
    db.delete(artifact)
    db.commit()
    # A failed delete leaves an inaccessible orphan, never a publicly accessible file.
    request.app.state.storage.delete(key)


@router.put("/artifacts/{artifact_id}/dataset", response_model=ArtifactMetadata, tags=["artifacts"])
def set_dataset(artifact_id: str, body: DatasetMetadata, owner: Owner, db: DB):
    artifact = owned_artifact(db, owner.id, artifact_id)
    if artifact.kind != "dataset":
        raise HTTPException(422, "Artifact is not a dataset")
    artifact.dataset_metadata = body.model_dump()
    db.commit()
    return artifact_view(artifact)
