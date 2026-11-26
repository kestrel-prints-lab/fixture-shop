"""HTTP routes of subscriptions. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from fastapi import APIRouter

from . import service

router = APIRouter()


@router.get("/{user_id}")
def get_subscriptions(user_id: str) -> dict:
    result = service.get_subscriptions(user_id)
    return result


@router.post("/{user_id}")
def create_subscription(user_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.create_subscription(user_id, body)
    return result


@router.post("/{user_id}/renew")
def renew(user_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.renew(user_id, body)
    return result


@router.post("/{user_id}/cancel")
def cancel(user_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.cancel(user_id, body)
    return result
