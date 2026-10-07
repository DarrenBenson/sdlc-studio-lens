"""US-01M4APC2: 6.1 header fields are stored, and a stale epoch is re-parsed."""

from pathlib import Path

import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.db.models.document import Document
from sdlc_lens.services.sync_engine import PARSER_EPOCH, sync_project
from tests.test_sync import _create_project, _write_md

_BODY = (
    "> **Status:** Done\n"
    "> **Size:** M\n"
    "> **Affects:** src/a.py\n"
    "> **Estimated-by:** Priya\n"
    "> **Delivered-by:** the build\n"
    "\n"
    "# US-01M4HDR1\n"
)


@pytest.mark.asyncio
async def test_headers_stored_and_stale_epoch_reparses(
    session: AsyncSession, tmp_path: Path
) -> None:
    sdlc = tmp_path / "sdlc-studio"
    sdlc.mkdir()
    _write_md(sdlc, "stories/US-01M4HDR1-headers.md", _BODY)
    project = await _create_project(session, str(sdlc))
    await sync_project(project, session)
    doc = (
        await session.execute(select(Document).where(Document.project_id == project.id))
    ).scalar_one()
    assert doc.parser_epoch == PARSER_EPOCH
    assert PARSER_EPOCH >= 2
    meta = doc.metadata_json or ""
    assert "size" in meta
    assert "affects" in meta
    assert "estimated-by" in meta
    assert "delivered-by" in meta

    doc.parser_epoch = PARSER_EPOCH - 1
    doc.metadata_json = None
    await session.commit()
    await sync_project(project, session)
    await session.refresh(doc)
    assert doc.parser_epoch == PARSER_EPOCH
    assert doc.metadata_json is not None
    assert "estimated-by" in doc.metadata_json
