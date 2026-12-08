import os

import pytest
from alembic import command
from alembic.config import Config
from app.core.auth import Identity
from app.models import LearningRecord
from app.repositories.learning import owned_record, profile_for
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

pytestmark = [
    pytest.mark.postgres,
    pytest.mark.skipif(
        os.environ.get("MLEA_TEST_POSTGRES") != "1",
        reason="Set MLEA_TEST_POSTGRES=1 against test-only DB",
    ),
]


def test_postgres_migration_and_owner_scoped_operations(monkeypatch):
    from pathlib import Path
    from uuid import uuid4

    from app.config import get_settings
    from fastapi import HTTPException

    # Require an explicit disposable database URL; never erase a development database.
    url = os.environ["MLEA_TEST_DATABASE_URL"]
    assert url.startswith("postgresql+psycopg://")
    monkeypatch.setenv("MLEA_DATABASE_URL", url)
    get_settings.cache_clear()
    command.upgrade(Config(str(Path(__file__).parents[1] / "alembic.ini")), "head")
    engine = create_engine(url)
    user = record = None
    try:
        with Session(engine) as db:
            user = profile_for(db, Identity("https://test-only", str(uuid4())))
            record = LearningRecord(owner_id=user.id, resource="notes", data={"text": "private"})
            db.add(record)
            db.commit()
            assert owned_record(db, user.id, "notes", record.id).data["text"] == "private"
            with pytest.raises(HTTPException) as exc:
                owned_record(db, "foreign-user", "notes", record.id)
            assert exc.value.status_code == 404
            db.delete(record)
            db.delete(user)
            db.commit()
    finally:
        engine.dispose()
        get_settings.cache_clear()
