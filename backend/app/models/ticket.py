"""Weighing tickets (printed receipts)."""

from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, func, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(Integer, ForeignKey("tenants.id"), nullable=False, index=True)

    weighing_id: Mapped[int] = mapped_column(Integer, ForeignKey("weighings.id"), nullable=False, unique=True)
    party_id: Mapped[int] = mapped_column(Integer, ForeignKey("parties.id"), nullable=False, index=True)
    vehicle_id: Mapped[int] = mapped_column(Integer, ForeignKey("vehicles.id"), nullable=False, index=True)
    item_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("items.id"), nullable=True, index=True)

    ticket_number: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    gross_weight_kg: Mapped[float] = mapped_column(Numeric(12, 3), nullable=False)
    tare_weight_kg: Mapped[float] = mapped_column(Numeric(12, 3), default=0.0)
    net_weight_kg: Mapped[float] = mapped_column(Numeric(12, 3), nullable=False)

    amount_bdt: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)  # net * rate
    paid_bdt: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    due_bdt: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)

    printed_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    is_printed: Mapped[bool] = mapped_column(Boolean, default=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    tenant: Mapped["Tenant"] = relationship(back_populates="tickets")
    party: Mapped["Party"] = relationship(back_populates="tickets")
    vehicle: Mapped["Vehicle"] = relationship()
    item: Mapped["Item"] = relationship()
    weighing: Mapped["Weighing"] = relationship(back_populates="ticket")