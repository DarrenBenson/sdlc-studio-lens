"""Rows parsed out of the tracked markdown the lens already stores."""

from __future__ import annotations

import json
import re
from pathlib import PurePosixPath
from typing import TYPE_CHECKING

from sqlalchemy import delete, select

from sdlc_lens.db.models.document import Document
from sdlc_lens.db.models.record import ArtefactLink, CriterionRow, EvidenceRow, ReportRow
from sdlc_lens.utils.sdlc_ids import norm_id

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


def _identity(value: str) -> str:
    """The name before a provenance stamp, so 'Ada; persona; v1' matches 'Ada'."""
    return value.split(";", 1)[0].strip().lower()


def same_person(reviewer: str, author: str) -> bool:
    """True when the recorded reviewer and author are the same person."""
    left = _identity(reviewer)
    right = _identity(author)
    return bool(left) and left == right


def review_is_same_person(cells: list) -> bool:
    """A critic row flags when column 3 (reviewer) and column 4 (author) match."""
    if len(cells) < 4:
        return False
    return same_person(str(cells[2]), str(cells[3]))


_TRY = re.compile(r"^## Try\b.*?(?=^## |\Z)", re.M | re.S)
_LC = re.compile(r"\[(LC-\d+)\]")


def try_lesson_codes(text: str) -> list[str]:
    """Lesson class codes tagged on a retro's Try items, in the order they appear."""
    match = _TRY.search(text)
    if match is None:
        return []
    return _LC.findall(match.group(0))


async def quality_index(session: AsyncSession, project_id: int) -> dict[str, dict]:
    """Flags keyed by normalised doc id.

    A Done story is unverified when any of its criteria is not ``yes``. A verdict
    row flags when its reviewer and author are the same person. Latest stored row
    per unit is the one the unique key kept.
    """
    documents = list(
        (await session.execute(select(Document).where(Document.project_id == project_id)))
        .scalars()
        .all()
    )
    by_path = {doc.file_path: doc for doc in documents}
    flags: dict[str, dict] = {}

    def slot(doc: Document) -> dict:
        key = norm_id(doc.doc_id)
        current = flags.get(key)
        if current is None:
            current = {
                "doc_id": doc.doc_id,
                "type": doc.doc_type,
                "file_path": doc.file_path,
                "status": doc.status,
                "unverified": False,
                "same_person_review": False,
            }
            flags[key] = current
        return current

    criteria = list(
        (await session.execute(select(CriterionRow).where(CriterionRow.project_id == project_id)))
        .scalars()
        .all()
    )
    for row in criteria:
        doc = by_path.get(row.source_path)
        if doc is None or doc.status != "Done":
            continue
        if row.verified_state != "yes":
            slot(doc)["unverified"] = True

    verdicts = list(
        (
            await session.execute(
                select(EvidenceRow).where(
                    EvidenceRow.project_id == project_id,
                    EvidenceRow.kind == "verdict",
                    EvidenceRow.retired.is_(False),
                )
            )
        )
        .scalars()
        .all()
    )
    by_doc_id: dict[str, Document] = {}
    for doc in documents:
        by_doc_id[norm_id(doc.doc_id)] = doc
        if doc.ref_id:
            by_doc_id[norm_id(doc.ref_id)] = doc
    for row in verdicts:
        try:
            cells = json.loads(row.payload)
        except json.JSONDecodeError:
            continue
        if not isinstance(cells, list) or not review_is_same_person(cells):
            continue
        doc = by_doc_id.get(norm_id(str(cells[0])))
        if doc is None:
            continue
        slot(doc)["same_person_review"] = True
    return flags


def decision_entries(payloads: list[str]) -> list[dict]:
    """Decision rows as stored: id and status, nothing derived."""
    found = []
    for payload in payloads:
        try:
            cells = json.loads(payload)
        except json.JSONDecodeError:
            continue
        if not isinstance(cells, list) or not cells:
            continue
        found.append(
            {
                "id": cells[0],
                "status": cells[3] if len(cells) > 3 else None,
            }
        )
    return found


def lesson_entry(line: str, reports_by_run: dict[str, str]) -> dict | None:
    """One lesson class, with each hit pointed at the sprint report for its run."""
    try:
        body = json.loads(line)
    except json.JSONDecodeError:
        return None
    if not isinstance(body, dict) or not body.get("id"):
        return None
    hits = []
    for hit in body.get("hits") or []:
        if not isinstance(hit, dict):
            continue
        run = str(hit.get("run") or "")
        hits.append({**hit, "run": run, "report_id": reports_by_run.get(run)})
    return {"id": body.get("id"), "state": body.get("state"), "hits": hits}
