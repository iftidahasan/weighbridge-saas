"""Stock ledger router."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.stock import Stock
from app.schemas.stock import StockOut

router = APIRouter()


@router.get("/", response_model=List[StockOut])
async def list_stock(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = await db.execute(select(Stock).where(Stock.tenant_id == current_user.tenant_id))
    return result.scalars().all()