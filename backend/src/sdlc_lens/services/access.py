"""Who may see a project.

Admins, named by login, see every project and may change them. A viewer sees a
GitHub project only when their token can read its repository, and a local
project only when their login is granted that slug. The GitHub answer is
cached briefly so a list does not call GitHub once per project per request.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import TYPE_CHECKING

import httpx
from sqlalchemy import select

from sdlc_lens.config import settings
from sdlc_lens.db.models.project import Project
from sdlc_lens.services.project import list_projects

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession

_CACHE_SECONDS = 60
_read_cache: dict[tuple[str, str], tuple[bool, float]] = {}


@dataclass
class Viewer:
    login: str
    admin: bool
    token: str | None = None


def admin_logins() -> set[str]:
    return {part.strip().lower() for part in settings.admin_logins.split(",") if part.strip()}


def is_admin(login: str) -> bool:
    return login.strip().lower() in admin_logins()


def local_grant(login: str, slug: str) -> bool:
    wanted = f"{login.strip().lower()}:{slug}"
    return any(part.strip().lower() == wanted for part in settings.local_grants.split(","))


def repo_full_name(repo_url: str | None) -> str | None:
    if not repo_url or "github.com/" not in repo_url:
        return None
    path = repo_url.split("github.com/", 1)[1].strip("/").removesuffix(".git")
    owner, _, name = path.partition("/")
    if not owner or not name:
        return None
    return f"{owner}/{name.split('/')[0]}"


def clear_read_cache() -> None:
    _read_cache.clear()


async def can_read_repo(viewer: Viewer, repo_url: str | None) -> bool:
    full_name = repo_full_name(repo_url)
    if full_name is None or not viewer.token:
        return False
    key = (viewer.login, full_name)
    cached = _read_cache.get(key)
    now = time.monotonic()
    if cached is not None and cached[1] > now:
        return cached[0]
    allowed = False
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"https://api.github.com/repos/{full_name}",
            headers={
                "Authorization": f"Bearer {viewer.token}",
                "Accept": "application/vnd.github+json",
            },
        )
        allowed = response.status_code == 200
    _read_cache[key] = (allowed, now + _CACHE_SECONDS)
    return allowed


async def viewer_can_see(viewer: Viewer, project: Project) -> bool:
    if viewer.admin:
        return True
    if project.source_type == "local":
        return local_grant(viewer.login, project.slug)
    return await can_read_repo(viewer, project.repo_url)


async def visible_projects(session: AsyncSession, viewer: Viewer) -> list[Project]:
    projects = await list_projects(session)
    if viewer.admin:
        return projects
    visible: list[Project] = []
    for project in projects:
        if await viewer_can_see(viewer, project):
            visible.append(project)
    return visible


async def visible_ids(session: AsyncSession, viewer: Viewer) -> set[int] | None:
    """None means every project. A set is the viewer's subset, and may be empty."""
    if viewer.admin:
        return None
    return {project.id for project in await visible_projects(session, viewer)}


async def visible_slugs(session: AsyncSession, viewer: Viewer) -> set[str] | None:
    if viewer.admin:
        return None
    return {project.slug for project in await visible_projects(session, viewer)}


async def project_by_slug(session: AsyncSession, slug: str) -> Project | None:
    result = await session.execute(select(Project).where(Project.slug == slug))
    return result.scalar_one_or_none()
