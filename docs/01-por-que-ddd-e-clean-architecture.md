# 01 — Por Que DDD e Clean Architecture Existem?

> **Fontes base deste capítulo:** Robert C. Martin (*Clean Architecture*, Caps. 1–2) e Eduard Ghergu, Ph.D. (*Domain-Driven Design: A Pragmatic Approach*, *Why DDD?*).

---

## 1. O Problema que Todo Projeto Sofre Depois de 6 Meses

No primeiro mês de um projeto, programar é fácil e rápido. No sexto mês, algo estranho começa a acontecer:
- Você mexe no cálculo de desconto e **quebra o relatório de estoque**.
- O time dobra de tamanho, mas as entregas ficam **mais lentas** e cheias de bugs.
- Ninguém tem coragem de encostar no arquivo `checkout.py` de 1.800 linhas.

**Por que isso acontece?** Porque o código funcionou *hoje*, mas ninguém pensou em deixá-lo **fácil de mudar amanhã**.

> **O objetivo real da arquitetura de software (Robert C. Martin):** diminuir o esforço humano para construir **e manter** o sistema ao longo do tempo.

---

## 2. Os Dois Valores do Software (A Analogia do Carro)

Todo programa tem **2 valores** (Cap. 2 de *Clean Architecture*):

1. **Comportamento (fazer o que o cliente pediu hoje):** é como o motor do carro ligar e andar.
2. **Arquitetura (ser fácil de mudar amanhã):** é como conseguir trocar o pneu ou o óleo sem precisar desmontar o motor inteiro!

Na **Matriz de Eisenhower** (Urgente × Importante):
- **Comportamento** parece sempre *urgente* ("o cliente quer para sexta-feira!").
- **Arquitetura** quase nunca parece *urgente*, mas é **sempre importante**.
- **Lição prática:** um programa que funciona hoje mas é impossível de mudar morre na primeira grande mudança de mercado; um programa com um bug hoje mas bem organizado você conserta em 10 minutos!

---

## 3. O Que Cada Um Faz (DDD × Clean Architecture)

Muita gente acha que DDD e Clean Architecture são concorrentes. Na verdade eles são **parceiros perfeitos**:

```mermaid
flowchart LR
    subgraph DDD["DDD = O QUÊ modelar (Regras do Negócio)"]
        D1["Falar a mesma língua do negócio"]
        D2["Separar áreas diferentes (Checkout ≠ Pagamentos)"]
        D3["Proteger dinheiro e estoque dentro de objetos seguros"]
    end

    subgraph CA["Clean Architecture = COMO proteger (Estrutura)"]
        C1["Regras no centro, Banco/Web/FastAPI na borda"]
        C2["Trocar banco ou API sem quebrar o negócio"]
        C3["Testar tudo em milissegundos sem servidor"]
    end

    DDD -->|"Define o coração do sistema"| CA
    CA -->|"Blinda o coração contra frameworks"| DDD
```

---

## 4. A Regra de Ouro do Pragmatismo (Eduard Ghergu)

**Você NÃO precisa usar DDD + Clean Architecture em 100% do sistema!**
- Para telas simples de cadastro (CRUD), use os padrões simples do repositório parceiro ([`pragmatic-architecture-alternatives-python`](https://github.com/gfgomes/pragmatic-architecture-alternatives-python)).
- Guarde DDD + Clean Architecture para o **coração complexo** onde erros custam caro (ex.: Checkout, Estoque Concorrente, Split de Pagamentos e Ledger Contábil).

---

**Anterior:** [00 — Começando do Zero](00-comecando-do-absoluto-zero.md) | **Próximo:** [02 — DDD Estratégico: Domínios, Linguagem e Bounded Contexts](02-ddd-estrategico-dominios-e-contextos.md)
