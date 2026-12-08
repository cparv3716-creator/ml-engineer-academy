from uuid import uuid4

import pytest
from app.services.storage import LocalBlobStore, validate_file
from fastapi import HTTPException


def test_storage_key_cannot_escape_root(tmp_path):
    store = LocalBlobStore(tmp_path)
    for value in ("../secret", "/etc/passwd", "c:/secret", "not-a-uuid"):
        with pytest.raises(ValueError):
            store.get(value)
    key = store.put(b"private")
    assert str(uuid4()) != key
    assert store.get(key) == b"private"
    store.delete(key)
    with pytest.raises(FileNotFoundError):
        store.get(key)


def test_notebook_cell_validation():
    for value in (
        b'{"nbformat":4,"metadata":{},"cells":[{"cell_type":"invalid","source":[]}]}',
        b'{"nbformat":4,"metadata":{},"cells":[{"cell_type":"code","source":[123]}]}',
    ):
        with pytest.raises(HTTPException):
            validate_file("notebook", value)
