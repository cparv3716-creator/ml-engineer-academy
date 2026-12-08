import logging
import threading
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from app.api.routes import router
from app.config import Settings, get_settings
from app.middleware.request import JsonFormatter, RequestMiddleware
from app.services.execution import DockerProvider
from app.services.storage import LocalBlobStore


def create_app(settings: Settings | None = None, execution=None, storage=None) -> FastAPI:
    settings = settings or get_settings()
    handler = logging.StreamHandler()
    handler.setFormatter(JsonFormatter())
    logging.getLogger().handlers = [handler]
    logging.getLogger().setLevel(logging.INFO)
    provider = execution or DockerProvider(settings)

    @asynccontextmanager
    async def lifespan(app):
        stop = threading.Event()

        def reaper():
            while not stop.is_set():
                provider.reap()
                stop.wait(10)

        worker = threading.Thread(target=reaper, name="sandbox-reaper", daemon=True)
        worker.start()
        yield
        stop.set()
        worker.join(timeout=4)

    app = FastAPI(title="ML Engineer Academy API", version=settings.version, lifespan=lifespan)
    app.state.execution = provider
    app.state.storage = storage or LocalBlobStore(settings.storage_root)
    app.add_middleware(RequestMiddleware, limit=settings.request_bytes)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
        allow_headers=["Authorization", "Content-Type"],
        expose_headers=["X-Request-ID", "Retry-After", "Content-Disposition"],
    )

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        # Do not reflect learner code, uploaded content or credentials in validation errors.
        return JSONResponse(
            status_code=422,
            content={
                "detail": [
                    {"loc": list(error["loc"]), "msg": error["msg"], "type": error["type"]}
                    for error in exc.errors()
                ]
            },
        )

    @app.exception_handler(SQLAlchemyError)
    async def database_error(request: Request, exc: SQLAlchemyError):
        logging.getLogger(__name__).error("database_unavailable")
        return JSONResponse(status_code=503, content={"detail": "Database unavailable"})

    @app.exception_handler(Exception)
    async def internal_error(request: Request, exc: Exception):
        logging.getLogger(__name__).error("internal_error")
        return JSONResponse(status_code=500, content={"detail": "Internal server error"})

    app.include_router(router)
    return app


app = create_app()
