"""Outbound HTTP calls made by checkout. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

import os

import httpx

CART_URL = os.environ["CART_URL"]
FRAUD_URL = os.environ["FRAUD_URL"]
PAYMENTS_URL = os.environ["PAYMENTS_URL"]
LEDGER_URL = os.environ["LEDGER_URL"]
FULFILMENT_URL = os.environ["FULFILMENT_URL"]
ORDERS_URL = os.environ["ORDERS_URL"]
SEND_RECEIPT_BASE = "http://notifications.notify.svc.cluster.local:8080"

_http = httpx.Client(timeout=5.0)


def load_cart(cart_id: str) -> dict:
    resp = _http.get(f"{CART_URL}/cart/{cart_id}")
    return resp.json()


def score_fraud(payload: dict) -> dict:
    resp = _http.post(f"{FRAUD_URL}/v1/score", json=payload)
    return resp.json()


def charge_payment(payload: dict) -> dict:
    resp = _http.post(f"{PAYMENTS_URL}/v1/payments", json=payload)
    return resp.json()


def post_ledger_entry(payload: dict) -> dict:
    resp = _http.post(f"{LEDGER_URL}/v1/entries", json=payload)
    return resp.json()


def submit_print_job(payload: dict) -> dict:
    resp = _http.post(f"{FULFILMENT_URL}/v1/jobs", json=payload)
    return resp.json()


def send_receipt(payload: dict) -> dict:
    resp = _http.post(f"{SEND_RECEIPT_BASE}/v1/messages", json=payload)
    return resp.json()


def fetch_order(order_id: str) -> dict:
    resp = _http.get(f"{ORDERS_URL}/api/orders/{order_id}")
    return resp.json()


def notify_callback(url: str, payload: dict) -> dict:
    resp = _http.post(url, json=payload)
    return resp.json()
