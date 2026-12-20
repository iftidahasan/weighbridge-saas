"""Billing / SaaS tier router."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.core.config import get_settings
from app.core.security import get_current_user
from app.models.user import User
from app.models.tenant import Tenant
from app.schemas.billing import BillingTier, TIERS

router = APIRouter()
settings = get_settings()


@router.get("/tiers", response_model=dict[str, BillingTier])
async def list_tiers():
    return TIERS


@router.get("/me/tier")
async def my_tier(current_user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    tenant = await db.get(Tenant, current_user.tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return {"tier": tenant.tier, "monthly_price_bdt": tenant.monthly_price_bdt}