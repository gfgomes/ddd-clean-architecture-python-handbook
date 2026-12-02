# 09 — Cookbook de Comandos e Fluxo Python (Guia do Zero)

> **Regra desta Wiki:** todo comando mencionado possui um **exemplo real pronto para copiar e executar** — funcionando direto com Python padrão (sem exigir instalação prévia para rodar todos os testes dos exemplos!) e também com ferramentas profissionais (`venv`, `pytest`, `ruff`, `mypy`, `uvicorn`).
>
> *Dúvida em algum termo técnico ou sigla? Veja o [10 — Glossário Completo: Termos Técnicos e Siglas](10-glossario-termos-tecnicos-e-siglas.md).*

---

## 1. Rodar Todos os Exemplos Agora (Zero Dependências Externas!)

Todos os 3 níveis de exemplos foram escritos usando Python moderno puro na camada de domínio, aplicação, SQLite e testes (`unittest`), então funcionam imediatamente na sua máquina:

```powershell
# 1. Conferir sua versão do Python (recomendado 3.10+)
python --version

# 2. Rodar testes do Nível 1 (Modelo Anêmico vs. Domínio Rico)
python -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v

# 3. Rodar testes do Nível 2 (DDD Tático no E-Commerce: Aggregate, Eventos e Use Case)
python -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v

# 4. Rodar testes do Nível 3 (Marketplace Completo: Checkout + ACL + Split + Ledger + SQLite + Teste de Arquitetura via AST!)
python -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v
```

**No Linux / macOS (Bash):**
```bash
python3 -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v
python3 -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v
python3 -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v
```

---

## 2. Ambiente Virtual (`venv`) + Ferramentas Profissionais (FastAPI, Pytest, Ruff, Mypy)

Quando quiser subir a borda HTTP real com **FastAPI** e usar **pytest / ruff / mypy**:

```powershell
# 1. Criar e ativar um ambiente virtual isolado no Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependências de desenvolvimento definidas no pyproject.toml
pip install -e ".[dev,web]"

# 3. Rodar TODOS os testes dos 3 níveis com pytest
pytest -v

# 4. Rodar linter e formatador ultra-rápido (Ruff)
ruff check examples/
ruff format --check examples/

# 5. Rodar checagem estática de tipos (Mypy) verificando todos os Protocols e dataclasses
mypy examples/03-full-clean-ddd-marketplace/src

# 6. Subir a API HTTP FastAPI do Nível 3 (Humble Object conectado ao Composition Root!)
$env:PYTHONPATH = "examples/03-full-clean-ddd-marketplace"
uvicorn src.web_fastapi:app --reload --port 8000
```

### Testando a API FastAPI no terminal (com o servidor rodando na porta 8000)

```powershell
# Realizar um checkout real passando estoque, cupom e Idempotency-Key:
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

## 3. Rodar Apenas o Teste de Arquitetura (Fitness Function da Regra de Dependência)

```powershell
# Valida via AST que `domain/` NUNCA importa `adapters/`, `application/`, `sqlite3`, `fastapi` ou `pydantic`:
python -m unittest examples/03-full-clean-ddd-marketplace/tests/test_architecture_rules.py -v
```

---

## 4. Executar os Scripts Demonstrativos Diretamente

```powershell
# Ver na prática o bug do modelo anêmico (before) vs. a proteção do domínio rico (after):
python examples/01-anemic-to-rich-domain/before_anemic.py
python examples/01-anemic-to-rich-domain/after_rich_domain.py
```

---

**Anterior:** [08 — Testes, Arquitetura e Anti-Patterns](08-testes-arquitetura-e-antipatterns.md) | **Próximo:** [10 — Glossário Completo: Termos Técnicos e Siglas](10-glossario-termos-tecnicos-e-siglas.md)
