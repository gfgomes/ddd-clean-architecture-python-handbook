# 11 — Fontes, Mapeamento dos Livros e Trilha de Estudo

> Este handbook foi destilado a partir das **duas obras principais solicitadas** — traduzidas para uma narrativa progressiva do zero ao profissional com código executável em **Python limpo** — complementado pelas referências clássicas da literatura de DDD e Arquitetura em Python.

---

## 1. Mapeamento das 2 Fontes Principais

### Fonte 1 — *Domain-Driven Design: A Pragmatic Approach* (Eduard Ghergu, Ph.D.)
| Seção do Livro | Onde está destilada neste Handbook |
| :--- | :--- |
| *Introduction & Why Domain-Driven Design?* | [01 — Por que DDD e Clean Architecture?](01-por-que-ddd-e-clean-architecture.md) |
| *Building Blocks: Domain, Model, Ubiquitous Language, Bounded Context / Context Maps* | [02 — DDD Estratégico](02-ddd-estrategico.md) |
| *Domain-Driven Design Patterns (Value Objects, Entities, Aggregates, Services, Repositories, Events)* | [03 — DDD Tático](03-ddd-tatico-blocos-de-construcao.md) + [`examples/01`](../examples/01-anemic-to-rich-domain/README.md) & [`examples/02`](../examples/02-ddd-tactical-ecommerce/README.md) |
| *The E-Commerce DDD Sample & Clean Architecture down-to-earth view (Domain, Application, Persistence, Infrastructure)* | [07 — Juntando DDD + Clean em Python](07-juntando-ddd-e-clean-architecture-em-python.md) + [`examples/03-full-clean-ddd-marketplace/`](../examples/03-full-clean-ddd-marketplace/README.md) |

### Fonte 2 — *Clean Architecture: A Craftsman's Guide to Software Structure and Design* (Robert C. Martin)
| Parte / Capítulos do Livro | Onde está destilada neste Handbook |
| :--- | :--- |
| **Part I** (Caps. 1–2: Design vs. Architecture, Behavior vs. Architecture, Eisenhower Matrix) | [01 — Por que DDD e Clean Architecture?](01-por-que-ddd-e-clean-architecture.md) |
| **Part II** (Caps. 3–6: Structured, OO/Polymorphism, Functional/Immutability/Event Sourcing) | [04 — Paradigmas e SOLID](04-clean-architecture-paradigmas-e-solid.md) |
| **Part III** (Caps. 7–11: SRP, OCP, LSP, ISP, DIP) | [04 — Paradigmas e SOLID](04-clean-architecture-paradigmas-e-solid.md) |
| **Part IV** (Caps. 12–14: REP, CCP, CRP + Tension Diagram; ADP, SDP, SAP + Main Sequence) | [05 — Componentes e Fronteiras](05-principios-de-componentes-e-fronteiras.md) |
| **Part V** (Caps. 15–19 & 24: Keeping Options Open, Independence, Boundaries, Policy & Level, Partial Boundaries) | [05 — Componentes e Fronteiras](05-principios-de-componentes-e-fronteiras.md) |
| **Part V** (Caps. 20–23, 25–27: Entities/Use Cases, Screaming Architecture, Dependency Rule, Humble Object, Main Component, Services/Kitty Problem) | [06 — Clean Architecture na Prática](06-clean-architecture-na-pratica.md) |
| **Part V** (Cap. 28: The Test Boundary & Testing API) | [08 — Testes, Arquitetura e Anti-Patterns](08-testes-arquitetura-e-antipatterns.md) |
| **Part VI** (Caps. 30–34: Database/Web/Frameworks are Details, Asymmetric Marriage, Cap. 34 *The Missing Chapter* by Simon Brown) | [06 — Clean Architecture na Prática](06-clean-architecture-na-pratica.md) & [07 — Python Pé no Chão](07-juntando-ddd-e-clean-architecture-em-python.md) |

---

## 2. Leituras Complementares Recomendadas (Ordem Didática)

1. ***Architecture Patterns with Python ("Cosmic Python")*** — Harry Percival & Bob Gregory *(Gratuito online em [`cosmicpython.com`](https://www.cosmicpython.com/))* — A melhor ponte prática de DDD, Repository, Unit of Work, Domain Events e CQRS escritos em Python idiomático.
2. ***Learning Domain-Driven Design*** — Vlad Khononov (O'Reilly) — A explicação moderna mais didática de Subdomínios, Context Mapping e quando escolher Transaction Script vs. Active Record vs. Domain Model.
3. ***Domain-Driven Design Distilled*** — Vaughn Vernon — Resumo direto e rápido para revisão de DDD Estratégico e Tático.
4. ***Domain-Driven Design: Tackling Complexity in the Heart of Software ("Blue Book")*** — Eric Evans — A obra fundadora original (leia depois de dominar os fundamentos práticos).
5. ***Fundamentals of Software Architecture*** & ***Software Architecture: The Hard Parts*** — Mark Richards & Neal Ford (O'Reilly) — Para evoluir de Monólito Modular para sistemas distribuídos e *Fitness Functions*.

---

## 3. Trilha Didática de Estudo (Do Zero ao Profissional em 4 Sprints)

| Sprint | O que ler | Prática obrigatória no código |
| :---: | :--- | :--- |
| **1 — Mentalidade & Domínio Rico** | Docs `01`, `02`, `03` + `10` (Glossário) | Rode e estude [`examples/01-anemic-to-rich-domain/`](../examples/01-anemic-to-rich-domain/README.md); crie um novo Value Object `Email` ou `Cpf` com testes |
| **2 — DDD Tático Completo** | Docs `03`, `04` | Rode [`examples/02-ddd-tactical-ecommerce/`](../examples/02-ddd-tactical-ecommerce/README.md); adicione regra de limite máximo de itens por pedido no Aggregate `Order` |
| **3 — Clean Architecture & Fronteiras** | Docs `05`, `06`, `07` | Estude [`examples/03-full-clean-ddd-marketplace/`](../examples/03-full-clean-ddd-marketplace/README.md); quebre propositalmente a Regra de Dependência importando `sqlite3` no `domain/` e veja `test_architecture_rules.py` barrar! |
| **4 — Extensibilidade Real (OCP/DIP)** | Docs `08`, `09` | Crie um novo adaptador (ex.: `InMemoryOrderRepository` ou nova política de frete) plugando no `composition_root.py` **sem alterar 1 linha do `domain/` ou `application/`** |

---

**Anterior:** [10 — Glossário Completo](10-glossario-termos-tecnicos-e-siglas.md) | **Voltar ao início:** [README](../README.md)
