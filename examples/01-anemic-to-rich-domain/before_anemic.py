"""ANTES (Anti-Pattern): Modelo Anêmico com Obsessão por Primitivos.

Problemas propositalmente demonstrados:
1. Dinheiro em float gera erro de arredondamento (0.1 + 0.2 != 0.3).
2. Qualquer parte do código altera `stock["available"]` diretamente, causando overselling (-2).
3. Regras de cupom espalhadas fora do objeto permitem desconto maior que o subtotal.
"""

from __future__ import annotations


def checkout_anemic(items: list[dict], stock: dict[str, int], discount_pct: float) -> dict:
    # Bug 1: aritmética em float
    subtotal = sum(item["price"] * item["qty"] for item in items)
    discount = subtotal * discount_pct
    total = subtotal - discount  # Pode ficar negativo se discount_pct > 1.0!

    # Bug 2: sem invariante protegendo estoque contra valor negativo (overselling)
    for item in items:
        stock[item["sku"]] = stock.get(item["sku"], 0) - item["qty"]

    return {"subtotal": subtotal, "discount": discount, "total": total, "stock": stock}


if __name__ == "__main__":
    stock_db = {"SKU-TENIS-42": 1}
    result = checkout_anemic(
        items=[{"sku": "SKU-TENIS-42", "price": 0.1, "qty": 3}],
        stock=stock_db,
        discount_pct=0.0,
    )
    print("Resultado ANÊMICO (com bugs silenciosos!):")
    print(f"  total float = {result['total']!r} (esperado 0.30, deu erro de ponto flutuante!)")
    print(f"  estoque pós-venda = {result['stock']} (OVERSELLING: estoque negativo!)")
