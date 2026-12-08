import json
import logging
import time
from uuid import uuid4

from starlette.responses import JSONResponse

logger = logging.getLogger("http")


class JsonFormatter(logging.Formatter):
    def format(self, record):
        payload = {
            "time": self.formatTime(record),
            "level": record.levelname,
            "logger": record.name,
            "event": record.getMessage(),
        }
        for key in ("request_id", "method", "path", "status", "duration_ms", "container_id"):
            if hasattr(record, key):
                payload[key] = getattr(record, key)
        return json.dumps(payload)


class RequestMiddleware:
    """ASGI body cap applies to streamed/chunked requests before JSON parsing."""

    def __init__(self, app, limit: int):
        self.app, self.limit = app, limit

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        request_id = str(uuid4())
        start = time.monotonic()
        body = bytearray()
        # Bounded buffering avoids handing a truncated body to downstream parsers.
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            chunk = message.get("body", b"")
            if len(body) + len(chunk) > self.limit:
                return await JSONResponse(
                    {"detail": "Request body too large"},
                    status_code=413,
                    headers={"X-Request-ID": request_id},
                )(scope, receive, send)
            body.extend(chunk)
            if not message.get("more_body", False):
                break
        replayed = False

        async def replay():
            nonlocal replayed
            if not replayed:
                replayed = True
                return {"type": "http.request", "body": bytes(body), "more_body": False}
            return await receive()

        async def wrapped_send(message):
            if message["type"] == "http.response.start":
                message["headers"].extend(
                    [
                        (b"x-request-id", request_id.encode()),
                        (b"x-content-type-options", b"nosniff"),
                    ]
                )
                logger.info(
                    "request_completed",
                    extra={
                        "request_id": request_id,
                        "method": scope["method"],
                        "path": scope["path"],
                        "status": message["status"],
                        "duration_ms": round((time.monotonic() - start) * 1000),
                    },
                )
            await send(message)

        await self.app(scope, replay, wrapped_send)
