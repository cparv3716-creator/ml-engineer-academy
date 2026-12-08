from dataclasses import dataclass

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.config import get_settings

bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class Identity:
    issuer: str
    subject: str


def current_identity(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> Identity:
    if credentials is None:
        raise HTTPException(401, "Bearer token required", headers={"WWW-Authenticate": "Bearer"})
    settings = get_settings()
    if not all([settings.jwt_public_key, settings.jwt_issuer, settings.jwt_audience]):
        raise HTTPException(503, "Identity provider is not configured")
    try:
        claims = jwt.decode(
            credentials.credentials,
            settings.jwt_public_key.replace("\\n", "\n"),
            algorithms=["RS256"],
            issuer=settings.jwt_issuer,
            audience=settings.jwt_audience,
            options={"require": ["exp", "iat", "sub", "iss", "aud"]},
        )
        subject = claims["sub"]
        if not isinstance(subject, str) or not 1 <= len(subject) <= 255:
            raise jwt.InvalidTokenError("Invalid subject")
    except jwt.InvalidKeyError as exc:
        raise HTTPException(503, "Identity provider key is invalid") from exc
    except (jwt.InvalidTokenError, ValueError) as exc:
        raise HTTPException(401, "Invalid token", headers={"WWW-Authenticate": "Bearer"}) from exc
    return Identity(settings.jwt_issuer, subject)
