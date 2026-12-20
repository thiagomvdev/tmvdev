# dio-agent-appsec

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como mentor de cibersegurança: em vez de responder direto, o agente entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção.

Nenhum modelo foi treinado. O agente aprende apenas pelo que está escrito nos arquivos (skill, conhecimento e persona).

## A especialização e por quê

<!-- Escreva com as suas palavras: por que análise de vulnerabilidades? O que muda no comportamento do agente? -->

Especialização escolhida: **análise de vulnerabilidades (AppSec)**.

## Arquivos criados ou alterados

| Arquivo | Tipo | O que faz |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | criado | Roteiro que o agente segue: contexto, impacto, probabilidade, severidade e correção |
| `skills/vulnerability-analysis/README.md` | criado | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | criado | Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| `agent/persona.md` | alterado | Trecho que define a postura de mentor de segurança |
| `AGENTS.md` | alterado | Linha na tabela de skills indicando quando usar a nova skill |
| `app.py` | criado | App de login de laboratório usado nos testes |

## Como rodar o agente

1. Instale o Hermes seguindo a documentação indicada no README do repositório base.
2. Clone este repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/dio-agent-appsec
   cd dio-agent-appsec
   ```
3. Abra o terminal **na pasta do projeto** e rode:
   ```bash
   hermes
   ```
   Se for aberto em outra pasta, o agente não encontra os arquivos.

## Teste com código vulnerável

O `app.py` é um login de laboratório com SQLite e dados fictícios. Para executá-lo:

```bash
python app.py
```

Fluxo do teste:

1. Pedir ao agente, como especialista em AppSec, que analise o `app.py`: encontrar a falha, explicar a exploração, citar a técnica do MITRE ATT&CK e reescrever o código.
2. Aplicar a correção e pedir uma nova varredura para confirmar a mitigação.
3. Descrever um cenário (por exemplo, um servidor Ubuntu de laboratório exposto na internet) e verificar se o agente pergunta o contexto antes de sugerir comandos.

> Todos os testes usam apenas código e servidores próprios, de laboratório.

## Evidências

<!-- Adicione os prints na pasta docs/ e referencie aqui. Todo arquivo citado precisa existir. -->

- Análise do `app.py` pelo agente: `docs/analise-app.png`
- Perguntas de contexto feitas pelo agente: `docs/perguntas-contexto.png`
- Comparação com um chat genérico (opcional): `docs/comparacao-chat-generico.png`

## Melhoria escolhida

<!-- Escolha uma e descreva: formato fixo de análise (impacto, probabilidade, severidade), skill de testes de segurança, trilha de estudos, novos cenários ou revisão no fluxo DevSecOps. -->

## Aviso

Material educacional. O código vulnerável existe só para estudo em ambiente controlado.
