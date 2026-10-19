"""Aggregate statistics API routes."""

from typing import Annotated

from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.api.deps import get_db
from sdlc_lens.api.schemas.stats import AggregateStats
from sdlc_lens.services.access import visible_ids
from sdlc_lens.services.stats import get_aggregate_stats

router = APIRouter(prefix="/stats", tags=["stats"])

DbDep = Annotated[AsyncSession, Depends(get_db)]


@router.get("", response_model=AggregateStats)
async def aggregate_stats(request: Request, db: DbDep) -> AggregateStats:
    """Get aggregate statistics across the projects this viewer may read."""
    stats = await get_aggregate_stats(db, await visible_ids(db, request.state.viewer))
    return AggregateStats(**stats)
