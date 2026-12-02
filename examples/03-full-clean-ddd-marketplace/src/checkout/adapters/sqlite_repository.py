"""Adaptador de Persistência SQLite real (anti-overselling com UPDATE condicional atômico)."""

from __future__ import annotations

import json
import sqlite3

from src.checkout.domain.entities import CheckoutLine, CheckoutOrder, CheckoutStatus
from src.checkout.domain.value_objects import Money


class SQLiteCheckoutAdapter:
    """Implementa InventoryPort e CheckoutOrderRepository usando SQLite real."""

    def __init__(self, db_path: str = ":memory:") -> None:
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._init_schema()

    def _init_schema(self) -> None:
        with self._conn:
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS inventory (
                    sku TEXT PRIMARY KEY,
                    available_qty INTEGER NOT NULL CHECK (available_qty >= 0),
                    reserved_qty INTEGER NOT NULL DEFAULT 0 CHECK (reserved_qty >= 0)
                )
                """
            )
            self._conn.execute(
                """
                CREATE TABLE IF NOT EXISTS checkout_orders (
                    order_id TEXT PRIMARY KEY,
                    customer_id TEXT NOT NULL,
                    idempotency_key TEXT UNIQUE NOT NULL,
                    lines_json TEXT NOT NULL,
                    discount_cents INTEGER NOT NULL,
                    status TEXT NOT NULL,
                    payment_id TEXT
                )
                """
            )

    def seed_stock(self, sku: str, available_qty: int) -> None:
        with self._conn:
            self._conn.execute(
                "INSERT OR REPLACE INTO inventory (sku, available_qty, reserved_qty) VALUES (?, ?, 0)",
                (sku, available_qty),
            )

    def get_available_qty(self, sku: str) -> int:
        row = self._conn.execute("SELECT available_qty FROM inventory WHERE sku = ?", (sku,)).fetchone()
        return int(row[0]) if row else 0

    def reserve_atomic(self, sku: str, quantity: int) -> bool:
        """UPDATE condicional atômico: impede overselling mesmo sob concorrência."""
        if quantity <= 0:
            return False
        with self._conn:
            cur = self._conn.execute(
                """
                UPDATE inventory
                SET available_qty = available_qty - ?,
                    reserved_qty = reserved_qty + ?
                WHERE sku = ? AND available_qty >= ?
                """,
                (quantity, quantity, sku, quantity),
            )
            return cur.rowcount == 1

    def release_atomic(self, sku: str, quantity: int) -> None:
        with self._conn:
            self._conn.execute(
                """
                UPDATE inventory
                SET available_qty = available_qty + ?,
                    reserved_qty = reserved_qty - ?
                WHERE sku = ? AND reserved_qty >= ?
                """,
                (quantity, quantity, sku, quantity),
            )

    def find_by_idempotency_key(self, idempotency_key: str) -> CheckoutOrder | None:
        row = self._conn.execute(
            """
            SELECT order_id, customer_id, idempotency_key, lines_json, discount_cents, status, payment_id
            FROM checkout_orders WHERE idempotency_key = ?
            """,
            (idempotency_key,),
        ).fetchone()
        if not row:
            return None
        raw_lines = json.loads(row[3])
        lines = tuple(
            CheckoutLine(
                sku=item["sku"],
                seller_id=item["seller_id"],
                quantity=item["quantity"],
                unit_price=Money(item["unit_price_cents"]),
            )
            for item in raw_lines
        )
        return CheckoutOrder(
            order_id=row[0],
            customer_id=row[1],
            idempotency_key=row[2],
            _lines=lines,
            discount=Money(row[4]),
            status=CheckoutStatus(row[5]),
            payment_id=row[6],
        )

    def save(self, order: CheckoutOrder) -> None:
        lines_payload = json.dumps(
            [
                {
                    "sku": line.sku,
                    "seller_id": line.seller_id,
                    "quantity": line.quantity,
                    "unit_price_cents": line.unit_price.cents,
                }
                for line in order.lines
            ]
        )
        with self._conn:
            self._conn.execute(
                """
                INSERT OR REPLACE INTO checkout_orders
                (order_id, customer_id, idempotency_key, lines_json, discount_cents, status, payment_id)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    order.order_id,
                    order.customer_id,
                    order.idempotency_key,
                    lines_payload,
                    order.discount.cents,
                    order.status.value,
                    order.payment_id,
                ),
            )
