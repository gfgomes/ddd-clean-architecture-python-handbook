# 03 — DDD Tático: Blocos de Construção em Python Limpo

> **Fonte base:** Eduard Ghergu, Ph.D. — *Domain-Driven Design: A Pragmatic Approach* (*Domain-Driven Design Patterns* e *The E-Commerce Domain-Driven Design Sample*).

Agora que você dominou as fronteiras estratégicas, conheça os **8 blocos táticos do DDD** traduzidos para **Python moderno, idiomático e limpo** (`dataclasses(frozen=True)`, `typing.Protocol`, zero framework dentro do domínio).

---

## 1. Value Object (Objeto de Valor)

- **Definição:** objeto definido **exclusivamente pelos seus valores**, **sem identidade (`id`)**, **imutável** e **autovalidado**. Dois `Money(1000, "BRL")` são completamente idênticos e intercambiáveis.
- **Por que muda o jogo:** elimina *Obsessão por Primitivos* (passar `float` ou `str` soltos por toda a aplicação e repetir `if amount < 0` em 15 arquivos).

```python
# Exemplo completo em: examples/01-anemic-to-rich-domain/after_rich_domain.py
from dataclasses import dataclass

@dataclass(frozen=True)
class Money:
    """Dinheiro sempre em centavos inteiros — zero erro de ponto flutuante (float)."""
    cents: int
    currency: str = "BRL"

    def __post_init__(self) -> None:
        if not isinstance(self.cents, int):
            raise TypeError("Money.cents deve ser inteiro (centavos).")
        if self.cents < 0:
            raise ValueError("Money não pode ser negativo.")
        if len(self.currency) != 3:
            raise ValueError("Moeda deve seguir código ISO de 3 letras (ex: BRL).")

    def add(self, other: "Money") -> "Money":
        self._assert_same_currency(other)
        return Money(self.cents + other.cents, self.currency)

    def subtract(self, other: "Money") -> "Money":
        self._assert_same_currency(other)
        if other.cents > self.cents:
            raise ValueError("Resultado monetário não pode ficar negativo.")
        return Money(self.cents - other.cents, self.currency)

    def _assert_same_currency(self, other: "Money") -> None:
        if self.currency != other.currency:
            raise ValueError(f"Moedas incompatíveis: {self.currency} vs {other.currency}")
```

---

## 2. Entity (Entidade)

- **Definição:** objeto que possui **identidade única contínua ao longo do tempo** (`order_id`, `reservation_id`), mesmo quando seus atributos mudam (ex.: um `Order` muda de `DRAFT` para `RESERVED` e `PAID`, mas continua sendo o mesmo pedido).
- **Regra de ouro:** a Entidade **não é um saco de dados com getters/setters** (isso seria um *Modelo Anêmico*). Ela expõe **métodos na Linguagem Ubíqua** que protegem suas regras de negócio!

---

## 3. Aggregate & Aggregate Root (Agregado e Raiz do Agregado)

Este é o padrão tático **mais importante** (e mais mal compreendido) do DDD:

- **O que é:** um **cluster de Entidades e Value Objects** tratados como uma **única unidade de consistência transacional**, acessados de fora **exclusivamente pela Aggregate Root** (Raiz do Agregado).
- **Por que existe:** para garantir **Invariantes** (regras que precisam ser verdadeiras **sempre**, sem exceção).
  - *Exemplo real no E-Commerce:* no Aggregate `Order` (Raiz) contendo `OrderLine` (itens internos), ninguém de fora pode fazer `order.lines.append(item)` pulando a verificação! Toda adição passa por `order.add_item(...)`, que verifica: (a) o pedido ainda está `DRAFT`, (b) a quantidade é `> 0`, (c) o total recalcula corretamente.
- **4 Regras Pragmáticas de Agregados (Vernon / Ghergu):**
  1. **Mantenha Agregados pequenos** (apenas o mínimo necessário para proteger invariantes verdadeiras).
  2. **Referencie outros Agregados apenas por ID** (`customer_id: str`, `sku: str`), nunca segurando o objeto inteiro em memória.
  3. **Modifique 1 Agregado por transação** sempre que possível; use **Domain Events** para coordenar outros Agregados com consistência eventual.
  4. **Invariantes fortes** ficam dentro do Agregado (ou travadas no banco via `UPDATE ... WHERE` atômico).

```mermaid
flowchart TB
    subgraph AGG["Aggregate: Order (Fronteira Transacional)"]
        ROOT["Order (Aggregate Root)<br/>id · status · apply_coupon() · confirm_payment()"]
        L1["OrderItem (Entidade interna)<br/>sku · qty · unit_price: Money"]
        VO1["Money · CouponCode (Value Objects)"]
        ROOT --> L1
        ROOT --> VO1
    end

    EXT["Código Externo / Use Case"] -->|"SÓ acessa pela Root!"| ROOT
    EXT -.->|"PROIBIDO acessar direto"| L1
```

---

## 4. Domain Service (Serviço de Domínio)

- **Quando usar:** quando uma regra de negócio pura **não pertence naturalmente a uma única Entidade**, mas envolve múltiplos Agregados ou algoritmos do domínio (ex.: `SplitCalculator` dividindo um pagamento entre múltiplos sellers + comissão da plataforma + taxa do gateway com conservação exata de centavos!).
- **Atenção:** Domain Service é **stateless** (sem estado), vive na camada `domain/` e **não acessa banco nem HTTP**.

---

## 5. Domain Event (Evento de Domínio)

- **Definição:** registro **imutável** de algo relevante que **já aconteceu** no negócio (sempre nomeado no **passado**): `OrderPaymentConfirmed`, `StockReservationExpired`, `RefundCommitted`.
- **Por que é poderoso:** desacopla Bounded Contexts! O `Order` apenas registra `self._events.append(OrderConfirmed(...))`; depois que a transação persiste, um despachante publica o evento para o contexto de Logística ou Notificações sem o `Order` conhecer e-mail ou frete.

---

## 6. Repository (Repositório) & Factory (Fábrica)

- **Repository:** oferece a ilusão de uma coleção em memória de **Aggregate Roots** (`get_by_id(order_id)`, `save(order)`).
  - **Regra crítica:** crie Repositórios **apenas para Aggregate Roots**, nunca para entidades filhas soltas (`OrderItemRepository` é quase sempre anti-pattern!).
  - No Python limpo + Clean Architecture, o **contrato** (`Protocol`) mora em `domain/ports.py` e a **implementação** (`SQLiteOrderRepository` / `SQLAlchemyOrderRepository`) mora em `adapters/`.
- **Factory:** encapsula criação complexa de um Agregado (ex.: `Order.create(...)` ou `JournalEntry.for_order_capture(...)`) garantindo que nenhum objeto nasça em estado inválido.

---

## 7. Application Service (Use Case / Serviço de Aplicação)

Não confunda **Domain Service** com **Application Service**:

| | **Domain Service** (`domain/`) | **Application Service / Use Case** (`application/`) |
| :--- | :--- | :--- |
| **Responsabilidade** | Regras e cálculos puros de negócio | **Orquestrar** um caso de uso completo |
| **O que faz** | Calcula split, valida elegibilidade de cupom | Carrega Agregado via Repository → chama método do Domínio → salva → publica Domain Events → retorna DTO |
| **Contém regras de negócio?** | **Sim** (regras puras) | **Não** — delega regras para Entidades, VOs e Domain Services |
| **Conhece transações / portas?** | Não | Sim (coordena Repositories, ACLs e Unit of Work via `Protocol`) |

Veja todos esses 8 blocos rodando juntos com testes reais em:
- [`examples/01-anemic-to-rich-domain/`](../examples/01-anemic-to-rich-domain/README.md)
- [`examples/02-ddd-tactical-ecommerce/`](../examples/02-ddd-tactical-ecommerce/README.md)

---

**Anterior:** [02 — DDD Estratégico](02-ddd-estrategico.md) | **Próximo:** [04 — Clean Architecture: Paradigmas e SOLID de Verdade](04-clean-architecture-paradigmas-e-solid.md)
