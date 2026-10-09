"""Criterion verdicts, evidence tables and retro links."""

from pathlib import Path

import pytest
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
