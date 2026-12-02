# Changelog

Todas as mudanças relevantes deste handbook são documentadas aqui seguindo [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [2.0.0] - 2026-12-02

### Alterado (Reescrita Completa com Foco em Iniciantes do Zero)
- **Expansão e quebra de 11 capítulos densos para 16 capítulos curtos e progressivos (`docs/00` a `docs/15`):**
  - Novo **[`docs/00-comecando-do-absoluto-zero.md`](docs/00-comecando-do-absoluto-zero.md)**: porta de entrada sem pré-requisitos, com analogia da construção civil, por que código vira "macarrão" e guia de leitura.
  - Divisão de DDD Estratégico em 2 capítulos (`02` Domínios/Contextos e `03` Context Map/ACL) e DDD Tático em 2 capítulos (`04` Value Objects/Entities e `05` Aggregates/Serviços/Eventos).
  - Divisão de Clean Architecture em 5 capítulos focados (`06` 3 Paradigmas, `07` SOLID Descomplicado em Python com Antes vs. Depois, `08` Componentes/Fronteiras, `09` Círculos e Regra de Dependência e `10` Banco/Web/Frameworks/Microserviços).
  - Atualização da Parte III (`11` Juntando tudo em Python, `12` Testes/Fitness Functions/Erros Comuns, `13` Cookbook de Comandos, `14` Glossário A–Z do Zero e `15` Fontes e Trilha de Estudo).
- **Didática renovada em todos os capítulos:** linguagem direta em português simples, analogias do dia a dia, explicação inline de termos técnicos e siglas, armadilhas de iniciante e mini-desafios práticos de 5 minutos.
- **Cross-link oficial** no `README.md` para o repositório irmão [Pragmatic Architecture Alternatives (Python)](https://github.com/gfgomes/pragmatic-architecture-alternatives-python) para projetos simples onde DDD pesado não compensa.

## [1.0.0] - 2026-12-02

### Adicionado
- **11 capítulos didáticos completos (do zero ao profissional):** destilando *Domain-Driven Design: A Pragmatic Approach* (Eduard Ghergu, Ph.D.) e *Clean Architecture* (Robert C. Martin) com código Python limpo.
- **3 níveis progressivos de código Python 100% executável sobre E-Commerce & Marketplace:**
  - `examples/01-anemic-to-rich-domain/`: antes vs. depois do modelo anêmico ao domínio rico.
  - `examples/02-ddd-tactical-ecommerce/`: Aggregate Root, Domain Events, Repository `Protocol` e Use Case.
  - `examples/03-full-clean-ddd-marketplace/`: 2 Bounded Contexts (`checkout` + `payments`), Anti-Corruption Layer, SQLite atômico anti-overselling, Split em centavos/`bps`, Ledger de Dupla Entrada imutável, Composition Root, borda FastAPI desacoplada e Fitness Function de arquitetura via `ast`.
- **Glossário do Zero (`docs/10-glossario-termos-tecnicos-e-siglas.md`)** + **Cookbook de Comandos (`docs/09-cookbook-comandos-e-fluxo-python.md`)**.
- **CI automático (`.github/workflows/ci-validate-handbook.yml`):** executa todos os testes Python, o teste da Regra de Dependência e a validação de links Markdown a cada push/PR.
