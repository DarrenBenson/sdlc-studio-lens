"""Criterion verdicts, evidence tables and retro links."""

import json
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.db.models.project import Project
from sdlc_lens.db.models.record import ArtefactLink, CriterionRow, EvidenceRow
from sdlc_lens.services.evidence import evidence_from_text
from sdlc_lens.services.sync_engine import sync_project

STORY = """# US0001: A story

> **Status:** Done

## Acceptance Criteria

### AC1: it holds

- **Then** it holds
- **Verified:** yes (2026-10-01)

### AC2: it does not

- **Then** it does not
- **Verified:** no
"""

VERDICTS = """# Critic Verdicts

| Unit | Verdict |
| --- | --- |
| US0001 | APPROVE |
| US0002 | REJECT |

SUPERSEDED unit=US0002
"""

RETRO = """# RETRO0001: Done

> **Run:** RUN-1
> **Batch:** US0001, BG0001
"""

REPORT = (
    b'{"schema": 2, "report_id": "RPT0001", "run_id": "RUN-1", '
    b'"retro_id": "RETRO0001", "generated_at": "2026-10-01T00:00:00Z", '
    b'"fingerprint": "abc", "sections": []}'
)


def test_decisions_velocity_and_deploy_log_parse() -> None:
    table = "| ID | Note |\n| --- | --- |\n| D0001 | kept |\n"
    assert evidence_from_text("decisions.md", table)[0]["kind"] == "decision"
    assert evidence_from_text("retros/VELOCITY.md", table)[0]["kind"] == "velocity"
    assert evidence_from_text("deploy-log.md", table)[0]["kind"] == "deploy"


@pytest.mark.asyncio
async def test_story_criteria_and_tables_and_retro_links(
    session: AsyncSession, tmp_path: Path
) -> None:
    root = tmp_path / "sdlc-studio"
    for folder in ("stories", "reviews", "retros", "reports"):
        (root / folder).mkdir(parents=True)
    (root / "stories" / "US0001-a.md").write_text(STORY, encoding="utf-8")
    (root / "reviews" / "critic-verdicts.md").write_text(VERDICTS, encoding="utf-8")
    (root / "retros" / "RETRO0001-done.md").write_text(RETRO, encoding="utf-8")
    (root / "reports" / "RPT0001.json").write_bytes(REPORT)
    project = Project(slug="p", name="P", source_type="local", sdlc_path=str(root))
    session.add(project)
    await session.commit()
    await session.refresh(project)
    await sync_project(project, session)

    criteria = list((await session.execute(select(CriterionRow))).scalars().all())
    by_ac = {row.ac_id: row.verified_state for row in criteria}
    assert by_ac == {"AC1": "yes", "AC2": "no"}
    dated = next(row for row in criteria if row.ac_id == "AC1")
    assert dated.verified_on == "2026-10-01"

    verdicts = list((await session.execute(select(EvidenceRow))).scalars().all())
    retired = {row.row_key: row.retired for row in verdicts}
    assert retired["US0001"] is False
    assert retired["US0002"] is True

    links = list((await session.execute(select(ArtefactLink))).scalars().all())
    rels = {(row.rel, row.target) for row in links}
    assert ("run", "RUN-1") in rels
    assert ("report", "RPT0001") in rels
    assert ("batch", "US0001") in rels
    assert ("batch", "BG0001") in rels


@pytest.fixture
async def client(app):
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as http:
        yield http


async def _project(
    session: AsyncSession, tmp_path: Path, slug: str, files: dict[str, str]
) -> None:
    root = tmp_path / slug / "sdlc-studio"
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    project = Project(slug=slug, name=slug, source_type="local", sdlc_path=str(root))
    session.add(project)
    await session.commit()
    await session.refresh(project)
    await sync_project(project, session)


class TestQuality:
    @pytest.mark.asyncio
    async def test_unverified_done_story_is_flagged(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        unverified = """# US0001: Checked

> **Status:** Done

## Acceptance Criteria

### AC1: open

- **Then** it holds
- **Verified:** no
"""
        verified = """# US0003: Supported

> **Status:** Done

## Acceptance Criteria

### AC1: closed

- **Then** it holds
- **Verified:** yes
"""
        await _project(
            session,
            tmp_path,
            "quality",
            {
                "stories/US0001-checked.md": unverified,
                "stories/US0003-supported.md": verified,
            },
        )
        everything = await client.get("/api/v1/projects/quality/documents")
        assert len(everything.json()["items"]) == 2
        listed = await client.get("/api/v1/projects/quality/documents?quality=unverified")
        assert listed.status_code == 200
        items = listed.json()["items"]
        assert [item["doc_id"] for item in items] == ["US0001-checked"]
        assert items[0]["unverified"] is True
        item = items[0]
        detail = await client.get(
            f"/api/v1/projects/quality/documents/{item['type']}/{item['doc_id']}"
        )
        assert detail.status_code == 200
        assert detail.json()["unverified"] is True
        sprint = await client.get("/api/v1/projects/quality/quality")
        assert sprint.status_code == 200
        assert sprint.json()["units"][0]["unverified"] is True

    @pytest.mark.asyncio
    async def test_same_person_review_is_flagged(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        story = """# US0002: Reviewed

> **Status:** Done

## Acceptance Criteria

### AC1: closed

- **Then** it holds
- **Verified:** yes
"""
        verdicts = """# Critic Verdicts

| Unit | Verdict | Reviewer | Author | Date |
| --- | --- | --- | --- | --- |
| US0002 | APPROVE | Ada; persona; v1 | Ada; persona; v1 | 2026-10-01 |
"""
        await _project(
            session,
            tmp_path,
            "review",
            {
                "stories/US0002-reviewed.md": story,
                "reviews/critic-verdicts.md": verdicts,
            },
        )
        listed = await client.get("/api/v1/projects/review/documents")
        item = next(row for row in listed.json()["items"] if row["doc_id"].startswith("US"))
        detail = await client.get(
            f"/api/v1/projects/review/documents/{item['type']}/{item['doc_id']}"
        )
        assert detail.status_code == 200
        body = detail.json()
        assert body["same_person_review"] is True
        assert body["unverified"] is False
        sprint = await client.get("/api/v1/projects/review/quality")
        units = sprint.json()["units"]
        assert any(row["same_person_review"] for row in units)


class TestLessons:
    @pytest.mark.asyncio
    async def test_decisions_and_lesson_classes_are_listed(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        await _seed_lessons(session, tmp_path)
        body = (await client.get("/api/v1/projects/learn/lessons")).json()
        assert {"id": "D0001", "status": "accepted"} in body["decisions"]
        assert body["lessons"][0]["id"] == "LC-003"
        assert body["lessons"][0]["state"] == "active"

    @pytest.mark.asyncio
    async def test_lesson_class_links_hitting_runs_to_sprint_pages(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        await _seed_lessons(session, tmp_path)
        hit = (await client.get("/api/v1/projects/learn/lessons")).json()["lessons"][0]["hits"][0]
        assert hit["run"] == "RUN-1"
        assert hit["report_id"] == "RPT0001"

    @pytest.mark.asyncio
    async def test_retro_try_item_links_to_its_lesson_class(
        self, client: AsyncClient, session: AsyncSession, tmp_path: Path
    ) -> None:
        await _seed_lessons(session, tmp_path)
        body = (await client.get("/api/v1/projects/learn/lessons")).json()
        links = body["retros"][0]["try_links"]
        assert links == [{"code": "LC-003", "lesson_id": "LC-003"}]


async def _seed_lessons(session: AsyncSession, tmp_path: Path) -> None:
    decisions = (
        "# Decisions\n\n"
        "| ID | Decision | Rationale | Status | Supersedes | Date |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
        "| D0001 | keep | because | accepted | -- | 2026-10-01 |\n"
    )
    lesson = json.dumps({"id": "LC-003", "state": "active", "hits": [{"run": "RUN-1"}]})
    retro = "# RETRO0001: Learn\n\n## Keep\n\n- fine\n\n## Try\n\n- [LC-003] call the command\n"
    report = json.dumps(
        {
            "schema": 2,
            "report_id": "RPT0001",
            "run_id": "RUN-1",
            "generated_at": "2026-10-01T00:00:00Z",
            "fingerprint": "abc",
            "signature": {"fingerprint": "abc", "principal": "Ada"},
            "sections": [],
        }
    )
    await _project(
        session,
        tmp_path,
        "learn",
        {
            "decisions.md": decisions,
            "lessons.jsonl": lesson + "\n",
            "retros/RETRO0001-learn.md": retro,
            "reports/RPT0001.json": report,
        },
    )
