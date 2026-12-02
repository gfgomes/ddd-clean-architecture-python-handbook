"""Testes unitários do Nível 01 — Domínio Rico (zero dependências externas)."""

from __future__ import annotations

import unittest

from after_rich_domain import Coupon, CouponExhaustedError, InsufficientStockError, Money, StockItem


class TestRichDomainLevel1(unittest.TestCase):
    def test_money_avoids_float_precision_bugs(self) -> None:
        # 10 centavos * 3 = exatamente 30 centavos (nunca 0.30000000000000004)
        total = Money(10).add(Money(20))
        self.assertEqual(total, Money(30))

    def test_money_rejects_negative_and_currency_mismatch(self) -> None:
        with self.assertRaises(ValueError):
            Money(-1)
        with self.assertRaises(ValueError):
            Money(100, "BRL").add(Money(100, "USD"))

    def test_stock_prevents_overselling_and_preserves_conservation(self) -> None:
        stock = StockItem(sku="SKU-TENIS-42", available_qty=3)
        stock.reserve(2)
        self.assertEqual(stock.available_qty, 1)
        self.assertEqual(stock.reserved_qty, 2)

        with self.assertRaises(InsufficientStockError):
            stock.reserve(2)

        # Invariante de conservação: disponível + reservado == estoque inicial
        self.assertEqual(stock.available_qty + stock.reserved_qty, 3)

        stock.release(2)
        self.assertEqual(stock.available_qty, 3)
        self.assertEqual(stock.reserved_qty, 0)

    def test_coupon_enforces_global_usage_limit(self) -> None:
        coupon = Coupon(code="DROP10", discount_bps=1000, max_uses=1)
        discount = coupon.redeem(Money(50000))
        self.assertEqual(discount, Money(5000))

        with self.assertRaises(CouponExhaustedError):
            coupon.redeem(Money(50000))


if __name__ == "__main__":
    unittest.main()
