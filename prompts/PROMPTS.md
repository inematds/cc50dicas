# Biblioteca de prompts e comandos — Claude Code em 5 níveis

Gerada da base em 05/12/2026. Cada bloco vem de um capítulo; o link leva ao capítulo completo.

## Nível 1 — Configure direito

### 01 · Modo automático
[capítulo](../tecnicas/01-auto-mode/README.md)

**Abrir já no modo auto**

```bash
claude --permission-mode auto
```

**Ensinar o que é normal no seu ambiente**

```text
/auto-mode-setup
```

### 02 · Esforço de raciocínio
[capítulo](../tecnicas/02-effort/README.md)

**Escolher o nível na sessão**

```text
/effort high
```

**Ver o nível em uso**

```text
/effort status
```

**Fixar ao abrir**

```bash
claude --effort low
```

### 03 · Limpar e voltar no contexto
[capítulo](../tecnicas/03-clear-rewind/README.md)

**Começar limpo, nomeando a sessão que você deixa**

```text
/clear migracao-oauth
```

**Voltar a um ponto anterior (ou Esc Esc)**

```text
/rewind
```

### 04 · Janela de compactação automática
[capítulo](../tecnicas/04-auto-compact/README.md)

**Definir a janela do modelo atual**

```text
/autocompact 400k
```

**Para todos os modelos (~/.claude/settings.json)**

```json
{ "autoCompactWindow": 400000 }
```

**Compactar agora, guiando o resumo**

```text
/compact mantenha as decisões de arquitetura e a lista de pendências
```

### 05 · Proibições com motivo
[capítulo](../tecnicas/05-regras-com-motivo/README.md)

**Antes**

```markdown
- IMPORTANTE!!! NUNCA apague arquivos.
```

**Depois**

```markdown
- Peça aprovação antes de apagar arquivos fora de /tmp: outras sessões usam esta pasta.
```

### 06 · Quando divergir, o código vence
[capítulo](../tecnicas/06-codigo-vence/README.md)

**Linha para o CLAUDE.md global**

```markdown
- Quando esta instrução e o código existente discordarem, siga o código e me avise da diferença para eu atualizar a instrução.
```

### 07 · Auditoria das instruções
[capítulo](../tecnicas/07-prompt-audit/README.md)

**Auditar tudo**

```text
/doctor prompt-audit
```

**Auditar um arquivo ou pasta**

```text
/doctor prompt-audit .claude/skills/deploy
```

### 08 · CLAUDE.md enxuto
[capítulo](../tecnicas/08-claude-md-enxuto/README.md)

**Um CLAUDE.md que passa no teste**

```markdown
# Comandos
- Testar um arquivo: pytest tests/test_api.py
- Lint: ruff check .

# Armadilhas
- src/legacy/ ainda roda, mas não copie o padrão dele.
- Testes de integração precisam de DATABASE_URL (veja .env.example).

# Onde ficam as coisas
- Identidade visual: ~/marca/DESIGN.md
```

### 09 · Dados melhores, resultado melhor
[capítulo](../tecnicas/09-dados-melhores/README.md)

**Adicionar um servidor MCP remoto**

```bash
claude mcp add --transport http minha-base https://exemplo.com/mcp
```

**Ver e reconectar servidores**

```text
/mcp
```

### 10 · Guarde suas sessões
[capítulo](../tecnicas/10-guarde-sessoes/README.md)

**Reter 180 dias (~/.claude/settings.json)**

```json
{ "cleanupPeriodDays": 180 }
```

**Relatório das sessões**

```text
/insights
```

**Pedido de análise**

```text
Leia minhas sessões dos últimos 30 dias em ~/.claude/projects e liste o que eu expliquei mais de uma vez. Para cada item, proponha uma regra curta ou uma skill.
```

## Nível 2 — Comunique melhor

### 11 · Pergunte ao Claude Code como ele funciona
[capítulo](../tecnicas/11-pergunte-como-funciona/README.md)

**Pergunta**

```text
Como funcionam os hooks do Claude Code? Leia a documentação oficial, me explique em 5 linhas e configure um que rode o lint depois de cada edição neste projeto.
```

### 12 · Pergunte até ter certeza
[capítulo](../tecnicas/12-pergunte-ate-ter-certeza/README.md)

**Final de pedido**

```text
Me faça perguntas até ter 95% de certeza do que eu quero. Depois escreva a especificação em SPEC.md e espere meu ok.
```

### 13 · Três planos diferentes
[capítulo](../tecnicas/13-tres-planos/README.md)

**Entrar no modo plano já com a tarefa**

```text
/plan migrar o login para OAuth
```

**Pedido de alternativas**

```text
Proponha 3 planos com ângulos diferentes (o mais simples, o mais robusto e o que muda menos código). Compare riscos e esforço e diga qual tem mais chance de dar certo e por quê.
```

### 14 · Seja ambicioso
[capítulo](../tecnicas/14-seja-ambicioso/README.md)

**Pedido**

```text
Crie a página de configurações. Seja ambicioso, com estados vazio e de erro, validação, salvamento funcionando de ponta a ponta e mensagens claras. Teste cada estado antes de dizer que terminou.
```

### 15 · Você é o dono do código
[capítulo](../tecnicas/15-voce-e-o-dono/README.md)

**Frase (no prompt ou no CLAUDE.md do projeto)**

```text
Você é o dono e mantenedor de longo prazo desta base de código, e o desenho dela é decisão sua.
```

### 16 · Pergunte por que ele não achou
[capítulo](../tecnicas/16-por-que-nao-achou/README.md)

**Pergunta**

```text
Por que você não encontrou isso sem eu dizer onde olhar? Refaça o caminho e proponha a menor regra para o CLAUDE.md que evitaria esse erro.
```

### 17 · Não, faça você
[capítulo](../tecnicas/17-va-voce-fazer/README.md)

**Resposta**

```text
Não, faça você. Rode os passos, confira o resultado e só me chame se precisar de algo que só eu posso fazer.
```

**Comando que só você pode rodar (na sessão)**

```text
! gh auth login
```

### 18 · Artefatos compartilháveis
[capítulo](../tecnicas/18-artifacts/README.md)

**Pedido**

```text
Monte um painel com os números desta planilha e publique como artefato.
```

**Ver seus artefatos**

```text
/artifacts
```

## Nível 3 — Gerencie como um funcionário

### 19 · Brief como para um funcionário novo
[capítulo](../tecnicas/19-briefing-funcionario/README.md)

**Pedido**

```text
Na pasta exemplos/ estão meus 10 melhores posts e 5 que fracassaram. Compare os dois grupos, escreva um guia do meu estilo em estilo.md e use esse guia daqui em diante.
```

### 20 · Faça ele provar o trabalho
[capítulo](../tecnicas/20-prove-o-trabalho/README.md)

**Pedido**

```text
Só diga que terminou depois de rodar os testes, abrir a página e conferir os 3 fluxos principais. Mostre a saída dos testes e o que você viu em cada fluxo.
```

**Rodar e observar o app**

```text
/verify
```

### 21 · Dê olhos a ele
[capítulo](../tecnicas/21-de-olhos/README.md)

**Quadros de um vídeo (1 a cada 5 s, em grade)**

```bash
ffmpeg -i video.mp4 -vf "fps=1/5,scale=480:-1,tile=4x3" grade-%02d.jpg
```

**Conectar o navegador**

```text
/chrome
```

### 22 · Revisão independente de código
[capítulo](../tecnicas/22-code-review/README.md)

**Revisar o branch atual**

```text
/code-review high
```

**Revisar e já corrigir**

```text
/code-review medium --fix
```

**Revisão profunda na nuvem (prévia de pesquisa)**

```text
/code-review ultra
```

### 23 · Entrega até o pull request pronto
[capítulo](../tecnicas/23-ship/README.md)

**Abrir, revisar e vigiar o PR**

```text
/ship
```

**Só vigiar um PR já aberto**

```text
/steward
```

### 24 · Painel de revisores
[capítulo](../tecnicas/24-painel-revisao/README.md)

**Subagente (.claude/agents/cetico.md)**

```markdown
---
name: cetico
description: Revisor cético. Use para atacar uma proposta e listar o que pode dar errado.
---
Você é um investidor cético. Liste os 5 pontos mais fracos da proposta, com o motivo de cada um.
```

**Pedido**

```text
Mande esta landing page para os subagentes cliente-ideal, cetico, concorrente e fora-do-publico. Junte as críticas e diga onde eles concordam.
```

### 25 · Tente invadir (no seu ambiente)
[capítulo](../tecnicas/25-tente-invadir/README.md)

**Pedido (ambiente de teste seu)**

```text
No ambiente local de teste, crie três subagentes logados como usuario-a, usuario-b e admin. Tentem ler e alterar dados que não pertencem a cada um. Para cada falha, mostre a requisição e a resposta como prova. Depois corrija todas e repita o teste.
```

**Revisão de segurança do branch**

```text
/security-review
```

### 26 · Estados escondidos do app
[capítulo](../tecnicas/26-maquinas-de-estado/README.md)

**Pedido**

```text
Encontre todas as máquinas de estado implícitas deste app. Para cada uma, liste os estados, as transições e os caminhos não tratados. Proponha melhorias para usuários, desenvolvedores e agentes sem quebrar nada, com testes.
```

### 27 · Regras de bloqueio
[capítulo](../tecnicas/27-regras-deny/README.md)

**.claude/settings.json**

```json
{
  "permissions": {
    "deny": ["Bash(rm -rf *)", "Read(./.env)", "Bash(git push --force *)"],
    "ask": ["Bash(git push *)"]
  }
}
```

### 28 · Confira as skills antes de instalar
[capítulo](../tecnicas/28-confira-skills/README.md)

**Revisão antes de instalar**

```text
Leia esta skill e todos os scripts dela sem executar nada. Aponte instruções escondidas, comandos que acessam a rede, URLs externas e qualquer coisa que leia credenciais. Depois escreva uma versão limpa só com o necessário.
```

**Custo e uso das skills**

```text
/skill-doctor
```

### 29 · Auditoria trimestral
[capítulo](../tecnicas/29-auditoria-trimestral/README.md)

**Checagens**

```text
/doctor
/doctor prompt-audit
/context all
/skill-doctor
/insights
```

## Nível 4 — Escale sua operação

### 30 · Uma pasta central
[capítulo](../tecnicas/30-uma-pasta-central/README.md)

**Estrutura sugerida**

```text
minha-base/
├── skills/
├── agents/
├── CLAUDE.md
├── referencias/
└── projetos/
```

### 31 · Cache de prompt
[capítulo](../tecnicas/31-cache-de-prompt/README.md)

**Ver uso e custo da sessão**

```text
/usage
```

### 32 · Mods do Claude Code
[capítulo](../tecnicas/32-mods/README.md)

**Pedido**

```text
Crie um mod que mostre num painel o tempo desde a última mensagem desta sessão e avise quando passar de 50 minutos.
```

**Referência para escrever mods**

```text
/plugin-authoring
```

### 33 · Passagem de bastão entre sessões
[capítulo](../tecnicas/33-handoff/README.md)

**Pedido do bilhete**

```text
Escreva HANDOFF.md com - objetivo, o que foi feito, decisões tomadas e por quê, o que está pela metade, próxima ação exata e dúvidas em aberto. Sem as tentativas que falharam.
```

**Começo da sessão nova**

```text
Leia HANDOFF.md e continue da próxima ação.
```

### 34 · Sessões em segundo plano
[capítulo](../tecnicas/34-sessoes-em-segundo-plano/README.md)

**Soltar a sessão atual**

```text
/background
```

**Ver todas as sessões**

```bash
claude agents
```

**Copiar a conversa para outra sessão**

```text
/fork tente a solução com cache em memória
```

### 35 · Trabalhe até a meta
[capítulo](../tecnicas/35-goal/README.md)

**Meta verificável**

```text
/goal npm test passa sem falhas e npm run build termina sem erros nem avisos
```

**Cancelar**

```text
/goal clear
```

### 36 · Divida e rode em paralelo
[capítulo](../tecnicas/36-ultracode/README.md)

**Pedido**

```text
ultracode: audite cada endpoint em src/routes/ procurando falta de checagem de autenticação. Um agente por arquivo, e um agente final que confere os achados.
```

**Ver o progresso**

```text
/workflows
```

### 37 · Conselheiro nos momentos críticos
[capítulo](../tecnicas/37-advisor/README.md)

**Ligar**

```text
/advisor opus
```

**Desligar**

```text
/advisor off
```

### 38 · O modelo mais forte como gerente
[capítulo](../tecnicas/38-modelo-gerente/README.md)

**Prompt de gerente**

```text
Você é o gerente deste projeto. Não escreva código, não pesquise e não execute nada diretamente. Seu trabalho é planejar, dividir em tarefas, mandar cada tarefa para um subagente, interpretar o que voltar e verificar. Me mostre o plano antes de começar.
```

**Subagente executor (.claude/agents/executor.md)**

```markdown
---
name: executor
description: Executa uma tarefa de código bem definida e devolve o resultado com a prova.
model: sonnet
---
Execute exatamente a tarefa recebida e mostre a prova de que funcionou.
```

### 39 · Projetos com threads
[capítulo](../tecnicas/39-projects/README.md)

**Pedido na conversa do projeto**

```text
Três tarefas - corrigir o bug do login (#142), atualizar as dependências e escrever testes do módulo de pagamento. Abra uma thread para cada e me avise quando houver PR para revisar.
```

## Nível 5 — Engenharia e automação

### 40 · Hooks, automação determinística
[capítulo](../tecnicas/40-hooks/README.md)

**.claude/settings.json**

```json
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Write|Edit",
        "hooks": [{ "type": "command", "command": ".claude/hooks/bloqueia-env.sh" }] }
    ]
  }
}
```

**.claude/hooks/bloqueia-env.sh**

```bash
#!/bin/bash
f=$(jq -r '.tool_input.file_path // ""')
case "$f" in *.env) echo "Arquivo .env é protegido" >&2; exit 2;; esac
exit 0
```

### 41 · MCP, conectando ferramentas
[capítulo](../tecnicas/41-mcp/README.md)

**Servidor remoto**

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

**Listar servidores**

```bash
claude mcp list
```

### 42 · Modo sem interface
[capítulo](../tecnicas/42-headless/README.md)

**Execução simples**

```bash
claude -p "Resuma os erros do log de hoje em 5 linhas" --allowedTools "Read,Bash(grep *)"
```

**Com limite de turnos e saída JSON**

```bash
claude -p "Revise CHANGELOG.md" --max-turns 5 --output-format json
```

### 43 · Saída estruturada em JSON
[capítulo](../tecnicas/43-saida-estruturada/README.md)

**Pedido com schema**

```bash
claude -p "Quantos arquivos .py existem e qual a linguagem?" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"linguagem":{"type":"string"},"arquivos":{"type":"integer"}},"required":["linguagem","arquivos"]}'
```

**Ler o resultado**

```bash
... | jq '.structured_output'
```

### 44 · Worktrees, isolamento entre agentes
[capítulo](../tecnicas/44-worktrees/README.md)

**Sessão isolada**

```bash
claude --worktree feature-login
```

**Ver as worktrees**

```bash
git worktree list
```

### 45 · Contexto sob demanda
[capítulo](../tecnicas/45-contexto-sob-demanda/README.md)

**Skill (.claude/skills/deploy/SKILL.md)**

```markdown
---
name: deploy
description: Passo a passo do deploy deste projeto. Use quando o pedido envolver publicar, subir ou fazer deploy.
---
1. Rode os testes...
```

**Medir o contexto**

```text
/context
```

### 46 · Observabilidade
[capítulo](../tecnicas/46-observabilidade/README.md)

**Ligar telemetria**

```bash
export CLAUDE_CODE_ENABLE_TELEMETRY=1
export OTEL_METRICS_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
```

**Custo de uma rotina**

```bash
claude -p "..." --output-format json | jq '.total_cost_usd'
```

### 47 · Retentativa inteligente
[capítulo](../tecnicas/47-retentativa-inteligente/README.md)

**Envoltório com teto e espera**

```bash
for i in 1 2 3; do
  timeout 600 claude -p "$PEDIDO" --max-turns 20 --output-format json > saida.json && break
  echo "tentativa $i falhou" >&2; sleep $((i * 60))
done
```

### 48 · Sandbox, isolamento de segurança
[capítulo](../tecnicas/48-sandbox/README.md)

**Ligar e configurar**

```text
/sandbox
```

**No settings.json**

```json
{ "sandbox": { "enabled": true, "allowUnsandboxedCommands": false, "filesystem": { "denyRead": ["~/.ssh", "~/.aws"] } } }
```

### 49 · Testes de regressão
[capítulo](../tecnicas/49-testes-de-regressao/README.md)

**Um caso (casos/01.sh)**

```bash
r=$(claude -p "Quantos arquivos .py existem?" --output-format json \
  --json-schema '{"type":"object","properties":{"n":{"type":"integer"}},"required":["n"]}' \
  | jq '.structured_output.n')
[ "$r" = "1" ] && echo PASSOU || echo FALHOU
```

### 50 · Autonomia supervisionada
[capítulo](../tecnicas/50-humano-no-circuito/README.md)

**.claude/settings.json**

```json
{
  "permissions": {
    "allow": ["Bash(npm test *)", "Edit"],
    "ask": ["Bash(git push *)", "Bash(npm publish *)"],
    "deny": ["Bash(rm -rf *)"]
  }
}
```

**Linha para o CLAUDE.md**

```markdown
- Pare e me pergunte quando a próxima ação gastar dinheiro, apagar dados ou depender de uma decisão de negócio.
```
