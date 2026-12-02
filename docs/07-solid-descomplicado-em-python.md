# 07 — SOLID Descomplicado em Python (Com Exemplos Ruim vs. Bom)

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Parte III (Caps. 7–11).

Muita gente decora a sigla **SOLID** para entrevista, mas não sabe aplicar no dia a dia. Aqui está cada uma das 5 letras explicada em português simples com **código Python real de E-Commerce**!

---

## S — SRP (*Single Responsibility Principle* — Responsabilidade Única)

> **Cuidado com o mito da internet!** SRP **NÃO** significa *"uma função deve fazer só uma coisa"*.
> **O que Uncle Bob realmente disse (Cap. 7):** *"Cada classe/módulo deve responder a **apenas um ator** (um grupo de pessoas ou departamento que pede mudanças)."*

- **Ruim (3 departamentos mexendo na mesma classe):**
  ```python
  class Order:
      def calculate_total(self): ...    # Time de Produto/Pricing muda isso
      def save_to_postgres(self): ...   # Time de Infra/DBA muda isso
      def render_pdf_invoice(self): ... # Time Fiscal muda isso
  ```
  *Problema:* o time Fiscal altera a fatura PDF e acaba quebrando o cálculo de preço sem querer!
- **Bom (1 classe por ator):**
  - `Order` → só regras de negócio do pedido (Pricing/Produto)
  - `OrderRepository` → só salvar/buscar no banco (Infra/Banco)
  - `InvoicePresenter` → só formatar PDF/JSON (Fiscal/UI)

---

## O — OCP (*Open-Closed Principle* — Aberto/Fechado)

> **Em português claro:** você deve conseguir **adicionar um comportamento novo criando código novo**, sem precisar ficar abrindo e remendando um `if/elif` gigante em código antigo que já funciona!

- **Ruim (toda vez que entra um novo meio de pagamento você edita o Checkout):**
  ```python
  def pay(gateway: str, cents: int) -> None:
      if gateway == "stripe": ...
      elif gateway == "pix": ...
      elif gateway == "boleto": ...  # Mais um elif todo mês!
  ```
- **Bom (você pluga novas implementações sem editar `CheckoutUseCase`):**
  ```python
  from typing import Protocol

  class PaymentGateway(Protocol):
      def charge(self, cents: int) -> str: ...

  class CheckoutUseCase:
      def __init__(self, gateway: PaymentGateway) -> None:
          self._gateway = gateway  # Aceita Stripe, Pix, Boleto ou Fake de teste!
  ```

---

## L — LSP (*Liskov Substitution Principle* — Substituição de Liskov)

> **Analogia:** se um carro aceita qualquer pneu aro 16, o pneu reserva precisa rodar igual ao titular — você não pode precisar de um aviso *"se for o estepe, não vire à esquerda!"*.

Em Python: se seu `CheckoutUseCase` espera um `InventoryPort.reserve(sku, qty) -> bool`, **tanto** `InMemoryInventory` (testes) **quanto** `SQLiteInventory` (produção) devem devolver `False` quando faltar estoque — nunca um devolver `False` e o outro estourar `RuntimeError` inesperado, forçando o código a escrever `if isinstance(inv, SQLiteInventory):`!

---

## I — ISP (*Interface Segregation Principle* — Segregação de Interface)

> **Em português claro:** **não obrigue ninguém a depender de métodos que não usa.** Interfaces pequenas são 10x melhores que uma interface "canivete suíço" gigante!

- **Ruim (interface gorda):**
  ```python
  class MegaEcommerceRepository(Protocol):
      def save_order(self, order): ...
      def reserve_stock(self, sku, qty): ...
      def send_marketing_email(self, email): ...
      def generate_tax_xml(self, order_id): ...
  ```
- **Bom (interfaces cirúrgicas em Python):**
  ```python
  class OrderSaver(Protocol):
      def save(self, order: "Order") -> None: ...

  class StockReserver(Protocol):
      def reserve_atomic(self, sku: str, quantity: int) -> bool: ...
  ```
  Olha como fica fácil criar um Fake para testar `CheckoutUseCase`: só precisa implementar 1 ou 2 métodos!

---

## D — DIP (*Dependency Inversion Principle* — Inversão de Dependência)

> **A estrela da Clean Architecture!** Em vez de o seu código de negócio importar o banco de dados diretamente, **o banco de dados é que se adapta ao contrato criado pelo seu código de negócio!**

```mermaid
flowchart LR
    subgraph RUIM["Sem DIP (Negócio preso ao SQLite)"]
        A1["CheckoutUseCase"] -->|"import sqlite3"| B1["SQLiteCheckoutAdapter"]
    end

    subgraph BOM["Com DIP (Negócio livre!)"]
        A2["CheckoutUseCase"] -->|"usa contrato"| P["InventoryPort (Protocol)"]
        B2["SQLiteCheckoutAdapter"] -.->|"obedece ao contrato"| P
    end
```

---

## Mini-Desafio (3 Minutos)

Abra `examples/03-full-clean-ddd-marketplace/src/checkout/domain/ports.py` e conte quantos métodos cada `Protocol` tem. Você vai ver que cada um tem apenas **1 ou 2 métodos** — isso é **ISP + DIP** funcionando juntos na vida real!

---

**Anterior:** [06 — Os 3 Paradigmas](06-clean-architecture-paradigmas-de-programacao.md) | **Próximo:** [08 — Pastas, Componentes e Fronteiras (Sem Dar Nó nos Imports)](08-componentes-coesao-acoplamento-e-fronteiras.md)
