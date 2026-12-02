# 02 — DDD Estratégico: Domínios, Linguagem Ubíqua e Bounded Contexts

> **Fonte base:** Eduard Ghergu, Ph.D. — *Domain-Driven Design: A Pragmatic Approach* (*Domain*, *Model*, *Ubiquitous Language*, *Bounded Context*).

> **Antes de programar qualquer classe:** o DDD Estratégico ensina você a **desenhar o mapa da empresa** antes de escrever código. Quem pula essa parte cria código bonito por dentro, mas todo emaranhado entre áreas diferentes!

---

## 1. Domínio, Modelo e os 3 Tipos de Subdomínio

- **Domínio:** é o negócio real da empresa (aqui: **uma loja online / Marketplace**).
- **Modelo:** é um "mapa simplificado" da realidade focado só no que importa. (Um mapa do metrô não desenha as árvores da rua — só as estações e linhas! Seu código também não precisa modelar tudo do mundo real, só o que resolve o problema.)

Para saber **onde gastar mais energia**, o DDD divide a empresa em **3 tipos de Subdomínio** (pense numa **Pizzaria**):

| Tipo | Na Pizzaria | No Nosso E-Commerce / Marketplace | O que fazer? |
| :--- | :--- | :--- | :--- |
| **Core Domain** *(Coração)* | A receita secreta da massa e do molho | **Checkout sem overselling** e **Split de Pagamentos / Ledger** | **Capriche aqui!** É onde você usa DDD + Clean Architecture |
| **Supporting** *(Apoio)* | Cardápio impresso e cadastro de motoboys | Catálogo de produtos, cadastro de sellers, cupons simples | Mantenha limpo e simples (Active Record / Vertical Slice) |
| **Generic** *(Genérico)* | Maquininha de cartão, telefone, conta de luz | Login/SSO, envio de e-mail/SMS, emissão de nota fiscal | **Não construa do zero!** Use pronto (serviço SaaS ou biblioteca) |

---

## 2. Linguagem Ubíqua (Falar a Mesma Língua do Negócio)

**"Ubíqua"** significa *"presente em todo lugar"*. A regra é simples: **se o pessoal de negócio chama algo de "Reservar Estoque" ou "Estornar Pedido", seu código Python deve usar EXATAMENTE essas palavras** — nada de traduzir para termos genéricos como `update_status(3)`!

| Código Confuso (Evite) | Código na Linguagem Ubíqua (Use!) | Por que é muito melhor? |
| :--- | :--- | :--- |
| `order.status = 2` | `order.confirm_payment(receipt)` | Qualquer pessoa lê e entende o que aconteceu no negócio |
| `db.dec(sku, 1)` | `inventory.reserve_atomic(sku, quantity=1)` | Fica óbvio que é uma reserva atômica, não uma exclusão |
| `calc(v, 12)` | `split_calculator.calculate(shares)` | O código conta a história real da empresa |

---

## 3. Bounded Context (Contexto Delimitado) — A Ideia Mais Libertadora do DDD

Tente responder rápido: **o que é um "Produto" num E-Commerce?**
- Para o time de **Marketing (Catálogo):** é título, fotos bonitas, descrição e palavras-chave do Google (SEO).
- Para o time de **Estoque / Checkout:** é só `sku`, `quantidade_disponivel` e `preco_em_centavos`.
- Para o time de **Logística (Frete):** é peso em gramas e dimensões da caixa (altura × largura × comprimento).
- Para o time de **Pagamentos (Financeiro):** é `seller_id`, valor cobrado e percentual de comissão — **ele nem quer saber o nome ou a foto do produto!**

Se você tentar criar **uma única classe gigante `Product` com 80 campos** tentando agradar os 4 times ao mesmo tempo, toda mudança de um time quebra o outro!

**A solução do DDD:** cada departamento tem sua própria fronteira fechada — chamada **Bounded Context** — com seu próprio modelo enxuto:

```mermaid
flowchart LR
    CAT["Contexto: Catálogo<br/>(título, fotos, descrição)"]
    CHK["Contexto: Checkout<br/>(SKU, estoque, pedido, cupom)"]
    PAY["Contexto: Pagamentos<br/>(seller, split, ledger contábil)"]
    LOG["Contexto: Logística<br/>(peso, caixa, CEP, rastreio)"]

    CAT -.-> CHK
    CHK --> PAY
    PAY -.-> LOG
```

---

## 4. Mini-Desafio (3 Minutos)

Pense na palavra **"Cliente"** (*Customer*) em uma loja online. Escreva em um papel quais **2 ou 3 campos** importam para cada contexto:
1. No contexto de **Checkout:** `customer_id`, `cpf` (para cupom), `endereco_entrega`.
2. No contexto de **Marketing / Newsletter:** `email`, `nome`, `aceitou_receber_ofertas`.
3. No contexto de **Suporte / Atendimento:** `customer_id`, `historico_chamados`, `telefone`.

Percebeu como separar por contexto deixa tudo muito mais simples? No próximo capítulo vamos ver **como um contexto conversa com o outro sem misturar os modelos**!

---

**Anterior:** [01 — Por Que DDD e Clean Architecture?](01-por-que-ddd-e-clean-architecture.md) | **Próximo:** [03 — Context Mapping e Anti-Corruption Layer (O Tradutor na Fronteira)](03-ddd-estrategico-context-map-e-acl.md)
