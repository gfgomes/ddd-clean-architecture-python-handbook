"""Ports (typing.Protocol) do Bounded Context Checkout."""

from __future__ import annotations

from typing import Protocol

from src.checkout.domain.entities import CheckoutLine, CheckoutOrder, PaymentReceipt


class CheckoutOrderRepository(Protocol):
    def find_by_idempotency_key(self, idempotency_key: str) -> CheckoutOrder | None: ...
    def save(self, order: CheckoutOrder) -> None: ...


class InventoryPort(Protocol):
    def reserve_atomic(self, sku: str, quantity: int) -> bool: ...
    def release_atomic(self, sku: str, quantity: int) -> None: ...


class PaymentGatewayPort(Protocol):
    """Contrato na linguagem do Checkout — implementado pela Anti-Corruption Layer!"""

    def charge_and_split(
        self,
        order_id: str,
        idempotency_key: str,
        lines: tuple[CheckoutLine, ...],
        discount_cents: int,
    ) -> PaymentReceipt: ...
