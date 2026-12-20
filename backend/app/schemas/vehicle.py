"""Vehicle schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class VehicleBase(BaseModel):
    number: str = Field(..., max_length=50)
    owner_name: Optional[str] = Field(None, max_length=200)
    tare_weight_kg: float = Field(0.0, ge=0)
    is_active: bool = True


class VehicleCreate(VehicleBase):
    pass


class VehicleUpdate(BaseModel):
    number: Optional[str] = Field(None, max_length=50)
    owner_name: Optional[str] = None
    tare_weight_kg: Optional[float] = Field(None, ge=0)
    is_active: Optional[bool] = None


class VehicleOut(VehicleBase):
    id: int
    tenant_id: int
    created_at: datetime

    class Config:
        from_attributes = True