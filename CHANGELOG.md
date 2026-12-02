# Changelog

Todas as mudanças relevantes deste handbook são documentadas aqui seguindo [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [1.0.0] - 2026-12-02

### Adicionado
- **11 capítulos didáticos completos (do zero ao profissional):** destilando *Domain-Driven Design: A Pragmatic Approach* (Eduard Ghergu, Ph.D.) e *Clean Architecture* (Robert C. Martin) com código Python limpo.
- **3 níveis progressivos de código Python 100% executável sobre E-Commerce & Marketplace:**
  - `examples/01-anemic-to-rich-domain/`: antes vs. depois do modelo anêmico ao domínio rico.
  - `examples/02-ddd-tactical-ecommerce/`: Aggregate Root, Domain Events, Repository `Protocol` e Use Case.
  - `examples/03-full-clean-ddd-marketplace/`: 2 Bounded Contexts (`checkout` + `payments`), Anti-Corruption Layer, SQLite atômico anti-overselling, Split em centavos/`bps`, Ledger de Dupla Entrada imutável, Composition Root, borda FastAPI desacoplada e Fitness Function de arquitetura via `ast`.
- **Glossário do Zero (`docs/10-glossario-termos-tecnicos-e-siglas.md`)** + **Cookbook de Comandos (`docs/09-cookbook-comandos-e-fluxo-python.md`)**.
- **CI automático (`.github/workflows/ci-validate-handbook.yml`):** executa todos os testes Python, o teste da Regra de Dependência e a validação de links Markdown a cada push/PR.
