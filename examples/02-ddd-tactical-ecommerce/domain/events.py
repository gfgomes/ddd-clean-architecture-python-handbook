"""Domain Events imutáveis (sempre nomeados no passado)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass(frozen=True)
class DomainEvent:
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc), kw_only=True)


@dataclass(frozen=True)
class OrderPlaced(DomainEvent):
    order_id: str
    customer_id: str
    total_cents: int


@dataclass(frozen=True)
class OrderPaymentConfirmed(DomainEvent):
    order_id: str
    payment_event_id: str
    total_cents: int
