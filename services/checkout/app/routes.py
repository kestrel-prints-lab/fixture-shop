"""HTTP routes of checkout. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from fastapi import APIRouter

from . import service

router = APIRouter()


@router.post("/{cart_id}")
def start_checkout(cart_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.start_checkout(cart_id, body)
    return result


@router.get("/sessions/{session_id}")
def get_session(session_id: str) -> dict:
    result = service.get_session(session_id)
    return result


@router.get("/orders/{order_id}/status")
def order_status(order_id: str) -> dict:
    result = service.order_status(order_id)
    return result


@router.post("/sessions/{session_id}/confirm")
def confirm(session_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.confirm(session_id, body)
    return result


@router.post("/sessions/{session_id}/abandon")
def abandon(session_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.abandon(session_id, body)
    return result
