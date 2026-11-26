"""checkout: Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from fastapi import FastAPI

from . import store
from .routes import router

app = FastAPI(title="checkout")
app.include_router(router, prefix="/checkout")
store.init_db()


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok"}
