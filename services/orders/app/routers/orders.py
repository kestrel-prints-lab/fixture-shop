from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from common.money import validate_amount
from common.refunds import process_refund

from .. import clients, db

router = APIRouter(prefix="/orders")


class OrderIn(BaseModel):
    partner_id: str
    total_cents: int


class RefundIn(BaseModel):
    amount_cents: int


def _load(order_id: str) -> dict:
    order = db.get_order(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="order not found")
    return order


@router.get("")
def list_orders() -> list[dict]:
    return db.list_orders()


@router.post("", status_code=201)
def create_order(body: OrderIn) -> dict:
    order = db.insert_order(body.partner_id, validate_amount(body.total_cents))
    clients.create_invoice(order)
    return order


@router.get("/{order_id}")
def get_order(order_id: str) -> dict:
    order = _load(order_id)
    return {**order, "charge_status": clients.fetch_charge_status(order["charge_id"])}


@router.post("/{order_id}/refund")
def refund_order(order_id: str, body: RefundIn) -> dict:
    order = _load(order_id)
    result = process_refund(order, body.amount_cents, issue=clients.issue_refund)
    db.record_refund(order_id, result["refunded_cents"])
    return result


@router.post("/{order_id}/notify", status_code=202)
def notify_partner(order_id: str) -> dict:
    order = _load(order_id)
    url = db.partner_webhook(order["partner_id"])
    if url:
        clients.post_webhook(url, {"event": "order.updated", "order_id": order_id})
    return {"notified": bool(url)}
