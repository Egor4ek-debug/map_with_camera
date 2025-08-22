from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db import get_session

router = APIRouter()


@router.get("/ping-db")
async def ping_db(session: AsyncSession = Depends(get_session)):
    await session.execute(select(1))
    return {"status": "ok"}
