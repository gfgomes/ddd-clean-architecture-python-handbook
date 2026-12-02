# 04 — DDD Tático (Parte 1): Value Objects e Entities

> **Fonte base:** Eduard Ghergu, Ph.D. — *Domain-Driven Design: A Pragmatic Approach* (*Domain-Driven Design Patterns*).

Agora vamos colocar a mão no **código Python**! Começaremos pelos **2 blocos mais fundamentais** do DDD Tático: **Value Objects** e **Entities**.

---

## 1. O Problema Real: "Obsessão por Primitivos" e o Bug do `float`

Abra o Python no seu terminal e digite `0.1 + 0.2`. O resultado não é `0.3` — é **`0.30000000000000004`**!
Quando você guarda dinheiro como `float` solto e validações espalhadas por vários arquivos (*Modelo Anêmico*), bugs silenciosos acontecem o tempo todo:
- Desconto maior que o valor do produto gera preço negativo (`-R$ 50,00`);
- Alguém soma Reais (`BRL`) com Dólares (`USD`) sem perceber;
- Alguém faz `estoque -= 3` quando só tinha `1` no estoque e vende produto que não existe (*overselling*).

Rode nosso exemplo **ANTES** para ver esses bugs acontecendo ao vivo:
```powershell
python examples/01-anemic-to-rich-domain/before_anemic.py
```

---

## 2. Value Object (A Analogia da Nota de R$ 50)

> **Analogia:** imagine duas **notas de R$ 50,00** na sua carteira. Se eu trocar a sua nota de R$ 50 por outra nota de R$ 50 igualzinha, você liga? **Não!** Porque o que importa é **o valor**, não "qual nota específica é".

Um **Value Object** em Python tem **3 superpoderes**:
1. **Sem identidade (`id`):** dois `Money(5000, "BRL")` são 100% iguais (`==`).
2. **Imutável (`@dataclass(frozen=True)`):** você nunca altera um `Money` por dentro; somar dois valores **cria um novo `Money`**.
3. **Autovalidado (`__post_init__`):** é **impossível** criar um `Money(-100)` ou somar `BRL` com `USD` — o objeto recusa na hora!

```python
# Caminho completo: examples/01-anemic-to-rich-domain/after_rich_domain.py
from dataclasses import dataclass

@dataclass(frozen=True)
class Money:
    cents: int          # R$ 49,90 = 4990 centavos (sempre inteiro!)
    currency: str = "BRL"

    def __post_init__(self) -> None:
        if not isinstance(self.cents, int) or isinstance(self.cents, bool):
            raise TypeError("Money.cents deve ser inteiro (centavos).")
        if self.cents < 0:
            raise ValueError("Money não pode ser negativo.")

    def add(self, other: "Money") -> "Money":
        if self.currency != other.currency:
            raise ValueError("Não é possível somar moedas diferentes!")
        return Money(self.cents + other.cents, self.currency)
```

---

## 3. Entity (A Analogia da Pessoa com CPF / Pedido com Número)

> **Analogia:** duas pessoas podem ter o mesmo nome ("Maria Silva") e a mesma idade, mas **não são a mesma pessoa** — cada uma tem um **CPF (identidade)** único! Da mesma forma, um **Pedido (`Order`)** muda de `RESERVADO` para `PAGO` e `ENVIADO`, mas continua sendo o **mesmo pedido `#ord-8471`**.

Uma **Entity** (Entidade):
- Tem uma **identidade única** (`order_id`, `sku`, `coupon_code`).
- **Não é um saco burro de dados** (*Modelo Anêmico*): ela tem **métodos com regras de negócio reais** que protegem seus dados!

Veja a diferença na nossa entidade `StockItem` (`examples/01-anemic-to-rich-domain/after_rich_domain.py`):
```python
@dataclass
class StockItem:
    sku: str
    available_qty: int
    reserved_qty: int = 0

    def reserve(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantidade deve ser maior que zero.")
        if quantity > self.available_qty:
            raise InsufficientStockError("Estoque insuficiente!")
        self.available_qty -= quantity
        self.reserved_qty += quantity
```
Ninguém mais faz `stock.available_qty -= 5` diretamente — todo mundo chama `stock.reserve(5)`, e a própria entidade garante que o estoque **nunca** fica negativo!

---

## 4. Tabela Rápida: Value Object vs. Entity

| Pergunta | Value Object | Entity |
| :--- | :--- | :--- |
| Precisa de um `id` único? | **Não** | **Sim** |
| Pode mudar depois de criado? | **Não** (`frozen=True`) | **Sim** (através de métodos seguros) |
| Exemplos no E-Commerce | `Money`, `CEP`, `Endereco`, `Email`, `CouponCode` | `Order`, `StockItem`, `Coupon`, `Seller` |

---

## 5. Rode Agora e Faça o Mini-Desafio

```powershell
python examples/01-anemic-to-rich-domain/after_rich_domain.py
python -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v
```

**Mini-Desafio (5 min):** crie um novo Value Object `@dataclass(frozen=True) class Email:` em `examples/01-anemic-to-rich-domain/after_rich_domain.py` que valide no `__post_init__` se tem `@` e domínio (ex.: `.`), normalize para minúsculas, e adicione 2 testes em `test_rich_domain.py`!

👉 Veja todos os arquivos em [`examples/01-anemic-to-rich-domain/README.md`](../examples/01-anemic-to-rich-domain/README.md).

---

**Anterior:** [03 — Context Mapping e ACL](03-ddd-estrategico-context-map-e-acl.md) | **Próximo:** [05 — DDD Tático (Parte 2): Aggregates, Services, Repositories e Eventos](05-ddd-tatico-aggregates-servicos-e-eventos.md)
