"""Refund rules shared by services that sell things.

The service supplies an ``issue`` callback that talks to its payment
provider; this module only applies the business rules and calls it back.
"""

from typing import Callable

from .money import validate_amount

RefundIssuer = Callable[[str, int], dict]


def remaining_refundable(order: dict) -> int:
    return order["total_cents"] - order.get("refunded_cents", 0)


def process_refund(order: dict, amount_cents: int, issue: RefundIssuer) -> dict:
    amount = validate_amount(amount_cents)
    if amount > remaining_refundable(order):
        raise ValueError("refund exceeds remaining order total")
    result = issue(order["id"], amount)
    return {"order_id": order["id"], "refunded_cents": amount, "provider_ref": result.get("id")}
