"""Outbound HTTP calls made by subscriptions. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

import os

import httpx

PRICING_URL = os.environ["PRICING_URL"]
NOTIFY_URL = os.environ["NOTIFY_URL"]

_http = httpx.Client(timeout=5.0)


def quote_price(payload: dict) -> dict:
    resp = _http.post(f"{PRICING_URL}/v1/quotes", json=payload)
    return resp.json()


def notify_renewal(payload: dict) -> dict:
    resp = _http.post(f"{NOTIFY_URL}/v1/messages", json=payload)
    return resp.json()
