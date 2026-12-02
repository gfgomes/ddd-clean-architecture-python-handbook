"""Borda HTTP FastAPI (Humble Object — Cap. 23 & 31: A Web é um Detalhe!).

Este arquivo contém ZERO regra de negócio: apenas valida payload HTTP com Pydantic,
traduz para Commands dos Use Cases e converte exceções de domínio em códigos HTTP.
Requer instalação opcional: `pip install -e ".[web]"`.
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.checkout.application.checkout_use_case import CheckoutItemInput, PlaceCheckoutCommand
from src.checkout.domain.entities import CheckoutDomainError, InsufficientStockError
from src.composition_root import build_marketplace_app
from src.payments.application.capture_and_refund import RefundExceedsCapturedError, RefundOrderCommand
from src.payments.domain.ledger import LedgerInvariantError

container = build_marketplace_app(db_path=":memory:")
container.checkout_db.seed_stock("SKU-TENIS-42", 10)
container.checkout_db.seed_stock("SKU-MEIA-G", 50)

app = FastAPI(title="Marketplace Clean Architecture + DDD API", version="1.0.0")


class CheckoutItemSchema(BaseModel):
    sku: str = Field(min_length=1)
    seller_id: str = Field(min_length=1)
    quantity: int = Field(gt=0)
    unit_price_cents: int = Field(gt=0)


class CheckoutRequestSchema(BaseModel):
    customer_id: str = Field(min_length=1)
    idempotency_key: str = Field(min_length=4)
    coupon_code: str | None = None
    items: list[CheckoutItemSchema] = Field(min_length=1)


class RefundRequestSchema(BaseModel):
    order_id: str
    idempotency_key: str
    seller_id: str
    amount_cents: int = Field(gt=0)


@app.post("/v1/checkout", status_code=201)
def create_checkout(body: CheckoutRequestSchema) -> dict:
    cmd = PlaceCheckoutCommand(
        customer_id=body.customer_id,
        idempotency_key=body.idempotency_key,
        coupon_code=body.coupon_code,
        items=tuple(
            CheckoutItemInput(
                sku=i.sku,
                seller_id=i.seller_id,
                quantity=i.quantity,
                unit_price_cents=i.unit_price_cents,
            )
            for i in body.items
        ),
    )
    try:
        res = container.checkout_use_case.execute(cmd)
        return {
            "order_id": res.order_id,
            "payment_id": res.payment_id,
            "status": res.status,
            "subtotal_cents": res.subtotal_cents,
            "discount_cents": res.discount_cents,
            "total_cents": res.total_cents,
        }
    except InsufficientStockError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    except CheckoutDomainError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/v1/refunds", status_code=201)
def create_refund(body: RefundRequestSchema) -> dict:
    try:
        res = container.refund_use_case.execute(
            RefundOrderCommand(
                order_id=body.order_id,
                idempotency_key=body.idempotency_key,
                seller_id=body.seller_id,
                amount_cents=body.amount_cents,
            )
        )
        return {
            "entry_id": res.entry_id,
            "order_id": res.order_id,
            "refunded_cents": res.refunded_cents,
            "total_refunded_for_order_cents": res.total_refunded_for_order_cents,
        }
    except RefundExceedsCapturedError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except LedgerInvariantError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
