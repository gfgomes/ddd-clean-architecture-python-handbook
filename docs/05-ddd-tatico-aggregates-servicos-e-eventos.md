# 05 — DDD Tático (Parte 2): Aggregates, Services, Repositories e Eventos

> **Fonte base:** Eduard Ghergu, Ph.D. — *Domain-Driven Design: A Pragmatic Approach* (*Domain-Driven Design Patterns* e *The E-Commerce DDD Sample*).

Agora que você dominou **Value Objects** e **Entities**, conheça os outros **5 blocos táticos** que dão superpoderes ao seu código sem virar bagunça.

---

## 1. Aggregate & Aggregate Root (A Analogia do Carro com Porta Única)

> **Analogia:** um **Carro** tem 4 rodas, motor e freios. Para acelerar ou frear, você não abre o capô em movimento para puxar o cabo do motor com a mão — você usa os **pedais do motorista**! O **Carro** é a *Aggregate Root* (porta única de controle); as rodas e o motor são partes internas protegidas por ele.

No nosso E-Commerce (`examples/02-ddd-tactical-ecommerce/domain/order.py`):
- **`Order` (Aggregate Root)** guarda os **`OrderItem`s** por dentro (`_items`).
- A propriedade `order.items` devolve uma **tupla imutável** (`tuple`) para que ninguém de fora consiga fazer `order.items.append(...)` burlado!
- Toda mudança (criar pedido, aplicar desconto, confirmar pagamento) passa por métodos de `Order`, que protegem as **Invariantes** *(regras que nunca podem ser quebradas, como "um pedido já pago não pode ser confirmado de novo")*.

```mermaid
flowchart TB
    EXT["Código Externo / Use Case"] -->|"SÓ fala com a Root!"| ROOT["Order (Aggregate Root)<br/>create() · confirm_payment() · total"]
    subgraph AGG["Fronteira do Aggregate"]
        ROOT --> ITEM["OrderItem (protegido por dentro)"]
        ROOT --> VO["Money (Value Object)"]
    end
    EXT -.->|"PROIBIDO mexer direto"| ITEM
```

**3 Regras Simples para Não Errar em Aggregates:**
1. **Mantenha pequeno:** só coloque dentro do Aggregate o que *precisa* ser validado junto na mesma transação.
2. **Conecte outros Aggregates só pelo ID:** o `Order` guarda `customer_id: str`, **nunca** o objeto `Customer` inteiro!
3. **1 Aggregate por transação** sempre que possível.

---

## 2. Domain Event (O Post-It Contando o Que Já Aconteceu)

> **Analogia:** quando um pedido é pago no caixa, o caixa cola um **post-it no mural** escrito *"Pedido #123 foi pago!"* (`OrderPaymentConfirmed`). Ele **não** precisa sair correndo para avisar o estoque, o e-mail e o financeiro — quem se interessar lê o mural!

- Sempre nomeado no **passado** (`OrderPlaced`, `OrderPaymentConfirmed`).
- Sempre **imutável** (`@dataclass(frozen=True)`): o passado não muda!
- Veja em: `examples/02-ddd-tactical-ecommerce/domain/events.py`.

---

## 3. Repository (A Prateleira de Guardar Aggregates)

> **Analogia:** o **Repository** é como uma estante organizada onde você só guarda e pega **caixas inteiras (`Order`)** — `orders.save(order)` e `orders.get_by_id("ord-123")`.

- **Regra importante:** você cria Repository **apenas para Aggregate Roots** (`OrderRepository`). Nunca crie `OrderItemRepository` separado, senão qualquer um altera os itens sem o `Order` saber!
- No Python + Clean Architecture, o contrato (`Protocol`) fica em `domain/ports.py` e o banco real (`SQLite` ou `InMemory`) fica em `infrastructure/` ou `adapters/`.

---

## 4. Domain Service vs. Application Service (A Diferença que Confunde Todo Mundo!)

| | **Domain Service** (`domain/`) | **Application Service / Use Case** (`application/`) |
| :--- | :--- | :--- |
| **Analogia** | **O Especialista Técnico** (só faz contas e regras puras) | **O Maestro da Orquestra** (coordena os passos, não toca nenhum instrumento) |
| **Exemplo real** | `SplitCalculator`: calcula quanto vai para cada seller e para a plataforma sem perder 1 centavo | `PlaceOrderUseCase`: reserva estoque → cria `Order` → salva no Repository → publica Eventos |
| **Fala com banco?** | **NUNCA!** | **Sim** (através dos Repositories/Protocols) |

---

## 5. Rode Agora e Faça o Mini-Desafio

```powershell
python -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v
```

**Mini-Desafio (5 min):** abra `examples/02-ddd-tactical-ecommerce/domain/order.py` e adicione uma regra no `Order.create`: um único pedido não pode ter mais do que **50 unidades somadas** de itens (se passar, lance `OrderDomainError`). Depois adicione um teste em `tests/test_place_order.py`!

👉 Veja todos os arquivos em [`examples/02-ddd-tactical-ecommerce/README.md`](../examples/02-ddd-tactical-ecommerce/README.md).

---

**Anterior:** [04 — Value Objects e Entities](04-ddd-tatico-value-objects-e-entities.md) | **Próximo:** [06 — Clean Architecture: Os 3 Paradigmas Explicados Sem Complicação](06-clean-architecture-paradigmas-de-programacao.md)
