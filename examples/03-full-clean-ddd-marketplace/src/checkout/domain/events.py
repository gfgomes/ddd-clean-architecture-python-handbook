"""Domain Events do Bounded Context Checkout."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass(frozen=True)
class CheckoutConfirmed:
    order_id: str
    payment_id: str
    total_cents: int
    occurred_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
