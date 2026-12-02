# 15 — Fontes, Mapeamento dos Livros e Trilha de Estudo em 4 Sprints

> Todo este handbook foi escrito em linguagem acessível para iniciantes a partir de **duas obras principais de referência**, complementadas pelos clássicos da literatura de DDD e Python.

---

## 1. Mapeamento das 2 Fontes Principais

### Fonte 1 — *Domain-Driven Design: A Pragmatic Approach* (Eduard Ghergu, Ph.D.)
| Seção do Livro | Capítulos Correspondentes Neste Handbook |
| :--- | :--- |
| *Introduction & Why Domain-Driven Design?* | [00 — Começando do Zero](00-comecando-do-absoluto-zero.md) · [01 — Por Que DDD e Clean?](01-por-que-ddd-e-clean-architecture.md) |
| *Domain, Model, Ubiquitous Language, Bounded Context* | [02 — DDD Estratégico](02-ddd-estrategico-dominios-e-contextos.md) |
| *Context Maps & Integration* | [03 — Context Mapping e ACL](03-ddd-estrategico-context-map-e-acl.md) |
| *DDD Tactical Patterns* | [04 — Value Objects e Entities](04-ddd-tatico-value-objects-e-entities.md) · [05 — Aggregates, Services e Eventos](05-ddd-tatico-aggregates-servicos-e-eventos.md) |
| *The E-Commerce Sample & Clean Architecture down-to-earth view* | [11 — Tour Guiado em Python](11-juntando-ddd-e-clean-architecture-em-python.md) + [`examples/03-full-clean-ddd-marketplace/`](../examples/03-full-clean-ddd-marketplace/README.md) |

### Fonte 2 — *Clean Architecture: A Craftsman's Guide to Software Structure and Design* (Robert C. Martin)
| Parte / Capítulos do Livro | Capítulos Correspondentes Neste Handbook |
| :--- | :--- |
| **Part I** (Caps. 1–2: Behavior vs. Architecture, Eisenhower Matrix) | [01 — Por Que DDD e Clean?](01-por-que-ddd-e-clean-architecture.md) |
| **Part II** (Caps. 3–6: Structured, OO/Polymorphism, Functional/Immutability) | [06 — Os 3 Paradigmas](06-clean-architecture-paradigmas-de-programacao.md) |
| **Part III** (Caps. 7–11: SRP, OCP, LSP, ISP, DIP) | [07 — SOLID Descomplicado em Python](07-solid-descomplicado-em-python.md) |
| **Part IV & V-a** (Caps. 12–19 & 24: REP/CCP/CRP, ADP/SDP/SAP, Boundaries & Partial Boundaries) | [08 — Componentes e Fronteiras](08-componentes-coesao-acoplamento-e-fronteiras.md) |
| **Part V-b** (Caps. 20–23 & 26: Dependency Rule, Screaming Architecture, Entities/Use Cases, Humble Object, Main Component) | [09 — Os 4 Círculos e a Regra de Dependência](09-clean-architecture-circulos-e-regra-de-dependencia.md) |
| **Part V-c & VI** (Cap. 27 Services/Kitty Problem + Caps. 30–34 Database/Web/Frameworks are Details & Simon Brown) | [10 — Banco, Web, Frameworks e Microserviços](10-banco-web-frameworks-e-microservicos.md) |
| **Part V-d** (Cap. 28: The Test Boundary & Testing API) | [12 — Testes, Fitness Functions e Erros Comuns](12-testes-fitness-functions-e-erros-comuns.md) |

---

## 2. Repositório Parceiro (Para Projetos Mais Simples!)
Se o projeto do dia a dia for um CRUD, backoffice, MVP ou cálculo isolado onde DDD completo seria exagero, use o par oficial deste handbook:
👉 [**gfgomes/pragmatic-architecture-alternatives-python**](https://github.com/gfgomes/pragmatic-architecture-alternatives-python)

---

## 3. Leituras Complementares Recomendadas (Depois Deste Handbook)

1. ***Architecture Patterns with Python ("Cosmic Python")*** — Harry Percival & Bob Gregory *(gratuito em [`cosmicpython.com`](https://www.cosmicpython.com/))* — Excelente continuação prática em Python.
2. ***Learning Domain-Driven Design*** — Vlad Khononov (O'Reilly) — Didática moderna e muito clara sobre Subdomínios e Context Mapping.
3. ***Domain-Driven Design Distilled*** — Vaughn Vernon — Livro curtinho para revisão rápida.
4. ***Domain-Driven Design ("Blue Book")*** — Eric Evans — O livro original (leia depois de já ter praticado bastante!).

---

## 4. Trilha Didática de Estudo (Sem Pressa — 4 Sprints)

| Sprint | Capítulos para Ler | Prática Obrigatória no Código |
| :---: | :--- | :--- |
| **1 — Sem Medo & Domínio Rico** | `00`, `01`, `02`, `03`, `04` | Rode [`examples/01-anemic-to-rich-domain/`](../examples/01-anemic-to-rich-domain/README.md) e faça o Mini-Desafio do Value Object `Email` |
| **2 — Aggregates, Eventos & SOLID** | `05`, `06`, `07` | Rode [`examples/02-ddd-tactical-ecommerce/`](../examples/02-ddd-tactical-ecommerce/README.md) e faça o Mini-Desafio do limite de 50 itens no `Order` |
| **3 — Clean Architecture & Fronteiras** | `08`, `09`, `10`, `11` | Estude [`examples/03-full-clean-ddd-marketplace/`](../examples/03-full-clean-ddd-marketplace/README.md) e faça o Mini-Desafio mudando a comissão no `composition_root.py` |
| **4 — Testes & Robô Fiscal AST** | `12`, `13`, `14` | Quebre de propósito a Regra de Dependência com `import sqlite3` no `domain/` e veja `test_architecture_rules.py` barrar na hora! |

---

**Anterior:** [14 — Glossário Completo](14-glossario-termos-tecnicos-e-siglas.md) | **Voltar ao início:** [README](../README.md)
