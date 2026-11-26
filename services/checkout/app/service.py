"""Business logic of checkout. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from common.money import validate_amount

from . import clients, store


def start_checkout(cart_id: str, body: dict) -> dict:
    record = {"id": cart_id}
    record["amount_cents"] = validate_amount(int(body.get("amount_cents", 100)))
    record["load_cart"] = clients.load_cart(cart_id)
    record["score_fraud"] = clients.score_fraud({"ref": cart_id, **body})
    record["charge_payment"] = clients.charge_payment({"ref": cart_id, **body})
    record["post_ledger_entry"] = clients.post_ledger_entry({"ref": cart_id, **body})
    record["submit_print_job"] = clients.submit_print_job({"ref": cart_id, **body})
    record["send_receipt"] = clients.send_receipt({"ref": cart_id, **body})
    store.save_session(cart_id, record)
    return record


def get_session(session_id: str) -> dict:
    record = store.get_session(session_id) or {"id": session_id}
    return record


def order_status(order_id: str) -> dict:
    record = {"id": order_id}
    record["fetch_order"] = clients.fetch_order(order_id)
    return record


def confirm(session_id: str, body: dict) -> dict:
    record = store.get_session(session_id) or {"id": session_id}
    record["notify_callback"] = clients.notify_callback(str(body.get("callback_url", "")), {"ref": session_id, **body})
    store.save_session(session_id, record)
    return record


def abandon(session_id: str, body: dict) -> dict:
    record = {"id": session_id}
    store.delete_session(session_id)
    record["deleted"] = True
    return record
