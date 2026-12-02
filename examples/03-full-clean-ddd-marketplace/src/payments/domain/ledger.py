"""Ledger Imutável de Dupla Entrada (Partida Dobrada) — 100% Python stdlib."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
import uuid


class LedgerInvariantError(Exception):
    """Violação de regra contábil no Ledger de Dupla Entrada."""


class EntryDirection(str, Enum):
    DEBIT = "DEBIT"
    CREDIT = "CREDIT"


@dataclass(frozen=True)
class LedgerLine:
    account_id: str
    direction: EntryDirection
    amount_cents: int

    def __post_init__(self) -> None:
        if not self.account_id.strip():
            raise LedgerInvariantError("account_id obrigatório.")
        if not isinstance(self.amount_cents, int) or self.amount_cents <= 0:
            raise LedgerInvariantError("amount_cents deve ser inteiro estritamente positivo.")


@dataclass(frozen=True)
class JournalEntry:
    """Lançamento contábil imutável: exige SUM(DEBIT) == SUM(CREDIT) na criação."""

    entry_id: str
    idempotency_key: str
    event_type: str
    order_id: str
    lines: tuple[LedgerLine, ...]
    reverses_entry_id: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        if len(self.lines) < 2:
            raise LedgerInvariantError("Um JournalEntry exige no mínimo 2 linhas (partida dobrada).")
        total_debits = sum(l.amount_cents for l in self.lines if l.direction == EntryDirection.DEBIT)
        total_credits = sum(l.amount_cents for l in self.lines if l.direction == EntryDirection.CREDIT)
        if total_debits != total_credits:
            raise LedgerInvariantError(
                f"Lançamento desbalanceado: débitos={total_debits}¢ != créditos={total_credits}¢."
            )

    @classmethod
    def create(
        cls,
        idempotency_key: str,
        event_type: str,
        order_id: str,
        lines: list[LedgerLine],
        reverses_entry_id: str | None = None,
    ) -> JournalEntry:
        return cls(
            entry_id=f"jrn-{uuid.uuid4().hex[:10]}",
            idempotency_key=idempotency_key,
            event_type=event_type,
            order_id=order_id,
            lines=tuple(lines),
            reverses_entry_id=reverses_entry_id,
        )

    @property
    def total_amount_cents(self) -> int:
        return sum(l.amount_cents for l in self.lines if l.direction == EntryDirection.DEBIT)
