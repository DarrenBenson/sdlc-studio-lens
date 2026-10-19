"""GitHub OAuth code exchange for viewer sign-in."""

from __future__ import annotations

import httpx

from sdlc_lens.config import settings


class GitHubOAuthError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


async def exchange_code(code: str) -> tuple[str, str]:
    """Return ``(login, user_token)`` for an OAuth code."""
    if not settings.github_oauth_client_id or not settings.github_oauth_client_secret:
        raise GitHubOAuthError("GitHub sign-in is not configured")
    async with httpx.AsyncClient() as client:
        token_response = await client.post(
            "https://github.com/login/oauth/access_token",
            data={
                "client_id": settings.github_oauth_client_id,
                "client_secret": settings.github_oauth_client_secret,
                "code": code,
            },
            headers={"Accept": "application/json"},
        )
        body = token_response.json()
        token = body.get("access_token") if isinstance(body, dict) else None
        if not token:
            raise GitHubOAuthError("GitHub did not return a user token")
        user_response = await client.get(
            "https://api.github.com/user",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
            },
        )
        user = user_response.json()
    login = user.get("login") if isinstance(user, dict) else None
    if not login:
        raise GitHubOAuthError("GitHub did not return a login")
    return str(login), str(token)
