"""Billing service — tier limits, price, suspension check."""

from app.schemas.billing import TIERS


class BillingService:
    @staticmethod
    def get_limits(tier: str):
        return TIERS.get(tier, TIERS["starter"])

    @staticmethod
    def is_within_limit(current: int, tier: str) -> bool:
        limits = TIERS.get(tier, TIERS["starter"])
        return current <= limits.max_weighings_per_month

    @staticmethod
    def price_for(tier: str) -> int:
        return TIERS.get(tier, TIERS["starter"]).monthly_price_bdt