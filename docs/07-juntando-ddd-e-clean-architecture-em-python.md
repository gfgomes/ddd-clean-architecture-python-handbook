# 07 — Juntando DDD + Clean Architecture em Python (Visão Pé no Chão)

> **Fontes base:** Eduard Ghergu — *Clean Architecture down-to-earth view* (Domain, Application, Persistence, Infrastructure) + Robert C. Martin — *Clean Architecture* (Caps. 22, 26, 30–34).

Muita documentação de DDD e Clean Architecture vem de Java/C# e tenta copiar verbosidade desnecessária para Python (`AbstractOrderServiceFactoryImpl`). **Em Python limpo, DDD + Clean Architecture fica surpreendentemente enxuto e legível** quando você usa os recursos certos da linguagem.

---

## 1. Mapa de Ferramentas Python por Camada (O Que Vai Onde)

| Camada | Pasta | O que PODE importar | Ferramenta Python Idiomática |
| :--- | :--- | :--- | :--- |
| **Domain** *(Centro)* | `src/<context>/domain/` | **Apenas biblioteca padrão Python** (`dataclasses`, `typing`, `datetime`, `enum`, `uuid`) | `@dataclass(frozen=True)` para Value Objects e Domain Events; `@dataclass` + métodos ricos para Entities/Aggregates; `typing.Protocol` para Ports |
| **Application** *(Casos de Uso)* | `src/<context>/application/` | `domain/` + stdlib | Classes de Use Case (`execute(cmd) -> result`), Request/Response DTOs imutáveis (`@dataclass(frozen=True)`) |
| **Adapters / Persistence** | `src/<context>/adapters/` | `domain/`, `application/`, drivers de banco (`sqlite3`, `sqlalchemy`, `psycopg`), HTTP clients | Repositórios concretos, **Anti-Corruption Layers (ACL)**, mappers de linha SQL ↔ Entidade |
| **Web / Delivery** | `src/web_fastapi.py` | `application/`, `fastapi`, `pydantic` | **Humble Object:** schemas Pydantic para validar JSON HTTP, chamada ao Use Case e mapeamento de exceções de domínio → HTTP `409`/`422` |
| **Main / Composition Root** | `src/composition_root.py` | **Todas as camadas** (é o único lugar permitido!) | Instancia banco, repositórios, ACLs e injeta nos Use Cases |

---

## 2. Por Que `typing.Protocol` + `dataclasses` > `ABC` + Pydantic no Domínio?

1. **Zero herança artificial com `Protocol` (PEP 544):** com `typing.Protocol` (*structural subtyping*), seu `SQLiteOrderRepository` ou `InMemoryOrderRepository` **nem precisa herdar** de uma classe base abstrata pesada — basta implementar os mesmos métodos tipados e `mypy`/`pyright` valida tudo estaticamente!
2. **Pydantic na Borda HTTP, `dataclasses` no Domínio:**
   - **Pydantic** é fantástico na borda (`web_fastapi.py`) para parsear JSON de rede, gerar OpenAPI automático e rejeitar payloads malformados com HTTP `422`.
   - **No `domain/`**, manter `dataclasses` puras da stdlib garante **Casamento Zero com Framework (Cap. 32)** — seu domínio roda em milissegundos sem depender de nenhuma versão específica de Pydantic, FastAPI ou SQLAlchemy!
3. **Inteiros para dinheiro (NUNCA `float`):** `0.1 + 0.2 == 0.30000000000000004` em `float` causa bugs contábeis reais. Use sempre `cents: int` (e `commission_bps: int` para percentuais)!

---

## 3. Fluxo Completo de uma Requisição no Nosso Marketplace Python

Acompanhe o caminho exato no nosso exemplo executável [`examples/03-full-clean-ddd-marketplace/`](../examples/03-full-clean-ddd-marketplace/README.md):

```mermaid
sequenceDiagram
    participant HTTP as FastAPI Route (web_fastapi.py)
    participant UC as CheckoutUseCase (checkout/application)
    participant DOM as Order Aggregate (checkout/domain)
    participant DB as SQLiteRepository (checkout/adapters)
    participant ACL as PaymentACL (checkout/adapters)
    participant PAY as CapturePaymentUseCase (payments/application)
    participant LED as Ledger + SplitCalculator (payments/domain)

    HTTP->>UC: PlaceCheckoutCommand (DTO)
    UC->>DB: reserve_stock(sku, qty) [UPDATE atômico SQL]
    UC->>DOM: Order.create(...) + apply_coupon(...)
    UC->>ACL: charge_and_split(order_id, items, idempotency_key)
    ACL->>PAY: Traduz para linguagem de Payments!
    PAY->>LED: SplitCalculator + JournalEntry (SUM debit == SUM credit)
    PAY-->>ACL: PaymentCaptureResult
    ACL-->>UC: PaymentReceipt (VO do Checkout)
    UC->>DOM: order.confirm_payment(receipt_id)
    UC->>DB: save(order)
    UC-->>HTTP: CheckoutResult (DTO)
```

Repare na beleza disso:
- O contexto **`checkout`** nunca importa nada de `payments/domain/` diretamente — ele fala com seu próprio `Protocol` `PaymentGateway`, implementado pela **Anti-Corruption Layer** (`payment_acl.py`).
- Se amanhã o contexto `payments` virar um microserviço separado em outra linguagem (Go/Java) atrás de HTTP/gRPC, **você só troca o arquivo `payment_acl.py`**. Zero linhas mudam no `checkout/domain/` ou `checkout/application/`!

---

**Anterior:** [06 — Clean Architecture na Prática](06-clean-architecture-na-pratica.md) | **Próximo:** [08 — Testes, Fitness Functions de Arquitetura e Anti-Patterns](08-testes-arquitetura-e-antipatterns.md)
