"""Testes E2E do Marketplace: SQLite atômico -> ACL -> Split -> Ledger Partida Dobrada -> Reembolso."""

from __future__ import annotations

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from src.checkout.application.checkout_use_case import CheckoutItemInput, PlaceCheckoutCommand
from src.checkout.domain.entities import InsufficientStockError
from src.composition_root import build_marketplace_app
from src.payments.application.capture_and_refund import RefundExceedsCapturedError, RefundOrderCommand
from src.payments.domain.ledger import EntryDirection


class TestMarketplaceCleanArchitectureE2E(unittest.TestCase):
    def setUp(self) -> None:
        self.app = build_marketplace_app(db_path=":memory:")
        self.app.checkout_db.seed_stock("SKU-TENIS-42", 2)
        self.app.checkout_db.seed_stock("SKU-MEIA-G", 5)

    def test_full_checkout_split_ledger_balance_and_idempotency(self) -> None:
        cmd = PlaceCheckoutCommand(
            customer_id="cust-100",
            idempotency_key="idem-bf-001",
            coupon_code="BLACK20",  # 20% desconto
            items=(
                CheckoutItemInput("SKU-TENIS-42", "seller-nike", 1, 49901),  # centavo ímpar proposital!
                CheckoutItemInput("SKU-MEIA-G", "seller-basic", 2, 2500),
            ),
        )

        first = self.app.checkout_use_case.execute(cmd)
        duplicate = self.app.checkout_use_case.execute(cmd)

        # Idempotência forte: mesma resposta, sem cobrar nem baixar estoque duas vezes
        self.assertEqual(first, duplicate)
        self.assertEqual(first.status, "CONFIRMED")
        self.assertEqual(self.app.checkout_db.get_available_qty("SKU-TENIS-42"), 1)
        self.assertEqual(self.app.checkout_db.get_available_qty("SKU-MEIA-G"), 3)

        # Conservação universal do Ledger de Dupla Entrada: SUM(DEBIT) === SUM(CREDIT)
        entries = self.app.ledger_repo.list_all()
        self.assertEqual(len(entries), 1)
        total_debits = sum(
            line.amount_cents for e in entries for line in e.lines if line.direction == EntryDirection.DEBIT
        )
        total_credits = sum(
            line.amount_cents for e in entries for line in e.lines if line.direction == EntryDirection.CREDIT
        )
        self.assertEqual(total_debits, total_credits)
        self.assertEqual(total_debits, first.total_cents)

    def test_sqlite_atomic_update_prevents_overselling_and_compensates(self) -> None:
        with self.assertRaises(InsufficientStockError):
            self.app.checkout_use_case.execute(
                PlaceCheckoutCommand(
                    customer_id="cust-101",
                    idempotency_key="idem-bf-002",
                    items=(
                        CheckoutItemInput("SKU-TENIS-42", "seller-nike", 2, 49900),
                        CheckoutItemInput("SKU-MEIA-G", "seller-basic", 99, 2500),
                    ),
                )
            )
        # SKU-TENIS-42 devolvido intacto; zero lançamentos gravados no Ledger
        self.assertEqual(self.app.checkout_db.get_available_qty("SKU-TENIS-42"), 2)
        self.assertEqual(len(self.app.ledger_repo.list_all()), 0)

    def test_partial_refund_and_strict_cap_prevent_over_refund(self) -> None:
        checkout = self.app.checkout_use_case.execute(
            PlaceCheckoutCommand(
                customer_id="cust-102",
                idempotency_key="idem-bf-003",
                items=(CheckoutItemInput("SKU-TENIS-42", "seller-nike", 1, 40000),),
            )
        )

        # Reembolso parcial de R$ 150,00 (15000¢)
        r1 = self.app.refund_use_case.execute(
            RefundOrderCommand(
                order_id=checkout.order_id,
                idempotency_key="ref-001",
                seller_id="seller-nike",
                amount_cents=15000,
            )
        )
        self.assertEqual(r1.total_refunded_for_order_cents, 15000)

        # Tentativa de estorno adicional de R$ 300,00 (total 450 > 400 capturado) -> BLOQUEADA!
        with self.assertRaises(RefundExceedsCapturedError):
            self.app.refund_use_case.execute(
                RefundOrderCommand(
                    order_id=checkout.order_id,
                    idempotency_key="ref-002",
                    seller_id="seller-nike",
                    amount_cents=30000,
                )
            )

        # Ledger continua perfeitamente balanceado e imutável (apenas 2 lançamentos: capture + refund 1)
        entries = self.app.ledger_repo.list_by_order(checkout.order_id)
        self.assertEqual(len(entries), 2)
        for entry in entries:
            debits = sum(l.amount_cents for l in entry.lines if l.direction == EntryDirection.DEBIT)
            credits = sum(l.amount_cents for l in entry.lines if l.direction == EntryDirection.CREDIT)
            self.assertEqual(debits, credits)


if __name__ == "__main__":
    unittest.main()
