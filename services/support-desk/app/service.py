"""Business logic of support-desk. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from common.money import validate_amount

from . import store


def list_tickets() -> dict:
    key = "all"
    record = {"id": key}
    record["items"] = store.list_ticket_records()
    return record


def create_ticket(body: dict) -> dict:
    key = str(body.get("id", "ticket-001"))
    record = {"id": key}
    store.save_ticket(key, record)
    return record


def get_ticket(ticket_id: str) -> dict:
    record = store.get_ticket(ticket_id) or {"id": ticket_id}
    return record
