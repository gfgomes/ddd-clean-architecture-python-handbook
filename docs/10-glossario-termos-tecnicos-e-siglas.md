# 10 — Glossário Completo: Termos Técnicos, Siglas e Acrônimos (Do Zero)

> **Guia pensado do zero:** todo termo técnico de arquitetura, DDD, finanças/e-commerce ou Python — e toda sigla usada neste handbook — está explicado aqui em linguagem simples e prática.

---

## Parte 1 — Dicionário de Termos Técnicos (A–Z)

### A – C
- **Acoplamento (*Coupling*):** grau de dependência entre dois módulos. Alto acoplamento significa que mudar um arquivo quebra outros 10 arquivos em cadeia.
- **Aggregate / Aggregate Root (Agregado e Raiz do Agregado):** grupo de Entidades e Value Objects tratados como **uma única fronteira de consistência transacional**, acessados de fora exclusivamente pela Raiz (ex.: `Order` controla seus `OrderItem`s).
- **Anti-Corruption Layer (Camada Anticorrupção):** adaptador na fronteira entre dois Bounded Contexts (ou entre seu sistema e uma API externa) que traduz modelos estranhos para a Linguagem Ubíqua do seu domínio, impedindo que a bagunça externa contamine seu código.
- **Asymmetric Marriage (Casamento Assimétrico):** expressão de Robert C. Martin sobre frameworks: você fica preso às convenções do framework, mas o framework pode mudar ou quebrar sem te consultar — por isso frameworks devem ficar na borda externa.
- **Bounded Context (Contexto Delimitado):** fronteira explícita onde cada termo de negócio tem **um único significado exato** (ex.: `Product` no Catálogo ≠ `SKU` no Estoque ≠ `SplitItem` em Pagamentos).
- **Chargeback:** estorno forçado pelo banco/emissor do cartão quando o comprador contesta a compra.
- **Coesão (*Cohesion*):** grau em que os elementos dentro de um mesmo módulo pertencem logicamente juntos e mudam pelos mesmos motivos.
- **Composition Root (Raiz de Composição / Main Component):** único arquivo na borda mais externa (`composition_root.py`) responsável por instanciar adaptadores concretos (banco, ACL, gateway) e injetá-los nos Use Cases.
- **Context Map (Mapa de Contextos):** diagrama que mostra todos os Bounded Contexts do sistema e o tipo de relacionamento entre eles (ACL, Customer/Supplier, Shared Kernel, Published Language, etc.).

### D – H
- **Dataclass (`@dataclass(frozen=True)`):** recurso nativo do Python para criar classes limpas e imutáveis sem código repetitivo — ideal para Value Objects, DTOs e Domain Events.
- **Dependency Rule (Regra de Dependência):** lei central da Clean Architecture: imports só apontam **de fora para dentro** (Adapters → Application → Domain). O domínio nunca importa banco, FastAPI ou frameworks.
- **Domain Event (Evento de Domínio):** fato imutável e nomeado no passado indicando algo importante que já ocorreu no negócio (`OrderPaymentConfirmed`, `RefundCommitted`).
- **Domain Service (Serviço de Domínio):** classe/função pura e sem estado em `domain/` para regras de negócio que envolvem mais de uma Entidade (ex.: `SplitCalculator`).
- **Entity (Entidade):** objeto de domínio com identidade própria que permanece a mesma mesmo quando seus dados mudam ao longo do tempo (`order_id`).
- **Escrow:** conta de retenção temporária onde o pagamento do comprador fica guardado até a entrega ser confirmada e passar o prazo de disputa antes do repasse ao vendedor.
- **Fake vs. Mock:** um **Fake** é uma implementação real simplificada em memória do `Protocol` (`InMemoryOrderRepository`); um **Mock** grava/verifica chamadas artificiais. Fakes geram testes muito menos frágeis.
- **Fitness Function (Teste de Arquitetura):** teste automatizado (ex.: via `ast` em Python) que verifica continuamente se o código continua respeitando regras arquiteturais como a Regra de Dependência.
- **Humble Object (Objeto Humilde):** padrão de Clean Architecture onde a camada colada em I/O (rota HTTP FastAPI, view, driver SQL) é mantida propositalmente fina e sem lógica de negócio, empurrando toda decisão para objetos puros e testáveis.

### I – P
- **Idempotência / Idempotency Key:** garantia de que executar a mesma operação 1 ou 10 vezes (ex.: reenvio de webhook de pagamento ou clique duplo no checkout) gera exatamente o mesmo resultado final sem duplicar cobrança ou baixa de estoque.
- **Imutabilidade:** propriedade de um objeto que não pode ser alterado após criado (`frozen=True`). Elimina efeitos colaterais ocultos e bugs de concorrência.
- **Invariante (*Invariant*):** regra de negócio que precisa ser verdadeira **em 100% dos momentos**, sem exceção (ex.: `available_qty >= 0`, `SUM(debits) === SUM(credits)`).
- **Ledger / Partida Dobrada (*Double-Entry*):** livro-razão financeiro imutável (somente inserção) onde toda movimentação possui débitos e créditos cuja soma é sempre igual. Estornos geram novos lançamentos compensatórios, nunca `UPDATE`/`DELETE`.
- **Main Sequence (Sequência Principal):** equilíbrio ideal entre Estabilidade e Abstração de componentes (evitando tanto a *Zona da Dor* quanto a *Zona da Inutilidade*).
- **Modelo Anêmico (*Anemic Domain Model*):** anti-pattern em que entidades são apenas estruturas de dados sem comportamento e toda lógica fica espalhada em serviços procedurais.
- **Monólito Modular:** sistema implantado em um único processo, mas organizado internamente em Bounded Contexts rigorosamente isolados (podendo virar microserviços no futuro se houver necessidade real).
- **Over-Engineering:** aplicar complexidade arquitetural exagerada onde um código simples resolveria melhor (ex.: DDD completo para CRUD trivial).
- **Overselling:** vender mais unidades de um produto do que existem em estoque devido a requisições simultâneas.
- **Policy & Level:** *Policy* são as regras de negócio; *Level* é a distância até o I/O. Políticas de alto nível (domínio) nunca dependem de detalhes de baixo nível (HTTP/SQL).
- **Port (`typing.Protocol`):** contrato/interface definido pelo domínio ou aplicação descrevendo *o que* ele precisa de fora (ex.: `OrderRepository`), sem saber *como* será implementado.

### R – W
- **Race Condition (Condição de Corrida):** bug de concorrência que ocorre quando duas requisições disputam o mesmo dado no mesmo instante (resolvido com `UPDATE ... WHERE` atômico ou lock transacional).
- **Repository (Repositório):** abstração de persistência com aparência de coleção em memória, criada **apenas para Aggregate Roots**.
- **Screaming Architecture:** arquitetura cuja estrutura de pastas "grita" o domínio do negócio (`checkout/`, `payments/`) em vez do framework (`fastapi/`, `sqlalchemy/`).
- **Subdomínio (Core / Supporting / Generic):** divisão do negócio por valor estratégico para decidir onde investir mais esforço de modelagem.
- **Ubiquitous Language (Linguagem Ubíqua):** vocabulário único compartilhado entre especialistas de negócio e o código-fonte.
- **Use Case (Caso de Uso / Application Service):** orquestrador de uma ação específica do usuário/sistema (ex.: `PlaceOrderUseCase`), recebendo um comando/DTO, acionando domínio e portas, e devolvendo um resultado/DTO.
- **Value Object (Objeto de Valor):** objeto imutável, sem identidade própria e definido apenas pelos seus valores (`Money`, `CouponCode`, `BasisPoints`).

---

## Parte 2 — Todas as Siglas e Acrônimos (A–Z)

| Sigla | Significado por Extenso | Contexto Prático neste Handbook |
| :--- | :--- | :--- |
| **ABC** | *Abstract Base Class* | Classe base abstrata clássica em Python (preferimos `typing.Protocol` por exigir zero herança) |
| **ACL** | *Anti-Corruption Layer* | Camada tradutora protegendo um Bounded Context contra modelos externos |
| **ADP** | *Acyclic Dependencies Principle* | Princípio de acoplamento: grafo de componentes sem ciclos |
| **API** | *Application Programming Interface* | Interface programática (HTTP/REST ou Testing API) |
| **AST** | *Abstract Syntax Tree* | Árvore sintática usada em `test_architecture_rules.py` para auditar imports em Python |
| **bps** | *Basis Points* (Pontos-Base) | 1/100 de 1% (`1200 bps = 12%`), permitindo cálculos de taxa em inteiros exatos |
| **BRL** | *Brazilian Real* (ISO 4217) | Código de moeda brasileira nos exemplos de `Money` |
| **CCP** | *Common Closure Principle* | Princípio de coesão: agrupar classes que mudam pelos mesmos motivos |
| **CEP** | *Código de Endereçamento Postal* | Código postal brasileiro (contexto de logística/frete) |
| **CI / CI/CD** | *Continuous Integration / Continuous Delivery* | Automação de testes e validação no GitHub Actions |
| **CLI** | *Command-Line Interface* | Execução via terminal (ex.: `python -m unittest`, `pytest`, `ruff`) |
| **CQRS** | *Command Query Responsibility Segregation* | Separação entre modelos de escrita (comandos/invariantes) e modelos de leitura (consultas) |
| **CRLF / LF** | *Carriage Return + Line Feed / Line Feed* | Padrões de quebra de linha Windows (`\r\n`) vs. Linux/macOS (`\n`) |
| **CRP** | *Common Reuse Principle* | Princípio de coesão: não obrigar consumidores a depender de código que não usam |
| **CRUD** | *Create, Read, Update, Delete* | Operações básicas de cadastro simples (onde DDD completo costuma ser desnecessário) |
| **DBA** | *Database Administrator* | Administrador de banco de dados (ator distinto do time de negócio no SRP) |
| **DDD** | *Domain-Driven Design* | Abordagem de modelagem de software centrada no domínio de negócio |
| **DIP** | *Dependency Inversion Principle* | "D" do SOLID: depender de abstrações (`Protocol`), não de concretos |
| **DTO** | *Data Transfer Object* | Objeto simples e imutável para cruzar fronteiras (Request/Response Models dos Use Cases) |
| **E2E** | *End-to-End* | Teste de ponta a ponta exercitando múltiplos contextos integrados |
| **HTTP** | *Hypertext Transfer Protocol* | Protocolo web usado na borda FastAPI |
| **I/O** | *Input / Output* | Operações externas (disco, banco, rede) isoladas nos adaptadores |
| **ISO** | *International Organization for Standardization* | Padrões internacionais (ex.: ISO 4217 para moedas `BRL`, `USD`) |
| **ISP** | *Interface Segregation Principle* | "I" do SOLID: interfaces pequenas e focadas por cliente |
| **JSON** | *JavaScript Object Notation* | Formato de payload da borda HTTP |
| **LSP** | *Liskov Substitution Principle* | "L" do SOLID: implementações devem honrar o contrato da abstração sem surpresas |
| **OCP** | *Open-Closed Principle* | "O" do SOLID: aberto para extensão (plugins), fechado para modificação |
| **OHS** | *Open Host Service* | Padrão de Context Map expondo API/contrato público bem definido |
| **OO / OOP** | *Object-Oriented Programming* | Paradigma que viabiliza polimorfismo seguro e inversão de dependência |
| **ORM** | *Object-Relational Mapping* | Mapeador objeto-relacional (ex.: SQLAlchemy — detalhe que deve ficar em `adapters/`) |
| **PDF** | *Portable Document Format* | Formato de documento (ex.: fatura/nota gerada por outro ator no SRP) |
| **PEP** | *Python Enhancement Proposal* | Proposta oficial de evolução da linguagem Python (ex.: PEP 544 = `typing.Protocol`) |
| **PL** | *Published Language* | Esquema compartilhado bem documentado usado na comunicação entre Bounded Contexts |
| **PR** | *Pull Request* | Pedido de revisão e merge no GitHub |
| **REP** | *Reuse/Release Equivalence Principle* | Princípio de coesão: unidade de reuso = unidade de release |
| **REST** | *Representational State Transfer* | Estilo arquitetural para APIs HTTP |
| **SaaS** | *Software as a Service* | Software contratado como serviço (ideal para subdomínios genéricos) |
| **SAP** | *Stable Abstractions Principle* | Princípio de acoplamento: módulos estáveis devem ser abstratos |
| **SDP** | *Stable Dependencies Principle* | Princípio de acoplamento: depender sempre na direção da estabilidade |
| **SEO** | *Search Engine Optimization* | Otimização para buscadores (atributo do contexto Catálogo, irrelevante em Estoque) |
| **SKU** | *Stock Keeping Unit* | Código único de item vendável no estoque |
| **SOLID** | *SRP, OCP, LSP, ISP, DIP* | Os 5 princípios clássicos de design orientado a objetos (Parte III de *Clean Architecture*) |
| **SQL** | *Structured Query Language* | Linguagem relacional usada no adaptador `sqlite_repository.py` |
| **SRP** | *Single Responsibility Principle* | "S" do SOLID: um módulo deve responder a um único ator/razão de mudança |
| **SSO** | *Single Sign-On* | Autenticação única (subdomínio genérico) |
| **TTL** | *Time To Live* | Tempo de expiração (ex.: reserva de carrinho de 15 minutos) |
| **UI** | *User Interface* | Interface de usuário (detalhe externo na Clean Architecture) |
| **UoW** | *Unit of Work* | Padrão que agrupa operações de persistência em uma única transação atômica |
| **UUID** | *Universally Unique Identifier* | Identificador único universal usado em pedidos e lançamentos contábeis |
| **VO** | *Value Object* | Abreviação de Objeto de Valor |

---

**Anterior:** [09 — Cookbook de Comandos e Fluxo Python](09-cookbook-comandos-e-fluxo-python.md) | **Próximo:** [11 — Fontes, Livros e Trilha de Estudo](11-fontes-livros-e-trilha-de-estudo.md)
