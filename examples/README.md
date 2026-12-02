# Exemplos Executáveis em Python Limpo (Do Zero ao Profissional)

> **Todos os exemplos rodam direto com Python 3.10+ (zero dependência externa obrigatória para executar todos os testes!)** e usam um único domínio real de ponta a ponta: **E-Commerce + Marketplace/Pagamentos** (nada de gerenciador de TODO!).
>
> **Apoio:** [00 — Começando do Zero](../docs/00-comecando-do-absoluto-zero.md) · [13 — Cookbook de Comandos](../docs/13-cookbook-comandos-e-fluxo-python.md) · [14 — Glossário do Zero](../docs/14-glossario-termos-tecnicos-e-siglas.md)

| Nível | Caminho Completo no Repositório | Foco Didático | Comando para Rodar Testes |
| :-: | :--- | :--- | :--- |
| **01** | [`examples/01-anemic-to-rich-domain/`](01-anemic-to-rich-domain/README.md) | **Antes vs. Depois:** Modelo Anêmico com bug de `float` vs. Domínio Rico (`Money`, `Coupon`, `StockItem`) | `python -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v` |
| **02** | [`examples/02-ddd-tactical-ecommerce/`](02-ddd-tactical-ecommerce/README.md) | **DDD Tático:** Aggregate Root `Order`, Domain Events, `Protocol` de Repositório, `PlaceOrderUseCase` e Fakes | `python -m unittest discover -s examples/02-ddd-tactical-ecommerce -p "test_*.py" -v` |
| **03** | [`examples/03-full-clean-ddd-marketplace/`](03-full-clean-ddd-marketplace/README.md) | **Profissional Completo:** 2 Bounded Contexts (`checkout` + `payments`), **ACL**, **SQLite atômico**, **Split em bps**, **Ledger Partida Dobrada**, `composition_root.py`, **FastAPI** e **Teste da Regra de Dependência via AST** | `python -m unittest discover -s examples/03-full-clean-ddd-marketplace -p "test_*.py" -v` |
