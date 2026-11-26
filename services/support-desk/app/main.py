"""support-desk: Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

from flask import Flask, jsonify

from . import store
from .routes import bp

app = Flask("support-desk")
app.register_blueprint(bp, url_prefix="/support")
store.init_db()


@app.get("/healthz")
def healthz():
    return jsonify(status="ok")
