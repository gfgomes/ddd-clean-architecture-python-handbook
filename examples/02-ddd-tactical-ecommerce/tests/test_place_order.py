"""Testes do Nível 02 — DDD Tático (Aggregate Order, Use Case, Compensação e Eventos)."""

from __future__ import annotations

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from application.place_order import InsufficientStockError, PlaceOrderCommand, PlaceOrderItemDTO, PlaceOrderUseCase
from domain.events import OrderPaymentConfirmed, OrderPlaced
from domain.order import OrderStatus
from infrastructure.in_memory_repos import (
    InMemoryEventPublisher,
    InMemoryInventoryRepository,
    InMemoryOrderRepository,
)


class TestPlaceOrderTacticalDDD(unittest.TestCase):
    def setUp(self) -> None:
        self.orders = InMemoryOrderRepository()
        self.inventory = InMemoryInventoryRepository({"SKU-TENIS-42": 2, "SKU-MEIA-G": 5})
        self.publisher = InMemoryEventPublisher()
        self.use_case = PlaceOrderUseCase(self.orders, self.inventory, self.publisher)

    def test_places_order_reserves_stock_and_emits_domain_event(self) -> None:
        result = self.use_case.execute(
            PlaceOrderCommand(
                customer_id="cust-001",
                items=(
                    PlaceOrderItemDTO(sku="SKU-TENIS-42", quantity=1, unit_price_cents=49900),
                    PlaceOrderItemDTO(sku="SKU-MEIA-G", quantity=2, unit_price_cents=2500),
                ),
                discount_bps=1000,  # 10%
            )
        )

        self.assertEqual(result.status, "RESERVED")
        self.assertEqual(result.subtotal_cents, 54900)
        self.assertEqual(result.total_cents, 49410)
        self.assertEqual(self.inventory.available("SKU-TENIS-42"), 1)
        self.assertEqual(self.inventory.available("SKU-MEIA-G"), 3)
        self.assertEqual(len(self.publisher.published), 1)
        self.assertIsInstance(self.publisher.published[0], OrderPlaced)

    def test_rolls_back_first_item_if_second_item_has_no_stock(self) -> None:
        with self.assertRaises(InsufficientStockError):
            self.use_case.execute(
                PlaceOrderCommand(
                    customer_id="cust-002",
                    items=(
                        PlaceOrderItemDTO(sku="SKU-TENIS-42", quantity=2, unit_price_cents=49900),
                        PlaceOrderItemDTO(sku="SKU-MEIA-G", quantity=99, unit_price_cents=2500),
                    ),
                )
            )
        # Compensação garantiu que SKU-TENIS-42 voltou intacto para 2!
        self.assertEqual(self.inventory.available("SKU-TENIS-42"), 2)
        self.assertEqual(len(self.publisher.published), 0)

    def test_payment_confirmation_is_idempotent(self) -> None:
        res = self.use_case.execute(
            PlaceOrderCommand(
                customer_id="cust-003",
                items=(PlaceOrderItemDTO(sku="SKU-MEIA-G", quantity=1, unit_price_cents=2500),),
            )
        )
        order = self.orders.get_by_id(res.order_id)
        assert order is not None

        order.confirm_payment("evt-pix-999")
        order.confirm_payment("evt-pix-999")  # Reenvio duplicado de webhook

        events = order.pull_events()
        self.assertEqual(order.status, OrderStatus.CONFIRMED)
        self.assertEqual(len(events), 1)
        self.assertIsInstance(events[0], OrderPaymentConfirmed)


if __name__ == "__main__":
    unittest.main()
