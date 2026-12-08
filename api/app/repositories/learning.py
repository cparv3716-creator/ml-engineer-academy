from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.auth import Identity
from app.models import LearningRecord, Profile


def profile_for(db: Session, identity: Identity) -> Profile:
    query = select(Profile).where(
        Profile.issuer == identity.issuer, Profile.subject == identity.subject
    )
    profile = db.scalar(query)
    if profile is not None:
        return profile
    profile = Profile(issuer=identity.issuer, subject=identity.subject)
    db.add(profile)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        profile = db.scalar(query)
        if profile is None:
            raise
    return profile


def owned_record(db: Session, owner: str, resource: str, record_id: str) -> LearningRecord:
    record = db.scalar(
        select(LearningRecord).where(
            LearningRecord.id == record_id,
            LearningRecord.owner_id == owner,
            LearningRecord.resource == resource,
        )
    )
    if record is None:
        raise HTTPException(404, "Record not found")
    return record


def commit(db: Session):
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(409, "Record already exists or conflicts with stored data") from exc
