"""Use Case (Application Service): orquestra reserva de estoque, Aggregate Order e eventos."""

from __future__ import annotations

from dataclasses import dataclass

from domain.money import Money
from domain.order import Order, OrderDomainError, OrderItem
from domain.ports import EventPublisher, InventoryRepository, OrderRepository


class InsufficientStockError(OrderDomainError):
    """Estoque insuficiente para um ou mais SKUs do carrinho."""


@dataclass(frozen=True)
class PlaceOrderItemDTO:
    sku: str
    quantity: int
    unit_price_cents: int


@dataclass(frozen=True)
class PlaceOrderCommand:
    customer_id: str
    items: tuple[PlaceOrderItemDTO, ...]
    discount_bps: int = 0


@dataclass(frozen=True)
class PlaceOrderResult:
    order_id: str
    status: str
    subtotal_cents: int
    total_cents: int


class PlaceOrderUseCase:
    def __init__(
        self,
        orders: OrderRepository,
        inventory: InventoryRepository,
        publisher: EventPublisher,
    ) -> None:
        self._orders = orders
        self._inventory = inventory
        self._publisher = publisher

    def execute(self, cmd: PlaceOrderCommand) -> PlaceOrderResult:
        reserved: list[tuple[str, int]] = []
        try:
            for item in cmd.items:
                if not self._inventory.reserve(item.sku, item.quantity):
                    raise InsufficientStockError(f"Estoque insuficiente para SKU {item.sku}.")
                reserved.append((item.sku, item.quantity))

            domain_items = [
                OrderItem(sku=i.sku, quantity=i.quantity, unit_price=Money(i.unit_price_cents))
                for i in cmd.items
            ]
            order = Order.create(
                customer_id=cmd.customer_id,
                items=domain_items,
                discount_bps=cmd.discount_bps,
            )
            self._orders.save(order)
            self._publisher.publish(order.pull_events())

            return PlaceOrderResult(
                order_id=order.order_id,
                status=order.status.value,
                subtotal_cents=order.subtotal.cents,
                total_cents=order.total.cents,
            )
        except Exception:
            # Compensação determinística: se algum item falhar, devolve os já reservados
            for sku, qty in reserved:
                self._inventory.release(sku, qty)
            raise
