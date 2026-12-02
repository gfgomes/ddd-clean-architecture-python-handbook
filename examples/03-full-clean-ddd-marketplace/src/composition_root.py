"""Main Component / Composition Root (Clean Architecture — Cap. 26).

Único ponto do sistema autorizado a instanciar adaptadores concretos (SQLite, ACL, Ledger)
e injetá-los nos Casos de Uso.
"""

from __future__ import annotations

from dataclasses import dataclass

from src.checkout.adapters.payment_acl import PaymentsContextACL
from src.checkout.adapters.sqlite_repository import SQLiteCheckoutAdapter
from src.checkout.application.checkout_use_case import CheckoutUseCase
from src.payments.adapters.in_memory_ledger import InMemoryLedgerRepository
from src.payments.application.capture_and_refund import CapturePaymentUseCase, RefundOrderUseCase
from src.payments.domain.split_calculator import SplitCalculator


@dataclass(frozen=True)
class MarketplaceContainer:
    checkout_db: SQLiteCheckoutAdapter
    ledger_repo: InMemoryLedgerRepository
    checkout_use_case: CheckoutUseCase
    refund_use_case: RefundOrderUseCase


def build_marketplace_app(db_path: str = ":memory:") -> MarketplaceContainer:
    # 1. Contexto Payments
    ledger_repo = InMemoryLedgerRepository()
    split_calculator = SplitCalculator(platform_commission_bps=1200, gateway_fee_bps=200)
    capture_use_case = CapturePaymentUseCase(ledger=ledger_repo, calculator=split_calculator)
    refund_use_case = RefundOrderUseCase(ledger=ledger_repo)

    # 2. Contexto Checkout + Anti-Corruption Layer ligando Checkout -> Payments
    checkout_db = SQLiteCheckoutAdapter(db_path=db_path)
    payment_acl = PaymentsContextACL(capture_use_case=capture_use_case)
    checkout_use_case = CheckoutUseCase(
        orders=checkout_db,
        inventory=checkout_db,
        payment_gateway=payment_acl,
    )

    return MarketplaceContainer(
        checkout_db=checkout_db,
        ledger_repo=ledger_repo,
        checkout_use_case=checkout_use_case,
        refund_use_case=refund_use_case,
    )
