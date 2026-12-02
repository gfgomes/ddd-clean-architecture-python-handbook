# 08 — Testes, Fitness Functions de Arquitetura e Anti-Patterns

> **Fontes base:** Robert C. Martin — *Clean Architecture* (Cap. 28 *The Test Boundary*) + Eduard Ghergu — *Domain-Driven Design: A Pragmatic Approach*.

---

## 1. A Fronteira de Testes (The Test Boundary — Cap. 28)

Uncle Bob trata os testes como **componentes de primeira classe do sistema**, sempre no círculo mais externo (os testes dependem do código de produção, nunca o contrário) e alerta para o **Problema dos Testes Frágeis (*Fragile Tests Problem*)**:

- **Erro clássico:** acoplar centenas de testes unitários diretamente às rotas HTTP ou a mocks internos de cada classe privada. Ao renomear um detalhe interno ou trocar um endpoint, 200 testes quebram mesmo sem nenhum bug de negócio!
- **Solução (Testing API):** teste principalmente através dos **Use Cases** e das **Entidades/Value Objects** do domínio usando **Fakes em memória** (`InMemoryOrderRepository`, `InMemoryLedgerRepository`), deixando poucos testes de integração reais para provar os adaptadores (SQLite/PostgreSQL/FastAPI).

```mermaid
flowchart TB
    E2E["Testes de Integração / E2E (Poucos)<br/>SQLite/Postgres real + ACL + FastAPI"]
    UC["Testes de Casos de Uso (Muitos · Rápidos)<br/>Use Cases com Fakes em memória"]
    DOM["Testes de Domínio + Invariantes (Base Enorme · < 1ms)<br/>Value Objects, Aggregates, Split, Ledger"]
    ARCH["Fitness Function de Arquitetura (AST Python)<br/>Impede violações da Regra de Dependência no CI!"]

    ARCH -.-> DOM
    DOM --> UC --> E2E
```

### Fakes vs. Mocks
- **Prefira Fakes (`InMemoryInventoryRepository`)** a `unittest.mock.MagicMock()` espalhado: um Fake implementa o mesmo `Protocol` de verdade (inclusive simulando estoque insuficiente e idempotência!), garantindo que o teste valide **comportamento**, não chamadas internas frágeis.

---

## 2. Automatizando a Regra de Dependência em Python (Fitness Function via `ast`)

Arquitetura que vive só no PowerPoint morre no segundo sprint. Em Python, você pode **transformar a Regra de Dependência de Clean Architecture em um teste automatizado** usando o módulo nativo `ast` (zero dependências externas!):

```python
# Implementação real completa em:
# examples/03-full-clean-ddd-marketplace/tests/test_architecture_rules.py
import ast, pathlib

FORBIDDEN_IN_DOMAIN = {"fastapi", "pydantic", "sqlite3", "sqlalchemy", "adapters", "application"}

def extract_imports(py_file: pathlib.Path) -> set[str]:
    tree = ast.parse(py_file.read_text(encoding="utf-8"))
    found = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            found.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.update(node.module.split("."))
    return found
```

Se qualquer desenvolvedor (ou agente de IA!) tentar escrever `import sqlite3` ou `from fastapi import HTTPException` dentro de `domain/`, o CI **falha imediatamente com mensagem clara**!

---

## 3. Os 6 Anti-Patterns Mais Comuns (e Como Evitar)

| Anti-Pattern | Sintoma no Código | Correção DDD + Clean Architecture |
| :--- | :--- | :--- |
| **1. Modelo Anêmico (*Anemic Domain Model*)** | Entidades são só `@dataclass` com dados e toda a regra de negócio fica em `OrderService` gigante de 800 linhas | Mova validações e transições de estado para métodos da Entidade/VO (`order.apply_coupon()`, `Money.subtract()`) — veja [`examples/01-anemic-to-rich-domain/`](../examples/01-anemic-to-rich-domain/README.md) |
| **2. Obsessão por Primitivos** | Passar `price: float`, `coupon: str`, `currency: str` soltos por 10 funções | Encapsule em Value Objects imutáveis (`Money`, `CouponCode`, `BasisPoints`) |
| **3. Agregado "Deus" (*God Aggregate*)** | `Customer` carrega lista inteira de todos os `Orders`, `Payments` e `Addresses` na mesma transação | Referencie outros Agregados **apenas por ID** (`customer_id: str`) |
| **4. Repositório para Entidade Filha** | Criar `OrderItemRepository` para alterar itens sem passar por `Order` | Repositório **apenas para Aggregate Roots** (`OrderRepository`) |
| **5. Vazamento de ORM / FastAPI no Domínio** | Classes de domínio herdando de `Base` (SQLAlchemy) ou `BaseModel` HTTP com `Depends(...)` | Mantenha `domain/` 100% Python stdlib; mapeie ORM/Pydantic na borda `adapters/` e `web_fastapi.py` |
| **6. Over-Engineering em CRUD Trivial** | 12 arquivos, 4 interfaces e 3 DTOs para salvar uma tabela de categorias simples | Aplique DDD + Clean completo no **Core Domain**; mantenha Subdomínios de apoio/genéricos simples! |

---

**Anterior:** [07 — Juntando DDD + Clean Architecture em Python](07-juntando-ddd-e-clean-architecture-em-python.md) | **Próximo:** [09 — Cookbook de Comandos e Fluxo Python (Do Zero)](09-cookbook-comandos-e-fluxo-python.md)
