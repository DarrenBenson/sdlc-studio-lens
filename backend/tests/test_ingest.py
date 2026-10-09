"""Allow-listed records on the local walk, the tarball and the Trees path."""

import io
import tarfile
from pathlib import Path
from unittest.mock import AsyncMock, patch

import pytest
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.db.models.project import Project
from sdlc_lens.db.models.record import LessonRow, Record, ReportRow
from sdlc_lens.services.github_source import RepoTree, _extract_records_from_tarball
from sdlc_lens.services.ingest import JSON_CAP, classify
from sdlc_lens.services.records import apply_records
from sdlc_lens.services.sync_engine import sync_project
from sdlc_lens.utils.hashing import compute_blob_sha, compute_hash

REPORT = b'{"schema": 2, "report_id": "RPT0001", "run_id": "RUN-1", "fingerprint": "abc"}'
RUN = b'{"run_id": "RUN-1", "outcome": "goal-reached"}'
LESSONS = b'{"id": "LC-001"}\n'
EPIC = b"# EP0001\n\n> **Status:** Draft\n\nEpic\n"


def _project(session: AsyncSession, root: Path | None = None) -> Project:
    project = Project(
        slug="local",
        name="Local",
        source_type="local" if root else "github",
        sdlc_path=str(root) if root else None,
        repo_url=None if root else "https://github.com/owner/repo",
        repo_branch="main",
        repo_path="sdlc-studio",
    )
    session.add(project)
    return project


def _tree_with(path: str, raw: bytes) -> bytes:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        payload = raw
        info = tarfile.TarInfo(f"owner-repo/{path}")
        info.size = len(payload)
        tar.addfile(info, io.BytesIO(payload))
    return buf.getvalue()


class TestClassify:
    def test_dot_dir_symlink_shape_and_other_json_are_not_admitted(self) -> None:
        assert classify(".local/run-state.json") is None
        assert classify("reports/.local/RPT0001.json") is None
        assert classify("notes.json") is None
        assert classify("reports/RPT0001.json") == "report"
        assert classify("reports/runs/RUN-1.json") == "run"
        assert classify("lessons.jsonl") == "lessons"


@pytest.mark.asyncio
async def test_local_sync_stores_reports_runs_and_lessons(
    session: AsyncSession, tmp_path: Path
) -> None:
    root = tmp_path / "sdlc-studio"
    (root / "epics").mkdir(parents=True)
    (root / "reports" / "runs").mkdir(parents=True)
    (root / "epics" / "EP0001-one.md").write_bytes(EPIC)
    (root / "reports" / "RPT0001.json").write_bytes(REPORT)
    (root / "reports" / "runs" / "RUN-1.json").write_bytes(RUN)
    (root / "lessons.jsonl").write_bytes(LESSONS)
    (root / ".local").mkdir()
    (root / ".local" / "run-state.json").write_bytes(b"{}")
    (root / "notes.json").write_bytes(b"{}")
    link = root / "reports" / "linked.json"
    link.symlink_to(root / "reports" / "RPT0001.json")

    project = _project(session, root)
    await session.commit()
    await session.refresh(project)
    result = await sync_project(project, session)
    assert result.added == 1
    rows = list((await session.execute(select(Record))).scalars().all())
    kinds = {row.file_path: row.kind for row in rows}
    assert kinds == {
        "reports/RPT0001.json": "report",
        "reports/runs/RUN-1.json": "run",
        "lessons.jsonl": "lessons",
    }
    assert all(not row.capped for row in rows)
    docs = result.added
    await sync_project(project, session)
    assert docs == 1


@pytest.mark.asyncio
async def test_tarball_bytes_store_the_same_records(session: AsyncSession) -> None:
    blob = _tree_with("sdlc-studio/reports/RPT0001.json", REPORT)
    extracted = _extract_records_from_tarball(blob, "sdlc-studio")
    assert list(extracted) == ["reports/RPT0001.json"]
    project = _project(session, None)
    await session.commit()
    await session.refresh(project)
    await apply_records(
        session,
        project,
        {"reports/RPT0001.json": (extracted["reports/RPT0001.json"], "sha")},
    )
    await session.commit()
    row = (await session.execute(select(ReportRow))).scalar_one()
    assert row.report_id == "RPT0001"


@pytest.mark.asyncio
async def test_incremental_tree_stores_a_record(session: AsyncSession) -> None:
    project = _project(session, None)
    await session.commit()
    await session.refresh(project)
    epic = {"epics/EP0001-one.md": EPIC}
    report_path = "reports/RPT0001.json"

    def tarball_return():
        return ({p: (compute_hash(c), c) for p, c in epic.items()}, {})

    tree = RepoTree(
        md_blobs={p: compute_blob_sha(c) for p, c in epic.items()},
        config_blobs={},
        record_blobs={report_path: compute_blob_sha(REPORT)},
    )
    with patch(
        "sdlc_lens.services.github_source.fetch_github_files_and_config",
        new_callable=AsyncMock,
        return_value=tarball_return(),
    ):
        first = await sync_project(project, session)
    assert first.fetch_path == "tarball"
    with (
        patch(
            "sdlc_lens.services.github_source.fetch_github_tree",
            new_callable=AsyncMock,
            return_value=tree,
        ),
        patch(
            "sdlc_lens.services.github_source.fetch_github_blobs",
            new_callable=AsyncMock,
            return_value={report_path: REPORT},
        ) as blobs,
    ):
        second = await sync_project(project, session)
    assert second.fetch_path == "incremental"
    assert report_path in blobs.await_args.kwargs["blob_shas"]
    row = (await session.execute(select(Record))).scalar_one()
    assert row.kind == "report"
    assert row.file_path == report_path


@pytest.mark.asyncio
async def test_over_cap_is_named_and_not_parsed(session: AsyncSession, tmp_path: Path) -> None:
    root = tmp_path / "sdlc-studio"
    (root / "reports").mkdir(parents=True)
    (root / "epics").mkdir()
    (root / "epics" / "EP0001-one.md").write_bytes(EPIC)
    (root / "reports" / "RPT0009.json").write_bytes(b"{" + b"x" * (JSON_CAP + 10))
    project = _project(session, root)
    await session.commit()
    await session.refresh(project)
    await sync_project(project, session)
    await session.refresh(project)
    row = (await session.execute(select(Record))).scalar_one()
    assert row.capped is True
    assert row.raw_text is None
    assert project.sync_notices and "RPT0009" in project.sync_notices
    assert (await session.execute(select(ReportRow))).scalar_one_or_none() is None


@pytest.mark.asyncio
async def test_records_do_not_delete_markdown(session: AsyncSession, tmp_path: Path) -> None:
    root = tmp_path / "sdlc-studio"
    (root / "epics").mkdir(parents=True)
    (root / "reports").mkdir()
    (root / "epics" / "EP0001-one.md").write_bytes(EPIC)
    project = _project(session, root)
    await session.commit()
    await session.refresh(project)
    await sync_project(project, session)
    (root / "reports" / "RPT0001.json").write_bytes(REPORT)
    result = await sync_project(project, session)
    assert result.deleted == 0
    from sdlc_lens.db.models.document import Document

    docs = list((await session.execute(select(Document))).scalars().all())
    assert len(docs) == 1


@pytest.mark.asyncio
async def test_stale_epoch_reparses_without_new_bytes(session: AsyncSession) -> None:
    project = _project(session, None)
    await session.commit()
    await session.refresh(project)
    await apply_records(session, project, {"reports/RPT0001.json": (REPORT, "sha")})
    await session.commit()
    row = (await session.execute(select(Record))).scalar_one()
    row.parser_epoch = 0
    await session.execute(select(ReportRow))
    child = (await session.execute(select(ReportRow))).scalar_one()
    await session.delete(child)
    await session.commit()
    await apply_records(session, project, {"reports/RPT0001.json": (None, "sha")})
    await session.commit()
    restored = (await session.execute(select(ReportRow))).scalar_one()
    assert restored.report_id == "RPT0001"
    lessons = list((await session.execute(select(LessonRow))).scalars().all())
    assert lessons == []
