from datetime import UTC, datetime, timedelta

import jwt
import pytest
from app.config import get_settings
from app.core.auth import current_identity
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa


@pytest.fixture
def keys(monkeypatch):
    private = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public = (
        private.public_key()
        .public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
        .decode()
    )
    monkeypatch.setenv("MLEA_JWT_PUBLIC_KEY", public)
    monkeypatch.setenv("MLEA_JWT_ISSUER", "https://issuer.test")
    monkeypatch.setenv("MLEA_JWT_AUDIENCE", "mlea")
    get_settings.cache_clear()
    yield private
    get_settings.cache_clear()


def token(key, **updates):
    now = datetime.now(UTC)
    claims = {
        "iss": "https://issuer.test",
        "aud": "mlea",
        "sub": "alice",
        "iat": now,
        "exp": now + timedelta(minutes=5),
    } | updates
    return jwt.encode(claims, key, algorithm="RS256")


def test_valid_token(client, app, keys):
    app.dependency_overrides.pop(current_identity)
    assert (
        client.get(
            "/api/v1/users/me", headers={"Authorization": f"Bearer {token(keys)}"}
        ).status_code
        == 200
    )


@pytest.mark.parametrize(
    "claims",
    [
        {"iss": "evil"},
        {"aud": "other"},
        {"sub": ""},
        {"exp": datetime(2020, 1, 1, tzinfo=UTC)},
    ],
)
def test_invalid_claims(client, app, keys, claims):
    app.dependency_overrides.pop(current_identity)
    assert (
        client.get(
            "/api/v1/users/me", headers={"Authorization": f"Bearer {token(keys, **claims)}"}
        ).status_code
        == 401
    )


def test_unsigned_token_rejected(client, app, keys):
    app.dependency_overrides.pop(current_identity)
    unsigned = jwt.encode({"sub": "alice"}, "", algorithm="none")
    assert (
        client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {unsigned}"}).status_code
        == 401
    )


def test_unconfigured_auth_fails_closed(client, app, monkeypatch):
    monkeypatch.setenv("MLEA_JWT_PUBLIC_KEY", "")
    get_settings.cache_clear()
    app.dependency_overrides.pop(current_identity)
    assert (
        client.get("/api/v1/users/me", headers={"Authorization": "Bearer anything"}).status_code
        == 503
    )


def test_invalid_provider_key_is_unavailable(client, app, keys, monkeypatch):
    monkeypatch.setenv("MLEA_JWT_PUBLIC_KEY", "malformed public key")
    get_settings.cache_clear()
    app.dependency_overrides.pop(current_identity)
    response = client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {token(keys)}"})
    assert response.status_code == 503
