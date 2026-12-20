"""Weighing records (gross / tare / net) — core transaction."""

from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, func, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Weighing(Base):
    __tablename__ = "weighings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(Integer, ForeignKey("tenants.id"), nullable=False, index=True)

    party_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("parties.id"), nullable=True, index=True)
    item_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("items.id"), nullable=True, index=True)
    vehicle_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("vehicles.id"), nullable=True, index=True)

    gross_weight_kg: Mapped[float] = mapped_column(Numeric(12, 3), nullable=False)
    tare_weight_kg: Mapped[float] = mapped_column(Numeric(12, 3), default=0.0)
    net_weight_kg: Mapped[float] = mapped_column(Numeric(12, 3), nullable=False)

    weight_in_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    weight_out_at: Mapped[DateTime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    is_out: Mapped[bool] = mapped_column(Boolean, default=False)  # True if second (out) weighing done

    indicator_serial: Mapped[str | None] = mapped_column(String(100), nullable=True)  # device serial
    synced_at: Mapped[DateTime | None] = mapped_column(DateTime(timezone=True), nullable=True)  # offline sync flag
    created_by_user_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"), nullable=True)

    tenant: Mapped["Tenant"] = relationship(back_populates="weighings")
    party: Mapped["Party"] = relationship(back_populates="weighings")
    item: Mapped["Item"] = relationship(back_populates="weighings")
    vehicle: Mapped["Vehicle"] = relationship(back_populates="weighings")
    ticket: Mapped["Ticket"] = relationship(back_populates="weighing", uselist=False, cascade="all, delete-orphan")