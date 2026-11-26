"""HTTP routes of cart. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from fastapi import APIRouter

from . import service

router = APIRouter()


@router.get("/{cart_id}")
def get_cart(cart_id: str) -> dict:
    result = service.get_cart(cart_id)
    return result


@router.post("/{cart_id}/items")
def add_item(cart_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.add_item(cart_id, body)
    return result


@router.post("/{cart_id}/items/{sku}/remove")
def remove_item(cart_id: str, sku: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.remove_item(cart_id, sku, body)
    return result


@router.get("/{cart_id}/total")
def get_cart_total(cart_id: str) -> dict:
    result = service.get_cart_total(cart_id)
    return result


@router.post("/{cart_id}/clear")
def clear_cart(cart_id: str, body: dict | None = None) -> dict:
    body = body or {}
    result = service.clear_cart(cart_id, body)
    return result
