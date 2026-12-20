"""Stock ledger (in / out by item and party)."""

from sqlalchemy import String, Integer, Boolean, DateTime, ForeignKey, func, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Stock(Base):
    __tablename__ = "stock"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    tenant_id: Mapped[int] = mapped_column(Integer, ForeignKey("tenants.id"), nullable=False, index=True)

    item_id: Mapped[int] = mapped_column(Integer, ForeignKey("items.id"), nullable=False, index=True)
    party_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("parties.id"), nullable=True, index=True)
    ticket_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("tickets.id"), nullable=True, index=True)

    quantity_kg: Mapped[float] = mapped_column(Numeric(12, 3), nullable=False)  # positive = in, negative = out
    transaction_type: Mapped[str] = mapped_column(String(20), nullable=False)  # "in" / "out"
    transaction_date: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    tenant: Mapped["Tenant"] = relationship(back_populates="stock")
    item: Mapped["Item"] = relationship()
    party: Mapped["Party"] = relationship()