"""One stage of a record-enrichment pipeline.

Each stage tags the records it receives, then forwards them to the next stage
at NEXT_STAGE_URL. The same image runs as every stage; only the env differs.
"""

import os

import requests
from fastapi import FastAPI
from pydantic import BaseModel

STAGE_NAME = os.environ.get("STAGE_NAME", "stage")
NEXT_STAGE_URL = os.environ["NEXT_STAGE_URL"]

app = FastAPI(title="enricher")


class Batch(BaseModel):
    records: list[dict]


def tag(records: list[dict]) -> list[dict]:
    return [{**r, "stages": [*r.get("stages", []), STAGE_NAME]} for r in records]


def forward(records: list[dict]) -> dict:
    resp = requests.post(f"{NEXT_STAGE_URL}/v1/enrich", json={"records": records}, timeout=5)
    return resp.json()


@app.post("/v1/enrich")
def enrich(batch: Batch) -> dict:
    return forward(tag(batch.records))


@app.get("/v1/status")
def status() -> dict:
    return {"stage": STAGE_NAME}


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}
