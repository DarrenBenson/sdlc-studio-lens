"""Rows parsed out of the tracked markdown the lens already stores."""

from __future__ import annotations

import json
import re
from pathlib import PurePosixPath
from typing import TYPE_CHECKING

from sqlalchemy import delete, select

from sdlc_lens.db.models.record import ArtefactLink, CriterionRow, EvidenceRow, ReportRow

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession
from sdlc_lens.services.parser import criterion_verdicts, parse_document

_SUPERSEDED = re.compile(r"SUPERSEDED\s+unit=(\S+)", re.IGNORECASE)
_ROW = re.compile(r"^\s*\|")
_SPLIT = re.compile(r"(?<!\\)\|")

_KIND_BY_NAME = {
    "critic-verdicts.md": "verdict",
    "decisions.md": "decision",
    "VELOCITY.md": "velocity",
    "deploy-log.md": "deploy",
}


def table_kind(rel_path: str) -> str | None:
    """Which evidence table a path is, or None when the file is not one of them."""
    return _KIND_BY_NAME.get(PurePosixPath(rel_path.replace("\\", "/")).name)


def markdown_table_rows(text: str) -> list[list[str]]:
    """Body rows of every markdown table. The separator row under the header is skipped."""
    rows: list[list[str]] = []
    seen_header = False
    for line in text.replace("\r\n", "\n").split("\n"):
        if not _ROW.match(line):
            seen_header = False
            continue
        cells = [cell.strip() for cell in _SPLIT.split(line.strip().strip("|"))]
        if cells and all(set(cell) <= set("-: ") and cell for cell in cells):
            continue
        if not seen_header:
            seen_header = True
            continue
        rows.append(cells)
    return rows


def superseded_units(text: str) -> set[str]:
    return {match.group(1) for match in _SUPERSEDED.finditer(text)}


def evidence_from_text(rel_path: str, text: str) -> list[dict]:
    """Table rows for a known evidence file. A SUPERSEDED line retires the named unit."""
    kind = table_kind(rel_path)
    if kind is None:
        return []
    retired = superseded_units(text)
    found: list[dict] = []
    for cells in markdown_table_rows(text):
        if not cells or not cells[0] or cells[0] in {"ID", "Unit", "Retro"}:
            continue
        key = cells[0]
        found.append(
            {
                "kind": kind,
                "row_key": key,
                "payload": json.dumps(cells),
                "retired": key in retired,
            }
        )
    return found


async def replace_evidence(
    session: AsyncSession,
    project_id: int,
    rel_path: str,
    text: str,
) -> None:
    """Replace this file's criterion rows, evidence rows and retro links."""
    await session.execute(
        delete(CriterionRow).where(
            CriterionRow.project_id == project_id, CriterionRow.source_path == rel_path
        )
    )
    await session.execute(
        delete(EvidenceRow).where(
            EvidenceRow.project_id == project_id, EvidenceRow.source_path == rel_path
        )
    )
    await session.execute(
        delete(ArtefactLink).where(
            ArtefactLink.project_id == project_id, ArtefactLink.source_path == rel_path
        )
    )
    for verdict in criterion_verdicts(text):
        session.add(
            CriterionRow(
                project_id=project_id,
                source_path=rel_path,
                ac_id=str(verdict["ac_id"]),
                verified_state=str(verdict["state"] or "none"),
                verified_on=verdict["when"],
            )
        )
    for row in evidence_from_text(rel_path, text):
        session.add(
            EvidenceRow(
                project_id=project_id,
                source_path=rel_path,
                kind=row["kind"],
                row_key=row["row_key"],
                payload=row["payload"],
                retired=row["retired"],
            )
        )
    if PurePosixPath(rel_path).name == "VELOCITY.md":
        return
    if not rel_path.replace("\\", "/").startswith("retros/"):
        return
    parsed = parse_document(text)
    run_id = str(parsed.metadata.get("run") or "").strip()
    if run_id:
        session.add(
            ArtefactLink(project_id=project_id, source_path=rel_path, rel="run", target=run_id)
        )
    batch = str(parsed.metadata.get("batch") or "")
    for token in re.split(r"[,\s]+", batch):
        if token:
            session.add(
                ArtefactLink(
                    project_id=project_id, source_path=rel_path, rel="batch", target=token
                )
            )
    if run_id:
        result = await session.execute(
            select(ReportRow.report_id).where(ReportRow.run_id == run_id)
        )
        for report_id in result.scalars().all():
            if report_id:
                session.add(
                    ArtefactLink(
                        project_id=project_id,
                        source_path=rel_path,
                        rel="report",
                        target=report_id,
                    )
                )
