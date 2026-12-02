# 02 — DDD Estratégico: Domínio, Linguagem Ubíqua e Bounded Contexts

> **Fonte base:** Eduard Ghergu, Ph.D. — *Domain-Driven Design: A Pragmatic Approach* (*Domain-Driven Design Building Blocks*: Domain, Model, Ubiquitous Language, Bounded Context / Context Maps, e *The E-Commerce Domain-Driven Design Sample*).

> **Erro nº 1 de quem aprende DDD:** pular direto para código (Entities, Repositories, Value Objects) e ignorar o **DDD Estratégico**. Sem fronteiras claras de contexto, até o código mais limpo vira um "monólito em bola de lama distribuído".

---

## 1. Domínio, Modelo e Subdomínios

- **Domínio (Domain):** a esfera de conhecimento e atividade real onde o negócio opera (no nosso handbook: **E-Commerce e Marketplace**).
- **Modelo (Model):** uma abstração simplificada e intencional do domínio — nunca tenta copiar o mundo real inteiro, apenas o que resolve o problema daquele contexto.
- **Subdomínios (classificação estratégica de investimento):**

| Tipo de Subdomínio | O que é no nosso E-Commerce / Marketplace | Onde investir engenharia |
| :--- | :--- | :--- |
| **Core Domain** *(Coração)* | **Checkout + Reserva de Estoque Concorrente** e **Split de Pagamentos / Ledger** | **Máximo investimento:** DDD completo + Clean Architecture + testes rigorosos — é seu diferencial competitivo |
| **Supporting Subdomain** *(Apoio)* | Catálogo de Produtos, Gestão de Sellers, Avaliações de Clientes | Necessário para o negócio, mas não é segredo industrial — mantenha limpo e pragmático |
| **Generic Subdomain** *(Genérico)* | Autenticação (SSO/OAuth), Envio de E-mail/SMS, Nota Fiscal via API pronta | **Compre ou use pronto** (SaaS / biblioteca madura) — não reinvente a roda |

---

## 2. Linguagem Ubíqua (Ubiquitous Language)

Um dos pilares mais fortes do DDD (Ghergu / Evans): **especialistas de negócio e desenvolvedores devem usar exatamente o mesmo vocabulário** — nas reuniões, nas Specs, nos nomes de classes, métodos e tabelas.

### Exemplo Real (Antes vs. Depois no E-Commerce)

| Código Genérico (Ruim) | Linguagem Ubíqua (DDD) | Por que importa |
| :--- | :--- | :--- |
| `order.status = 3` | `order.confirm_payment(event_id)` | O código expressa a ação real do negócio e protege a transição |
| `update_qty(sku, -1)` | `inventory.reserve(sku, qty, ttl_minutes=15)` | Torna explícita a diferença entre reservar no carrinho e dar baixa definitiva |
| `calc_fee(v)` | `split_calculator.calculate(items, commission_bps=1200)` | Fala a mesma língua do time financeiro (pontos-base e centavos) |
| `user_balance += x` | `ledger.post_journal_entry(debits, credits)` | Elimina atalhos perigosos em dinheiro |

---

## 3. Bounded Contexts (Contextos Delimitados)

A mesma palavra tem significados **completamente diferentes** em partes diferentes da empresa. Tentar criar uma única classe gigante `Product` ou `Order` para a empresa inteira é a receita certa para acoplamento destrutivo.

Veja a palavra **"Produto"** no nosso E-Commerce / Marketplace:
- No **Catálogo:** título, descrição HTML, fotos, categorias, SEO.
- No **Estoque / Checkout:** `sku`, `available_qty`, `reserved_qty`, `unit_price_cents`.
- Na **Logística / Frete:** peso em gramas, dimensões (altura × largura × comprimento), CEP do CD.
- No **Pagamentos / Ledger:** `seller_id`, `gross_amount_cents`, `commission_bps` (nem precisa saber o nome ou a foto do produto!).

Cada fronteira onde um termo tem **um único significado inequívoco** é um **Bounded Context**.

```mermaid
flowchart TB
    subgraph CAT["Bounded Context: Catálogo"]
        P1["CatalogItem (título, fotos, SEO)"]
    end

    subgraph CHK["Bounded Context: Checkout & Estoque"]
        P2["Order + StockReservation + Coupon"]
    end

    subgraph PAY["Bounded Context: Pagamentos & Ledger"]
        P3["PaymentSplit + JournalEntry + Escrow"]
    end

    subgraph LOG["Bounded Context: Logística"]
        P4["Shipment (peso, dimensões, rastreio)"]
    end

    CAT -.->|"Published Language (SKU + Preço)"| CHK
    CHK -->|"ACL (Anti-Corruption Layer)"| PAY
    PAY -.->|"Evento: PaymentCaptured"| LOG
```

---

## 4. Context Mapping (Os 7 Padrões de Relação entre Contextos)

No livro de Eduard Ghergu (*Context Maps*), mapear **como dois Bounded Contexts se integram** evita que a bagunça de um sistema vaze para dentro do outro:

| Padrão | Relação | Exemplo no E-Commerce / Marketplace |
| :--- | :--- | :--- |
| **Shared Kernel** *(Núcleo Compartilhado)* | Dois contextos compartilham um pequeno módulo comum (ex.: `Money` em centavos) | Exige coordenação estrita — mantenha mínimo! |
| **Customer / Supplier** | O contexto *Upstream* (fornecedor) evolui considerando as necessidades do *Downstream* (cliente) | Catálogo fornece contrato versionado para o Checkout |
| **Conformist** | O *Downstream* aceita o modelo do *Upstream* sem poder negociar | Integrar diretamente com API pública da Receita/Correios quando não vale traduzir |
| **Anti-Corruption Layer (ACL)** | **O padrão mais importante!** Uma camada tradutora na fronteira converte o modelo externo para a Linguagem Ubíqua do seu contexto | Nosso `PaymentGatewayACL` em [`examples/03-full-clean-ddd-marketplace/src/checkout/adapters/payment_acl.py`](../examples/03-full-clean-ddd-marketplace/src/checkout/adapters/payment_acl.py) impede que o Checkout dependa dos tipos internos do módulo de Pagamentos ou de um gateway externo (Stripe/Pagar.me) |
| **Open Host Service (OHS) + Published Language (PL)** | O *Upstream* expõe uma API pública bem definida e um schema de eventos padrão (OpenAPI/JSON Schema) | Evento público `OrderPaymentCapturedV1` consumido por Logística e Fiscal |
| **Separate Ways** | Os contextos não se integram — duplicar um pequeno dado sai mais barato que acoplar | Relatórios gerenciais isolados vs. sistema transacional |
| **Partnership** | Dois times evoluem juntos com entrega coordenada | Checkout e Antifraude sincronizando um novo fluxo de 3DS |

### Regra Prática de Ouro (Ghergu)
> Antes de escrever a primeira linha de Python, desenhe o **Context Map** do sistema (mesmo que em 10 linhas de Mermaid). Se você não consegue explicar onde termina o contexto `checkout` e onde começa o contexto `payments`, suas pastas de código também não vão saber.

---

**Anterior:** [01 — Por que DDD e Clean Architecture?](01-por-que-ddd-e-clean-architecture.md) | **Próximo:** [03 — DDD Tático: Blocos de Construção em Python Limpo](03-ddd-tatico-blocos-de-construcao.md)
