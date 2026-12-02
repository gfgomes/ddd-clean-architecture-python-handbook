# 14 — Glossário Completo: Termos Técnicos, Siglas e Acrônimos (Do Zero)

> **Guia pensado do zero:** toda palavra técnica em inglês ou jargão de DDD, Clean Architecture, finanças/e-commerce ou Python — e toda sigla usada neste handbook — está explicada aqui em linguagem fácil e direta.

---

## Parte 1 — Dicionário de Termos Técnicos (A–Z)

### A – C
- **Acoplamento (*Coupling*):** quanto um pedaço do código está "grudado" no outro. Alto acoplamento significa que mudar 1 arquivo quebra outros 10 sem querer.
- **Aggregate / Aggregate Root (Agregado e Raiz do Agregado):** analogia do **carro com pedais únicos** — um conjunto de objetos protegidos por uma única porta de entrada (`Order`), garantindo que ninguém quebre suas regras internas.
- **Anti-Corruption Layer (Camada Anticorrupção):** analogia do **tradutor na alfândega** — 1 arquivo na fronteira (`payment_acl.py`) que traduz um sistema externo para a língua do seu domínio, evitando sujeira no seu código.
- **Asymmetric Marriage (Casamento Assimétrico):** expressão de Robert C. Martin sobre frameworks: você fica preso ao framework se espalhá-lo pelo código todo, mas o framework pode mudar sem pedir licença. Solução: mantenha FastAPI/Pydantic só na borda.
- **Bounded Context (Contexto Delimitado):** departamento isolado onde cada palavra tem **um único significado claro** (ex.: "Produto" no Catálogo tem foto e descrição; em Pagamentos só tem vendedor e valor).
- **Chargeback:** estorno forçado pelo banco do cartão quando o comprador contesta uma compra.
- **Coesão (*Cohesion*):** analogia da **caixa de ferramentas** — guardar juntos os arquivos que mudam pelos mesmos motivos.
- **Composition Root (Raiz de Composição / Main Component):** analogia do **quadro de energia da casa** (`composition_root.py`) — único arquivo que conhece as implementações concretas e pluga tudo na hora de ligar o programa.
- **Context Map (Mapa de Contextos):** desenho que mostra todos os Bounded Contexts da empresa e como eles se comunicam.

### D – H
- **Dataclass (`@dataclass(frozen=True)`):** recurso nativo do Python para criar classes limpas e imutáveis com poucas linhas — perfeito para Value Objects, DTOs e Eventos.
- **Dependency Rule (Regra de Dependência):** lei nº 1 da Clean Architecture: `import`s só apontam **de fora para dentro** (Adapters → Application → Domain). O domínio nunca importa banco nem FastAPI.
- **Domain Event (Evento de Domínio):** analogia do **post-it no mural** — registro imutável, sempre no passado (`OrderPaymentConfirmed`), avisando que algo importante aconteceu.
- **Domain Service (Serviço de Domínio):** especialista puro em `domain/` para contas/regras que não pertencem a uma única Entidade (ex.: `SplitCalculator`). Nunca acessa banco!
- **Entity (Entidade):** analogia da **pessoa com CPF** — objeto com identidade única (`order_id`) que muda de estado ao longo do tempo e protege suas próprias regras.
- **Escrow:** conta de retenção temporária onde o dinheiro do pagamento fica guardado até a entrega ser confirmada antes de ir para o vendedor.
- **Fake vs. Mock:** **Fake** é um simulador simples de verdade em memória (`InMemoryOrderRepository`); **Mock** é um boneco de papelão que só finge respostas e gera testes frágeis.
- **Fitness Function (Robô Fiscal de Arquitetura):** teste automatizado (`test_architecture_rules.py`) que audita o código via `ast` e falha o CI se alguém quebrar a Regra de Dependência.
- **Humble Object (Objeto Humilde):** camada propositalmente fina e "burra" colada na web ou no banco (`web_fastapi.py`), sem nenhuma regra de negócio dentro.

### I – P
- **Idempotência / Idempotency Key:** garantia de que clicar 2 vezes em "Pagar" ou receber o mesmo webhook 3 vezes produz o mesmo resultado de executar **1 única vez**, sem cobrar nem baixar estoque em dobro.
- **Imutabilidade:** analogia do **extrato bancário escrito à caneta** — um objeto criado com `frozen=True` nunca muda; qualquer mudança gera um novo objeto, eliminando bugs de concorrência.
- **Invariante (*Invariant*):** regra inegociável que precisa ser verdadeira **100% do tempo** (ex.: estoque nunca negativo; soma de débitos sempre igual à soma de créditos).
- **Ledger / Partida Dobrada (*Double-Entry*):** livro-razão financeiro que só permite **adicionar** lançamentos (nunca apagar nem editar) onde `SUM(débitos) === SUM(créditos)`.
- **Main Sequence (Sequência Principal):** equilíbrio saudável entre estabilidade e abstração de componentes.
- **Modelo Anêmico (*Anemic Domain Model*):** erro de criar classes que só guardam dados sem nenhuma regra dentro, jogando todos os `if`s em serviços gigantes.
- **Monólito Modular:** sistema rodando em 1 único servidor/processo, mas organizado por dentro em módulos isolados com fronteiras limpas (pronto para virar microserviço só se um dia precisar).
- **Over-Engineering:** construir um prédio de 20 andares para uma barraca de limonada — complicar demais um problema simples.
- **Overselling:** vender mais unidades do que existem em estoque por causa de compras simultâneas.
- **Port (`typing.Protocol`):** analogia da **tomada padrão** — contrato definido pelo domínio dizendo *quais métodos* ele precisa, sem se importar *quem* vai implementar.

### R – W
- **Race Condition (Condição de Corrida):** bug quando duas requisições chegam no mesmo milissegundo e disputam o mesmo dado (evitado no SQL com `UPDATE ... WHERE available_qty >= ?`).
- **Repository (Repositório):** analogia da **prateleira de caixas inteiras** — guarda e busca apenas **Aggregate Roots** (`OrderRepository`).
- **Screaming Architecture:** pastas que "gritam" o assunto do negócio (`checkout/`, `payments/`) em vez do nome do framework (`fastapi/`, `sqlalchemy/`).
- **Subdomínio (Core / Supporting / Generic):** dividir a empresa entre o que é coração secreto (*Core*), o que é apoio (*Supporting*) e o que pode comprar pronto (*Generic*).
- **Ubiquitous Language (Linguagem Ubíqua):** usar exatamente os mesmos termos de negócio nas reuniões e nos nomes de classes/métodos em Python.
- **Use Case (Caso de Uso / Application Service):** analogia do **maestro** — coordena 1 ação do usuário chamando domínio, repositórios e eventos.
- **Value Object (Objeto de Valor):** analogia da **nota de R$ 50** — objeto imutável, sem `id`, autovalidado e definido só pelos seus valores (`Money`).

---

## Parte 2 — Todas as Siglas e Acrônimos (A–Z)

| Sigla | Significado por Extenso | Explicação Simples |
| :--- | :--- | :--- |
| **ABC** | *Abstract Base Class* | Classe abstrata tradicional do Python (aqui preferimos `typing.Protocol`) |
| **ACL** | *Anti-Corruption Layer* | Tradutor na fronteira entre dois contextos ou API externa |
| **ADP** | *Acyclic Dependencies Principle* | Regra que proíbe ciclos de `import` (`A` importa `B` e `B` importa `A`) |
| **API** | *Application Programming Interface* | Porta de comunicação programática entre sistemas |
| **AST** | *Abstract Syntax Tree* | Leitura estruturada do código Python usada pelo nosso "robô fiscal" de arquitetura |
| **bps** | *Basis Points* (Pontos-Base) | 1/100 de 1% (`1200 bps = 12%`), permitindo contas financeiras só com inteiros |
| **BRL** | *Brazilian Real* (ISO 4217) | Código oficial do Real brasileiro |
| **CCP** | *Common Closure Principle* | Regra de coesão: agrupe arquivos que mudam pelos mesmos motivos |
| **CEP** | *Código de Endereçamento Postal* | Código postal brasileiro |
| **CI / CI/CD** | *Continuous Integration / Continuous Delivery* | Robô no GitHub Actions que roda todos os testes a cada push |
| **CLI** | *Command-Line Interface* | Uso via terminal de texto |
| **CQRS** | *Command Query Responsibility Segregation* | Separar modelos de escrita (regras rígidas) de modelos de leitura (relatórios rápidos) |
| **CRLF / LF** | *Carriage Return + Line Feed / Line Feed* | Quebras de linha Windows (`\r\n`) vs. Linux/macOS (`\n`) |
| **CRP** | *Common Reuse Principle* | Regra de coesão: não obrigue ninguém a importar código que não usa |
| **CRUD** | *Create, Read, Update, Delete* | Cadastro básico de criar, ler, atualizar e apagar |
| **DBA** | *Database Administrator* | Administrador de banco de dados |
| **DDD** | *Domain-Driven Design* | Design de software guiado pelo domínio de negócio |
| **DIP** | *Dependency Inversion Principle* | "D" do SOLID: depender de abstrações (`Protocol`), não de concretos |
| **DTO** | *Data Transfer Object* | Pacotinho simples de dados (Command / Result) que entra e sai dos Use Cases |
| **E2E** | *End-to-End* | Teste de ponta a ponta atravessando vários módulos juntos |
| **HTTP** | *Hypertext Transfer Protocol* | Protocolo da web usado pelo FastAPI |
| **I/O** | *Input / Output* | Conversa com mundo externo (banco, disco, rede) |
| **ISO** | *International Organization for Standardization* | Padrões internacionais (como moedas `BRL`, `USD`) |
| **ISP** | *Interface Segregation Principle* | "I" do SOLID: interfaces pequenas e focadas |
| **JSON** | *JavaScript Object Notation* | Formato de texto enviado e recebido por APIs web |
| **LSP** | *Liskov Substitution Principle* | "L" do SOLID: substitutos devem honrar o contrato sem surpresas |
| **MVP** | *Minimum Viable Product* | Primeira versão mínima do produto para validar a ideia rápido |
| **OCP** | *Open-Closed Principle* | "O" do SOLID: estender criando código novo sem remendar código velho |
| **OHS** | *Open Host Service* | Contrato público documentado oferecido por um Bounded Context |
| **OO / OOP** | *Object-Oriented Programming* | Orientação a Objetos (viabiliza polimorfismo / arquitetura de plugins) |
| **ORM** | *Object-Relational Mapping* | Biblioteca que liga classes a tabelas SQL (ex.: SQLAlchemy) |
| **PDF** | *Portable Document Format* | Formato de documento (ex.: fatura) |
| **PEP** | *Python Enhancement Proposal* | Proposta oficial do Python (`PEP 544` = `typing.Protocol`) |
| **PL** | *Published Language* | Formato padrão de eventos/mensagens compartilhado entre contextos |
| **PR** | *Pull Request* | Pedido de revisão de código no GitHub |
| **REP** | *Reuse/Release Equivalence Principle* | Regra de coesão: unidade de reuso = unidade de versão/release |
| **REST** | *Representational State Transfer* | Estilo padrão de APIs HTTP |
| **SaaS** | *Software as a Service* | Ferramenta pronta contratada como serviço |
| **SAP** | *Stable Abstractions Principle* | Módulos estáveis devem ser abstratos (`Protocol`s / políticas) |
| **SDP** | *Stable Dependencies Principle* | Depender sempre na direção do mais estável |
| **SEO** | *Search Engine Optimization* | Otimização de páginas para buscadores (Google) |
| **SKU** | *Stock Keeping Unit* | Código único de cada produto no estoque |
| **SOLID** | *SRP, OCP, LSP, ISP, DIP* | Os 5 princípios clássicos de design (Cap. 07) |
| **SQL** | *Structured Query Language* | Linguagem de banco de dados relacional |
| **SRP** | *Single Responsibility Principle* | "S" do SOLID: 1 classe/módulo responde a apenas 1 ator/departamento |
| **SSO** | *Single Sign-On* | Login único corporativo |
| **TTL** | *Time To Live* | Tempo de validade/expiração (ex.: reserva de 15 minutos) |
| **UI** | *User Interface* | Tela/interface visual (detalhe externo) |
| **UoW** | *Unit of Work* | Agrupamento de operações de banco em 1 transação atômica |
| **UUID** | *Universally Unique Identifier* | Código identificador único gerado automaticamente |
| **VO** | *Value Object* | Abreviação de Objeto de Valor |

---

**Anterior:** [13 — Cookbook de Comandos Python](13-cookbook-comandos-e-fluxo-python.md) | **Próximo:** [15 — Fontes, Livros e Trilha de Estudo em 4 Sprints](15-fontes-livros-e-trilha-de-estudo.md)
