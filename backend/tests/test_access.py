"""A viewer who cannot read a repository cannot see that project."""

import datetime

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from sdlc_lens.api.auth import COOKIE
from sdlc_lens.api.deps import get_db
from sdlc_lens.config import settings
from sdlc_lens.db.models.document import Document
from sdlc_lens.db.models.project import Project
from sdlc_lens.db.models.viewer_session import ViewerSession
from sdlc_lens.main import create_app
from sdlc_lens.services.access import clear_read_cache
from sdlc_lens.services.fts import FTS5_CREATE_SQL, fts_insert
from sdlc_lens.utils.crypto import encrypt_token


class _Response:
    def __init__(self, status_code: int) -> None:
        self.status_code = status_code


class _GitHub:
    async def __aenter__(self) -> "_GitHub":
        return self

    async def __aexit__(self, *_args) -> None:
        return None

    async def get(self, url: str, headers: dict | None = None) -> _Response:
        del headers
        if url.endswith("/owner/visible"):
            return _Response(200)
        return _Response(404)


@pytest.fixture
def raw_app(engine):
    application = create_app()
    session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async def override_get_db():
        async with session_factory() as sess:
            yield sess

    application.dependency_overrides[get_db] = override_get_db
    application.state.session_factory = session_factory
    return application


@pytest.fixture
async def client(raw_app):
    transport = ASGITransport(app=raw_app)
    async with AsyncClient(transport=transport, base_url="http://test") as http:
        yield http


class TestViewerScope:
    async def test_unreadable_repo_is_hidden(
        self,
        client: AsyncClient,
        session: AsyncSession,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        clear_read_cache()
        monkeypatch.setattr(settings, "admin_logins", "")
        monkeypatch.setattr(settings, "local_grants", "")
        monkeypatch.setattr(
            "sdlc_lens.services.access.httpx.AsyncClient",
            lambda *args, **kwargs: _GitHub(),
        )
        session.add(
            ViewerSession(
                id="sess-maya",
                login="maya",
                access_token=encrypt_token("ghu_maya"),
                expires_at=datetime.datetime.now(datetime.UTC).replace(tzinfo=None)
                + datetime.timedelta(hours=1),
            )
        )
        visible = Project(
            slug="visible",
            name="Visible",
            source_type="github",
            repo_url="https://github.com/owner/visible",
        )
        hidden = Project(
            slug="hidden",
            name="Hidden",
            source_type="github",
            repo_url="https://github.com/owner/hidden",
        )
        session.add_all([visible, hidden])
        await session.commit()
        await session.refresh(visible)
        await session.refresh(hidden)
        await session.execute(text(FTS5_CREATE_SQL))
        for project, word in ((visible, "alpha-only"), (hidden, "beta-only")):
            doc = Document(
                project_id=project.id,
                doc_type="story",
                doc_id=f"US-{project.slug}",
                title=word,
                status="Draft",
                content=word,
                file_path=f"stories/{project.slug}.md",
                file_hash="a" * 64,
                synced_at=datetime.datetime.now(tz=datetime.UTC),
            )
            session.add(doc)
            await session.commit()
            await session.refresh(doc)
            await fts_insert(session, doc.id, doc.title, doc.content or "")
        await session.commit()
        client.cookies.set(COOKIE, "sess-maya")

        listed = await client.get("/api/v1/projects")
        assert listed.status_code == 200
        slugs = [item["slug"] for item in listed.json()]
        assert slugs == ["visible"]

        found = await client.get("/api/v1/search?q=beta-only")
        assert found.status_code == 200
        assert found.json()["items"] == []
        own = await client.get("/api/v1/search?q=alpha-only")
        assert [item["project_slug"] for item in own.json()["items"]] == ["visible"]

        stats = await client.get("/api/v1/stats")
        assert stats.json()["total_projects"] == 1

        direct = await client.get("/api/v1/projects/hidden")
        assert direct.status_code == 404
        assert (await client.get("/api/v1/projects/visible")).status_code == 200

        dora = await client.get("/api/v1/dora?slugs=hidden")
        assert dora.status_code == 404
        assert "Hidden" not in dora.text
        connections = await client.get("/api/v1/connections/repos")
        assert connections.status_code == 403
