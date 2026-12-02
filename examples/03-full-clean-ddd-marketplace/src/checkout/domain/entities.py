"""Entidades e Aggregate Root do Bounded Context Checkout."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import uuid

from src.checkout.domain.events import CheckoutConfirmed
from src.checkout.domain.value_objects import Money


class CheckoutDomainError(Exception):
    """Erro de regra de negócio do contexto Checkout."""


class InsufficientStockError(CheckoutDomainError):
    """Saldo insuficiente para reservar SKU no estoque."""


class CheckoutStatus(str, Enum):
    RESERVED = "RESERVED"
    CONFIRMED = "CONFIRMED"
    FAILED = "FAILED"


@dataclass(frozen=True)
class CheckoutLine:
    sku: str
    seller_id: str
    quantity: int
    unit_price: Money

    def __post_init__(self) -> None:
        if not self.sku.strip() or not self.seller_id.strip():
            raise CheckoutDomainError("sku e seller_id são obrigatórios.")
        if self.quantity <= 0:
            raise CheckoutDomainError("quantity deve ser > 0.")

    @property
    def line_total(self) -> Money:
        return self.unit_price.multiply(self.quantity)


@dataclass(frozen=True)
class PaymentReceipt:
    """VO na Linguagem Ubíqua do Checkout (desacoplado do modelo interno de Payments!)."""

    payment_id: str
    charged_cents: int


@dataclass
class CheckoutOrder:
    order_id: str
    customer_id: str
    idempotency_key: str
    _lines: tuple[CheckoutLine, ...]
    discount: Money = field(default_factory=lambda: Money(0))
    status: CheckoutStatus = CheckoutStatus.RESERVED
    payment_id: str | None = None
    _events: list[CheckoutConfirmed] = field(default_factory=list)

    @classmethod
    def create(
        cls,
        customer_id: str,
        idempotency_key: str,
        lines: list[CheckoutLine],
        discount_bps: int = 0,
    ) -> CheckoutOrder:
        if not customer_id.strip() or not idempotency_key.strip():
            raise CheckoutDomainError("customer_id e idempotency_key são obrigatórios.")
        if not lines:
            raise CheckoutDomainError("Checkout exige ao menos 1 item.")
        order = cls(
            order_id=f"ord-{uuid.uuid4().hex[:10]}",
            customer_id=customer_id,
            idempotency_key=idempotency_key,
            _lines=tuple(lines),
        )
        if discount_bps > 0:
            order.discount = order.subtotal.percentage_bps(discount_bps)
        return order

    @property
    def lines(self) -> tuple[CheckoutLine, ...]:
        return self._lines

    @property
    def subtotal(self) -> Money:
        acc = Money(0)
        for line in self._lines:
            acc = acc.add(line.line_total)
        return acc

    @property
    def total(self) -> Money:
        return self.subtotal.subtract(self.discount)

    def confirm(self, receipt: PaymentReceipt) -> None:
        if self.status != CheckoutStatus.RESERVED:
            raise CheckoutDomainError(f"Não é possível confirmar pedido em estado {self.status.value}.")
        if receipt.charged_cents != self.total.cents:
            raise CheckoutDomainError(
                f"Valor cobrado ({receipt.charged_cents}¢) difere do total do pedido ({self.total.cents}¢)."
            )
        self.status = CheckoutStatus.CONFIRMED
        self.payment_id = receipt.payment_id
        self._events.append(
            CheckoutConfirmed(
                order_id=self.order_id,
                payment_id=receipt.payment_id,
                total_cents=self.total.cents,
            )
        )

    def pull_events(self) -> list[CheckoutConfirmed]:
        ev = list(self._events)
        self._events.clear()
        return ev
