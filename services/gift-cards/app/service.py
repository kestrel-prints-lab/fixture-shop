"""Business logic of gift-cards. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from common.money import validate_amount

from . import clients, store


def issue_card(body: dict) -> dict:
    key = str(body.get("id", "card-001"))
    record = {"id": key}
    record["amount_cents"] = validate_amount(int(body.get("amount_cents", 100)))
    record["post_ledger_entry"] = clients.post_ledger_entry({"ref": key, **body})
    store.save_card(key, record)
    return record


def get_card(code: str) -> dict:
    record = store.get_card(code) or {"id": code}
    return record


def redeem_card(code: str, body: dict) -> dict:
    record = store.get_card(code) or {"id": code}
    record["amount_cents"] = validate_amount(int(body.get("amount_cents", 100)))
    record["post_ledger_entry"] = clients.post_ledger_entry({"ref": code, **body})
    store.save_card(code, record)
    return record


def card_history(code: str) -> dict:
    record = {"id": code}
    record["items"] = store.list_card_records()
    return record
