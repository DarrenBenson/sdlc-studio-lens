"""Sprint report pages read from ingested records."""

from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.api.deps import get_db
from sdlc_lens.db.models.record import Record
from sdlc_lens.services.project import ProjectNotFoundError, get_project_by_slug
from sdlc_lens.services.report_view import latest_per_run, render_stored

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
