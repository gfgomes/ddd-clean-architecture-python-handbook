"""Ports (typing.Protocol) do Bounded Context Payments."""

from __future__ import annotations

from typing import Protocol

from src.payments.domain.ledger import JournalEntry


class LedgerRepository(Protocol):
    def find_by_idempotency_key(self, idempotency_key: str) -> JournalEntry | None: ...
    def append(self, entry: JournalEntry) -> None: ...
    def list_by_order(self, order_id: str) -> list[JournalEntry]: ...
    def list_all(self) -> list[JournalEntry]: ...
