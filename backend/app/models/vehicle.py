"""Vehicles (trucks / pickups / vans) with tare weight."""

from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, func, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(Integer, ForeignKey("tenants.id"), nullable=False, index=True)

    number: Mapped[str] = mapped_column(String(50), nullable=False, index=True)  # e.g. Dhaka-Metro-A-11-1234
    owner_name: Mapped[str | None] = mapped_column(String(200), nullable=True)
    tare_weight_kg: Mapped[float] = mapped_column(Numeric(10, 2), default=0.0)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    tenant: Mapped["Tenant"] = relationship(back_populates="vehicles")
    weighings: Mapped[list["Weighing"]] = relationship(back_populates="vehicle")