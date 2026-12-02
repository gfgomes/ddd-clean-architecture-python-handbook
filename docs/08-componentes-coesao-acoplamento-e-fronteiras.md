# 08 — Pastas, Componentes e Fronteiras (Sem Dar Nó nos Imports)

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Parte IV (Caps. 12–14) e Parte V (Caps. 15–19 & 24).

Enquanto o SOLID ajuda a organizar **classes individuais**, este capítulo explica como organizar **pastas e pacotes inteiros** (`src/checkout/`, `src/payments/`) sem criar uma teia de imports impossível de desfazer.

---

## 1. Coesão: O Que Deve Ficar na Mesma Pasta? (A Caixa de Ferramentas)

> **Analogia:** você guarda pregos e martelo na mesma caixa porque **usa juntos**; não guarda tempero de cozinha na caixa de ferramentas só porque ambos têm tampa!

Uncle Bob resume isso em 3 regrinhas práticas (Cap. 13):
1. **Agrupe o que muda junto (*CCP*):** se alterar uma regra de Checkout quase sempre mexe em `entities.py` e `value_objects.py`, eles devem morar lado a lado em `src/checkout/domain/`.
2. **Não obrigue ninguém a carregar peso morto (*CRP*):** o módulo de `payments` não deve precisar instalar ou importar nada de `shipping` (frete) ou de geração de PDF.
3. **Empacote o que se reutiliza junto (*REP*):** se um pacote vai ser publicado e versionado para vários times, suas classes devem fazer sentido juntas.

---

## 2. Acoplamento: As 2 Regras que Salvam Seu Projeto de Travar

### Regra A — Proibido Ciclo de Imports (*ADP* — Cap. 14)
Se o arquivo `A` importa `B`, e `B` importa `A`, você criou um **ciclo** (`ImportError: circular import` em Python!).
- **Como quebrar um ciclo em 10 segundos:** use **DIP** — crie um `Protocol` no meio (ou um adaptador/ACL) para que as setas apontem em **uma única direção**!

```mermaid
flowchart LR
    subgraph CICLO["RUIM: Ciclo (Trava tudo!)"]
        C1["checkout"] --> P1["payments"]
        P1 --> C1
    end

    subgraph SEM["BOM: Direção Única (Sem Ciclo!)"]
        C2["checkout/adapters/payment_acl.py"] --> P2["payments/application/"]
    end
```

### Regra B — O Que Muda Pouco Nunca Depende do Que Muda Todo Dia (*SDP* e *SAP*)
- **Estável (muda pouco, todo mundo depende):** suas regras centrais de negócio (`Money`, `Order`, `JournalEntry`, `Protocol`s).
- **Instável (muda toda hora):** rotas HTTP FastAPI, templates HTML, bibliotecas externas, scripts de integração.
- **Regra simples:** rotas HTTP e adaptadores podem importar o domínio; **o domínio NUNCA importa rotas HTTP nem banco de dados!**

---

## 3. Fronteiras, Arquitetura de Plugins e "Manter Opções Abertas" (Caps. 15–19 & 24)

> **A frase mais famosa do livro (Cap. 15):** *"Um bom arquiteto maximiza o número de decisões que NÃO precisam ser tomadas agora."*

Quando você coloca uma **fronteira (`Protocol`)** entre o seu negócio e o banco de dados:
- Você pode começar desenvolvendo com **SQLite em memória** (zero instalação, testes em 0,05 segundos!)
- E só decidir entre PostgreSQL, MySQL ou DynamoDB meses depois, plugando um novo adaptador — **sem reescrever o negócio!**

### Fronteiras Parciais: Não Precisa Começar com Microserviços! (Cap. 24)
Você não precisa de 5 servidores Docker separados no dia 1 para ter fronteiras limpas!
Use um **Monólito Modular** (como fizemos em `examples/03-full-clean-ddd-marketplace/`): `src/checkout/` e `src/payments/` rodam no **mesmo processo Python**, mas separados por pastas rigorosas e uma ACL (`payment_acl.py`). Se um dia precisar separar em dois servidores, a fronteira já está pronta!

---

**Anterior:** [07 — SOLID Descomplicado](07-solid-descomplicado-em-python.md) | **Próximo:** [09 — Clean Architecture: Os 4 Círculos e a Regra de Dependência](09-clean-architecture-circulos-e-regra-de-dependencia.md)
