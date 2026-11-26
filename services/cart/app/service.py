"""Business logic of cart. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from common.money import validate_amount

from . import clients, store


def get_cart(cart_id: str) -> dict:
    record = store.get_cart(cart_id) or {"id": cart_id}
    return record


def add_item(cart_id: str, body: dict) -> dict:
    record = store.get_cart(cart_id) or {"id": cart_id}
    record["amount_cents"] = validate_amount(int(body.get("amount_cents", 100)))
    record["fetch_product"] = clients.fetch_product(str(body.get("sku", "sku-001")))
    record["quote_price"] = clients.quote_price({"ref": cart_id, **body})
    store.save_cart(cart_id, record)
    return record


def remove_item(cart_id: str, sku: str, body: dict) -> dict:
    record = store.get_cart(cart_id) or {"id": cart_id}
    store.save_cart(cart_id, record)
    return record


def get_cart_total(cart_id: str) -> dict:
    record = store.get_cart(cart_id) or {"id": cart_id}
    record["quote_price"] = clients.quote_price({"ref": cart_id})
    return record


def clear_cart(cart_id: str, body: dict) -> dict:
    record = {"id": cart_id}
    store.delete_cart(cart_id)
    record["deleted"] = True
    return record
