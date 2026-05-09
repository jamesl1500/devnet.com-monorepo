""" Security utilities for the application. """
from datetime import datetime, timedelta, timezone as UTC
import secrets
import jwt
from app.core.config import settings

def _make_token(subject, token_type, ttl, extra=None):
    now = datetime.now(UTC)
    payload = {
        "sub": str(subject),
        "type": token_type,            # 'access' or 'refresh'
        "iat": int(now.timestamp()),
        "exp": int((now + ttl).timestamp()),
        "jti": secrets.token_urlsafe(16),  # unique token id — needed for revocation
    }
    if extra:
        payload.update(extra)
    return jwt.encode(payload, settings.app_secret_key, algorithm=settings.jwt_algorithm)

def decode_token(token: str, expected_type) -> dict:
    payload = jwt.decode(token, settings.app_secret_key, algorithms=[settings.jwt_algorithm])
    if payload.get("type") != expected_type:
        raise jwt.InvalidTokenError(f"expected {expected_type} token")
    return payload