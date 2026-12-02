# 13 — Cookbook de Comandos e Fluxo Python (Guia do Zero)

> **Guia pensado do zero:** todo comando abaixo traz um **exemplo real pronto para copiar e rodar** na sua máquina. Todos os 3 níveis de exemplos funcionam com Python 3.10+ puro (sem precisar instalar nada para rodar todos os 13 testes!).
>
> *Dúvida sobre algum termo técnico ou sigla? Consulte o [14 — Glossário Completo: Termos Técnicos e Siglas](14-glossario-termos-tecnicos-e-siglas.md).*

---

## 1. Rodar Todos os Exemplos Agora (Zero Dependências Externas!)

```powershell
# 1. Conferir sua versão do Python (recomendado 3.10 ou superior)
python --version

# 2. Ver o bug do Modelo Anêmico (antes) vs. Domínio Rico (depois)
python examples/01-anemic-to-rich-domain/before_anemic.py
python examples/01-anemic-to-rich-domain/after_rich_domain.py

# 3. Rodar testes do Nível 1 (Value Objects Money, Coupon e StockItem)
python -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v

# 4. Rodar testes do Nível 2 (DDD Tático: Aggregate Order, Compensação e Eventos)
python -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v

# 5. Rodar testes do Nível 3 (Marketplace Completo: SQLite + ACL + Split + Ledger + Robô Fiscal AST!)
python -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v

# 6. Rodar APENAS o Robô Fiscal da Regra de Dependência (AST)
python -m unittest examples/03-full-clean-ddd-marketplace/tests/test_architecture_rules.py -v
```

**No Linux / macOS (Bash):**
```bash
python3 -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v
python3 -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v
python3 -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v
```

---

## 2. Ambiente Virtual (`venv`), Pytest, Ruff, Mypy e API FastAPI

```powershell
# 1. Criar e ativar um ambiente virtual isolado no Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependências opcionais (FastAPI + Pytest + Ruff + Mypy)
pip install -e ".[dev,web]"

# 3. Rodar TODOS os testes de todos os níveis com pytest
pytest -v

# 4. Verificar estilo e bugs comuns com Ruff
ruff check examples/
ruff format --check examples/

# 5. Verificar tipos estáticos (Protocols e dataclasses) com Mypy
mypy examples/03-full-clean-ddd-marketplace/src

# 6. Subir a API HTTP FastAPI do Nível 3 na porta 8000
$env:PYTHONPATH = "examples/03-full-clean-ddd-marketplace"
uvicorn src.web_fastapi:app --reload --port 8000
```

### Testando a API FastAPI no terminal (com o servidor rodando na porta 8000)

```powershell
# Fazer um checkout real passando estoque, cupom BLACK20 e chave de idempotência:
$body = @{
  customer_id = "cust-001"
  idempotency_key = "idem-checkout-2026-0001"
  coupon_code = "BLACK20"
  items = @(
    @{ sku = "SKU-TENIS-42"; seller_id = "seller-nike"; quantity = 1; unit_price_cents = 49900 },
    @{ sku = "SKU-MEIA-G";   seller_id = "seller-basic"; quantity = 2; unit_price_cents = 2500 }
  )
} | ConvertTo-Json -Depth 5

Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/v1/checkout" -ContentType "application/json" -Body $body
```

---

## 3. Conferir Sintaxe de Todos os Arquivos Python

```powershell
python -m compileall -q examples/
```

---

**Anterior:** [12 — Testes, Fitness Functions e Erros Comuns](12-testes-fitness-functions-e-erros-comuns.md) | **Próximo:** [14 — Glossário Completo: Termos Técnicos e Siglas](14-glossario-termos-tecnicos-e-siglas.md)
