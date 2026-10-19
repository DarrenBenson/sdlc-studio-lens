"""Session gate for the API.

Health and the login routes are public. Every other API route needs a session.
A mutation also needs an admin login. A non-admin who asks for a project they
cannot see gets the same not-found response as a missing project.
"""

from __future__ import annotations

import datetime
import secrets

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse, RedirectResponse, Response
from sqlalchemy import select

from sdlc_lens.config import settings
from sdlc_lens.db.models.viewer_session import ViewerSession
from sdlc_lens.services.access import Viewer, is_admin, project_by_slug, viewer_can_see
from sdlc_lens.services.github_oauth import GitHubOAuthError, exchange_code
from sdlc_lens.utils.crypto import decrypt_token, encrypt_token

COOKIE = "sdlc_lens_session"
_PUBLIC_PREFIXES = ("/api/v1/system/health", "/api/v1/auth/login", "/api/v1/auth/callback")
_MUTATIONS = {"POST", "PUT", "PATCH", "DELETE"}

router = APIRouter(prefix="/auth", tags=["auth"])


def _error(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message}})


def _is_api(path: str) -> bool:
    return path == "/api" or path.startswith("/api/")


def _is_public(path: str) -> bool:
    return any(path == prefix or path.startswith(prefix + "/") for prefix in _PUBLIC_PREFIXES)


def _slug(path: str) -> str | None:
    marker = "/api/v1/projects/"
    if not path.startswith(marker):
        return None
    slug = path[len(marker) :].split("/", 1)[0]
    return slug or None


def _utcnow() -> datetime.datetime:
    return datetime.datetime.now(datetime.UTC).replace(tzinfo=None)


async def _viewer_from_cookie(request: Request) -> Viewer | None:
    session_id = request.cookies.get(COOKIE)
    if not session_id:
        return None
    factory = request.app.state.session_factory
    async with factory() as session:
        result = await session.execute(select(ViewerSession).where(ViewerSession.id == session_id))
        row = result.scalar_one_or_none()
        if row is None or row.expires_at <= _utcnow():
            return None
        return Viewer(
            login=row.login,
            admin=is_admin(row.login),
            token=decrypt_token(row.access_token),
        )


async def open_session(request: Request, login: str, token: str) -> str:
    session_id = secrets.token_urlsafe(32)
    factory = request.app.state.session_factory
    async with factory() as session:
        session.add(
            ViewerSession(
                id=session_id,
                login=login,
                access_token=encrypt_token(token),
                expires_at=_utcnow() + datetime.timedelta(days=7),
            )
        )
        await session.commit()
    return session_id


def install_auth(app) -> None:
    @app.middleware("http")
    async def authenticate(request: Request, call_next) -> Response:
        path = request.url.path
        if not _is_api(path) or _is_public(path):
            return await call_next(request)
        preset = getattr(request.app.state, "test_viewer", None)
        viewer = preset if preset is not None else await _viewer_from_cookie(request)
        if viewer is None:
            return _error(401, "UNAUTHENTICATED", "Sign in to continue.")
        request.state.viewer = viewer
        if request.method in _MUTATIONS and not viewer.admin:
            return _error(403, "FORBIDDEN", "This action is limited to an admin.")
        if path.startswith("/api/v1/connections") and not viewer.admin:
            return _error(403, "FORBIDDEN", "Connection management is limited to an admin.")
        slug = _slug(path)
        if slug and not viewer.admin:
            factory = request.app.state.session_factory
            async with factory() as session:
                project = await project_by_slug(session, slug)
                if project is not None and not await viewer_can_see(viewer, project):
                    return _error(404, "NOT_FOUND", f"Project not found: {slug}")
        return await call_next(request)


@router.get("/login")
async def login() -> Response:
    if not settings.github_oauth_client_id:
        return _error(400, "NOT_CONFIGURED", "GitHub sign-in is not configured.")
    redirect = f"{settings.public_base_url.rstrip('/')}/api/v1/auth/callback"
    url = (
        "https://github.com/login/oauth/authorize"
        f"?client_id={settings.github_oauth_client_id}&redirect_uri={redirect}&scope=repo"
    )
    return RedirectResponse(url, status_code=302)


@router.get("/callback")
async def callback(request: Request, code: str = "") -> Response:
    if not code:
        return _error(400, "VALIDATION_ERROR", "Missing the GitHub code.")
    try:
        login_name, token = await exchange_code(code)
    except GitHubOAuthError as exc:
        return _error(400, "GITHUB_OAUTH", exc.message)
    session_id = await open_session(request, login_name, token)
    response = RedirectResponse("/", status_code=302)
    response.set_cookie(
        COOKIE,
        session_id,
        httponly=True,
        samesite="lax",
        max_age=7 * 24 * 3600,
        path="/",
    )
    return response
