<div align="center">

# DDD & Clean Architecture Handbook (Python)

**Guia Completo do Zero ao Profissional — Domain-Driven Design Pragmático + Clean Architecture com Código Python Limpo e Executável**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](docs/09-cookbook-comandos-e-fluxo-python.md)
[![DDD](https://img.shields.io/badge/Design-DDD%20Estrat%C3%A9gico%20%26%20T%C3%A1tico-6E40C9?style=for-the-badge)](docs/02-ddd-estrategico.md)
[![Clean Architecture](https://img.shields.io/badge/Architecture-Clean%20Architecture-1A7F37?style=for-the-badge)](docs/06-clean-architecture-na-pratica.md)
[![Real Domain](https://img.shields.io/badge/Domain-E--Commerce%20%26%20Marketplace-BF8700?style=for-the-badge)](examples/README.md)

[Por que DDD + Clean?](docs/01-por-que-ddd-e-clean-architecture.md) · [Python Pé no Chão](docs/07-juntando-ddd-e-clean-architecture-em-python.md) · [Cookbook de Comandos](docs/09-cookbook-comandos-e-fluxo-python.md) · [Glossário do Zero](docs/10-glossario-termos-tecnicos-e-siglas.md) · [Exemplos Executáveis](examples/README.md)

</div>

---

> [!IMPORTANT]
> **Zero exemplos de "gerenciador de TODO".** Todo este handbook foi construído sobre **E-Commerce e Marketplace/Pagamentos reais** (Pedidos, Reserva Atômica de Estoque, Cupons, Anti-Corruption Layer, Split Multi-Seller em Centavos Inteiros, Ledger Imutável de Dupla Entrada e Reembolso) — baseado em *Domain-Driven Design: A Pragmatic Approach* (Eduard Ghergu, Ph.D.) e *Clean Architecture* (Robert C. Martin), com código **100% executável e testado em Python**.

## Mapa Visual: Como DDD e Clean Architecture se Encaixam

```mermaid
flowchart TB
    subgraph L4["Borda Externa — Detalhes (FastAPI · SQLite/PostgreSQL · Gateways)"]
        WEB["web_fastapi.py (Humble Object)"]
        DB["sqlite_repository.py (UPDATE atômico)"]
        ACL["payment_acl.py (Anti-Corruption Layer)"]
        MAIN["composition_root.py (Main Component)"]
    end

    subgraph L2["Application — Casos de Uso (DTOs + Orquestração)"]
        UC1["CheckoutUseCase"]
        UC2["CapturePaymentUseCase & RefundOrderUseCase"]
    end

    subgraph L1["Domain — Coração do Negócio (100% Python Puro · Zero Framework)"]
        D1["Bounded Context: Checkout<br/>Order · StockReservation · Money · Coupon · Events · Protocols"]
        D2["Bounded Context: Payments<br/>SplitCalculator · JournalEntry (Partida Dobrada) · Protocols"]
    end

    WEB --> UC1
    DB -.->|"implementa Protocol"| D1
    ACL -.->|"traduz contexto"| UC2
    UC1 --> D1
    UC2 --> D2
    MAIN --> WEB & DB & ACL & UC1 & UC2
```

---

## Índice Completo do Handbook (11 Capítulos)

### Parte I — Domain-Driven Design (Estratégico e Tático)
| # | Capítulo | O que você vai dominar |
| :-: | :--- | :--- |
| **01** | [Por que DDD e Clean Architecture?](docs/01-por-que-ddd-e-clean-architecture.md) | Comportamento vs. Arquitetura (Matriz de Eisenhower), custo de mudança e quando **não** usar DDD pesado |
| **02** | [DDD Estratégico](docs/02-ddd-estrategico.md) | Domínio, Subdomínios (Core/Supporting/Generic), Linguagem Ubíqua, Bounded Contexts e os 7 padrões de Context Mapping (incluindo ACL) |
| **03** | [DDD Tático em Python Limpo](docs/03-ddd-tatico-blocos-de-construcao.md) | Value Objects (`Money` em centavos), Entities, Aggregates & Invariantes, Domain Services, Repositories, Factories, Domain Events e Application Services |

### Parte II — Clean Architecture (Do Fundamento às Pastas)
| # | Capítulo | O que você vai dominar |
| :-: | :--- | :--- |
| **04** | [Paradigmas e SOLID de Verdade](docs/04-clean-architecture-paradigmas-e-solid.md) | Disciplinas dos 3 paradigmas (Estruturado, OO/Polimorfismo, Funcional/Imutabilidade) + SOLID como Uncle Bob realmente define (SRP = Atores!) |
| **05** | [Princípios de Componentes e Fronteiras](docs/05-principios-de-componentes-e-fronteiras.md) | Coesão (`REP`, `CCP`, `CRP` + Triângulo de Tensão), Acoplamento (`ADP`, `SDP`, `SAP` + Main Sequence), Boundaries, Policy & Level e Partial Boundaries |
| **06** | [Clean Architecture na Prática](docs/06-clean-architecture-na-pratica.md) | Regra de Dependência, Screaming Architecture, Humble Object, Main Component, Kitty Problem (Microserviços), Banco/Web/Frameworks são Detalhes e Cap. 34 |

### Parte III — Integração Python, Testes, Comandos e Referências
| # | Capítulo | O que você vai dominar |
| :-: | :--- | :--- |
| **07** | [Juntando DDD + Clean Architecture em Python](docs/07-juntando-ddd-e-clean-architecture-em-python.md) | Visão "pé no chão" em Python: `dataclasses(frozen=True)`, `typing.Protocol`, Pydantic só na borda HTTP, SQLite/PostgreSQL atômico, ACL e Composition Root |
| **08** | [Testes, Fitness Functions e Anti-Patterns](docs/08-testes-arquitetura-e-antipatterns.md) | Test Boundary, Fakes vs. Mocks, **teste automatizado da Regra de Dependência via `ast`** e os 6 anti-patterns clássicos |
| **09** | [Cookbook de Comandos Python (Do Zero)](docs/09-cookbook-comandos-e-fluxo-python.md) | Exemplo real para cada comando (`unittest`, `venv`, `pytest`, `ruff`, `mypy`, `uvicorn`/FastAPI e fitness function) |
| **10** | [Glossário Completo: Termos Técnicos e Siglas](docs/10-glossario-termos-tecnicos-e-siglas.md) | **Do zero:** dicionário em linguagem direta de todos os termos técnicos + tabela A–Z de todas as siglas |
| **11** | [Fontes, Livros e Trilha de Estudo](docs/11-fontes-livros-e-trilha-de-estudo.md) | Mapeamento capítulo a capítulo de Ghergu + Robert C. Martin, leituras complementares (*Cosmic Python*, Khononov, Evans) e trilha em 4 sprints |

---

## Exemplos Executáveis Progressivos ([`examples/`](examples/README.md))

| Nível | Caminho Completo no Repositório | O que executa e prova na prática |
| :-: | :--- | :--- |
| **01** | [`examples/01-anemic-to-rich-domain/`](examples/01-anemic-to-rich-domain/README.md) | **Antes vs. Depois:** bug real de `float`/cupom no modelo anêmico vs. Domínio Rico com Value Objects (`Money`, `Coupon`, `StockItem`) + testes |
| **02** | [`examples/02-ddd-tactical-ecommerce/`](examples/02-ddd-tactical-ecommerce/README.md) | **DDD Tático:** Aggregate Root `Order`, reserva de estoque, `DomainEvent`, `Protocol` de Repositório, `PlaceOrderUseCase` e Fakes em memória |
| **03** | [`examples/03-full-clean-ddd-marketplace/`](examples/03-full-clean-ddd-marketplace/README.md) | **Arquitetura Profissional Completa:** 2 Bounded Contexts (`checkout` + `payments`), **Anti-Corruption Layer**, **SQLite real atômico**, **Split em bps**, **Ledger de Dupla Entrada**, `composition_root.py`, borda **FastAPI** e **Fitness Function via AST** provando a Regra de Dependência |

---

## Quickstart de 10 Segundos (Roda sem Instalar Nada!)

```powershell
# Roda todos os testes de domínio, integração SQLite e Fitness Function de Arquitetura:
python -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v
python -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v
python -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v
```
