"""Business logic of pricing. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from common.money import validate_amount

from . import clients, store


def create_quote(body: dict) -> dict:
    key = str(body.get("id", "quote-001"))
    record = {"id": key}
    record["amount_cents"] = validate_amount(int(body.get("amount_cents", 100)))
    record["evaluate_promotions"] = clients.evaluate_promotions({"ref": key, **body})
    record["lookup_tax"] = clients.lookup_tax(str(body.get("region", "region-001")))
    store.save_quote(key, record)
    return record


def get_quote(quote_id: str) -> dict:
    record = store.get_quote(quote_id) or {"id": quote_id}
    return record


def list_price_books() -> dict:
    key = "all"
    record = {"id": key}
    record["items"] = store.list_quote_records()
    return record
