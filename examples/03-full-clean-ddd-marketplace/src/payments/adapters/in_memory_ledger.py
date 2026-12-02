"""Repositório append-only em memória do Ledger (nunca faz UPDATE nem DELETE)."""

from __future__ import annotations

from src.payments.domain.ledger import JournalEntry


class InMemoryLedgerRepository:
    def __init__(self) -> None:
        self._entries: list[JournalEntry] = []
        self._by_key: dict[str, JournalEntry] = {}

    def find_by_idempotency_key(self, idempotency_key: str) -> JournalEntry | None:
        return self._by_key.get(idempotency_key)

    def append(self, entry: JournalEntry) -> None:
        if entry.idempotency_key in self._by_key:
            raise ValueError(f"Chave de idempotência duplicada: {entry.idempotency_key}")
        self._entries.append(entry)
        self._by_key[entry.idempotency_key] = entry

    def list_by_order(self, order_id: str) -> list[JournalEntry]:
        return [e for e in self._entries if e.order_id == order_id]

    def list_all(self) -> list[JournalEntry]:
        return list(self._entries)
