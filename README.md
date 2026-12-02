<div align="center">

# DDD & Clean Architecture Handbook (Python)

**Do Absoluto Zero ao Nível Profissional — Explicado em Linguagem Simples, com Analogias do Dia a Dia, Código Python Executável e Zero "App de TODO"**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](docs/13-cookbook-comandos-e-fluxo-python.md)
[![Para Iniciantes](https://img.shields.io/badge/N%C3%ADvel-Zero%20ao%20Pro-0E8A16?style=for-the-badge)](docs/00-comecando-do-absoluto-zero.md)
[![DDD](https://img.shields.io/badge/Design-DDD%20Descomplicado-6E40C9?style=for-the-badge)](docs/02-ddd-estrategico-dominios-e-contextos.md)
[![Clean Architecture](https://img.shields.io/badge/Architecture-Clean%20Architecture-1A7F37?style=for-the-badge)](docs/09-clean-architecture-circulos-e-regra-de-dependencia.md)
[![Real Domain](https://img.shields.io/badge/Domain-E--Commerce%20%26%20Marketplace-BF8700?style=for-the-badge)](examples/README.md)

[Comece do Zero (Cap. 00)](docs/00-comecando-do-absoluto-zero.md) · [SOLID Descomplicado](docs/07-solid-descomplicado-em-python.md) · [Python na Prática](docs/11-juntando-ddd-e-clean-architecture-em-python.md) · [Cookbook de Comandos](docs/13-cookbook-comandos-e-fluxo-python.md) · [Glossário A–Z](docs/14-glossario-termos-tecnicos-e-siglas.md) · [Exemplos Executáveis](examples/README.md)

</div>

---

> [!TIP]
> **Nunca ouviu falar de DDD, SOLID ou Clean Architecture antes?**
> Não se assuste com os nomes em inglês! Comece pelo **[Capítulo 00 — Começando do Absoluto Zero](docs/00-comecando-do-absoluto-zero.md)**. Cada capítulo foi quebrado em pedaços curtos (5–10 minutos de leitura), com **analogias do mundo real**, exemplos de **Antes vs. Depois em Python**, **erros comuns de iniciantes** e um **mini-desafio prático** no final.

> [!NOTE]
> **Seu projeto ainda é pequeno ou simples (CRUD, MVP, automação)?**
> Você **não** precisa usar DDD pesado em todo projeto! Confira o repositório irmão **[Pragmatic Architecture Alternatives (Python)](https://github.com/gfgomes/pragmatic-architecture-alternatives-python)**, também escrito em linguagem simples para iniciantes, mostrando alternativas mais leves (Transaction Script, Active Record, Camadas Simples, Feature Folders e Modular Monolith).

> [!IMPORTANT]
> **Zero exemplos de "gerenciador de TODO".** Todo este handbook usa um único cenário real que todo mundo entende: **E-Commerce e Marketplace/Pagamentos** (Pedidos, Reserva de Estoque, Cupons, Split entre Vendedores em Centavos Inteiros, Livro-Razão Imutável e Reembolso) — baseado nos livros *Domain-Driven Design: A Pragmatic Approach* (Eduard Ghergu, Ph.D.) e *Clean Architecture* (Robert C. Martin), com **100% do código testado em Python**.

---

## Mapa Visual: Como DDD e Clean Architecture se Encaixam

```mermaid
flowchart TB
    subgraph L4["Borda Externa — Detalhes Trocáveis (FastAPI · SQLite/PostgreSQL · Gateways)"]
        WEB["web_fastapi.py (Porta de Entrada HTTP)"]
        DB["sqlite_repository.py (Banco SQLite Real)"]
        ACL["payment_acl.py (Tradutor / Anti-Corruption Layer)"]
        MAIN["composition_root.py (Painel que Liga Tudo)"]
    end

    subgraph L2["Application — Casos de Uso (O Maestro do Fluxo)"]
        UC1["CheckoutUseCase"]
        UC2["CapturePaymentUseCase & RefundOrderUseCase"]
    end

    subgraph L1["Domain — Coração do Negócio (100% Python Puro · Zero Framework)"]
        D1["Bounded Context: Checkout<br/>Order · StockReservation · Money · Coupon · Events · Protocols"]
        D2["Bounded Context: Payments<br/>SplitCalculator · JournalEntry (Partida Dobrada) · Protocols"]
    end

    WEB --> UC1
    DB -.->|"cumpre contrato (Protocol)"| D1
    ACL -.->|"traduz entre contextos"| UC2
    UC1 --> D1
    UC2 --> D2
    MAIN --> WEB & DB & ACL & UC1 & UC2
```

---

## Índice Completo do Handbook (16 Capítulos Curtos e Progressivos)

### Parte 0 — Aquecimento (Sem Pré-Requisitos!)
| # | Capítulo | O que você vai aprender de forma simples |
| :-: | :--- | :--- |
| **00** | [Começando do Absoluto Zero](docs/00-comecando-do-absoluto-zero.md) | O que é arquitetura de software usando a analogia de uma casa, por que código vira "macarrão", como ler os diagramas e como usar este guia |
| **01** | [Por que DDD e Clean Architecture?](docs/01-por-que-ddd-e-clean-architecture.md) | Funcionar hoje vs. ser fácil de mudar amanhã (Matriz de Eisenhower), o custo real da bagunça e quando **não** usar DDD |

### Parte I — Domain-Driven Design Descomplicado (DDD)
| # | Capítulo | O que você vai aprender de forma simples |
| :-: | :--- | :--- |
| **02** | [DDD Estratégico: Domínios, Subdomínios e Contextos](docs/02-ddd-estrategico-dominios-e-contextos.md) | Onde investir seu tempo (Core vs. Supporting vs. Generic), Linguagem Ubíqua e por que "Produto" significa coisas diferentes em cada setor (Bounded Context) |
| **03** | [DDD Estratégico: Context Map e Anti-Corruption Layer](docs/03-ddd-estrategico-context-map-e-acl.md) | Como times e módulos conversam sem contaminar o código um do outro: os 7 padrões de integração e o "tradutor diplomático" (ACL) |
| **04** | [DDD Tático: Value Objects e Entities](docs/04-ddd-tatico-value-objects-e-entities.md) | Por que `float` quebra dinheiro (`0.1 + 0.2`), criando `Money` imutável em centavos e a diferença clara entre **Value Object** (nota de R$ 50) e **Entity** (seu CPF) |
| **05** | [DDD Tático: Aggregates, Serviços, Repositórios e Eventos](docs/05-ddd-tatico-aggregates-servicos-e-eventos.md) | Como proteger regras de negócio com Aggregate Root (o "porteiro"), quando usar Domain Services, Repositories, Factories e Domain Events |

### Parte II — Clean Architecture Descomplicada
| # | Capítulo | O que você vai aprender de forma simples |
| :-: | :--- | :--- |
| **06** | [Clean Architecture: Os 3 Paradigmas de Programação](docs/06-clean-architecture-paradigmas-de-programacao.md) | Estruturado, Orientado a Objetos (Polimorfismo como "tomada universal") e Funcional (Imutabilidade) explicados sem jargão acadêmico |
| **07** | [SOLID Descomplicado em Python (Antes vs. Depois)](docs/07-solid-descomplicado-em-python.md) | As 5 letras (`S`, `O`, `L`, `I`, `D`) explicadas como Uncle Bob realmente definiu (SRP = atores diferentes!), com exemplos reais de E-Commerce |
| **08** | [Componentes: Coesão, Acoplamento e Fronteiras](docs/08-componentes-coesao-acoplamento-e-fronteiras.md) | Como agrupar arquivos em pacotes sem criar loops de import (`REP`, `CCP`, `CRP`, `ADP`, `SDP`, `SAP`) e como traçar fronteiras pragmáticas |
| **09** | [Clean Architecture: Círculos e a Regra de Dependência](docs/09-clean-architecture-circulos-e-regra-de-dependencia.md) | A regra de ouro das setas apontando sempre para dentro, Screaming Architecture, Humble Object e o `Main Component` (Composition Root) |
| **10** | [Banco, Web, Frameworks e Microserviços são Detalhes](docs/10-banco-web-frameworks-e-microservicos.md) | Por que o banco de dados e o FastAPI não devem mandar nas suas regras de negócio e a armadilha de começar com microserviços cedo demais (*Kitty Problem*) |

### Parte III — Python Real, Testes, Comandos e Apoio
| # | Capítulo | O que você vai aprender de forma simples |
| :-: | :--- | :--- |
| **11** | [Juntando DDD e Clean Architecture em Python](docs/11-juntando-ddd-e-clean-architecture-em-python.md) | Mapa de pastas pé no chão com `dataclasses(frozen=True)`, `typing.Protocol`, Pydantic apenas na borda HTTP, SQLite atômico e `composition_root.py` |
| **12** | [Testes, Fitness Functions e Erros Comuns](docs/12-testes-fitness-functions-e-erros-comuns.md) | Fakes vs. Mocks explicados com calma, **robô em Python (`ast`) que impede violações de arquitetura no CI** e os 6 erros clássicos para evitar |
| **13** | [Cookbook de Comandos Python (Do Zero)](docs/13-cookbook-comandos-e-fluxo-python.md) | Receita pronta de todos os comandos (`python`, `venv`, `unittest`, `pytest`, `ruff`, `mypy`, `uvicorn`/FastAPI) com exemplo real de entrada e saída |
| **14** | [Glossário Completo: Termos Técnicos e Siglas](docs/14-glossario-termos-tecnicos-e-siglas.md) | **Dicionário do zero:** explicação simples de cada termo técnico (ex.: *Headless*, *Invariante*, *Idempotência*, *Fake vs. Mock*) + tabela A–Z de siglas |
| **15** | [Fontes, Livros e Trilha de Estudo](docs/15-fontes-livros-e-trilha-de-estudo.md) | Mapeamento capítulo a capítulo de Ghergu + Robert C. Martin, leituras complementares (*Cosmic Python*, Khononov, Evans) e plano de estudo em 4 sprints |

---

## Exemplos Executáveis Progressivos ([`examples/`](examples/README.md))

| Nível | Caminho Completo no Repositório | O que você vê rodando na prática |
| :-: | :--- | :--- |
| **01** | [`examples/01-anemic-to-rich-domain/`](examples/01-anemic-to-rich-domain/README.md) | **Antes vs. Depois:** bug real de `float` (`0.30000000000000004`) e estoque negativo vs. Domínio Rico com Value Objects (`Money`, `Coupon`, `StockItem`) |
| **02** | [`examples/02-ddd-tactical-ecommerce/`](examples/02-ddd-tactical-ecommerce/README.md) | **DDD Tático:** Aggregate Root `Order`, reserva de estoque, `DomainEvent`, `Protocol` de Repositório, `PlaceOrderUseCase` e Fakes em memória |
| **03** | [`examples/03-full-clean-ddd-marketplace/`](examples/03-full-clean-ddd-marketplace/README.md) | **Arquitetura Profissional Completa:** 2 Bounded Contexts (`checkout` + `payments`), **Anti-Corruption Layer**, **SQLite real atômico**, **Split em centavos/`bps`**, **Ledger de Dupla Entrada**, `composition_root.py`, borda **FastAPI** e **Fitness Function via AST** provando a Regra de Dependência |

---

## Quickstart de 10 Segundos (Roda sem Instalar Nada!)

Todos os testes rodam com a biblioteca padrão do **Python 3.10+**, sem precisar instalar nenhum pacote externo:

```powershell
# Roda todos os testes de domínio, integração SQLite e Fitness Function de Arquitetura:
python -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v
python -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v
python -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v
```
