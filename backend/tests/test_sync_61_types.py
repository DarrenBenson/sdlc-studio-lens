"""US-01M4AP74: a 6.1 fixture syncs issue, charter, report and archive rows."""

from pathlib import Path

import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.db.models.document import Document
from sdlc_lens.services.sync_engine import sync_project
from tests.test_sync import _create_project, _write_md


@pytest.mark.asyncio
async def test_six_one_types_are_not_other(session: AsyncSession, tmp_path: Path) -> None:
    sdlc = tmp_path / "sdlc-studio"
    sdlc.mkdir()
    _write_md(sdlc, "issues/IS-01M4IS010-a-gap.md", "# IS-01M4IS010\n")
    _write_md(sdlc, "charters/SC-01M4SC010-next.md", "# SC-01M4SC010\n")
    _write_md(sdlc, "reports/RPT-01M4RP010-sprint.md", "# RPT-01M4RP010\n")
    _write_md(
        sdlc,
        "archive/2026-07/stories/US-01M4US010-old.md",
        "# US-01M4US010\n",
    )
    project = await _create_project(session, str(sdlc))
    await sync_project(project, session)
    rows = (
        (await session.execute(select(Document).where(Document.project_id == project.id)))
        .scalars()
        .all()
    )
    types = {doc.doc_id: doc.doc_type for doc in rows}
    assert types["IS-01M4IS010-a-gap"] == "issue"
    assert types["SC-01M4SC010-next"] == "charter"
    assert types["RPT-01M4RP010-sprint"] == "report"
    assert types["US-01M4US010-old"] == "story"
    assert "other" not in types.values()
