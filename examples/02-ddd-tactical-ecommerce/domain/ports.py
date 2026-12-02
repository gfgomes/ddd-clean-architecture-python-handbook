"""Ports (contratos via typing.Protocol) — DIP puro sem herança artificial."""

from __future__ import annotations

from typing import Protocol

from domain.events import DomainEvent
from domain.order import Order


class OrderRepository(Protocol):
    def save(self, order: Order) -> None: ...
    def get_by_id(self, order_id: str) -> Order | None: ...


class InventoryRepository(Protocol):
    def reserve(self, sku: str, quantity: int) -> bool: ...
    def release(self, sku: str, quantity: int) -> None: ...


class EventPublisher(Protocol):
    def publish(self, events: list[DomainEvent]) -> None: ...
