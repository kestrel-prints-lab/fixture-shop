"""In-memory SQLite storage for orders and partner settings."""

import sqlite3
import uuid

_conn = sqlite3.connect(":memory:", check_same_thread=False)
_conn.row_factory = sqlite3.Row


def init_db() -> None:
    _conn.execute(
        "CREATE TABLE IF NOT EXISTS orders ("
        " id TEXT PRIMARY KEY, partner_id TEXT, total_cents INTEGER, refunded_cents INTEGER DEFAULT 0,"
        " charge_id TEXT)"
    )
    _conn.execute("CREATE TABLE IF NOT EXISTS partners (id TEXT PRIMARY KEY, webhook_url TEXT)")
    _conn.execute(
        "INSERT OR IGNORE INTO partners VALUES ('p-001', 'https://hooks.partner-one.example/orders')"
    )
    _conn.commit()


def list_orders() -> list[dict]:
    return [dict(r) for r in _conn.execute("SELECT * FROM orders ORDER BY id")]


def insert_order(partner_id: str, total_cents: int) -> dict:
    order_id = uuid.uuid4().hex[:12]
    _conn.execute(
        "INSERT INTO orders (id, partner_id, total_cents, charge_id) VALUES (?, ?, ?, ?)",
        (order_id, partner_id, total_cents, f"ch_{order_id}"),
    )
    _conn.commit()
    return get_order(order_id)


def get_order(order_id: str) -> dict | None:
    row = _conn.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    return dict(row) if row else None


def record_refund(order_id: str, amount_cents: int) -> None:
    _conn.execute(
        "UPDATE orders SET refunded_cents = refunded_cents + ? WHERE id = ?", (amount_cents, order_id)
    )
    _conn.commit()


def partner_webhook(partner_id: str) -> str | None:
    row = _conn.execute("SELECT webhook_url FROM partners WHERE id = ?", (partner_id,)).fetchone()
    return row["webhook_url"] if row else None
