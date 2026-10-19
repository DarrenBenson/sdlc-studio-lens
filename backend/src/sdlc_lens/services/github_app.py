"""Mint a GitHub App installation token.

The lens syncs a project that has an installation id with this token, so that
project stores no PAT.
"""

from __future__ import annotations

import base64
import json
import time

import httpx
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

from sdlc_lens.config import settings


class GitHubAppError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


def _b64(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def app_private_key() -> str:
    return settings.github_app_private_key.replace("\\n", "\n")


def sign_app_jwt(app_id: str, pem: str) -> str:
    header = _b64(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    now = int(time.time())
    payload = _b64(json.dumps({"iat": now - 60, "exp": now + 540, "iss": app_id}).encode())
    signing_input = f"{header}.{payload}".encode()
    key = serialization.load_pem_private_key(pem.encode(), password=None)
    signature = key.sign(signing_input, padding.PKCS1v15(), hashes.SHA256())
    return f"{header}.{payload}.{_b64(signature)}"


async def mint_installation_token(installation_id: int) -> str:
    if not settings.github_app_id or not app_private_key().strip():
        raise GitHubAppError("GitHub App credentials are not configured")
    jwt = sign_app_jwt(settings.github_app_id, app_private_key())
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"https://api.github.com/app/installations/{installation_id}/access_tokens",
            headers={
                "Authorization": f"Bearer {jwt}",
                "Accept": "application/vnd.github+json",
            },
        )
    if response.status_code >= 400:
        raise GitHubAppError("GitHub refused the installation token")
    body = response.json()
    token = body.get("token") if isinstance(body, dict) else None
    if not token:
        raise GitHubAppError("GitHub did not return an installation token")
    return str(token)
