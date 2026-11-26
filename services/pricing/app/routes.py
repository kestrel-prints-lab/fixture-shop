"""HTTP routes of pricing. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from flask import Blueprint, jsonify, request

from . import clients, service

bp = Blueprint("pricing", __name__)


@bp.post("/quotes")
def create_quote():
    body = request.get_json(silent=True) or {}
    result = service.create_quote(body)
    return jsonify(result)


@bp.get("/quotes/<quote_id>")
def get_quote(quote_id: str):
    result = service.get_quote(quote_id)
    return jsonify(result)


@bp.get("/price-books")
def list_price_books():
    result = service.list_price_books()
    return jsonify(result)


@bp.post("/quotes/preview")
def preview_quote():
    body = request.get_json(silent=True) or {}
    return jsonify({"lookup_tax": clients.lookup_tax(str(body.get("region", "region-001")))})
