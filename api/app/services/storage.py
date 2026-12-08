"""Private blob storage port. Keys are server-generated UUIDs, never client paths."""

import hashlib
import io
import json
import os
import re
from pathlib import Path
from typing import Protocol
from uuid import UUID, uuid4

from fastapi import HTTPException
from PIL import Image, UnidentifiedImageError
from sqlalchemy.orm import Session

from app.models import Artifact


class BlobStore(Protocol):
    def put(self, content: bytes) -> str: ...
    def get(self, key: str) -> bytes: ...
    def delete(self, key: str) -> None: ...


class LocalBlobStore:
    def __init__(self, root: Path):
        self.root = root.resolve()

    def _path(self, key: str) -> Path:
        if str(UUID(key)) != key:
            raise ValueError("Invalid storage key")
        return self.root / key

    def put(self, content: bytes) -> str:
        self.root.mkdir(parents=True, exist_ok=True, mode=0o700)
        key = str(uuid4())
        descriptor = os.open(self._path(key), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            with os.fdopen(descriptor, "wb") as target:
                target.write(content)
        except BaseException:
            self.delete(key)
            raise
        return key

    def get(self, key: str) -> bytes:
        return self._path(key).read_bytes()

    def delete(self, key: str) -> None:
        self._path(key).unlink(missing_ok=True)


def validate_file(kind: str, content: bytes) -> str:
    if kind == "chart":
        try:
            with Image.open(io.BytesIO(content)) as image:
                if image.format != "PNG" or image.width * image.height > 16_000_000:
                    raise ValueError("Unsupported image")
                image.verify()
        except (ValueError, OSError, UnidentifiedImageError, Image.DecompressionBombError) as exc:
            raise HTTPException(422, "Chart must be a valid bounded PNG") from exc
        return "image/png"
    if kind == "notebook":
        try:
            notebook = json.loads(content)
            if notebook.get("nbformat") != 4 or not isinstance(notebook.get("cells"), list):
                raise ValueError("Invalid notebook")
            if not isinstance(notebook.get("metadata"), dict):
                raise ValueError("Invalid notebook metadata")
            for cell in notebook["cells"]:
                if cell.get("cell_type") not in ("code", "markdown", "raw"):
                    raise ValueError("Invalid notebook cell")
                source = cell.get("source")
                if not isinstance(source, str | list) or (
                    isinstance(source, list) and not all(isinstance(line, str) for line in source)
                ):
                    raise ValueError("Invalid notebook source")
        except (ValueError, AttributeError, TypeError, UnicodeError) as exc:
            raise HTTPException(422, "Expected an nbformat 4 notebook") from exc
        return "application/x-ipynb+json"
    return "application/octet-stream"


def stage_artifact(
    db: Session,
    store: BlobStore,
    owner: str,
    kind: str,
    filename: str,
    content: bytes,
) -> Artifact:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._ -]{0,119}", filename):
        raise HTTPException(422, "Invalid filename")
    media_type = validate_file(kind, content)
    key = store.put(content)
    artifact = Artifact(
        owner_id=owner,
        kind=kind,
        filename=filename,
        media_type=media_type,
        size_bytes=len(content),
        sha256=hashlib.sha256(content).hexdigest(),
        storage_key=key,
    )
    db.add(artifact)
    return artifact


def artifact_view(artifact: Artifact) -> dict:
    return {
        "id": artifact.id,
        "kind": artifact.kind,
        "filename": artifact.filename,
        "media_type": artifact.media_type,
        "size_bytes": artifact.size_bytes,
        "sha256": artifact.sha256,
        "created_at": artifact.created_at,
        "dataset_metadata": artifact.dataset_metadata,
    }
