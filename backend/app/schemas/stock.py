"""Stock schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class StockBase(BaseModel):
    item_id: int
    party_id: Optional[int] = None
    ticket_id: Optional[int] = None
    quantity_kg: float
    transaction_type: str = Field(..., max_length=20)  # "in" / "out"


class StockOut(StockBase):
    id: int
    tenant_id: int
    transaction_date: datetime

    class Config:
        from_attributes = True