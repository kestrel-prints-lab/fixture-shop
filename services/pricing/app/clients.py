"""Outbound HTTP calls made by pricing. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

import os

import requests

PROMOTIONS_URL = os.environ["PROMOTIONS_URL"]
LOOKUP_TAX_BASE = "http://tax.finance.svc.cluster.local:8080"


def evaluate_promotions(payload: dict) -> dict:
    resp = requests.post(f"{PROMOTIONS_URL}/promotions/evaluate", json=payload, timeout=5)
    return resp.json()


def lookup_tax(region: str) -> dict:
    resp = requests.get(f"{LOOKUP_TAX_BASE}/v1/rates/{region}", timeout=5)
    return resp.json()
