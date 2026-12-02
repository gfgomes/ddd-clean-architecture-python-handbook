"""Caso de Uso de Checkout: idempotência, reserva atômica, cobrança via ACL e compensação."""

from __future__ import annotations

from dataclasses import dataclass

from src.checkout.domain.entities import CheckoutLine, CheckoutOrder, InsufficientStockError
from src.checkout.domain.ports import CheckoutOrderRepository, InventoryPort, PaymentGatewayPort
from src.checkout.domain.value_objects import Money

# Tabela simples de cupons suportados no exemplo (em produção viria de um CouponRepository)
COUPONS_BPS: dict[str, int] = {"BLACK20": 2000, "VIP10": 1000}


@dataclass(frozen=True)
class CheckoutItemInput:
    sku: str
    seller_id: str
    quantity: int
    unit_price_cents: int


@dataclass(frozen=True)
class PlaceCheckoutCommand:
    customer_id: str
    idempotency_key: str
    items: tuple[CheckoutItemInput, ...]
    coupon_code: str | None = None


@dataclass(frozen=True)
class PlaceCheckoutResult:
    order_id: str
    payment_id: str
    status: str
    subtotal_cents: int
    discount_cents: int
    total_cents: int


class CheckoutUseCase:
    def __init__(
        self,
        orders: CheckoutOrderRepository,
        inventory: InventoryPort,
        payment_gateway: PaymentGatewayPort,
    ) -> None:
        self._orders = orders
        self._inventory = inventory
        self._payment_gateway = payment_gateway

    def execute(self, cmd: PlaceCheckoutCommand) -> PlaceCheckoutResult:
        # 1. Idempotência forte: repetir a mesma chave devolve o pedido já confirmado sem cobrar 2x
        existing = self._orders.find_by_idempotency_key(cmd.idempotency_key)
        if existing is not None:
            return self._to_result(existing)

        discount_bps = COUPONS_BPS.get(cmd.coupon_code.upper(), 0) if cmd.coupon_code else 0
        reserved: list[tuple[str, int]] = []

        try:
            # 2. Reserva atômica de estoque item a item (anti-overselling)
            for item in cmd.items:
                if not self._inventory.reserve_atomic(item.sku, item.quantity):
                    raise InsufficientStockError(f"Estoque insuficiente para SKU {item.sku}.")
                reserved.append((item.sku, item.quantity))

            lines = [
                CheckoutLine(
                    sku=i.sku,
                    seller_id=i.seller_id,
                    quantity=i.quantity,
                    unit_price=Money(i.unit_price_cents),
                )
                for i in cmd.items
            ]
            order = CheckoutOrder.create(
                customer_id=cmd.customer_id,
                idempotency_key=cmd.idempotency_key,
                lines=lines,
                discount_bps=discount_bps,
            )

            # 3. Chama Bounded Context de Pagamentos através da Anti-Corruption Layer
            receipt = self._payment_gateway.charge_and_split(
                order_id=order.order_id,
                idempotency_key=cmd.idempotency_key,
                lines=order.lines,
                discount_cents=order.discount.cents,
            )
            order.confirm(receipt)
            self._orders.save(order)
            return self._to_result(order)
        except Exception:
            # 4. Compensação: devolve o estoque se pagamento ou validação falharem
            for sku, qty in reserved:
                self._inventory.release_atomic(sku, qty)
            raise

    @staticmethod
    def _to_result(order: CheckoutOrder) -> PlaceCheckoutResult:
        return PlaceCheckoutResult(
            order_id=order.order_id,
            payment_id=order.payment_id or "",
            status=order.status.value,
            subtotal_cents=order.subtotal.cents,
            discount_cents=order.discount.cents,
            total_cents=order.total.cents,
        )
