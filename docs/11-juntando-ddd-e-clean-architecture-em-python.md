# 11 — Tour Guiado: Juntando DDD + Clean Architecture em Python Real

> **Fontes base:** Eduard Ghergu (*Clean Architecture down-to-earth view*) + Robert C. Martin (*Clean Architecture*, Caps. 22 & 26).

Chega de teoria solta! Vamos acompanhar **passo a passo** o que acontece quando um cliente compra **1 tênis (de um vendedor) + 2 meias (de outro vendedor)** com o cupom `BLACK20` no nosso código real em [`examples/03-full-clean-ddd-marketplace/`](../examples/03-full-clean-ddd-marketplace/README.md)!

---

## 1. O Mapa de Qual Ferramenta Python Vai em Cada Pasta

| Pasta | O que mora aqui | O que PODE importar | Por que usar isso em Python? |
| :--- | :--- | :--- | :--- |
| `src/<contexto>/domain/` | Regras puras (`Money`, `Order`, `SplitCalculator`, `JournalEntry`, `Protocol`s) | **Só Python padrão** (`dataclasses`, `typing`, `enum`, `datetime`) | Zero dependência externa; testa em menos de 1 milissegundo |
| `src/<contexto>/application/` | Casos de Uso (`CheckoutUseCase`, `RefundOrderUseCase`) + DTOs de entrada/saída | `domain/` + Python padrão | Orquestra os passos sem saber se o banco é SQLite ou Postgres |
| `src/<contexto>/adapters/` | Banco real (`sqlite_repository.py`) e Tradutor (`payment_acl.py`) | `domain/`, `application/`, `sqlite3` / drivers externos | Onde vive o SQL real e a comunicação entre contextos |
| `src/web_fastapi.py` | Rotas HTTP + validação de JSON com **Pydantic** | `application/`, `fastapi`, `pydantic` | **Humble Object:** só recebe HTTP, chama Use Case e devolve JSON |
| `src/composition_root.py` | O "quadro de energia" que cria e pluga tudo | **Todas as camadas** (único arquivo permitido!) | Concentra toda a configuração em 1 único lugar |

---

## 2. O Caminho Completo de Uma Compra Real (Passo a Passo)

```mermaid
sequenceDiagram
    participant C as Cliente (HTTP JSON)
    participant W as 1. web_fastapi.py (Atendente)
    participant U as 2. CheckoutUseCase (Maestro)
    participant DB as 3. SQLiteAdapter (Estoque)
    participant ACL as 4. payment_acl.py (Tradutor)
    participant P as 5. CapturePaymentUseCase
    participant L as 6. Split + Ledger (Partida Dobrada)

    C->>W: POST /v1/checkout (idempotency_key + itens + BLACK20)
    W->>U: Entrega PlaceCheckoutCommand (DTO limpo)
    U->>DB: UPDATE inventory SET available_qty = available_qty - ? WHERE available_qty >= ?
    U->>ACL: Pede cobrança na língua do Checkout
    ACL->>P: Traduz para a língua de Payments!
    P->>L: Divide centavos entre sellers + plataforma + gateway (SUM débito == SUM crédito)
    L-->>ACL: Lançamento contábil salvo!
    ACL-->>U: Devolve PaymentReceipt
    U->>DB: Salva pedido CONFIRMED
    U-->>W: Devolve PlaceCheckoutResult
    W-->>C: HTTP 201 Created
```

### 3 Detalhes de Engenharia Profissional que Você Pode Ver Rodando Agora
1. **Idempotência (clique duplo sem cobrar 2x):** se a internet falhar e o app enviar o mesmo `idempotency_key` duas vezes, `CheckoutUseCase` devolve o pedido já salvo — sem baixar estoque nem cobrar novamente!
2. **Compensação automática:** se o 1º item reservou estoque, mas o 2º item não tinha saldo, o bloco `except:` devolve automaticamente a reserva do 1º item para o banco!
3. **Conservação exata de centavos:** mesmo com um preço ímpar (`R$ 499,01 = 49901¢`) e desconto + comissão de `12%` + taxa de `2%`, **nenhum centavo some no arredondamento** (`SUM(débitos) === SUM(créditos)`).

---

## 3. Rode Agora e Veja Acontecer

```powershell
python -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v
```

**Mini-Desafio (5 min):** abra `examples/03-full-clean-ddd-marketplace/src/composition_root.py` e mude `platform_commission_bps=1200` (12%) para `1500` (15%). Rode os testes novamente — eles continuam passando porque a conservação de centavos vale para **qualquer** percentual!

---

**Anterior:** [10 — Banco, Web, Frameworks e Microserviços](10-banco-web-frameworks-e-microservicos.md) | **Próximo:** [12 — Testes Sem Dor, Robô Fiscal de Arquitetura e Erros Comuns](12-testes-fitness-functions-e-erros-comuns.md)
