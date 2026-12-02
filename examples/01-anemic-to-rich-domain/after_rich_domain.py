"""DEPOIS (DDD): Domínio Rico com Value Objects imutáveis e Entidade com invariantes."""

from __future__ import annotations

from dataclasses import dataclass


class DomainError(Exception):
    """Erro base de violação de regra de negócio."""


class InsufficientStockError(DomainError):
    """Tentativa de reservar mais itens do que o saldo disponível."""


class CouponExhaustedError(DomainError):
    """Cupom atingiu o limite máximo global de usos."""


@dataclass(frozen=True)
class Money:
    """Value Object: dinheiro sempre em centavos inteiros (zero erro de float)."""

    cents: int
    currency: str = "BRL"

    def __post_init__(self) -> None:
        if not isinstance(self.cents, int) or isinstance(self.cents, bool):
            raise TypeError("Money.cents deve ser int (centavos).")
        if self.cents < 0:
            raise ValueError("Money não pode ser negativo.")
        if len(self.currency) != 3 or not self.currency.isupper():
            raise ValueError("Moeda deve ser código ISO de 3 letras maiúsculas (ex.: BRL).")

    def add(self, other: Money) -> Money:
        self._ensure_same_currency(other)
        return Money(self.cents + other.cents, self.currency)

    def subtract(self, other: Money) -> Money:
        self._ensure_same_currency(other)
        if other.cents > self.cents:
            raise ValueError("Subtração geraria saldo monetário negativo.")
        return Money(self.cents - other.cents, self.currency)

    def multiply(self, quantity: int) -> Money:
        if quantity < 0:
            raise ValueError("Quantidade não pode ser negativa.")
        return Money(self.cents * quantity, self.currency)

    def percentage_bps(self, bps: int) -> Money:
        """Calcula percentual em basis points (ex.: 2000 bps = 20%) com divisão inteira."""
        if not (0 <= bps <= 10_000):
            raise ValueError("Basis points devem estar entre 0 e 10000.")
        return Money((self.cents * bps) // 10_000, self.currency)

    def _ensure_same_currency(self, other: Money) -> None:
        if self.currency != other.currency:
            raise ValueError(f"Moedas incompatíveis: {self.currency} vs {other.currency}")


@dataclass
class Coupon:
    """Entidade de Cupom com cota global protegida por invariante."""

    code: str
    discount_bps: int  # 2000 = 20%
    max_uses: int
    used_count: int = 0

    def __post_init__(self) -> None:
        if not self.code.strip():
            raise ValueError("Código de cupom obrigatório.")
        if not (0 < self.discount_bps <= 10_000):
            raise ValueError("Desconto deve estar entre 1 e 10000 bps.")
        if self.max_uses <= 0:
            raise ValueError("max_uses deve ser positivo.")

    def redeem(self, subtotal: Money) -> Money:
        if self.used_count >= self.max_uses:
            raise CouponExhaustedError(f"Cupom {self.code} esgotado ({self.max_uses} usos).")
        self.used_count += 1
        return subtotal.percentage_bps(self.discount_bps)


@dataclass
class StockItem:
    """Entidade de Estoque: garante a invariante available_qty >= 0 (anti-overselling)."""

    sku: str
    available_qty: int
    reserved_qty: int = 0

    def __post_init__(self) -> None:
        if self.available_qty < 0 or self.reserved_qty < 0:
            raise ValueError("Quantidades de estoque nunca podem ser negativas.")

    def reserve(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantidade de reserva deve ser > 0.")
        if quantity > self.available_qty:
            raise InsufficientStockError(
                f"SKU {self.sku}: pedido {quantity}, disponível {self.available_qty}."
            )
        self.available_qty -= quantity
        self.reserved_qty += quantity

    def release(self, quantity: int) -> None:
        if quantity <= 0 or quantity > self.reserved_qty:
            raise ValueError("Quantidade inválida para liberação de reserva.")
        self.reserved_qty -= quantity
        self.available_qty += quantity


if __name__ == "__main__":
    stock = StockItem(sku="SKU-TENIS-42", available_qty=2)
    coupon = Coupon(code="BLACK20", discount_bps=2000, max_uses=100)
    unit_price = Money(cents=49900, currency="BRL")  # R$ 499,00

    stock.reserve(1)
    subtotal = unit_price.multiply(1)
    discount = coupon.redeem(subtotal)
    total = subtotal.subtract(discount)

    print("Resultado DOMÍNIO RICO (invariantes garantidas):")
    print(f"  subtotal={subtotal.cents}¢ | desconto={discount.cents}¢ | total={total.cents}¢")
    print(f"  estoque -> disponível={stock.available_qty}, reservado={stock.reserved_qty}")
