"""Outbound HTTP calls made by orders.

Each function is one case for the Phase A linker (see testenv/expected/phase-a.yaml):
  issue_refund         target from an env var        -> CALLS payments
  fetch_charge_status  env var, path payments lacks  -> unmatched_outbound
  create_invoice       literal internal URL          -> CALLS billing
  post_webhook         URL read from the database    -> unresolved_outbound
"""

import os

import httpx

PAYMENTS_URL = os.environ["PAYMENTS_URL"]
BILLING_INVOICES_URL = "http://billing.billing.svc.cluster.local/v1/invoices"

_http = httpx.Client(timeout=5.0)


def issue_refund(order_id: str, amount_cents: int) -> dict:
    resp = _http.post(f"{PAYMENTS_URL}/v1/refunds", json={"order_id": order_id, "amount_cents": amount_cents})
    resp.raise_for_status()
    return resp.json()


def fetch_charge_status(charge_id: str) -> str:
    resp = _http.get(f"{PAYMENTS_URL}/v1/charges/{charge_id}")
    return resp.json().get("status", "unknown") if resp.is_success else "unknown"


def create_invoice(order: dict) -> None:
    _http.post(BILLING_INVOICES_URL, json={"order_id": order["id"], "amount_cents": order["total_cents"]})


def post_webhook(url: str, payload: dict) -> None:
    _http.post(url, json=payload)
