"""The portfolio reads summary rows and hides projects the viewer cannot read."""

import datetime

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from sdlc_lens.api.auth import COOKIE
from sdlc_lens.api.deps import get_db
from sdlc_lens.config import settings
from sdlc_lens.db.models.portfolio import PortfolioSummary
from sdlc_lens.db.models.project import Project
from sdlc_lens.db.models.record import Record
from sdlc_lens.db.models.viewer_session import ViewerSession
from sdlc_lens.main import create_app
from sdlc_lens.services import portfolio as portfolio_service
from sdlc_lens.services.access import clear_read_cache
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


def _sign_in(session: AsyncSession) -> None:
    session.add(
        ViewerSession(
            id="sess-maya",
            login="maya",
            access_token=encrypt_token("ghu_maya"),
            expires_at=datetime.datetime.now(datetime.UTC).replace(tzinfo=None)
            + datetime.timedelta(hours=1),
        )
    )


class TestPortfolio:
    async def test_scoped_to_the_viewer_without_parsing_record_json(
        self,
        client: AsyncClient,
        session: AsyncSession,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        clear_read_cache()
        monkeypatch.setattr(settings, "admin_logins", "")
        monkeypatch.setattr(
            "sdlc_lens.services.access.httpx.AsyncClient",
            lambda *args, **kwargs: _GitHub(),
        )

        parsed: list[str] = []

        def _record_parse(raw: str | None) -> dict:
            parsed.append(raw or "")
            return {}

        monkeypatch.setattr(portfolio_service, "_load_json", _record_parse)
        _sign_in(session)
        visible = Project(
            slug="visible",
            name="Visible",
            source_type="github",
            repo_url="https://github.com/owner/visible",
            schema_version="3",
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
        record = Record(
            project_id=visible.id,
            file_path="reports/RPT0001.json",
            kind="report",
            content_hash="b" * 64,
            raw_text="{not json",
        )
        session.add(record)
        session.add(
            PortfolioSummary(
                project_id=visible.id,
                has_sprint_records=True,
                last_run_id="RUN-1",
                goal_verdict="achieved",
                schema_version="3",
            )
        )
        session.add(
            PortfolioSummary(
                project_id=hidden.id,
                has_sprint_records=True,
                last_run_id="RUN-HIDDEN",
            )
        )
        await session.commit()
        client.cookies.set(COOKIE, "sess-maya")

        response = await client.get("/api/v1/portfolio")
        assert response.status_code == 200
        body = response.json()["projects"]
        assert [item["slug"] for item in body] == ["visible"]
        assert body[0]["tile"] == "sprint"
        assert body[0]["last_run_id"] == "RUN-1"
        assert body[0]["goal_verdict"] == "achieved"
        assert parsed == []

    async def test_missing_records_is_a_tile(
        self, client: AsyncClient, session: AsyncSession, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        clear_read_cache()
        monkeypatch.setattr(settings, "admin_logins", "maya")
        _sign_in(session)
        session.add(
            Project(slug="bare", name="Bare", source_type="local", sdlc_path="/tmp/bare")
        )
        await session.commit()
        client.cookies.set(COOKIE, "sess-maya")

        response = await client.get("/api/v1/portfolio")
        assert response.status_code == 200
        body = response.json()["projects"]
        assert body[0]["slug"] == "bare"
        assert body[0]["tile"] == "no sprint records"
