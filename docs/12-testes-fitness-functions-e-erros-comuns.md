# 12 — Testes Sem Dor, Robô Fiscal de Arquitetura e Erros Comuns

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Cap. 28 (*The Test Boundary*).

Muita gente evita escrever testes porque acha trabalhoso subir banco, configurar servidor e montar dezenas de mocks. Com DDD + Clean Architecture, testar vira a parte **mais rápida e gostosa** do desenvolvimento!

---

## 1. Fakes vs. Mocks (A Analogia do Simulador de Voo vs. Boneco de Papelão)

- **Mock (`MagicMock`):** é como um **boneco de papelão** que só diz "sim" para o que você mandou dizer. Se você mudar o nome de um método interno, o teste quebra mesmo sem nenhum bug real (*Testes Frágeis*).
- **Fake (`InMemoryOrderRepository`):** é como um **simulador de voo simples** — funciona de verdade em memória (salva num `dict`, bloqueia estoque insuficiente, checa idempotência), mas roda em **0,001 segundo**!

**Dica de ouro:** teste quase tudo através dos **Use Cases** e do **Domínio** usando **Fakes em memória**, e deixe poucos testes de integração com **SQLite/Postgres real** para provar que suas queries SQL funcionam.

---

## 2. O "Robô Fiscal" da Arquitetura (Fitness Function via `ast`)

De que adianta desenhar Clean Architecture se, 2 meses depois, alguém com pressa escreve `import sqlite3` dentro de `domain/entities.py`?

No nosso exemplo profissional (`examples/03-full-clean-ddd-marketplace/tests/test_architecture_rules.py`), criamos um **teste automatizado em Python puro** (usando o módulo nativo `ast`, que lê o código-fonte sem executá-lo) que **vigia automaticamente 3 regras**:
1. Nenhum arquivo em `*/domain/` pode importar `application`, `adapters`, `sqlite3`, `fastapi`, `pydantic` ou `sqlalchemy`.
2. Nenhum arquivo em `*/application/` pode importar `adapters`, `sqlite3`, `fastapi` ou `pydantic`.
3. `checkout/domain` e `checkout/application` nunca podem importar `payments` diretamente (têm que passar pela ACL!).

### Experimento de 2 Minutos (Veja o Fiscal em Ação!)
1. Abra `examples/03-full-clean-ddd-marketplace/src/checkout/domain/value_objects.py`.
2. Adicione `import sqlite3` no topo do arquivo.
3. Rode:
   ```powershell
   python -m unittest examples/03-full-clean-ddd-marketplace/tests/test_architecture_rules.py -v
   ```
4. Veja o teste **falhar instantaneamente** apontando exatamente o arquivo e o import proibido! Depois apague a linha `import sqlite3` e veja voltar a passar.

---

## 3. Os 6 Erros Mais Comuns de Iniciantes em DDD & Clean Architecture

| Erro Clássico | Como identificar no seu código | Como consertar |
| :--- | :--- | :--- |
| **1. Modelo Anêmico** | Classes só têm campos; toda regra fica em funções gigantes fora delas | Mova validações para métodos da própria Entidade/VO (`stock.reserve()`, `Money.add()`) |
| **2. Usar `float` para dinheiro** | `price: float = 19.99` | Use sempre centavos inteiros (`cents: int = 1999`) dentro de `Money` |
| **3. Aggregate Gigante** | `Customer` carrega lista de todos os `Orders`, `Payments` e `Addresses` | Conecte outros Aggregates **somente pelo ID** (`customer_id: str`) |
| **4. Repositório de Entidade Filha** | Criar `OrderItemRepository` para editar itens fora do `Order` | Crie Repositório **somente para Aggregate Roots** (`OrderRepository`) |
| **5. FastAPI / ORM dentro do Domínio** | `from fastapi import HTTPException` dentro de `domain/` ou `application/` | Confine FastAPI/Pydantic em `web_fastapi.py` e SQL em `adapters/` |
| **6. Over-Engineering em CRUD Simples** | Criar 12 arquivos para um cadastro básico de categorias | Use os padrões simples do [repositório parceiro](https://github.com/gfgomes/pragmatic-architecture-alternatives-python)! |

---

**Anterior:** [11 — Tour Guiado em Python](11-juntando-ddd-e-clean-architecture-em-python.md) | **Próximo:** [13 — Cookbook de Comandos Python (Do Zero)](13-cookbook-comandos-e-fluxo-python.md)
