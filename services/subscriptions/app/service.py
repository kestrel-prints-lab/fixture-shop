"""Business logic of subscriptions. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from common.money import validate_amount

from . import clients, store


def get_subscriptions(user_id: str) -> dict:
    record = {"id": user_id}
    record["items"] = store.list_subscription_records()
    return record


def create_subscription(user_id: str, body: dict) -> dict:
    record = {"id": user_id}
    record["quote_price"] = clients.quote_price({"ref": user_id, **body})
    store.save_subscription(user_id, record)
    return record


def renew(user_id: str, body: dict) -> dict:
    record = store.get_subscription(user_id) or {"id": user_id}
    record["quote_price"] = clients.quote_price({"ref": user_id, **body})
    record["notify_renewal"] = clients.notify_renewal({"ref": user_id, **body})
    store.save_subscription(user_id, record)
    return record


def cancel(user_id: str, body: dict) -> dict:
    record = {"id": user_id}
    store.delete_subscription(user_id)
    record["deleted"] = True
    return record
