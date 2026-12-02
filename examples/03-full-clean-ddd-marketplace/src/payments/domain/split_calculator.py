"""Domain Service puro: SplitCalculator em centavos e basis points com conservação exata."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SellerSplitAllocation:
    seller_id: str
    gross_cents: int
    seller_net_cents: int
    platform_fee_cents: int
    gateway_fee_cents: int


@dataclass(frozen=True)
class PaymentSplitResult:
    gross_total_cents: int
    platform_fee_total_cents: int
    gateway_fee_total_cents: int
    allocations: tuple[SellerSplitAllocation, ...]


class SplitCalculator:
    """Calcula split multi-seller sem perder 1 único centavo por arredondamento."""

    def __init__(self, platform_commission_bps: int = 1200, gateway_fee_bps: int = 200) -> None:
        if not (0 <= platform_commission_bps + gateway_fee_bps <= 10_000):
            raise ValueError("Soma de taxas não pode exceder 10000 bps (100%).")
        self._platform_bps = platform_commission_bps
        self._gateway_bps = gateway_fee_bps

    def calculate(self, shares: tuple[tuple[str, int], ...]) -> PaymentSplitResult:
        if not shares:
            raise ValueError("Split exige ao menos 1 seller.")

        allocations: list[SellerSplitAllocation] = []
        for seller_id, gross in shares:
            if gross <= 0:
                raise ValueError(f"Valor bruto inválido para seller {seller_id}: {gross}")
            platform_fee = (gross * self._platform_bps) // 10_000
            gateway_fee = (gross * self._gateway_bps) // 10_000
            # Centavo residual vai para o seller -> conservação exata: net + platform + gateway == gross
            seller_net = gross - platform_fee - gateway_fee
            allocations.append(
                SellerSplitAllocation(
                    seller_id=seller_id,
                    gross_cents=gross,
                    seller_net_cents=seller_net,
                    platform_fee_cents=platform_fee,
                    gateway_fee_cents=gateway_fee,
                )
            )

        return PaymentSplitResult(
            gross_total_cents=sum(a.gross_cents for a in allocations),
            platform_fee_total_cents=sum(a.platform_fee_cents for a in allocations),
            gateway_fee_total_cents=sum(a.gateway_fee_cents for a in allocations),
            allocations=tuple(allocations),
        )
