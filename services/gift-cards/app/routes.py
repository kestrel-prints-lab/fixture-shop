"""HTTP routes of gift-cards. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from flask import Blueprint, jsonify, request

from . import service

bp = Blueprint("gift_cards", __name__)


@bp.post("/cards")
def issue_card():
    body = request.get_json(silent=True) or {}
    result = service.issue_card(body)
    return jsonify(result)


@bp.get("/cards/<code>")
def get_card(code: str):
    result = service.get_card(code)
    return jsonify(result)


@bp.post("/cards/<code>/redeem")
def redeem_card(code: str):
    body = request.get_json(silent=True) or {}
    result = service.redeem_card(code, body)
    return jsonify(result)


@bp.get("/cards/<code>/history")
def card_history(code: str):
    result = service.card_history(code)
    return jsonify(result)
