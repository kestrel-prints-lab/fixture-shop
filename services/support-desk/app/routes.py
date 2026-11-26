"""HTTP routes of support-desk. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from flask import Blueprint, jsonify, request

from . import service

bp = Blueprint("support_desk", __name__)


@bp.get("/tickets")
def list_tickets():
    result = service.list_tickets()
    return jsonify(result)


@bp.post("/tickets")
def create_ticket():
    body = request.get_json(silent=True) or {}
    result = service.create_ticket(body)
    return jsonify(result)


@bp.get("/tickets/<ticket_id>")
def get_ticket(ticket_id: str):
    result = service.get_ticket(ticket_id)
    return jsonify(result)
