# 04 — Clean Architecture: Paradigmas de Programação e SOLID de Verdade

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Parte II (Caps. 3–6: *Programming Paradigms*) e Parte III (Caps. 7–11: *SOLID Design Principles*).

---

## 1. Os 3 Paradigmas Sob a Ótica da Arquitetura (Caps. 3–6)

A sacada genial de Uncle Bob na Parte II é que **cada paradigma não adicionou capacidades novas — ele impôs uma disciplina (tirou algo perigoso!)**:

| Paradigma | O que ele RETIROU (Disciplina) | Impacto direto na Arquitetura |
| :--- | :--- | :--- |
| **Estruturado** | Retirou o `goto` irrestrito (transferência direta de controle) | Permite quebrar sistemas em módulos menores e testáveis via testes falsificáveis |
| **Orientado a Objetos (OO)** | Retirou ponteiros de função soltos (transferência indireta de controle) → **Polimorfismo seguro** | **Inversão de Dependência absoluta:** o domínio chama uma interface (`Protocol`), e o banco/gateway pluga-se por fora sem o domínio saber! É a base de **arquitetura de plugins** |
| **Funcional** | Retirou mutação livre de variáveis (atribuição) | **Imutabilidade** elimina *race conditions* e deadlocks. Na prática, separamos um núcleo **imutável** (Value Objects, cálculos de split, Event Sourcing / Ledger append-only) de uma borda controlada que persiste estado |

> **Conexão imediata com nosso Marketplace:** nosso Ledger de Dupla Entrada em [`examples/03-full-clean-ddd-marketplace/src/payments/domain/ledger.py`](../examples/03-full-clean-ddd-marketplace/src/payments/domain/ledger.py) aplica **Imutabilidade (Cap. 6)** — nunca altera nem apaga lançamentos, apenas adiciona novos eventos contábeis!

---

## 2. Os 5 Princípios SOLID (Como Uncle Bob Realmente Define!)

### S — SRP (*Single Responsibility Principle*) — Cap. 7
> **A definição errada popular:** *"uma função/classe deve fazer apenas uma coisa."* (Isso é regra de refatoração de função, não o SRP!)
> **A definição real de Uncle Bob:** *"Um módulo deve ser responsável por um, e apenas um, **ator** (grupo de usuários ou stakeholders que pede mudanças)."*

- **Exemplo real no E-Commerce:** se a classe `Order` tem (1) `calculate_total()` usado pelo time de **Produto/Pricing**, (2) `save_to_postgres()` usado pela equipe de **Infra/DBA**, e (3) `format_invoice_pdf()` usado pelo time **Fiscal**, uma mudança do time Fiscal pode quebrar o cálculo de preço ou causar conflitos de merge!
- **Solução:** separe por ator — `Order` (regras de negócio), `OrderRepository` (persistência) e `InvoicePresenter` (formatação).

### O — OCP (*Open-Closed Principle*) — Cap. 8
> *"Um artefato de software deve estar aberto para extensão, mas fechado para modificação."*

Em Clean Architecture, OCP é obtido por **Controle Direcional de Dependências**: o módulo de cálculo de desconto ou pagamento depende de uma abstração (`DiscountPolicy` / `PaymentGateway`), não de `if gateway == "stripe": ... elif gateway == "pagarme": ...`. Adicionar Pix ou Mercado Pago exige **criar uma nova classe**, nunca editar o caso de uso de Checkout!

### L — LSP (*Liskov Substitution Principle*) — Cap. 9
> *"Subtipos devem poder substituir seus tipos base sem quebrar o comportamento esperado pelo cliente."*

No nível arquitetural, se o `CheckoutUseCase` depende do contrato `InventoryRepository.reserve(sku, qty) -> bool`, tanto `InMemoryInventoryRepository` (testes) quanto `SQLiteInventoryRepository` (produção) devem respeitar exatamente a mesma semântica (atomicidade e erro/retorno quando não há saldo) — sem precisar de `if isinstance(repo, SQLiteInventoryRepository):`!

### I — ISP (*Interface Segregation Principle*) — Cap. 10
> *"Não dependa de coisas que você não usa."*

Em Python, em vez de criar uma interface gorda `EcommerceStore(get_order, save_order, reserve_stock, refund_payment, send_email)`, crie `Protocol`s pequenos e coesos por caso de uso:

```python
from typing import Protocol

class StockReserver(Protocol):
    def reserve(self, sku: str, quantity: int) -> bool: ...

class OrderSaver(Protocol):
    def save(self, order: "Order") -> None: ...
```
Assim o `CheckoutUseCase` só conhece as operações exatas de que precisa — e criar fakes para teste fica trivial.

### D — DIP (*Dependency Inversion Principle*) — Cap. 11
> *"Módulos de alto nível (políticas de negócio) não devem depender de módulos de baixo nível (detalhes de banco/HTTP). Ambos devem depender de abstrações estáveis."*

```mermaid
flowchart LR
    subgraph RUIM["Sem DIP (Acoplado)"]
        UC1["CheckoutUseCase"] --> PG1["PostgresOrderRepo"]
    end

    subgraph BOM["Com DIP (Clean Architecture)"]
        UC2["CheckoutUseCase (application/)"] --> PORT["OrderRepository (Protocol em domain/)"]
        PG2["SQLiteOrderRepository (adapters/)"] -.->|"implementa"| PORT
    end
```

Notice o fluxo de execução vs. fluxo de dependência de código:
- Em **tempo de execução**, o `CheckoutUseCase` chama o `SQLiteOrderRepository`.
- Em **código-fonte (imports)**, é o `SQLiteOrderRepository` quem importa o `Protocol` do `domain/`. O domínio **nunca importa `sqlite3`, `sqlalchemy` nem `fastapi`**!

---

**Anterior:** [03 — DDD Tático](03-ddd-tatico-blocos-de-construcao.md) | **Próximo:** [05 — Princípios de Componentes, Coesão, Acoplamento e Fronteiras](05-principios-de-componentes-e-fronteiras.md)
