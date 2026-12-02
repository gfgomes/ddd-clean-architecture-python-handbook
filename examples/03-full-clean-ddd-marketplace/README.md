# Nível 03 — Marketplace Profissional: DDD Estratégico/Tático + Clean Architecture Completa (Python)

> **Caminho completo deste pacote no repositório:** `examples/03-full-clean-ddd-marketplace/`

Implementação de referência unindo **Eduard Ghergu (DDD Pragmático)** e **Robert C. Martin (Clean Architecture)** em Python limpo, com **2 Bounded Contexts isolados (`checkout` e `payments`)**, **Anti-Corruption Layer**, **SQLite real atômico**, **Ledger Imutável de Partida Dobrada**, **Composition Root**, **borda HTTP FastAPI (Humble Object)** e **Fitness Function de Arquitetura via AST**.

## Mapa Completo de Caminhos

| Caminho Completo no Repositório | Bounded Context / Camada | Responsabilidade |
| :--- | :--- | :--- |
| `examples/03-full-clean-ddd-marketplace/src/checkout/domain/value_objects.py` | Checkout / Domain | `Money` (centavos inteiros), `CouponPolicy` |
| `examples/03-full-clean-ddd-marketplace/src/checkout/domain/entities.py` | Checkout / Domain | Aggregate Root `CheckoutOrder`, `CheckoutLine`, `PaymentReceipt` |
| `examples/03-full-clean-ddd-marketplace/src/checkout/domain/events.py` | Checkout / Domain | Domain Event `CheckoutConfirmed` |
| `examples/03-full-clean-ddd-marketplace/src/checkout/domain/ports.py` | Checkout / Domain | `Protocol`s: `CheckoutOrderRepository`, `InventoryPort`, `PaymentGatewayPort` |
| `examples/03-full-clean-ddd-marketplace/src/checkout/application/checkout_use_case.py` | Checkout / Application | `CheckoutUseCase` (idempotência + reserva atômica + pagamento via ACL + compensação) |
| `examples/03-full-clean-ddd-marketplace/src/checkout/adapters/sqlite_repository.py` | Checkout / Adapters | Persistência **SQLite real** com `UPDATE ... WHERE available_qty >= ?` anti-overselling |
| `examples/03-full-clean-ddd-marketplace/src/checkout/adapters/payment_acl.py` | Checkout / Adapters | **Anti-Corruption Layer (ACL)** traduzindo Checkout → Payments sem acoplar domínios |
| `examples/03-full-clean-ddd-marketplace/src/payments/domain/split_calculator.py` | Payments / Domain | Algoritmo puro de Split Multi-Seller em `bps` com conservação exata de centavos |
| `examples/03-full-clean-ddd-marketplace/src/payments/domain/ledger.py` | Payments / Domain | `JournalEntry` + `LedgerLine` (Partida Dobrada imutável: `SUM(debit) == SUM(credit)`) |
| `examples/03-full-clean-ddd-marketplace/src/payments/domain/ports.py` | Payments / Domain | `Protocol` `LedgerRepository` |
| `examples/03-full-clean-ddd-marketplace/src/payments/application/capture_and_refund.py` | Payments / Application | `CapturePaymentUseCase` (idempotente) e `RefundOrderUseCase` (teto estrito de estorno) |
| `examples/03-full-clean-ddd-marketplace/src/payments/adapters/in_memory_ledger.py` | Payments / Adapters | Repositório append-only com deduplicação por `idempotency_key` |
| `examples/03-full-clean-ddd-marketplace/src/composition_root.py` | Main Component | Único arquivo que instancia concretos e conecta tudo (Cap. 26 Uncle Bob) |
| `examples/03-full-clean-ddd-marketplace/src/web_fastapi.py` | Web / Delivery | Borda HTTP **FastAPI + Pydantic** (Humble Object 100% descartável) |
| `examples/03-full-clean-ddd-marketplace/tests/test_marketplace_e2e.py` | Tests | Testes integrados: Checkout → SQLite → ACL → Split → Ledger → Reembolso |
| `examples/03-full-clean-ddd-marketplace/tests/test_architecture_rules.py` | Tests (Fitness Function) | **Teste automatizado via AST Python** garantindo a Regra de Dependência e isolamento entre Bounded Contexts! |

## Comandos Prontos para Executar

```powershell
# 1. Rodar todos os testes E2E + Teste de Arquitetura via AST (zero dependências externas!)
python -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v

# 2. Rodar apenas a Fitness Function da Regra de Dependência
python -m unittest examples/03-full-clean-ddd-marketplace/tests/test_architecture_rules.py -v

# 3. (Opcional — após `pip install -e ".[web]"`) Subir a API FastAPI na porta 8000
$env:PYTHONPATH = "examples/03-full-clean-ddd-marketplace"
uvicorn src.web_fastapi:app --reload --port 8000
```
