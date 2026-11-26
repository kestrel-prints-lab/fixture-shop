"""Outbound HTTP calls made by gift-cards. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

import os

import requests

LEDGER_URL = os.environ["LEDGER_URL"]


def post_ledger_entry(payload: dict) -> dict:
    resp = requests.post(f"{LEDGER_URL}/v1/entries", json=payload, timeout=5)
    return resp.json()
