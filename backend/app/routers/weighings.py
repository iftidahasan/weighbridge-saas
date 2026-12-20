"""Weighing records router — the core transaction."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.weighing import Weighing
from app.schemas.weighing import WeighingCreate, WeighingUpdate, WeighingOut

router = APIRouter()


@router.post("/", response_model=WeighingOut, status_code=status.HTTP_201_CREATED)
async def create_weighing(payload: WeighingCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    data = payload.model_dump()
    data["tenant_id"] = current_user.tenant_id
    data["created_by_user_id"] = current_user.id
    weighing = Weighing(**data)
    db.add(weighing)
    await db.commit()
    await db.refresh(weighing)
    return weighing


@router.get("/", response_model=List[WeighingOut])
async def list_weighings(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = await db.execute(select(Weighing).where(Weighing.tenant_id == current_user.tenant_id))
    return result.scalars().all()


@router.get("/{weighing_id}", response_model=WeighingOut)
async def get_weighing(weighing_id: int, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    weighing = await db.get(Weighing, weighing_id)
    if not weighing or weighing.tenant_id != current_user.tenant_id:
        raise HTTPException(status_code=404, detail="Weighing not found")
    return weighing


@router.patch("/{weighing_id}", response_model=WeighingOut)
async def update_weighing(weighing_id: int, payload: WeighingUpdate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    weighing = await db.get(Weighing, weighing_id)
    if not weighing or weighing.tenant_id != current_user.tenant_id:
        raise HTTPException(status_code=404, detail="Weighing not found")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(weighing, k, v)
    await db.commit()
    await db.refresh(weighing)
    return weighing