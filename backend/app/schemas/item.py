"""Item schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ItemBase(BaseModel):
    name: str = Field(..., max_length=200)
    name_bn: Optional[str] = Field(None, max_length=200)
    unit: str = Field("kg", max_length=50)
    rate_per_unit_bdt: float = Field(0.0, ge=0)
    is_active: bool = True


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    name_bn: Optional[str] = None
    unit: Optional[str] = Field(None, max_length=50)
    rate_per_unit_bdt: Optional[float] = Field(None, ge=0)
    is_active: Optional[bool] = None


class ItemOut(ItemBase):
    id: int
    tenant_id: int
    created_at: datetime

    class Config:
        from_attributes = True