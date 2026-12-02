# 10 — Por Que Banco, Web e Frameworks São "Detalhes" (e Como Organizar Pastas)

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Cap. 27 (*Services*) e Parte VI (Caps. 30–34, incluindo o *Cap. 34 — The Missing Chapter* de Simon Brown).

Quando novatos ouvem *"o banco de dados é um detalhe"* pela primeira vez, parece loucura (*"como assim, tudo vai pro banco!"*). Vamos explicar em português super claro o que Uncle Bob realmente quis dizer!

---

## 1. "O Banco de Dados É um Detalhe" (Cap. 30)

Isso **não** significa que o banco não é importante. Significa que **as regras do seu negócio não pertencem ao SQLite nem ao PostgreSQL**:
- Se o banco fosse trocado de SQLite para PostgreSQL (ou salvo em arquivos em memória nos testes), a regra *"não vender mais tênis do que existe em estoque"* continua **exatamente igual**!
- Por isso, no nosso exemplo, `CheckoutOrder` não herda de nenhuma classe de banco — o SQL fica isolado em `sqlite_repository.py`.

---

## 2. "A Web É um Detalhe" (Cap. 31)

Seu sistema de Marketplace não precisa existir **só** como página web ou API REST:
- Hoje o cliente chama via **FastAPI** (`web_fastapi.py`).
- Amanhã o time pode chamar o **mesmo `CheckoutUseCase`** por um robô de fila (SQS/RabbitMQ) ou por um comando de terminal!
- Como a regra não está presa na rota HTTP, você reaproveita 100% do código sem copiar nada.

---

## 3. "Frameworks São Detalhes — O Casamento Assimétrico" (Cap. 32)

> **Analogia:** Uncle Bob chama usar um framework espalhado pelo código inteiro de **"Casamento Assimétrico"** — você promete fidelidade eterna ao framework (colocando decorators e heranças dele em 100 arquivos), mas o framework pode mudar de versão e quebrar tudo sem pedir sua permissão!

**Como usar FastAPI e Pydantic do jeito inteligente:**
- Use **FastAPI** e **Pydantic** com força total **na porta de entrada (`web_fastapi.py`)** para validar JSON HTTP e gerar documentação automática (`/docs`).
- Mantenha **`domain/` e `application/` 100% em Python puro (`dataclasses`, `Protocol`)**. Você ganha toda a produtividade do framework sem ficar refém dele!

---

## 4. A Armadilha dos Microserviços ("The Kitty Problem" — Cap. 27)

Muita gente acha que *"quebrar o sistema em 10 microserviços deixa a arquitetura limpa"*. **Mentira perigosa!**
- Se 4 microserviços dependem dos mesmos campos internos e toda vez que você muda 1 coluna precisa atualizar e fazer deploy dos 4 juntos, você **não desacoplou nada** — só trocou chamadas rápidas em Python por chamadas lentas de rede!
- **Conselho de ouro:** comece organizando fronteiras limpas **dentro do mesmo repositório** (Monólito Modular: `src/checkout/` + `src/payments/` + `payment_acl.py`). Só separe em servidores diferentes quando tiver necessidade real de escala ou times independentes.

---

## 5. Qual Jeito de Organizar Pastas Escolher? (Cap. 34 — Simon Brown)

| Jeito de Organizar | Pastas | Bom ou Ruim? |
| :--- | :--- | :--- |
| **1. Por Camada Global** | `routes/`, `services/`, `repositories/` na raiz | **Fica bagunçado rápido** quando o projeto cresce (1 feature espalhada em 5 pastas) |
| **2. Por Feature (Vertical Slice)** | `features/create_product.py`, `features/sales_report.py` | **Ótimo para projetos simples/backoffice** (veja o [repo parceiro](https://github.com/gfgomes/pragmatic-architecture-alternatives-python)!) |
| **3. Por Bounded Context + Clean Layers** *(Usado aqui!)* | `src/checkout/{domain,application,adapters}` + `src/payments/{domain,application,adapters}` | **Padrão ouro para domínios complexos:** junta o melhor do DDD + Clean Architecture! |

---

**Anterior:** [09 — Os 4 Círculos e a Regra de Dependência](09-clean-architecture-circulos-e-regra-de-dependencia.md) | **Próximo:** [11 — Tour Guiado no Nosso Marketplace Real em Python](11-juntando-ddd-e-clean-architecture-em-python.md)
