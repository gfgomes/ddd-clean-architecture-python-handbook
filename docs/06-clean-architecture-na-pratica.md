# 06 — Clean Architecture na Prática (Círculos, Detalhes e Organização de Pacotes)

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Parte V (Caps. 20–23, 25–28) e Parte VI (Caps. 30–34, incluindo o famoso *Capítulo 34 — The Missing Chapter* de Simon Brown).

---

## 1. A Regra de Dependência (The Dependency Rule — Cap. 22)

O coração da Clean Architecture cabe em **uma única frase**:

> **Dependências de código-fonte só podem apontar para DENTRO — das camadas externas (detalhes) para as camadas internas (políticas de negócio). Nada em um círculo interno pode sequer mencionar o nome de algo declarado em um círculo externo.**

```mermaid
flowchart TB
    subgraph L4["4. Frameworks & Drivers (Mais Externo — Detalhes)"]
        W["FastAPI / Uvicorn · SQLite / PostgreSQL · Stripe HTTP · CLI"]
    end
    subgraph L3["3. Interface Adapters (Tradutores & Humble Objects)"]
        AD["Controllers · Presenters · SQLiteOrderRepository · PaymentACL"]
    end
    subgraph L2["2. Application Business Rules (Use Cases)"]
        UC["CheckoutUseCase · CapturePaymentUseCase · RefundOrderUseCase"]
    end
    subgraph L1["1. Enterprise Business Rules (Domain / Entities / VOs)"]
        DM["Order · StockReservation · Money · SplitCalculator · JournalEntry · Protocols"]
    end

    L4 --> L3 --> L2 --> L1
```

### Entidades vs. Casos de Uso (Cap. 20)
- **Entities (Círculo 1 — Regras Críticas da Empresa):** regras que continuariam válidas mesmo se o sistema nem fosse automatizado (ex.: *estoque não pode ficar negativo*, *débitos sempre igualam créditos*, *dinheiro em centavos inteiros*).
- **Use Cases (Círculo 2 — Regras Específicas da Aplicação):** orquestram o fluxo de entrada/saída de uma funcionalidade específica da aplicação (ex.: *"ao finalizar checkout, reserve o estoque, cobre via ACL e grave o pedido"*). Usam **Request Models** e **Response Models** (DTOs simples) — nunca devolvem `Request` do FastAPI nem linhas cruas do SQLAlchemy!

---

## 2. Screaming Architecture — A Arquitetura que "Grita" o Negócio (Cap. 21)

Se você olha para a planta baixa de um prédio, ela "grita" *Hospital*, *Biblioteca* ou *Casa* — não *"Tijolos e Cimento"*.
Do mesmo modo, ao abrir seu repositório Python, as pastas de topo devem gritar **`checkout/`**, **`payments/`**, **`inventory/`** — e **não** `fastapi_routes/`, `pydantic_models/`, `sqlalchemy_tables/`!

---

## 3. Humble Object, Presenters e Main Component (Caps. 23 & 26)

### Humble Object Pattern (Cap. 23)
Separe o comportamento em duas classes:
- **Objeto Testável (Rico):** contém toda a lógica de decisão/formatação (fácil de testar em milissegundos sem servidor).
- **Humble Object (Humilde / Fino):** a borda colada em UI, HTTP ou banco de dados — tão fina e burra que quase não tem lógica (ex.: a função de rota FastAPI que apenas valida o JSON de entrada, chama `use_case.execute(request)` e retorna o status HTTP!).

### O Main Component / Composition Root (Cap. 26)
> *"Main é o detalhe mais baixo e mais sujo de todos — o ponto de entrada que cria todas as fábricas, conecta o banco, pluga os adaptadores concretos nos Use Cases e passa o controle para o sistema."*

No nosso exemplo completo, esse papel é desempenhado por [`examples/03-full-clean-ddd-marketplace/src/composition_root.py`](../examples/03-full-clean-ddd-marketplace/src/composition_root.py). **Nenhum outro arquivo de negócio instancia `SQLiteOrderRepository` ou `FastAPI`!**

---

## 4. A Falácia dos Microserviços ("The Kitty Problem" — Cap. 27)

Uncle Bob desmonta dois mitos perigosos sobre microserviços:
1. **Serviços NÃO garantem desacoplamento:** se dois serviços compartilham acoplamento de dados (mudou 1 campo no `Order` e teve que alterar 4 serviços juntos), você só trocou chamadas de função rápidas por chamadas de rede lentas e frágeis!
2. **Arquitetura vem das Fronteiras, não do processo de deploy:** projete **componentes bem desacoplados** dentro do código primeiro; transformar um componente em microserviço depois vira uma mera decisão de deploy, não uma reescrita.

---

## 5. Banco de Dados, Web e Frameworks São Detalhes (Caps. 30–32)

- **Banco de dados é um detalhe (Cap. 30):** o modelo de domínio não é o schema de tabelas relacionais; o banco é apenas um mecanismo de persistência plugável atrás de um `Repository` (`Protocol`).
- **A Web é um detalhe (Cap. 31):** HTTP/REST/GraphQL/CLI são apenas mecanismos de entrega (*delivery mechanisms*). Seu caso de uso de Checkout deve rodar igual via FastAPI, via CLI ou via worker de fila!
- **Frameworks são detalhes — o "Casamento Assimétrico" (Cap. 32):** você assume um compromisso enorme com o framework (ele exige herdar classes, decorators e injeção proprietária por todo o código), mas o framework não assume nenhum compromisso com você. **Regra:** mantenha FastAPI, Pydantic HTTP schemas e SQLAlchemy **confinados à borda externa (`adapters/` e `web_fastapi.py`)**.

---

## 6. Como Organizar Pastas na Prática? (Cap. 34 — *The Missing Chapter*)

Simon Brown compara 4 formas de organizar código:

| Estilo | Estrutura | Veredito Profissional |
| :--- | :--- | :--- |
| **1. Package by Layer** | `controllers/`, `services/`, `repositories/` na raiz | **Evite em sistemas médios/grandes:** obriga tudo a ser público e espalha uma única feature por 5 pastas |
| **2. Package by Feature** | `checkout/`, `payments/` com tudo dentro | Melhor coesão, mas ainda pode misturar banco e domínio sem disciplina |
| **3. Ports and Adapters** | `domain/`, `application/`, `adapters/` | Excelente para 1 Bounded Context pequeno/médio |
| **4. Package by Component / Bounded Context + Clean Layers** *(Recomendado!)* | `src/checkout/{domain,application,adapters}` + `src/payments/{domain,application,adapters}` | **Padrão Ouro:** combina *Screaming Architecture* + *Bounded Contexts* do DDD + *Regra de Dependência* verificada por teste de arquitetura! |

---

**Anterior:** [05 — Princípios de Componentes e Fronteiras](05-principios-de-componentes-e-fronteiras.md) | **Próximo:** [07 — Juntando DDD + Clean Architecture em Python (Visão Pé no Chão)](07-juntando-ddd-e-clean-architecture-em-python.md)
