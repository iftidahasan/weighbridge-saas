"""Weighing schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class WeighingBase(BaseModel):
    party_id: Optional[int] = None
    item_id: Optional[int] = None
    vehicle_id: Optional[int] = None
    gross_weight_kg: float = Field(..., ge=0)
    tare_weight_kg: float = Field(0.0, ge=0)
    net_weight_kg: float = Field(..., ge=0)
    is_out: bool = False
    indicator_serial: Optional[str] = Field(None, max_length=100)
    notes: Optional[str] = None


class WeighingCreate(WeighingBase):
    pass


class WeighingUpdate(BaseModel):
    party_id: Optional[int] = None
    item_id: Optional[int] = None
    vehicle_id: Optional[int] = None
    gross_weight_kg: Optional[float] = Field(None, ge=0)
    tare_weight_kg: Optional[float] = Field(None, ge=0)
    net_weight_kg: Optional[float] = Field(None, ge=0)
    is_out: Optional[bool] = None


class WeighingOut(WeighingBase):
    id: int
    tenant_id: int
    weight_in_at: datetime
    weight_out_at: Optional[datetime] = None
    synced_at: Optional[datetime] = None

    class Config:
        from_attributes = True