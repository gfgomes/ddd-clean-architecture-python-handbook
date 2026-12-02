# 05 — Princípios de Componentes, Coesão, Acoplamento e Fronteiras

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Parte IV (Caps. 12–14: *Component Principles*) e Parte V (Caps. 15–19 e 24: *Architecture, Independence, Boundaries, Policy & Level, Partial Boundaries*).

Se SOLID organiza **classes e funções**, os Princípios de Componentes organizam **pacotes, módulos e bibliotecas** (`src/checkout/`, `src/payments/`, pacotes PyPI internos).

---

## 1. Coesão de Componentes — Quais Classes Ficam Juntas? (Cap. 13)

Existem 3 princípios que puxam o arquiteto em direções opostas — o famoso **Triângulo de Tensão da Coesão**:

| Sigla | Princípio | Regra em Linguagem Simples |
| :--- | :--- | :--- |
| **REP** | *Reuse/Release Equivalence Principle* | Classes agrupadas em um componente devem ser versionadas e liberadas juntas com propósito coeso |
| **CCP** | *Common Closure Principle* *(SRP de pacotes)* | **Agrupe classes que mudam pelos mesmos motivos e ao mesmo tempo**; separe as que mudam por razões diferentes |
| **CRP** | *Common Reuse Principle* *(ISP de pacotes)* | **Não force usuários de um módulo a depender de coisas que não usam** (ex.: não obrigue o serviço de Logística a importar bibliotecas de PDF ou Gateway de Cartão) |

- **Início do projeto:** priorize **CCP** (velocidade de mudança — tudo de uma feature/contexto junto).
- **Conforme o sistema amadurece e é reutilizado por vários times:** balanceie com **REP** e **CRP** para evitar que qualquer mudança dispare rebuild/redeploy no ecossistema inteiro.

---

## 2. Acoplamento de Componentes — Como Módulos Dependem Entre Si? (Cap. 14)

### 2.1 ADP (*Acyclic Dependencies Principle*)
> *"O grafo de dependências entre componentes não pode conter ciclos."*

Se `checkout` importa `payments` e `payments` importa `checkout`, você não consegue testar, publicar nem evoluir nenhum dos dois isoladamente (o "efeito manhã seguinte").
- **Como quebrar um ciclo em Python:** use **DIP** (extraia um `Protocol` na fronteira) ou publique um **Domain Event** / crie um pequeno contrato compartilhado (OHS/Published Language).

### 2.2 SDP (*Stable Dependencies Principle*)
> *"Dependa na direção da estabilidade."*

Um módulo é **estável** quando muitos outros dependem dele (difícil de mudar) e **instável** quando ele depende de muitos outros (fácil de mudar).
Métrica de Instabilidade: $I = \frac{\text{Fan-out}}{\text{Fan-in} + \text{Fan-out}}$ (onde $I=0$ é máxima estabilidade e $I=1$ é máxima instabilidade).
- **Regra:** um módulo estável (`domain/`) **nunca** deve depender de um módulo instável (`adapters/web_fastapi.py`).

### 2.3 SAP (*Stable Abstractions Principle*)
> *"Um componente deve ser tão abstrato quanto for estável."*

- Se um módulo é muito estável ($I \approx 0$) mas totalmente concreto ($A \approx 0$), ele cai na **Zona da Dor (Zone of Pain)** — todo mundo depende dele e ele é rígido demais para estender (ex.: schema de banco acoplado em todo lugar).
- Se um módulo é muito abstrato ($A \approx 1$) e ninguém depende dele ($I \approx 1$), ele cai na **Zona da Inutilidade (Zone of Uselessness)** — interfaces que ninguém implementa.
- **Sequência Principal (Main Sequence):** o equilíbrio saudável fica onde módulos estáveis são ricos em abstrações/políticas (`domain/` + `Protocol`s) e módulos instáveis são concretos (`adapters/`, `web_fastapi.py`, `sqlite_repository.py`).

---

## 3. Fronteiras, Arquitetura de Plugins e Policy/Level (Caps. 15–19 & 24)

### O verdadeiro trabalho do arquiteto: **Manter opções abertas (Cap. 15)**
Uma boa arquitetura permite **adiar decisões de detalhes** (PostgreSQL vs. SQLite vs. DynamoDB, FastAPI vs. Flask vs. CLI, mensageria SQS vs. Kafka) o máximo possível — porque todas elas entram como **plugins** atrás de fronteiras!

### Policy e Level (Cap. 19)
Uncle Bob define **Nível (Level)** como a distância de uma política até as entradas e saídas (I/O):
- **Alto nível (mais longe do I/O):** regras puras de split de pagamento, conservação de centavos, invariantes de reserva de estoque.
- **Baixo nível (colado no I/O):** rotas HTTP FastAPI, queries SQLite/PostgreSQL, chamadas HTTP para Stripe.
- **Regra absoluta:** **dependências de código sempre apontam do baixo nível para o alto nível.**

### Fronteiras Parciais — Pragmatismo Contra Over-Engineering (Cap. 24)
Criar fronteiras completas (com DTOs de entrada, DTOs de saída, interfaces bilaterais e pacotes separados) em todo lugar desde o dia 1 custa caro. Uncle Bob propõe **3 formas de Fronteiras Parciais** quando você suspeita que vai precisar separar no futuro, mas ainda não precisa de microserviços:
1. **Pular o último passo (Monólito Modular):** construa o código com a mesma separação limpa de pastas e interfaces (`src/checkout/` e `src/payments/`), mas faça deploy no mesmo processo — é exatamente o padrão usado no nosso [`examples/03-full-clean-ddd-marketplace/`](../examples/03-full-clean-ddd-marketplace/README.md)!
2. **Fronteira Unidimensional (Strategy):** apenas 1 interface de saída (`PaymentGateway`) sem toda a cerimônia bidirecional.
3. **Facade:** uma classe simples concentrando chamadas a um subsistema que poderá ser extraído depois.

---

**Anterior:** [04 — Paradigmas e SOLID](04-clean-architecture-paradigmas-e-solid.md) | **Próximo:** [06 — Clean Architecture na Prática (Círculos, Humble Object, Main e Detalhes)](06-clean-architecture-na-pratica.md)
