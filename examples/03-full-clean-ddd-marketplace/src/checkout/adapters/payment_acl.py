"""Anti-Corruption Layer (ACL): traduz entre o Bounded Context Checkout e o Bounded Context Payments.

Benefício DDD + Clean Architecture:
- `checkout/domain` e `checkout/application` NÃO importam nada de `payments`.
- Se amanhã `payments` virar um microserviço HTTP/gRPC, trocamos APENAS este adaptador!
"""

from __future__ import annotations

from src.checkout.domain.entities import CheckoutLine, PaymentReceipt
from src.payments.application.capture_and_refund import (
    CapturePaymentCommand,
    CapturePaymentUseCase,
    SellerShareInput,
)


class PaymentsContextACL:
    def __init__(self, capture_use_case: CapturePaymentUseCase) -> None:
        self._capture = capture_use_case

    def charge_and_split(
        self,
        order_id: str,
        idempotency_key: str,
        lines: tuple[CheckoutLine, ...],
        discount_cents: int,
    ) -> PaymentReceipt:
        # Traduz itens do Checkout para o contrato de entrada do contexto Payments
        gross_by_seller: dict[str, int] = {}
        for line in lines:
            gross_by_seller[line.seller_id] = gross_by_seller.get(line.seller_id, 0) + line.line_total.cents

        # Distribui o desconto proporcionalmente mantendo a soma exata de centavos
        total_gross = sum(gross_by_seller.values())
        payable_total = total_gross - discount_cents

        seller_ids = list(gross_by_seller.keys())
        shares: list[SellerShareInput] = []
        allocated = 0
        for idx, seller_id in enumerate(seller_ids):
            if idx == len(seller_ids) - 1:
                amount = payable_total - allocated
            else:
                amount = (payable_total * gross_by_seller[seller_id]) // total_gross
                allocated += amount
            shares.append(SellerShareInput(seller_id=seller_id, gross_cents=amount))

        result = self._capture.execute(
            CapturePaymentCommand(
                order_id=order_id,
                idempotency_key=f"pay:{idempotency_key}",
                seller_shares=tuple(shares),
            )
        )
        return PaymentReceipt(payment_id=result.entry_id, charged_cents=result.gross_total_cents)
