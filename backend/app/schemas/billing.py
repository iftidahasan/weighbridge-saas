"""Billing / tier schemas."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class BillingTier(BaseModel):
    tier: str  # starter / growth / enterprise
    monthly_price_bdt: int
    max_weighings_per_month: int
    max_users: int
    max_locations: int
    sms_alerts: bool
    excel_export: bool
    api_access: bool
    priority_support: bool


TIERS: dict[str, BillingTier] = {
    "starter": BillingTier(
        tier="starter",
        monthly_price_bdt=999,
        max_weighings_per_month=500,
        max_users=1,
        max_locations=1,
        sms_alerts=True,
        excel_export=False,
        api_access=False,
        priority_support=False,
    ),
    "growth": BillingTier(
        tier="growth",
        monthly_price_bdt=1999,
        max_weighings_per_month=2500,
        max_users=3,
        max_locations=2,
        sms_alerts=True,
        excel_export=True,
        api_access=False,
        priority_support=False,
    ),
    "enterprise": BillingTier(
        tier="enterprise",
        monthly_price_bdt=3999,
        max_weighings_per_month=10000,
        max_users=50,
        max_locations=100,
        sms_alerts=True,
        excel_export=True,
        api_access=True,
        priority_support=True,
    ),
}


class BillingCreate(BaseModel):
    tenant_id: int
    tier: str
    monthly_price_bdt: int