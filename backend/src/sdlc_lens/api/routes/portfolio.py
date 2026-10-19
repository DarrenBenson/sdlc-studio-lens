"""Portfolio across the projects the viewer may read."""

from typing import Annotated

from fastapi import APIRouter, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.api.deps import get_db
from sdlc_lens.services.portfolio import portfolio_tiles

router = APIRouter(prefix="/portfolio", tags=["portfolio"])

DbDep = Annotated[AsyncSession, Depends(get_db)]


@router.get("")
async def portfolio(request: Request, db: DbDep) -> dict:
    tiles = await portfolio_tiles(db, request.state.viewer)
    return {"projects": tiles}
