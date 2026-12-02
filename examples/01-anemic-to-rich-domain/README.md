# Nível 01 — Do Modelo Anêmico ao Domínio Rico (Python Limpo)

> **Caminho completo deste pacote no repositório:** `examples/01-anemic-to-rich-domain/`

Compare lado a lado o código procedural acoplado a primitivos (`float`, `dict`) com um **Domínio Rico** protegido por **Value Objects** (`Money`, `Coupon`) e **Entidade** (`StockItem`).

## Mapa Completo de Caminhos

| Arquivo (caminho completo no repo) | O que demonstra |
| :--- | :--- |
| `examples/01-anemic-to-rich-domain/before_anemic.py` | **ANTES (Anti-pattern):** `float` gerando `0.30000000000000004`, estoque ficando negativo (`-2`) e cupom expirado/esgotado passando sem trava |
| `examples/01-anemic-to-rich-domain/after_rich_domain.py` | **DEPOIS (DDD):** Value Objects imutáveis (`Money` em centavos inteiros, `Coupon`) + Entidade `StockItem` protegendo invariantes |
| `examples/01-anemic-to-rich-domain/test_rich_domain.py` | Testes automatizados comprovando todas as invariantes |

## Comandos Prontos para Executar

```powershell
# 1. Ver os problemas do modelo anêmico acontecendo ao vivo
python examples/01-anemic-to-rich-domain/before_anemic.py

# 2. Ver o domínio rico impedindo bugs financeiros e de estoque
python examples/01-anemic-to-rich-domain/after_rich_domain.py

# 3. Rodar a suíte de testes unitários
python -m unittest discover -s examples/01-anemic-to-rich-domain -p "test_*.py" -v
```
