from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import get_settings


class Base(DeclarativeBase):
    pass


@lru_cache
def session_factory() -> sessionmaker[Session]:
    url = get_settings().database_url
    options = {"connect_timeout": 3} if url.startswith("postgresql") else {}
    return sessionmaker(create_engine(url, pool_pre_ping=True, connect_args=options))


def get_db():
    with session_factory()() as session:
        yield session
