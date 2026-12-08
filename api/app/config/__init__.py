from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="MLEA_", env_file=".env", extra="ignore")

    version: str = "0.1.0"
    database_url: str = "postgresql+psycopg://mlea:mlea@localhost:5432/mlea"
    cors_origins: list[str] = ["http://localhost:3000"]
    jwt_public_key: str = ""
    jwt_issuer: str = ""
    jwt_audience: str = ""
    docker_host: str = ""
    python_image: str = "mlea-python:dev"
    cpp_image: str = "mlea-cpp:dev"
    java_image: str = "mlea-java:dev"
    sandbox_runtime: str | None = None
    concurrency: int = Field(default=2, ge=1, le=32)
    memory_mb: int = Field(default=768, ge=256, le=4096)
    workspace_mb: int = Field(default=128, ge=32, le=512)
    output_bytes: int = Field(default=65_536, ge=1024, le=65_536)
    artifact_bytes: int = Field(default=10_485_760, ge=1024, le=10_485_760)
    request_bytes: int = Field(default=12_582_912, ge=262_144, le=16_777_216)
    storage_root: Path = Path(".data/artifacts")


@lru_cache
def get_settings() -> Settings:
    return Settings()
