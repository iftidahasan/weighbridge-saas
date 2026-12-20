"""Party schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class PartyBase(BaseModel):
    name: str = Field(..., max_length=200)
    name_bn: Optional[str] = Field(None, max_length=200)
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    nid: Optional[str] = Field(None, max_length=30)
    opening_due_bdt: float = Field(0.0, ge=0)
    is_active: bool = True


class PartyCreate(PartyBase):
    pass


class PartyUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    name_bn: Optional[str] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=500)
    nid: Optional[str] = Field(None, max_length=30)
    opening_due_bdt: Optional[float] = Field(None, ge=0)
    is_active: Optional[bool] = None


class PartyOut(PartyBase):
    id: int
    tenant_id: int
    created_at: datetime

    class Config:
        from_attributes = True