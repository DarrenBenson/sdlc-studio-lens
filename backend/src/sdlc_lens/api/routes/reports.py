"""Sprint report pages read from ingested records."""

import json
from typing import Annotated

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.api.deps import get_db
from sdlc_lens.config import price_table, set_price_table
from sdlc_lens.db.models.record import Record
from sdlc_lens.services.project import ProjectNotFoundError, get_project_by_slug
from sdlc_lens.services.report_view import (
    cost_trend,
    dora_portfolio,
    latest_per_run,
    price_tokens,
    pricing_snapshot,
    render_stored,
)

DbDep = Annotated[AsyncSession, Depends(get_db)]

router = APIRouter(tags=["reports"])


def _missing(message: str) -> JSONResponse:
    return JSONResponse(
        status_code=404,
        content={"error": {"code": "NOT_FOUND", "message": message}},
    )


async def _project(slug: str, db: AsyncSession):
    try:
        return await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return _missing(exc.message)


@router.get("/projects/{slug}/reports", response_model=None)
async def list_reports(slug: str, db: DbDep) -> dict | JSONResponse:
    """The sprint timeline: latest report per run, earlier reports as history."""
    project = await _project(slug, db)
    if isinstance(project, JSONResponse):
        return project
    result = await db.execute(
        select(Record).where(Record.project_id == project.id, Record.kind == "report")
    )
    rendered = []
    for record in result.scalars().all():
        if record.capped or not record.raw_text:
            continue
        page = render_stored(record.raw_text)
        page["file_path"] = record.file_path
        rendered.append(page)
    current, history = latest_per_run(rendered)
    return {"reports": current, "history": history}


@router.get("/projects/{slug}/reports/{report_id}", response_model=None)
async def get_report(slug: str, report_id: str, db: DbDep) -> dict | JSONResponse:
    """One report page. Schema 1 and 2 render their sections; anything else is generic."""
    project = await _project(slug, db)
    if isinstance(project, JSONResponse):
        return project
    result = await db.execute(
        select(Record).where(
            Record.project_id == project.id,
            Record.kind == "report",
            Record.file_path.like(f"%{report_id}%"),
        )
    )
    matches = [row for row in result.scalars().all() if not row.capped and row.raw_text]
    if not matches:
        return _missing(f"No report {report_id}")
    page = render_stored(matches[0].raw_text)
    if page.get("report_id") not in {None, report_id} and report_id not in (matches[0].file_path):
        return _missing(f"No report {report_id}")
    page["file_path"] = matches[0].file_path
    return page


async def _payloads(db: AsyncSession, project_id: int) -> list[dict]:
    result = await db.execute(
        select(Record).where(Record.project_id == project_id, Record.kind == "report")
    )
    payloads: list[dict] = []
    for record in result.scalars().all():
        if record.capped or not record.raw_text:
            continue
        try:
            payload = json.loads(record.raw_text)
        except json.JSONDecodeError:
            continue
        if isinstance(payload, dict):
            payloads.append(payload)
    return payloads


def _with_money(payloads: list[dict]) -> list[dict]:
    """Attach money to each trend row from that report's snapshot, else the table."""
    by_id = {payload.get("report_id"): payload for payload in payloads}
    table = price_table()
    sprints = []
    for view in cost_trend(payloads):
        payload = by_id.get(view["report_id"]) or {}
        snap = pricing_snapshot(payload)
        if snap is not None:
            money = price_tokens(
                view["tokens_by_model"], snap["models"], snap.get("as_of"), "snapshot"
            )
        else:
            money = price_tokens(
                view["tokens_by_model"], table["models"], table.get("as_of"), "price_table"
            )
        sprints.append({**view, "money": money})
    return sprints


class PriceTableBody(BaseModel):
    as_of: str = ""
    models: dict[str, float] = {}


@router.get("/price-table")
async def get_price_table() -> dict:
    """The admin price table. Money shown from it is always an estimate."""
    table = price_table()
    return {**table, "label": "estimate"}


@router.put("/price-table")
async def put_price_table(body: PriceTableBody) -> dict:
    """Replace the admin price table. The date is what the cost view shows beside the estimate."""
    table = set_price_table(body.as_of, body.models)
    return {**table, "label": "estimate"}


@router.get("/projects/{slug}/cost", response_model=None)
async def project_cost(slug: str, db: DbDep) -> dict | JSONResponse:
    """Forecast against actual, copied from each signed report, plus labelled money."""
    project = await _project(slug, db)
    if isinstance(project, JSONResponse):
        return project
    return {"sprints": _with_money(await _payloads(db, project.id))}


@router.get("/projects/{slug}/dora", response_model=None)
async def project_dora(slug: str, db: DbDep) -> dict | JSONResponse:
    """One project's DORA figures, each with its band and mapping."""
    project = await _project(slug, db)
    if isinstance(project, JSONResponse):
        return project
    return dora_portfolio([{"slug": slug, "payloads": await _payloads(db, project.id)}])


@router.get("/dora", response_model=None)
async def compare_dora(request: Request, slugs: str, db: DbDep) -> dict | JSONResponse:
    """Several projects the viewer may read. Differing mappings are not on one scale."""
    from sdlc_lens.services.access import viewer_can_see

    projects = []
    for slug in [part.strip() for part in slugs.split(",") if part.strip()]:
        project = await _project(slug, db)
        if isinstance(project, JSONResponse):
            return project
        if not await viewer_can_see(request.state.viewer, project):
            return JSONResponse(
                status_code=404,
                content={"error": {"code": "NOT_FOUND", "message": f"Project not found: {slug}"}},
            )
        projects.append({"slug": slug, "payloads": await _payloads(db, project.id)})
    return dora_portfolio(projects)
