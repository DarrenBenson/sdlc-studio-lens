"""Portfolio tiles read from summary rows.

Ingest writes the row. The read path does not parse a record's JSON, so a
corrupt record cannot turn the portfolio into an error.
"""

from __future__ import annotations

import json
from typing import TYPE_CHECKING

from sqlalchemy import select

from sdlc_lens.db.models.portfolio import PortfolioSummary
from sdlc_lens.db.models.record import Record, ReportRow
from sdlc_lens.services.access import visible_projects

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession

    from sdlc_lens.db.models.project import Project
    from sdlc_lens.services.access import Viewer


def _sections(payload: dict) -> list[dict]:
    sections = payload.get("sections")
    if not isinstance(sections, list):
        return []
    return [section for section in sections if isinstance(section, dict)]


def _figure(payload: dict, section_key: str, figure_key: str) -> str | None:
    for section in _sections(payload):
        if section.get("key") != section_key:
            continue
        figures = section.get("figures")
        if isinstance(figures, dict):
            figure = figures.get(figure_key)
            if isinstance(figure, dict) and figure.get("value") is not None:
                return str(figure["value"])
        if isinstance(figures, list):
            for figure in figures:
                if isinstance(figure, dict) and figure.get("key") == figure_key:
                    value = figure.get("value")
                    return None if value is None else str(value)
    return None


def _known_issue_count(payload: dict) -> int:
    for section in _sections(payload):
        if section.get("key") in {"known_issues", "known-issues"}:
            rows = section.get("rows")
            return len(rows) if isinstance(rows, list) else 0
    return 0


def _signed(payload: dict) -> bool:
    signature = payload.get("signature")
    return isinstance(signature, dict) and bool(signature.get("principal"))


def _load_json(raw: str | None) -> dict:
    if not raw:
        return {}
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return {}
    return payload if isinstance(payload, dict) else {}


async def refresh_portfolio_summary(session: AsyncSession, project: Project) -> None:
    """Rewrite one project's summary from the records ingest just stored."""
    result = await session.execute(
        select(Record, ReportRow)
        .join(ReportRow, ReportRow.record_id == Record.id)
        .where(Record.project_id == project.id, Record.kind == "report")
    )
    rows = list(result.all())
    summary = await session.scalar(
        select(PortfolioSummary).where(PortfolioSummary.project_id == project.id)
    )
    if summary is None:
        summary = PortfolioSummary(project_id=project.id)
        session.add(summary)
    summary.skill_version = project.profile
    summary.schema_version = project.schema_version
    if not rows:
        summary.has_sprint_records = False
        summary.last_run_id = None
        summary.goal_verdict = None
        summary.dora_headline = None
        summary.dora_mapping = None
        summary.open_known_issues = 0
        summary.unsigned_reports = 0
        return
    record, report = max(rows, key=lambda pair: pair[0].id)
    payload = _load_json(record.raw_text)
    summary.has_sprint_records = True
    summary.last_run_id = report.run_id
    summary.goal_verdict = _figure(payload, "goal", "goal_verdict")
    summary.dora_headline = _figure(payload, "dora", "deployment_frequency")
    summary.dora_mapping = _figure(payload, "dora", "mapping")
    summary.open_known_issues = _known_issue_count(payload)
    summary.unsigned_reports = sum(
        1 for item, _report in rows if not _signed(_load_json(item.raw_text))
    )


def _tile(project: Project, summary: PortfolioSummary | None) -> dict:
    base = {
        "slug": project.slug,
        "name": project.name,
        "schema_version": project.schema_version,
        "skill_version": project.profile,
        "last_synced_at": project.last_synced_at.isoformat() if project.last_synced_at else None,
    }
    if summary is None or not summary.has_sprint_records:
        return {**base, "tile": "no sprint records"}
    return {
        **base,
        "tile": "sprint",
        "last_run_id": summary.last_run_id,
        "goal_verdict": summary.goal_verdict,
        "dora_headline": summary.dora_headline,
        "dora_mapping": summary.dora_mapping,
        "open_known_issues": summary.open_known_issues,
        "unsigned_reports": summary.unsigned_reports,
        "skill_version": summary.skill_version or project.profile,
        "schema_version": summary.schema_version or project.schema_version,
    }


async def portfolio_tiles(session: AsyncSession, viewer: Viewer) -> list[dict]:
    """Tiles for the projects this viewer may read. Does not parse record JSON."""
    projects = await visible_projects(session, viewer)
    if not projects:
        return []
    ids = [project.id for project in projects]
    result = await session.execute(
        select(PortfolioSummary).where(PortfolioSummary.project_id.in_(ids))
    )
    summaries = {row.project_id: row for row in result.scalars().all()}
    return [_tile(project, summaries.get(project.id)) for project in projects]
