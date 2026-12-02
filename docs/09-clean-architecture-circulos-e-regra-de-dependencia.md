# 09 — Clean Architecture: Os 4 Círculos e a Regra de Dependência

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Parte V (Caps. 20–23 & 26).

Chegamos ao coração visual da **Clean Architecture**! Se você entender **uma única regra** deste capítulo, já entendeu 80% do livro inteiro.

---

## 1. A Regra de Dependência (A Analogia da Cebola / Castelo)

Imagine um **castelo medieval com muralhas concêntricas**:
- No **centro mais protegido** mora o tesouro do reino: **as regras de negócio da empresa (`domain/`)**.
- Nas **muralhas de fora** ficam as estradas, pontes e portões: **FastAPI, SQLite, PostgreSQL, Stripe (`adapters/`, `web_fastapi.py`)**.

> **A Regra de Dependência (Lei nº 1 da Clean Architecture):**
> **As setas de `import` só podem apontar de FORA para DENTRO!**
> Quem está fora (`web_fastapi.py`, `sqlite_repository.py`) pode importar quem está dentro (`application/`, `domain/`).
> Quem está dentro (`domain/`) **JAMAIS** pode importar (nem sequer citar o nome de!) nada que esteja fora!

```mermaid
flowchart TB
    subgraph L4["4. Borda Externa — Frameworks & Banco (FastAPI · SQLite · HTTP)"]
        W["web_fastapi.py · sqlite_repository.py · payment_acl.py"]
    end
    subgraph L3["3. Application — Casos de Uso (Os Maestros)"]
        UC["CheckoutUseCase · CapturePaymentUseCase · RefundOrderUseCase"]
    end
    subgraph L1["1. Domain — Coração do Negócio (100% Python Puro!)"]
        DM["Money · Order · SplitCalculator · JournalEntry · Protocols"]
    end

    L4 -->|"PODE importar"| L3
    L3 -->|"PODE importar"| L1
```

---

## 2. Screaming Architecture — Pastas que "Gritam" o Negócio (Cap. 21)

Olhe para duas árvores de pastas e responda: **o que cada sistema faz?**

- **Ruim (grita o framework):**
  ```text
  src/
  ├── fastapi_routes/
  ├── pydantic_schemas/
  └── sqlalchemy_models/
  ```
  *Não dá para saber se é um hospital, um jogo ou um banco!*
- **Bom (grita o negócio — *Screaming Architecture*):**
  ```text
  src/
  ├── checkout/
  └── payments/
  ```
  *Na mesma hora você sabe que é um sistema de compras e pagamentos!*

---

## 3. Os 3 Padrões Práticos que Amarram Tudo

### A. Entities vs. Use Cases (Cap. 20)
- **Entities (`domain/`):** regras universais do negócio (*"estoque nunca fica negativo"*, *"débitos sempre igualam créditos"*).
- **Use Cases (`application/`):** o passo a passo de **1 ação do usuário** (*"finalizar checkout"*, *"estornar pedido"*). Eles recebem um pedido simples (**Command DTO**) e devolvem uma resposta simples (**Result DTO**).

### B. Humble Object ("Objeto Humilde" — Cap. 23)
Deixe a camada colada no FastAPI (`web_fastapi.py`) **tão simples e "burra" que quase não dá para errar**: ela só recebe o JSON, chama `checkout_use_case.execute(cmd)` e devolve o resultado. **Zero `if` de regra de negócio dentro da rota!**

### C. Main Component / Composition Root ("O Quadro de Energia" — Cap. 26)
Se o `CheckoutUseCase` não pode importar `SQLiteCheckoutAdapter`, **quem é que conecta os dois?**
Um **único arquivo na borda mais externa**, chamado **Composition Root** (`examples/03-full-clean-ddd-marketplace/src/composition_root.py`)! Ele é como o quadro elétrico da casa: é o único lugar que conhece todas as peças concretas, instancia cada uma e pluga tudo na hora de ligar o programa.

---

**Anterior:** [08 — Componentes e Fronteiras](08-componentes-coesao-acoplamento-e-fronteiras.md) | **Próximo:** [10 — Por Que Banco, Web e Frameworks São "Detalhes" (e o Perigo dos Microserviços)](10-banco-web-frameworks-e-microservicos.md)
