# Plano do curso ê¢â¬â openpcbot v3: seu Jarvis local

Formato: `formato-curso-v2` (ARCKHê AI, dark êÂ¢mbar + camada de aprendizagem). Self-contained,
abre em `file://`, publica no GitHub Pages da raiz (`linnoff88-dev/curso-openpcbotv3`).

- **courseId** (`<meta name="ARCKHê-course">` e `manifest.course`): `curso-openpcbotv3`
- **TêÂ­tulo:** openpcbot v3: seu Jarvis local
- **SubtêÂ­tulo:** assistente pessoal multicanal com fila durêÂ¡vel, cêÂ©rebro com memêÂ³ria e custo por chamada, rodando na sua mêÂ¡quina
- **PêÂºblico:** quem vai instalar, usar e configurar o v3 (o Nei hoje; qualquer pessoa têÂ©cnica que clone o repo). Define termos na primeira apariêÂ§êÂ£o (erro #31).
- **Fonte de verdade do conteêÂºdo:** `~/projetos/openpcbotv3/README.md` (seêÂ§êÂµes 1 a 15, incluindo 9b), `CHANGELOG.md` (3.0.0 a 3.2.3), `CLAUDE.md`, `docs/CONECTORES.md`, `docs/INCORPORAR-V3.md`, `PLANO-MIGRACAO-V3.md`. Nada inventado: comando, flag, arquivo e nêÂºmero saem desses arquivos. Se nêÂ£o estiver lêÂ¡, nêÂ£o entra.
- **Template de estrutura:** os arquivos jêÂ¡ em `curso/trilhaN/index.html` e `modulo-N-1.html` (copiados de `curso-open-source-ai-v2`). Manter nav, CSS, snippets, medidores, `data-ARCKHê-*`, TOC. Trocar TODO o conteêÂºdo.

## Trilhas e mêÂ³dulos (4 trilhas êâ 2 mêÂ³dulos, 6 têÂ³picos cada = 48 têÂ³picos)

### Trilha 1 êÂ· Fundamentos (emerald) ê¢â¬â "Entenda o que roda"
- **1.1 O que êÂ© o openpcbot v3** êÂ· ê°Å¸Â§Â  êÂ· "Um Jarvis que cabe na sua mêÂ¡quina"
  TêÂ³picos: (1) assistente pessoal multicanal: Telegram, CLI, HTTP; (2) as seis camadas: canais, bus, fila, orquestrador, cêÂ©rebro, gestor do Ollama, custo; (3) de onde veio: v1 ê¢â â v2 (`openpcbot`, `@ARCKHêclaudebot`) ê¢â â v3 ao lado (`@ARCKHêv3bot`, porta 3142), estrangulamento, nêÂ£o corte; (4) o que roda local e o que vai pra nuvem: Ollama (custo zero) vs OpenRouter/Claude por tier; (5) regras de ouro (mêÂ³dulo ê¢â°Â¤500 linhas, toda chamada de LLM pelo gateway, Ollama sêÂ³ via systemd, sem mêÂ­dia paga sem confirmaêÂ§êÂ£o); (6) o que ele jêÂ¡ faz hoje (3.2.3) e o que ainda nêÂ£o (fase 8, fase 10).
- **1.2 O caminho de uma mensagem** êÂ· ê°Å¸ââ¬ êÂ· "Do Telegram ao resultado, passo a passo"
  TêÂ³picos: (1) adaptador de canal publica no bus; chats que respondem vs chats observados; (2) janela `collect` de 2 s e os outros modos; (3) roteador em Ollama pequeno decide direto vs agente e o tier; (4) resposta direta: identidade + persona + USER.md + memêÂ³ria em 3 camadas + histêÂ³rico; (5) agente: job na lane `agente`, `claude -p`, especialistas read-only em paralelo + lead, sessêÂ£o retomada; (6) depois da resposta: turno logado, memêÂ³ria com regex PT-BR, proposta pro vault, custo em `chamadas_llm`.

### Trilha 2 êÂ· Instalar e operar (blue) ê¢â¬â "Coloque no ar e mantenha no ar"
- **2.1 Subir o v3** êÂ· ê°Å¸Å¡â¬ êÂ· "Do clone ao serviêÂ§o em 20 minutos"
  TêÂ³picos: (1) prêÂ©-requisitos: Node, Ollama como serviêÂ§o systemd na 11434, `claude` CLI, `.env` do v2 pras keys compartilhadas; (2) bot prêÂ³prio no BotFather e `TELEGRAM_BOT_TOKEN_V3` (o token do v2 êÂ© recusado); (3) `.env` do v3: `ALLOWED_CHAT_ID`, `PORT_V3`, `PISO_RAM_GB`, `ORCAMENTO_MENSAL_USD`, `DASHBOARD_TOKEN_V3`, `HTTP_BIND_V3`; (4) `config/*.yaml`: `ollama.yaml` (papêÂ©is roteador/geral/embed, mesmas tags do v2), `precos.yaml`, `orcamento.yaml`; (5) `bash scripts/instalar-servico.sh`: build, unit `--user`, `MemoryMax=2G`, restart sem sudo; (6) primeira conversa: `/versao`, `/health`, `/chatid`, `npm run cli`.
- **2.2 Operar no dia a dia** êÂ· ê°Å¸Â©Âº êÂ· "DiagnêÂ³stico, logs e o que fazer quando quebra"
  TêÂ³picos: (1) `npm run doctor` (o que cada linha checa) e `npm run doctor -- --deep` (4 probes reais); (2) `journalctl --user -u openpcbotv3` e o dashboard em `:3142/`; (3) `/health`, `/status`, `/usage`: ler fila, Ollama, RAM, custo; (4) alertas no Telegram com dedupe (Ollama fora, RAM baixa, lease morto, zumbi, 3 falhas, orêÂ§amento 70/100 %); (5) backup noturno `VACUUM INTO` + `age`/gzip, retenêÂ§êÂ£o 14, e restauraêÂ§êÂ£o; (6) quando quebra: `FALHAS.md` (uma linha por falha), restart, `/parar tudo`, garantias de memêÂ³ria na coexistêÂªncia (nunca descarregar modelo alheio).

### Trilha 3 êÂ· Usar no dia a dia (purple) ê¢â¬â "Converse, delegue, lembre"
- **3.1 Comandos e conversa** êÂ· ê°Å¸âÂ¬ êÂ· "Tudo que o bot entende"
  TêÂ³picos: (1) mapa dos comandos por grupo (fila, custo, saêÂºde, memêÂ³ria, tarefas, cron, controle da conversa); (2) fila na prêÂ¡tica: `/status [id]`, `/cancelar`, `/prioridade`, lanes `chat|agente|ollama|cron|io`; (3) `/tarefa add [quando] <texto>`, formatos de `quando`, lembretes, `/daily` êÂ s 8h; (4) `/cron lista|on|off` e os jobs padrêÂ£o (lembretes, indexar-memoria, decaimento, consolidacao-noturna, backup-noturno, daily-8h); (5) `/agentes`, `/skills`, `/novo` vs `/compress`; (6) pedir trabalho de agente: como escrever o pedido, acompanhar com `/status N`, o que volta e onde fica (`store/saidas`).
- **3.2 CêÂ©rebro e conectores** êÂ· ê°Å¸Â§Â¬ êÂ· "MemêÂ³ria que aprende com vocêÂª"
  TêÂ³picos: (1) o que o cêÂ©rebro guarda: `memories` (FTS5 + salience), vetores bge-m3, `conversation_log`, insights; (2) `/memoria lista|buscar|salvar|esquecer` e o retrieval em 3 camadas com teto de tokens; (3) vault: `MEMORY.md` e `USER.md`, propostas automêÂ¡ticas, `/memoria propostas|aprovar|descartar`; (4) consolidaêÂ§êÂ£o noturna: duplicatas, contradiêÂ§êÂµes ê¢â â `superseded`, insights, `/consolidar`; (5) conectores: vêÂ¡rias contas Gmail, vêÂ¡rias agendas, Telegram observado (`/fontes`, `/fontes ingerir gmail|agenda`, `docs/CONECTORES.md`, credencial Google uma vez, `token_gmail_<conta>.json`); (6) o que a memêÂ³ria ainda nêÂ£o faz (frase inteira, nêÂ£o fato extraêÂ­do) e como corrigir uma memêÂ³ria errada.

### Trilha 4 êÂ· Configurar e estender (amber) ê¢â¬â "Deixe o Jarvis com a sua cara"
- **4.1 Controle da conversa** êÂ· ê°Å¸Å½âºê¯Â¸Â êÂ· "Parar, priorizar, dar voz"
  TêÂ³picos: (1) interruptores `/parar tudo|agentes|<agente> [motivo]` e `/retomar`: o que bloqueia, o que continua, persistêÂªncia em `prefs`, o limite de 30 s; (2) modos de fila `/fila collect|followup|steer|interrupt` com a diferenêÂ§a honesta pro OpenClaw (steer nêÂ£o injeta no agente; interrupt descarta resposta em voo por geraêÂ§êÂ£o); (3) persona em 3 camadas: `IDENTIDADE.md`, `agents/<id>/SOUL.md`, `personalidades/<nome>.md` + `/personality`; (4) `/context [detail]`: ler o custo fixo do prompt e cortar overhead; (5) `mcp_config` por agente com `--strict-mcp-config`; (6) `/ajuda <comando>` e o CHANGELOG 3.2.x como fonte.
- **4.2 Agentes, skills, custo e o que vem** êÂ· ê°Å¸Â§Â© êÂ· "Estenda sem quebrar"
  TêÂ³picos: (1) `agents/<id>/agent.yaml` + `CLAUDE.md`: modelo (alias opus/sonnet/haiku/fable), effort, `read_only`, `cwd`; especialistas vs lead; (2) `skills/<id>/SKILL.md`: sêÂ³ metadata entra no prompt, rascunhos em `skills/_rascunhos/`, as 15 skills herdadas do v2; (3) custo: tiers localê¢â âbaratoê¢â âpremium, `precos.yaml`, orêÂ§amento com aviso 70 % e trava 100 %, `/usage` por tier e agente; (4) gestor do Ollama: papêÂ©is, 1 modelo grande residente, preflight de RAM, `descarregar_alheios: false`, `/ollama preflight <m>`; (5) canais extras: Slack (probe OAuth, desligado atêÂ© o corte), WhatsApp (recusa enquanto o v2 êÂ© dono), HTTP `POST /mensagem`; (6) roadmap: fase 8 (corte, sêÂ³ com ordem), fase 10 (cliente MCP no caminho Ollama, servidor MCP do ARCKHêvox, voz no Telegram), `docs/INCORPORAR-V3.md` e o que Hermes/OpenClaw ensinaram.

## Regras de conteêÂºdo (alêÂ©m dos erros crêÂ­ticos da skill)

- Sem travessêÂ£o em nenhum texto (regra da identidade do projeto). Sem clichêÂª.
- Todo comando, flag, arquivo e nêÂºmero vem da fonte de verdade. Marcar variêÂ¡vel com `<isto-voce-troca>`.
- Cada mêÂ³dulo: 6 têÂ³picos, 500 a 800 linhas, ê¢â°Â¥2 SVG futuristas inline (cor da trilha + ciano `#697B93`, `role="img"` + `aria-label` que ensina), ê¢â°Â¥2 grids ê¢Åâ/ê¢Åâ, ê¢â°Â¥1 timeline, ê¢â°Â¥2 tip boxes, ê¢â°Â¥1 code box copy-run com objetivo + bloco + como verificar (mêÂ³dulos prêÂ¡ticos: todos exceto 1.1, que ainda tem ê¢â°Â¥1 code box de `/versao`).
- MêÂ³dulos de fundamento (1.1, 1.2) definem cada termo na primeira vez ("Novo aqui?").
- IDs: `data-ARCKHê-topic="modulo-N-M#topico-K"`, `data-ARCKHê-module="N-M"`, `data-ARCKHê-block="mN-M-tK-pJ"`.
- Manifesto idêÂªntico em todas as pêÂ¡ginas (o `index.html` da raiz êÂ© a referêÂªncia; um script confere).
