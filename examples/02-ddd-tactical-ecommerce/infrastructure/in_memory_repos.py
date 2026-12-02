"""Adaptadores Fake em memória implementando os Protocols do domínio."""

from __future__ import annotations

from domain.events import DomainEvent
from domain.order import Order


class InMemoryOrderRepository:
    def __init__(self) -> None:
        self._storage: dict[str, Order] = {}

    def save(self, order: Order) -> None:
        self._storage[order.order_id] = order

    def get_by_id(self, order_id: str) -> Order | None:
        return self._storage.get(order_id)


class InMemoryInventoryRepository:
    def __init__(self, initial_stock: dict[str, int]) -> None:
        self._available = dict(initial_stock)

    def reserve(self, sku: str, quantity: int) -> bool:
        if quantity <= 0 or self._available.get(sku, 0) < quantity:
            return False
        self._available[sku] -= quantity
        return True

    def release(self, sku: str, quantity: int) -> None:
        self._available[sku] = self._available.get(sku, 0) + quantity

    def available(self, sku: str) -> int:
        return self._available.get(sku, 0)


class InMemoryEventPublisher:
    def __init__(self) -> None:
        self.published: list[DomainEvent] = []

    def publish(self, events: list[DomainEvent]) -> None:
        self.published.extend(events)
