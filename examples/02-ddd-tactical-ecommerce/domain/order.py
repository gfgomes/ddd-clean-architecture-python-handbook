"""Aggregate Root Order protegendo todas as invariantes de pedido."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import uuid

from domain.events import DomainEvent, OrderPaymentConfirmed, OrderPlaced
from domain.money import Money


class OrderDomainError(Exception):
    """Violação de regra de negócio no Aggregate Order."""


class OrderStatus(str, Enum):
    RESERVED = "RESERVED"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"


@dataclass(frozen=True)
class OrderItem:
    """Entidade interna / VO do Aggregate Order — nunca editada fora da Root."""

    sku: str
    quantity: int
    unit_price: Money

    def __post_init__(self) -> None:
        if not self.sku.strip():
            raise OrderDomainError("SKU obrigatório.")
        if self.quantity <= 0:
            raise OrderDomainError("Quantidade do item deve ser maior que zero.")

    @property
    def line_total(self) -> Money:
        return self.unit_price.multiply(self.quantity)


@dataclass
class Order:
    """Aggregate Root: única porta de entrada para mutações de um pedido."""

    order_id: str
    customer_id: str
    _items: list[OrderItem] = field(default_factory=list)
    _discount: Money = field(default_factory=lambda: Money(0))
    status: OrderStatus = OrderStatus.RESERVED
    _processed_payment_events: set[str] = field(default_factory=set)
    _events: list[DomainEvent] = field(default_factory=list)

    @classmethod
    def create(cls, customer_id: str, items: list[OrderItem], discount_bps: int = 0) -> Order:
        if not customer_id.strip():
            raise OrderDomainError("customer_id obrigatório.")
        if not items:
            raise OrderDomainError("Um pedido precisa conter ao menos 1 item.")

        order = cls(order_id=f"ord-{uuid.uuid4().hex[:8]}", customer_id=customer_id, _items=list(items))
        if discount_bps > 0:
            order._discount = order.subtotal.percentage_bps(discount_bps)

        order._events.append(
            OrderPlaced(order_id=order.order_id, customer_id=customer_id, total_cents=order.total.cents)
        )
        return order

    @property
    def items(self) -> tuple[OrderItem, ...]:
        """Expõe tupla imutável para impedir mutação externa sem passar pela Root."""
        return tuple(self._items)

    @property
    def subtotal(self) -> Money:
        acc = Money(0)
        for item in self._items:
            acc = acc.add(item.line_total)
        return acc

    @property
    def total(self) -> Money:
        return self.subtotal.subtract(self._discount)

    def confirm_payment(self, payment_event_id: str) -> None:
        """Transição idempotente RESERVED -> CONFIRMED."""
        if payment_event_id in self._processed_payment_events:
            return  # Idempotência: reenvio de webhook não gera erro nem evento duplicado
        if self.status != OrderStatus.RESERVED:
            raise OrderDomainError(f"Não é possível confirmar pedido no estado {self.status.value}.")

        self.status = OrderStatus.CONFIRMED
        self._processed_payment_events.add(payment_event_id)
        self._events.append(
            OrderPaymentConfirmed(
                order_id=self.order_id,
                payment_event_id=payment_event_id,
                total_cents=self.total.cents,
            )
        )

    def pull_events(self) -> list[DomainEvent]:
        events = list(self._events)
        self._events.clear()
        return events
