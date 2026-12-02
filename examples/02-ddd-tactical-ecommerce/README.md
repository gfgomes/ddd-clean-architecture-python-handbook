# Nível 02 — DDD Tático Completo no E-Commerce (Python Limpo)

> **Caminho completo deste pacote no repositório:** `examples/02-ddd-tactical-ecommerce/`

Mostra todos os blocos táticos do DDD trabalhando juntos em Python puro: **Value Objects**, **Aggregate Root (`Order`)**, **Domain Events (`OrderPlaced`, `OrderPaymentConfirmed`)**, **Ports (`typing.Protocol`)**, **Use Case (`PlaceOrderUseCase`)** e **Fakes em memória** para testes ultra-rápidos.

## Mapa Completo de Caminhos

| Arquivo (caminho completo no repo) | Camada | Papel no DDD / Clean Architecture |
| :--- | :--- | :--- |
| `examples/02-ddd-tactical-ecommerce/domain/money.py` | Domain | Value Object `Money` em centavos inteiros |
| `examples/02-ddd-tactical-ecommerce/domain/events.py` | Domain | Domain Events imutáveis no passado (`OrderPlaced`, `OrderPaymentConfirmed`) |
| `examples/02-ddd-tactical-ecommerce/domain/order.py` | Domain | Aggregate Root `Order` + entidade interna `OrderItem` + máquina de estados |
| `examples/02-ddd-tactical-ecommerce/domain/ports.py` | Domain | Contratos `typing.Protocol` (`OrderRepository`, `InventoryRepository`, `EventPublisher`) |
| `examples/02-ddd-tactical-ecommerce/application/place_order.py` | Application | `PlaceOrderUseCase` + Request/Response DTOs |
| `examples/02-ddd-tactical-ecommerce/infrastructure/in_memory_repos.py` | Infrastructure | Fakes em memória implementando os `Protocol`s para testes |
| `examples/02-ddd-tactical-ecommerce/tests/test_place_order.py` | Tests | Testes de negócio, idempotência, estoque insuficiente e emissão de Domain Events |

## Comando Pronto para Executar

```powershell
python -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v
```
