"""Ticket schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TicketBase(BaseModel):
    weighing_id: int
    party_id: int
    vehicle_id: int
    item_id: Optional[int] = None
    ticket_number: str = Field(..., max_length=50)
    gross_weight_kg: float
    tare_weight_kg: float = 0.0
    net_weight_kg: float
    amount_bdt: float = Field(0.0, ge=0)
    paid_bdt: float = Field(0.0, ge=0)
    due_bdt: float = Field(0.0, ge=0)
    notes: Optional[str] = None


class TicketCreate(TicketBase):
    pass


class TicketOut(TicketBase):
    id: int
    tenant_id: int
    printed_at: datetime
    is_printed: bool

    class Config:
        from_attributes = True