# 00 — Começando do Zero (Sem Medo de DDD nem Clean Architecture!)

> **Se você está começando agora:** respire fundo! DDD (*Domain-Driven Design*) e Clean Architecture têm nomes bonitos e intimidadores, mas por trás deles existem apenas **ideias simples de organização** para impedir que sistemas grandes e importantes virem um emaranhado impossível de dar manutenção.

---

## 1. Antes de Tudo: Você Precisa Mesmo Disto Agora?

Seja honesto com o seu projeto atual:
- Se você está construindo um **cadastro simples, backoffice, MVP rápido ou API pequena**, **comece pelo nosso repositório parceiro mais simples:**
  👉 [**Pragmatic Architecture Alternatives (Python para Novatos)**](https://github.com/gfgomes/pragmatic-architecture-alternatives-python) *(Transaction Script, Active Record, 3 Camadas, Vertical Slice e Functional Core)*.
- **Fique aqui** se você quer aprender como engenheiros sêniores projetam **o coração crítico de sistemas reais** — onde um bug custa dinheiro de verdade (ex.: *500 clientes disputando os últimos 2 tênis em estoque*, *divisão de pagamento entre vários vendedores* e *estorno sem dar prejuízo*).

---

## 2. A Analogia do Shopping Center (Entenda o Handbook Inteiro em 1 Minuto)

Imagine construir um **Shopping Center** inteiro:
- **DDD (Domain-Driven Design)** é o **planejamento das lojas e regras do shopping**:
  - Separa a *Praça de Alimentação* do *Estacionamento* e do *Financeiro* (cada departamento tem suas próprias regras e vocabulário — chamamos isso de **Bounded Contexts**).
  - Garante que o programador e o dono do shopping usem os mesmos nomes (**Linguagem Ubíqua**).
  - Coloca travas reais nos objetos importantes (ex.: o caixa nunca aceita nota negativa — **Value Objects** e **Aggregates**).
- **Clean Architecture** é a **planta elétrica e hidráulica do prédio**:
  - Garante que você pode trocar a companhia de luz (banco de dados), trocar a fachada (FastAPI/Web) ou trocar a maquininha de cartão (Gateway de pagamento) **sem precisar derrubar as paredes das lojas (seu código de negócio)**!

---

## 3. Como Ler Este Guia Sem Travar

Quebramos os assuntos difíceis em **capítulos curtos e focados** (`00` até `15`):
1. **Leia um capítulo por vez** (~5 a 8 minutos cada).
2. Toda vez que aparecer uma palavra técnica ou sigla (como *Invariante*, *Idempotência*, *ACL*, *Protocol*, *DTO*), explicamos na hora — e você também pode consultar o **[14 — Glossário Completo do Zero](14-glossario-termos-tecnicos-e-siglas.md)**.
3. **Execute o código real** no terminal! Nada aqui é "gerenciador de TODO": tudo roda em Python puro sobre **E-Commerce e Marketplace de verdade**.
4. Faça os **Mini-Desafios de 5 minutos** no final dos capítulos — é mexendo no código que a ficha cai!

---

**Próximo capítulo:** [01 — Por Que DDD e Clean Architecture Existem?](01-por-que-ddd-e-clean-architecture.md)
