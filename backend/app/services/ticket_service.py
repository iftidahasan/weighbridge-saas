"""Ticket service — generates ticket number and computes dues."""

from app.models.ticket import Ticket
from app.models.weighing import Weighing
from app.models.item import Item


class TicketService:
    @staticmethod
    def generate_number(tenant_id: int, count: int) -> str:
        return f"TK-{tenant_id}-{count + 1:06d}"

    @staticmethod
    def compute_amount(weighing: Weighing, item: Item | None) -> float:
        if not item or not item.rate_per_unit_bdt:
            return 0.0
        return round(weighing.net_weight_kg * item.rate_per_unit_bdt, 2)

    @staticmethod
    def compute_due(amount_bdt: float, paid_bdt: float) -> float:
        return round(amount_bdt - paid_bdt, 2)