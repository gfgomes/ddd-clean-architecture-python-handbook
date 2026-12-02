"""Value Objects do Bounded Context Checkout (100% Python stdlib)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    cents: int
    currency: str = "BRL"

    def __post_init__(self) -> None:
        if not isinstance(self.cents, int) or isinstance(self.cents, bool):
            raise TypeError("Money.cents deve ser inteiro.")
        if self.cents < 0:
            raise ValueError("Money.cents não pode ser negativo.")
        if len(self.currency) != 3 or not self.currency.isupper():
            raise ValueError("Moeda inválida (ex.: BRL).")

    def add(self, other: Money) -> Money:
        if self.currency != other.currency:
            raise ValueError(f"Moedas incompatíveis: {self.currency} vs {other.currency}")
        return Money(self.cents + other.cents, self.currency)

    def multiply(self, qty: int) -> Money:
        if qty < 0:
            raise ValueError("Quantidade não pode ser negativa.")
        return Money(self.cents * qty, self.currency)

    def subtract(self, other: Money) -> Money:
        if self.currency != other.currency:
            raise ValueError("Moedas incompatíveis.")
        if other.cents > self.cents:
            raise ValueError("Resultado monetário não pode ficar negativo.")
        return Money(self.cents - other.cents, self.currency)

    def percentage_bps(self, bps: int) -> Money:
        if not (0 <= bps <= 10_000):
            raise ValueError("Basis points devem estar entre 0 e 10000.")
        return Money((self.cents * bps) // 10_000, self.currency)
