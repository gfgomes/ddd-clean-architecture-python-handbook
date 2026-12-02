# 06 — Clean Architecture: Os 3 Paradigmas Explicados Sem Complicação

> **Fonte base:** Robert C. Martin — *Clean Architecture*, Parte II (Caps. 3–6).

Antes de falar de camadas, Robert C. Martin faz uma observação surpreendente: **em 60 anos de computação, existem apenas 3 paradigmas de programação — e cada um deles funcionou porque TIROU algo perigoso do programador!**

---

## 1. Programação Estruturada — "Tirar os Pulos Malucos (`goto`)"

- **O que tirou:** pulos livres para qualquer linha do programa (`goto`), substituindo por blocos organizados (`if`, `while`, `for`, funções).
- **Por que importa hoje:** permite quebrar um sistema grande em **funções pequenas e testáveis**. Como não podemos provar matematicamente que um sistema não tem bugs, provamos falsificando hipóteses com **testes automatizados**.

---

## 2. Orientação a Objetos (OO) — "A Tomada Padrão (Polimorfismo)"

> **Analogia:** você não precisa saber se a energia da sua casa vem de uma hidrelétrica, de painel solar ou de gerador a diesel — basta a parede ter uma **tomada padrão**!

No livro, Uncle Bob explica que o grande superpoder arquitetural da OO não é encapsulamento nem herança — é o **Polimorfismo seguro**:
- Seu código de negócio (`CheckoutUseCase`) exige apenas uma **"tomada" (`Protocol`)**: *"preciso de alguém que tenha o método `save(order)`"*.
- No teste, você pluga um banco de mentira em memória (`InMemoryOrderRepository`).
- Em produção, você pluga um banco real (`SQLiteOrderRepository` ou PostgreSQL).
- **Resultado:** o código de negócio **nunca precisa mudar** quando você troca o banco! Isso é a base de uma **arquitetura de plugins**.

---

## 3. Programação Funcional — "O Caderno Escrito à Caneta (Imutabilidade)"

> **Analogia:** pense no **extrato da sua conta bancária**. Quando você paga um boleto errado e o banco devolve o dinheiro, o banco **não passa corretivo** apagando a linha de ontem — ele **adiciona uma nova linha de estorno**!

- **O que tirou:** sair alterando variáveis existentes em todo lugar (mutação livre).
- **Por que importa na arquitetura:** quase todos os bugs terríveis de concorrência (*race conditions* e travamentos) só acontecem quando duas requisições tentam **alterar o mesmo valor ao mesmo tempo**. Se o valor nunca muda (`frozen=True` no Python), o bug simplesmente não existe!
- **Como aplicamos em Python:**
  - Nossos **Value Objects** (`Money`, `LedgerLine`) e **Domain Events** são 100% imutáveis (`@dataclass(frozen=True)`).
  - Nosso **Ledger de Dupla Entrada** (`examples/03-full-clean-ddd-marketplace/src/payments/domain/ledger.py`) **nunca apaga nem edita lançamentos** — apenas adiciona novos! (É o conceito de *Event Sourcing* / *Append-Only* citado no Cap. 6 do livro!)

---

## Resumo para Guardar no Bolso

| Paradigma | Analogia | O que nos dá na Clean Architecture |
| :--- | :--- | :--- |
| **Estruturado** | Blocos de Lego testáveis | Funções pequenas fáceis de testar |
| **Orientado a Objetos** | **Tomada padrão (Plugin)** | Trocar banco, API ou gateway sem mexer no domínio |
| **Funcional** | **Extrato bancário à caneta** | Imutabilidade (`frozen=True`) eliminando bugs de concorrência |

---

**Anterior:** [05 — DDD Tático (Parte 2)](05-ddd-tatico-aggregates-servicos-e-eventos.md) | **Próximo:** [07 — SOLID Descomplicado em Python (Ruim vs. Bom)](07-solid-descomplicado-em-python.md)
