"""Tenant schemas."""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class TenantBase(BaseModel):
    name: str = Field(..., max_length=200)
    subdomain: str = Field(..., max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    tier: str = Field("starter", max_length=20)
    monthly_price_bdt: int = Field(999, ge=0)


class TenantCreate(TenantBase):
    pass


class TenantOut(TenantBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True