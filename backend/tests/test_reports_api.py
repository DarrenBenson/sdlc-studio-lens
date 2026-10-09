"""Sprint report rendering: schema 1, schema 2, an unknown schema, and the fingerprint line."""

import json
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.db.models.project import Project
from sdlc_lens.services.report_view import fingerprint_statement, render_report
from sdlc_lens.services.sync_engine import sync_project

FIXTURES = Path(__file__).parent / "fixtures" / "reports"


def _page(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class TestRender:
    def test_schema_1_and_2_fixtures_render(self) -> None:
        for name in ("RPT0002.json", "RPT0010.json", "RPT0019.json"):
            page = render_report(_page(name))
            assert page["badge"] is None
            assert page["sections"]
            assert "authentic" not in json.dumps(page).lower()

    def test_unknown_schema_is_generic(self) -> None:
        page = render_report(
            {
                "schema": 9,
                "report_id": "RPT0099",
                "sections": [{"key": "notes", "title": "Notes", "figures": {}, "rows": []}],
            }
        )
        assert page["badge"] == "format not recognised"
        assert page["sections"][0]["generic"] is True

    def test_fingerprint_is_a_content_match_not_an_authenticity_claim(self) -> None:
        match = fingerprint_statement({"fingerprint": "abc", "signature": {"fingerprint": "abc"}})
        assert match == "content matches the signed fingerprint"
        miss = fingerprint_statement({"fingerprint": "abc", "signature": {"fingerprint": "no"}})
        assert "authentic" not in miss

    def test_local_source_is_labelled_private(self) -> None:
        page = render_report(
            {
                "schema": 2,
                "report_id": "RPT0001",
                "fingerprint": "abc",
                "signature": {"fingerprint": "abc", "principal": "Ada"},
                "sections": [
                    {
                        "key": "goal",
                        "title": "Goal",
                        "figures": {
                            "sprint_goal": {
                                "key": "sprint_goal",
                                "value": "Ship it",
                                "source": "sdlc-studio/.local/run-state.json",
                            }
                        },
                    }
                ],
            }
        )
        figure = page["sections"][0]["figures"][0]
        assert figure["label"] == "private run state, not reviewable"


@pytest.fixture
async def client(app):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c


@pytest.mark.asyncio
async def test_timeline_keeps_earlier_reports_as_history(
    client: AsyncClient, session: AsyncSession, tmp_path: Path
) -> None:
    root = tmp_path / "sdlc-studio" / "reports"
    root.mkdir(parents=True)
    older = {
        "schema": 2,
        "report_id": "RPT0001",
        "run_id": "RUN-1",
        "generated_at": "2026-10-01T00:00:00Z",
        "fingerprint": "a",
        "signature": {"fingerprint": "a", "principal": "Ada"},
        "sections": [],
    }
    newer = {**older, "report_id": "RPT0002", "generated_at": "2026-10-02T00:00:00Z"}
    (root / "RPT0001.json").write_text(json.dumps(older), encoding="utf-8")
    (root / "RPT0002.json").write_text(json.dumps(newer), encoding="utf-8")
    project = Project(
        slug="p",
        name="P",
        source_type="local",
        sdlc_path=str(tmp_path / "sdlc-studio"),
    )
    session.add(project)
    await session.commit()
    await session.refresh(project)
    await sync_project(project, session)
    listed = await client.get("/api/v1/projects/p/reports")
    assert listed.status_code == 200
    body = listed.json()
    assert [row["report_id"] for row in body["reports"]] == ["RPT0002"]
    assert [row["report_id"] for row in body["history"]] == ["RPT0001"]
    page = await client.get("/api/v1/projects/p/reports/RPT0002")
    assert page.status_code == 200
    assert page.json()["signoff"]["fingerprint"] == "content matches the signed fingerprint"
