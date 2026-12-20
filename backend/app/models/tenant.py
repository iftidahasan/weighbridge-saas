"""Tenant (multi-tenant SaaS account = one weighbridge business)."""

from sqlalchemy import String, Integer, Boolean, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Tenant(Base):
    __tablename__ = "tenants"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    subdomain: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    address: Mapped[str | None] = mapped_column(String(500), nullable=True)

    tier: Mapped[str] = mapped_column(String(20), default="starter")  # starter/growth/enterprise
    monthly_price_bdt: Mapped[int] = mapped_column(Integer, default=999)

    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    users: Mapped[list["User"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")
    parties: Mapped[list["Party"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")
    items: Mapped[list["Item"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")
    vehicles: Mapped[list["Vehicle"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")
    weighings: Mapped[list["Weighing"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")
    tickets: Mapped[list["Ticket"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")
    stock: Mapped[list["Stock"]] = relationship(back_populates="tenant", cascade="all, delete-orphan")