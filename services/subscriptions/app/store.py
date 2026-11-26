"""In-memory SQLite storage for subscription records. Generated from testenv/topology/topology.yaml by testenv/topology/generate.js. Do not edit by hand."""

import json
import sqlite3

_conn = sqlite3.connect(":memory:", check_same_thread=False)


def init_db() -> None:
    _conn.execute("CREATE TABLE IF NOT EXISTS t_subscription (id TEXT PRIMARY KEY, body TEXT)")


def get_subscription(key: str) -> dict | None:
    row = _conn.execute("SELECT body FROM t_subscription WHERE id = ?", (key,)).fetchone()
    return json.loads(row[0]) if row else None


def save_subscription(key: str, record: dict) -> None:
    _conn.execute("INSERT OR REPLACE INTO t_subscription VALUES (?, ?)", (key, json.dumps(record)))


def list_subscription_records() -> list[dict]:
    return [json.loads(r[0]) for r in _conn.execute("SELECT body FROM t_subscription ORDER BY id")]


def delete_subscription(key: str) -> None:
    _conn.execute("DELETE FROM t_subscription WHERE id = ?", (key,))
