"""Persist allow-listed records and the child rows parsed from them."""

from __future__ import annotations

import json
from typing import TYPE_CHECKING

from sqlalchemy import delete, select, text

from sdlc_lens.db.models.record import LessonRow, Record, ReportRow, RunRow

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession

    from sdlc_lens.db.models.project import Project
from sdlc_lens.services.ingest import PROJECT_CAP, RECORD_EPOCH, cap_reason, classify
from sdlc_lens.utils.hashing import compute_hash

_FTS = "CREATE VIRTUAL TABLE IF NOT EXISTS records_fts USING fts5(file_path, body)"


async def _ensure_fts(session: AsyncSession) -> None:
    await session.execute(text(_FTS))


async def _fts_delete(session: AsyncSession, file_path: str, body: str) -> None:
    del body
    await session.execute(
        text("DELETE FROM records_fts WHERE file_path = :file_path"),
        {"file_path": file_path},
    )


async def _fts_insert(session: AsyncSession, file_path: str, body: str) -> None:
    await session.execute(
        text("INSERT INTO records_fts(file_path, body) VALUES (:file_path, :body)"),
        {"file_path": file_path, "body": body},
    )


def _children(kind: str, raw_text: str) -> dict:
    """Parsed child fields. Unknown JSON still returns the envelope keys it has."""
    if kind == "lessons":
        lines = [line for line in raw_text.split("\n") if line.strip()]
        return {"lessons": lines}
    try:
        payload = json.loads(raw_text)
    except json.JSONDecodeError:
        return {}
    if not isinstance(payload, dict):
        return {}
    if kind == "report":
        return {
            "schema": payload.get("schema") if isinstance(payload.get("schema"), int) else None,
            "report_id": payload.get("report_id"),
            "run_id": payload.get("run_id"),
            "retro_id": payload.get("retro_id"),
            "fingerprint": payload.get("fingerprint"),
        }
    return {"run_id": payload.get("run_id"), "outcome": payload.get("outcome")}


async def _replace_children(session: AsyncSession, record: Record, raw_text: str | None) -> None:
    await session.execute(delete(ReportRow).where(ReportRow.record_id == record.id))
    await session.execute(delete(RunRow).where(RunRow.record_id == record.id))
    await session.execute(delete(LessonRow).where(LessonRow.record_id == record.id))
    if record.capped or not raw_text:
        return
    parsed = _children(record.kind, raw_text)
    if record.kind == "report":
        session.add(
            ReportRow(
                record_id=record.id,
                report_id=parsed.get("report_id"),
                run_id=parsed.get("run_id"),
                retro_id=parsed.get("retro_id"),
                fingerprint=parsed.get("fingerprint"),
            )
        )
        record.schema_version = parsed.get("schema")
    elif record.kind == "run":
        session.add(
            RunRow(
                record_id=record.id,
                run_id=parsed.get("run_id"),
                outcome=parsed.get("outcome"),
            )
        )
    else:
        for number, line in enumerate(parsed.get("lessons") or [], start=1):
            session.add(LessonRow(record_id=record.id, line_no=number, body=line))


async def lesson_lines(session: AsyncSession, project_id: int) -> list[str]:
    """Lesson-class lines in file order. The body is the ingested JSONL line."""
    result = await session.execute(
        select(LessonRow.body)
        .join(Record, LessonRow.record_id == Record.id)
        .where(Record.project_id == project_id, Record.kind == "lessons")
        .order_by(LessonRow.line_no)
    )
    return list(result.scalars().all())


async def apply_records(
    session: AsyncSession,
    project: Project,
    incoming: dict[str, tuple[bytes | None, str | None]],
) -> list[str]:
    """Upsert allow-listed records.

    ``incoming`` maps a relative path to ``(raw, blob_sha)``. ``raw`` is None when
    the bytes did not change: a stale parser epoch re-parses the stored text and
    does not ask for a download.
    """
    await _ensure_fts(session)
    result = await session.execute(select(Record).where(Record.project_id == project.id))
    existing = {row.file_path: row for row in result.scalars().all()}
    notices: list[str] = []
    running = 0
    seen: set[str] = set()

    for path in sorted(incoming):
        kind = classify(path)
        if kind is None:
            continue
        seen.add(path)
        raw, blob_sha = incoming[path]
        stored = existing.get(path)
        if raw is None and stored is not None and stored.raw_text:
            if (stored.parser_epoch or 0) >= RECORD_EPOCH and stored.blob_sha == blob_sha:
                continue
            raw = stored.raw_text.encode()
        if raw is None:
            continue
        reason = cap_reason(kind, raw)
        if reason is None and running + len(raw) > PROJECT_CAP:
            reason = f"{path} exceeds the {PROJECT_CAP}-byte project record cap"
        if reason is None:
            running += len(raw)
        text = None if reason else raw.decode("utf-8", errors="replace")
        if stored is None:
            stored = Record(
                project_id=project.id,
                file_path=path,
                kind=kind,
                content_hash="",
            )
            session.add(stored)
            await session.flush()
            existing[path] = stored
        elif stored.raw_text:
            await _fts_delete(session, path, stored.raw_text)
        stored.kind = kind
        stored.raw_text = text
        stored.content_hash = compute_hash(raw)
        stored.blob_sha = blob_sha or stored.blob_sha
        stored.parser_epoch = RECORD_EPOCH
        stored.capped = reason is not None
        stored.cap_reason = reason
        if reason:
            notices.append(f"{path}: {reason}")
        await _replace_children(session, stored, text)
        if text:
            await _fts_insert(session, path, text)

    for path, stored in existing.items():
        if path in seen:
            continue
        if stored.raw_text:
            await _fts_delete(session, path, stored.raw_text)
        await session.delete(stored)

    project.sync_notices = "\n".join(notices) or None
    await session.flush()
    from sdlc_lens.services.portfolio import refresh_portfolio_summary

    await refresh_portfolio_summary(session, project)
    return notices
