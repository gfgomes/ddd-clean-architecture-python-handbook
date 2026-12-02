# 03 — Context Mapping e Anti-Corruption Layer (O Tradutor na Fronteira)

> **Fonte base:** Eduard Ghergu, Ph.D. — *Domain-Driven Design: A Pragmatic Approach* (*Context Maps*).

No capítulo anterior vimos que um E-Commerce tem áreas separadas (**Bounded Contexts**): `Checkout`, `Pagamentos`, `Catálogo`, `Logística`.
Mas na prática **eles precisam conversar** — por exemplo, quando o cliente clica em "Finalizar Compra", o `Checkout` precisa cobrar o pagamento em `Pagamentos`!

O **Context Map** é o desenho que responde: *"como dois contextos conversam sem um sujar o código do outro?"*

---

## 1. A Analogia do Tradutor na Alfândega (Anti-Corruption Layer — ACL)

Imagine que você tem uma empresa brasileira (`Checkout`) e precisa comprar peças de um fornecedor japonês (`Gateway de Pagamento` ou módulo `Payments`):
- **Jeito ruim (sem tradutor):** você obriga todos os seus funcionários no Brasil a aprenderem japonês só para falar com o fornecedor. Se amanhã você trocar para um fornecedor alemão, precisa treinar a empresa inteira de novo!
- **Jeito profissional (Anti-Corruption Layer — ACL):** você coloca **1 único tradutor na porta** (`payment_acl.py`). Toda a sua empresa continua falando português (`PaymentReceipt`); só o tradutor sabe falar com o sistema externo!

```mermaid
flowchart LR
    CHK["Checkout (Fala a língua do Checkout)<br/>chama charge_and_split()"] --> ACL["PaymentACL (O Tradutor)<br/>payment_acl.py"]
    ACL --> PAY["Payments (Fala a língua do Financeiro)<br/>CapturePaymentUseCase"]
```

Veja nossa ACL real funcionando em Python em:
👉 `examples/03-full-clean-ddd-marketplace/src/checkout/adapters/payment_acl.py`

Se amanhã o time de `Payments` mudar o nome dos campos ou virar uma API HTTP externa (como Stripe ou Mercado Pago), **você só altera o tradutor `payment_acl.py`** — zero linhas mudam no `Checkout`!

---

## 2. Os Outros Jeitos de Conectar Contextos (Sem Complicar)

Além da **ACL** (a estrela principal!), existem outros padrões de relacionamento no Context Map:

| Padrão | Analogia Simples | Quando usar |
| :--- | :--- | :--- |
| **Anti-Corruption Layer (ACL)** | **Tradutor na porta** | Sempre que você quer proteger seu código de um sistema externo, legado ou de outro contexto |
| **Shared Kernel** *(Núcleo Compartilhado)* | **Um caderno pequeno em comum** | Dois times compartilham um pacote bem pequenininho (ex.: classe `Money`). *Cuidado: mantenha mínimo!* |
| **Customer / Supplier** | **Cliente e Fornecedor amigos** | O time que fornece o dado (ex.: Catálogo) combina o formato junto com quem consome (Checkout) |
| **Conformist** | **"Aceita como veio"** | Quando você integra com um órgão público (ex.: Receita/Correios) que não vai mudar a API por você, e o dado é simples demais para valer um tradutor |
| **Open Host Service + Published Language** | **Cardápio público padronizado** | Um contexto publica uma API ou evento bem documentado (ex.: evento `CheckoutConfirmed`) para qualquer outro contexto consumir |
| **Separate Ways** | **Cada um no seu canto** | Quando integrar dá mais trabalho do que manter separado (ex.: relatório simples do financeiro) |

---

## 3. Regra de Ouro para Iniciantes

> **Na dúvida ao integrar com qualquer API externa (Stripe, Correios, AWS, outro módulo): crie 1 arquivo tradutor (ACL)!** São ~30 linhas de Python que salvam meses de dor de cabeça no futuro.

---

**Anterior:** [02 — DDD Estratégico](02-ddd-estrategico-dominios-e-contextos.md) | **Próximo:** [04 — DDD Tático (Parte 1): Value Objects e Entities](04-ddd-tatico-value-objects-e-entities.md)
