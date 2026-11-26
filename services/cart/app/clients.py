"""Outbound HTTP calls made by cart. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

import os

import httpx

CATALOG_URL = os.environ["CATALOG_URL"]
PRICING_URL = os.environ["PRICING_URL"]

_http = httpx.Client(timeout=5.0)


def fetch_product(sku: str) -> dict:
    resp = _http.get(f"{CATALOG_URL}/catalog/products/{sku}")
    return resp.json()


def quote_price(payload: dict) -> dict:
    resp = _http.post(f"{PRICING_URL}/v1/quotes", json=payload)
    return resp.json()
