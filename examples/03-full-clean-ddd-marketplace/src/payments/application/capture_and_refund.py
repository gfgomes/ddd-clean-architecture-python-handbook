"""Casos de Uso de Pagamentos: Captura com Split Idempotente e Reembolso com Teto Estrito."""

from __future__ import annotations

from dataclasses import dataclass

from src.payments.domain.ledger import EntryDirection, JournalEntry, LedgerInvariantError, LedgerLine
from src.payments.domain.ports import LedgerRepository
from src.payments.domain.split_calculator import SplitCalculator


class RefundExceedsCapturedError(LedgerInvariantError):
    """Tentativa de estornar mais do que o valor efetivamente capturado no pedido."""


@dataclass(frozen=True)
class SellerShareInput:
    seller_id: str
    gross_cents: int


@dataclass(frozen=True)
class CapturePaymentCommand:
    order_id: str
    idempotency_key: str
    seller_shares: tuple[SellerShareInput, ...]


@dataclass(frozen=True)
class CapturePaymentResult:
    entry_id: str
    order_id: str
    gross_total_cents: int


@dataclass(frozen=True)
class RefundOrderCommand:
    order_id: str
    idempotency_key: str
    seller_id: str
    amount_cents: int


@dataclass(frozen=True)
class RefundOrderResult:
    entry_id: str
    order_id: str
    refunded_cents: int
    total_refunded_for_order_cents: int


class CapturePaymentUseCase:
    def __init__(self, ledger: LedgerRepository, calculator: SplitCalculator) -> None:
        self._ledger = ledger
        self._calculator = calculator

    def execute(self, cmd: CapturePaymentCommand) -> CapturePaymentResult:
        existing = self._ledger.find_by_idempotency_key(cmd.idempotency_key)
        if existing is not None:
            return CapturePaymentResult(
                entry_id=existing.entry_id,
                order_id=existing.order_id,
                gross_total_cents=existing.total_amount_cents,
            )

        split = self._calculator.calculate(tuple((s.seller_id, s.gross_cents) for s in cmd.seller_shares))

        lines: list[LedgerLine] = [
            LedgerLine("PAYMENT_CLEARING", EntryDirection.DEBIT, split.gross_total_cents)
        ]
        for alloc in split.allocations:
            if alloc.seller_net_cents > 0:
                lines.append(
                    LedgerLine(
                        f"SELLER:{alloc.seller_id}:ESCROW_RECEIVABLE",
                        EntryDirection.CREDIT,
                        alloc.seller_net_cents,
                    )
                )
        if split.platform_fee_total_cents > 0:
            lines.append(
                LedgerLine("PLATFORM:COMMISSION_REVENUE", EntryDirection.CREDIT, split.platform_fee_total_cents)
            )
        if split.gateway_fee_total_cents > 0:
            lines.append(
                LedgerLine("GATEWAY:FEE_PAYABLE", EntryDirection.CREDIT, split.gateway_fee_total_cents)
            )

        entry = JournalEntry.create(
            idempotency_key=cmd.idempotency_key,
            event_type="ORDER_CAPTURED",
            order_id=cmd.order_id,
            lines=lines,
        )
        self._ledger.append(entry)
        return CapturePaymentResult(
            entry_id=entry.entry_id,
            order_id=entry.order_id,
            gross_total_cents=entry.total_amount_cents,
        )


class RefundOrderUseCase:
    def __init__(self, ledger: LedgerRepository) -> None:
        self._ledger = ledger

    def execute(self, cmd: RefundOrderCommand) -> RefundOrderResult:
        if cmd.amount_cents <= 0:
            raise LedgerInvariantError("Valor de reembolso deve ser positivo.")

        existing = self._ledger.find_by_idempotency_key(cmd.idempotency_key)
        entries = self._ledger.list_by_order(cmd.order_id)
        captured = sum(e.total_amount_cents for e in entries if e.event_type == "ORDER_CAPTURED")
        already_refunded = sum(e.total_amount_cents for e in entries if e.event_type == "ORDER_REFUNDED")

        if existing is not None:
            return RefundOrderResult(
                entry_id=existing.entry_id,
                order_id=existing.order_id,
                refunded_cents=existing.total_amount_cents,
                total_refunded_for_order_cents=already_refunded,
            )

        if captured == 0:
            raise LedgerInvariantError(f"Pedido {cmd.order_id} não possui pagamento capturado.")
        if already_refunded + cmd.amount_cents > captured:
            raise RefundExceedsCapturedError(
                f"Reembolso excede o valor capturado: já estornado={already_refunded}¢, "
                f"solicitado={cmd.amount_cents}¢, capturado={captured}¢."
            )

        capture_entry = next(e for e in entries if e.event_type == "ORDER_CAPTURED")
        reversal = JournalEntry.create(
            idempotency_key=cmd.idempotency_key,
            event_type="ORDER_REFUNDED",
            order_id=cmd.order_id,
            reverses_entry_id=capture_entry.entry_id,
            lines=[
                LedgerLine(f"SELLER:{cmd.seller_id}:ESCROW_RECEIVABLE", EntryDirection.DEBIT, cmd.amount_cents),
                LedgerLine("PAYMENT_CLEARING", EntryDirection.CREDIT, cmd.amount_cents),
            ],
        )
        self._ledger.append(reversal)
        return RefundOrderResult(
            entry_id=reversal.entry_id,
            order_id=cmd.order_id,
            refunded_cents=cmd.amount_cents,
            total_refunded_for_order_cents=already_refunded + cmd.amount_cents,
        )
