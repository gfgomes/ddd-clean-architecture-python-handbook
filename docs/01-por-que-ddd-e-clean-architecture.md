# 01 — Por que DDD e Clean Architecture? (Começando do Zero)

> **Fontes base deste capítulo:**
> - Robert C. Martin — *Clean Architecture*, Parte I (Cap. 1 *What Is Design and Architecture?* e Cap. 2 *A Tale of Two Values*)
> - Eduard Ghergu, Ph.D. — *Domain-Driven Design: A Pragmatic Approach* (*Why Domain-Driven Design?*)

---

## 1. O Mito de "Design vs. Arquitetura"

Robert C. Martin derruba logo no Capítulo 1 um mito muito comum: não existe uma linha dura separando "arquitetura" (alto nível) de "design" (baixo nível). As decisões de baixo nível (nomes de classes, quem importa quem, onde fica uma regra de desconto) sustentam diretamente a arquitetura de alto nível.

> **O objetivo real da arquitetura de software (Uncle Bob):** minimizar o esforço humano necessário para **construir e manter** o sistema ao longo de toda a sua vida útil.

Se a cada nova feature o time precisa de mais pessoas e mais semanas para entregar menos código — enquanto o número de bugs cresce —, a arquitetura degradou.

---

## 2. Os Dois Valores do Software e a Matriz de Eisenhower

Todo software oferece **dois valores** distintos aos stakeholders:

1. **Comportamento (Behavior):** fazer o que o negócio pediu *hoje* (fechar um pedido, aplicar cupom, cobrar no cartão).
2. **Arquitetura (Soft-ware = "fácil de mudar"):** permitir que o software continue fácil de alterar *amanhã*, quando as regras de negócio mudarem.

Usando a **Matriz de Eisenhower** (Cap. 2 de *Clean Architecture*):

| | **Urgente** | **Não Urgente** |
| :--- | :--- | :--- |
| **Importante** | Bugs em produção / regras críticas hoje | **Arquitetura limpa & modelagem do domínio** |
| **Não Importante** | Pedidos barulhentos sem impacto real | Perfumaria técnica |

- **Comportamento** é urgente, mas nem sempre mais importante que a capacidade de mudar.
- **Arquitetura** raramente parece "urgente" hoje, mas é **sempre importante**.
- **Regra de ouro de Uncle Bob:** um programa que funciona hoje mas é impossível de mudar vai morrer quando o negócio evoluir; um programa que tem um bug hoje mas é fácil de mudar sobrevive por décadas.

---

## 3. O que Cada Disciplina Resolve (e Como Elas se Completam)

Muita gente confunde **DDD (Domain-Driven Design)** com **Clean Architecture**. Elas **não competem** — elas resolvem problemas ortogonais:

```mermaid
flowchart LR
    subgraph DDD["DDD — O QUÊ modelar (Complexidade de Negócio)"]
        D1["Linguagem Ubíqua<br/>(Negócio e Código falam igual)"]
        D2["Bounded Contexts<br/>(Checkout ≠ Pagamentos ≠ Catálogo)"]
        D3["Modelo Rico<br/>(Value Objects, Aggregates, Eventos)"]
    end

    subgraph CA["Clean Architecture — COMO estruturar (Controle de Dependências)"]
        C1["Regra de Dependência<br/>(Tudo aponta para o Domínio)"]
        C2["Fronteiras e Plugins<br/>(Banco, Web e Frameworks são Detalhes)"]
        C3["Testabilidade Total<br/>(Testar regras sem subir servidor/DB)"]
    end

    DDD -->|"Define o coração do sistema"| CA
    CA -->|"Protege o domínio contra frameworks e banco"| DDD
```

- **DDD** (Eduard Ghergu / Eric Evans) responde: *"Como entender um negócio complexo (como um E-Commerce com estoque, cupons, split e estornos) e transformar essas regras em um modelo fiel que não vira um espaguete?"*
- **Clean Architecture** (Robert C. Martin) responde: *"Como organizar camadas, pacotes e interfaces para que o banco de dados, o FastAPI, o Redis ou o gateway de pagamento sejam plugins substituíveis que nunca contaminam o domínio?"*

---

## 4. Pragmatismo: Quando NÃO Usar DDD Completo nem Clean Architecture Pesada

Seguindo a linha pragmática de Eduard Ghergu (*Domain-Driven Design: A Pragmatic Approach*):

| Tipo de Projeto / Subdomínio | Abordagem Recomendada | Por quê? |
| :--- | :--- | :--- |
| **CRUD simples** (cadastro de estados, tabelas auxiliares, backoffice trivial) | Transaction Script / FastAPI + SQL direto simples | DDD tático completo aqui é *over-engineering* caro sem retorno |
| **Protótipo descartável** (validar hipótese em 3 dias) | Código simples bem modularizado | Otimize velocidade de aprendizado; refatore se virar produto |
| **Core Domain complexo** (Checkout anti-overselling, Precificação, Split/Ledger de Marketplace, Antifraude) | **DDD Estratégico + Tático + Clean Architecture** | Regras mudam toda semana e erros custam dinheiro real — aqui o investimento se paga em dobro |

> **Regra pragmática:** você não precisa aplicar DDD tático pesado em 100% do sistema. Aplique forte no **Core Domain** (onde a empresa ganha dinheiro e tem complexidade real) e mantenha simples nos subdomínios de apoio/genéricos!

---

**Próximo capítulo:** [02 — DDD Estratégico: Domínio, Linguagem Ubíqua e Bounded Contexts](02-ddd-estrategico.md)
