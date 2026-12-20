"""Party CRUD router."""

from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.party import Party
from app.schemas.party import PartyCreate, PartyUpdate, PartyOut

router = APIRouter()


@router.post("/", response_model=PartyOut, status_code=status.HTTP_201_CREATED)
async def create_party(payload: PartyCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    party = Party(**payload.model_dump(), tenant_id=current_user.tenant_id)
    db.add(party)
    await db.commit()
    await db.refresh(party)
    return party


@router.get("/", response_model=List[PartyOut])
async def list_parties(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = await db.execute(select(Party).where(Party.tenant_id == current_user.tenant_id))
    return result.scalars().all()


@router.get("/{party_id}", response_model=PartyOut)
async def get_party(party_id: int, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    party = await db.get(Party, party_id)
    if not party or party.tenant_id != current_user.tenant_id:
        raise HTTPException(status_code=404, detail="Party not found")
    return party


@router.patch("/{party_id}", response_model=PartyOut)
async def update_party(party_id: int, payload: PartyUpdate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    party = await db.get(Party, party_id)
    if not party or party.tenant_id != current_user.tenant_id:
        raise HTTPException(status_code=404, detail="Party not found")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(party, k, v)
    await db.commit()
    await db.refresh(party)
    return party