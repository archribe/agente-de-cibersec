# GuardAI — DIO Agent especializado em Cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para análise de vulnerabilidades e mentoria em segurança da informação.

Este repositório é a entrega do desafio **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades** do Bootcamp Santander Cibersegurança (DIO).

O objetivo foi transformar o DIO Agent em um mentor de AppSec: em vez de responder direto, ele **entende o contexto**, avalia **impacto, probabilidade e severidade** e orienta a correção de forma defensiva — sem entregar exploits prontos.

---

## Especialização e por quê

O agente original é um mentor educacional da DIO. Aqui ele ganhou uma especialização em **segurança da informação**, focada em:

1. **Análise de vulnerabilidades** — identificar falhas (ex.: SQL Injection), explicar o risco e orientar a mitigação.
2. **Postura de mentor em segurança** — perguntar contexto antes de sugerir qualquer comando ou correção.
3. **Correção prática de código** — reescrever trechos inseguros (consultas parametrizadas, hash de senhas, comparação em tempo constante) e validar com testes.

**Por que essa especialização?** Porque cibersegurança se aprende fazendo análise e correção, não só memorizando termos. O agente conduz o estudante pelo mesmo raciocínio que um profissional de AppSec usaria.

**Melhoria escolhida:** além da skill de análise, o agente foi ensinado a **corrigir código vulnerável** (login com SQL Injection → consultas parametrizadas + PBKDF2-HMAC-SHA256) e a validar a correção com testes automatizados.

---

## Arquivos criados ou alterados

| Arquivo | O que faz |
|---------|-----------|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro que o agente segue para analisar vulnerabilidades (contexto → risco → severidade → orientação defensiva) |
| `skills/vulnerability-analysis/README.md` | Explica a skill para pessoas (estudantes e revisores) |
| `agent/knowledge/security-basics.md` | Fundamentos: tríade CIA, vulnerabilidade, ameaça, risco e boas práticas |
| `agent/persona.md` | Trecho de especialização em segurança (perguntar antes de agir, postura defensiva) |
| `AGENTS.md` | Linha na tabela de skills + seção Security Skills apontando para `vulnerability-analysis` |
| `examples/app-vulneravel.py` | Código de exemplo com SQL Injection (laboratório) |
| `examples/app.py` | Código corrigido (consultas parametrizadas + hash de senha) |
| `tests/test_app.py` | Testes que validam hash, login seguro e rejeição de injeção SQL |

Os demais arquivos (skills originais, docs da DIO, etc.) vêm do repositório base e foram mantidos.

---

## Como rodar o agente

1. **Instale um harness** compatível com `AGENTS.md`. Exemplos:
   - [Hermes](https://hermes-agent.nousresearch.com/docs) (usado nas aulas do desafio)
   - [Google Antigravity](https://antigravity.google/docs)
   - [Claude Code](https://code.claude.com/docs)

2. **Clone ou baixe este repositório** e abra a pasta do projeto no harness (a pasta que contém o `AGENTS.md`).

   ```bash
   git clone https://github.com/SEU-USUARIO/guardai-dio-agent.git
   cd guardai-dio-agent
   ```

3. **Importante:** abra o terminal **dentro da pasta do projeto**. Se o harness rodar em outro diretório, ele não encontra os arquivos de skill e conhecimento.

4. **Converse naturalmente.** Exemplos de prompt:

   ```
   Atue como especialista em AppSec. Leia o arquivo examples/app-vulneravel.py.
   Identifique se existe vulnerabilidade crítica, explique como um atacante
   poderia explorá-la, cite a técnica no MITRE ATT&CK e reescreva o código
   de forma segura.
   ```

   ```
   Tenho um servidor Ubuntu de laboratório exposto na internet.
   Quero avaliar os riscos antes de qualquer comando.
   ```

O agente deve **perguntar contexto** (sistema, exposição, dados sensíveis) antes de sugerir ações, e seguir a skill `vulnerability-analysis` quando o tema for segurança.

---

## Evidências (prints)

Na pasta `examples/` há capturas da sessão com o agente:

- `codigo-vulneravel-antesdoagente.png` — análise do código vulnerável
- `codigo-corrigido-peloagente.png` — código endurecido (hash + consulta parametrizada) e validação com testes

Use esses prints no GitHub e na submissão do desafio; evidência pesa no portfólio.

---

## Demonstração: do vulnerável ao seguro

### Antes (SQL Injection)

O login montava a query concatenando a entrada do usuário:

```python
query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
```

Um atacante poderia injetar condições sempre verdadeiras e contornar a autenticação. Técnica relacionada no MITRE ATT&CK: **T1190 – Exploit Public-Facing Application**.

### Depois (mitigações aplicadas)

- Consulta **parametrizada** (`?` + tupla de parâmetros).
- Senhas armazenadas como **hash PBKDF2-HMAC-SHA256** (600.000 iterações, salt aleatório por senha).
- Comparação de hash em **tempo constante** (`hmac.compare_digest`).
- Hash dummy para usuários inexistentes (reduz timing que revelaria se a conta existe).

Os testes em `tests/test_app.py` confirmam:

- salt diferente a cada hash;
- senha em texto puro nunca é armazenada;
- login legítimo funciona;
- tentativa de injeção SQL é rejeitada.

Para rodar os testes:

```bash
python -m unittest discover -s tests -v
```

---

## Estrutura do repositório

```
guardai-dio-agent/
├── README.md                          # Este arquivo
├── AGENTS.md                          # Definição do agente (inclui skill de segurança)
├── CLAUDE.md                          # Atalho para Claude Code
├── agent/
│   ├── persona.md                     # Personalidade + especialização em segurança
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md         # Fundamentos de segurança (novo)
├── skills/
│   ├── vulnerability-analysis/        # Skill nova do desafio
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── explain-concept/
│   ├── web-search/
│   ├── portfolio-review/
│   └── ai-builder-path/
├── examples/
│   ├── app-vulneravel.py              # Código com SQL Injection (lab)
│   └── app.py                         # Código corrigido
├── tests/
│   └── test_app.py
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## Checklist de entrega

- [x] Skill `vulnerability-analysis` com `SKILL.md` (`name` + `description`) e `README.md`
- [x] Skill registrada na tabela do `AGENTS.md`
- [x] `agent/knowledge/security-basics.md` com CIA, vulnerabilidade, ameaça, risco e boas práticas
- [x] Trecho de especialização em `agent/persona.md`
- [x] Exemplos de código vulnerável e corrigido (somente laboratório)
- [x] README explica especialização, arquivos alterados e como rodar
- [x] Repositório público, nome legível, em minúsculas e sem acento

---

## Base e créditos

Projeto evoluído a partir do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), no contexto do Bootcamp Santander Cibersegurança — DIO.

Bons estudos e boa análise. 🛡️
