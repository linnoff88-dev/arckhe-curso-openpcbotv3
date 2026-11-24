# Plano do curso â€” openpcbot v3: seu Jarvis local

Formato: `formato-curso-v2` (ARCKHÉ AI, dark Ã¢mbar + camada de aprendizagem). Self-contained,
abre em `file://`, publica no GitHub Pages da raiz (`linnoff88-dev/curso-openpcbotv3`).

- **courseId** (`<meta name="ARCKHÉ-course">` e `manifest.course`): `curso-openpcbotv3`
- **TÃ­tulo:** openpcbot v3: seu Jarvis local
- **SubtÃ­tulo:** assistente pessoal multicanal com fila durÃ¡vel, cÃ©rebro com memÃ³ria e custo por chamada, rodando na sua mÃ¡quina
- **PÃºblico:** quem vai instalar, usar e configurar o v3 (o Nei hoje; qualquer pessoa tÃ©cnica que clone o repo). Define termos na primeira apariÃ§Ã£o (erro #31).
- **Fonte de verdade do conteÃºdo:** `~/projetos/openpcbotv3/README.md` (seÃ§Ãµes 1 a 15, incluindo 9b), `CHANGELOG.md` (3.0.0 a 3.2.3), `CLAUDE.md`, `docs/CONECTORES.md`, `docs/INCORPORAR-V3.md`, `PLANO-MIGRACAO-V3.md`. Nada inventado: comando, flag, arquivo e nÃºmero saem desses arquivos. Se nÃ£o estiver lÃ¡, nÃ£o entra.
- **Template de estrutura:** os arquivos jÃ¡ em `curso/trilhaN/index.html` e `modulo-N-1.html` (copiados de `curso-open-source-ai-v2`). Manter nav, CSS, snippets, medidores, `data-ARCKHÉ-*`, TOC. Trocar TODO o conteÃºdo.

## Trilhas e mÃ³dulos (4 trilhas Ã— 2 mÃ³dulos, 6 tÃ³picos cada = 48 tÃ³picos)

### Trilha 1 Â· Fundamentos (emerald) â€” "Entenda o que roda"
- **1.1 O que Ã© o openpcbot v3** Â· ðŸ§  Â· "Um Jarvis que cabe na sua mÃ¡quina"
  TÃ³picos: (1) assistente pessoal multicanal: Telegram, CLI, HTTP; (2) as seis camadas: canais, bus, fila, orquestrador, cÃ©rebro, gestor do Ollama, custo; (3) de onde veio: v1 â†’ v2 (`openpcbot`, `@ARCKHÉclaudebot`) â†’ v3 ao lado (`@ARCKHÉv3bot`, porta 3142), estrangulamento, nÃ£o corte; (4) o que roda local e o que vai pra nuvem: Ollama (custo zero) vs OpenRouter/Claude por tier; (5) regras de ouro (mÃ³dulo â‰¤500 linhas, toda chamada de LLM pelo gateway, Ollama sÃ³ via systemd, sem mÃ­dia paga sem confirmaÃ§Ã£o); (6) o que ele jÃ¡ faz hoje (3.2.3) e o que ainda nÃ£o (fase 8, fase 10).
- **1.2 O caminho de uma mensagem** Â· ðŸ”€ Â· "Do Telegram ao resultado, passo a passo"
  TÃ³picos: (1) adaptador de canal publica no bus; chats que respondem vs chats observados; (2) janela `collect` de 2 s e os outros modos; (3) roteador em Ollama pequeno decide direto vs agente e o tier; (4) resposta direta: identidade + persona + USER.md + memÃ³ria em 3 camadas + histÃ³rico; (5) agente: job na lane `agente`, `claude -p`, especialistas read-only em paralelo + lead, sessÃ£o retomada; (6) depois da resposta: turno logado, memÃ³ria com regex PT-BR, proposta pro vault, custo em `chamadas_llm`.

### Trilha 2 Â· Instalar e operar (blue) â€” "Coloque no ar e mantenha no ar"
- **2.1 Subir o v3** Â· ðŸš€ Â· "Do clone ao serviÃ§o em 20 minutos"
  TÃ³picos: (1) prÃ©-requisitos: Node, Ollama como serviÃ§o systemd na 11434, `claude` CLI, `.env` do v2 pras keys compartilhadas; (2) bot prÃ³prio no BotFather e `TELEGRAM_BOT_TOKEN_V3` (o token do v2 Ã© recusado); (3) `.env` do v3: `ALLOWED_CHAT_ID`, `PORT_V3`, `PISO_RAM_GB`, `ORCAMENTO_MENSAL_USD`, `DASHBOARD_TOKEN_V3`, `HTTP_BIND_V3`; (4) `config/*.yaml`: `ollama.yaml` (papÃ©is roteador/geral/embed, mesmas tags do v2), `precos.yaml`, `orcamento.yaml`; (5) `bash scripts/instalar-servico.sh`: build, unit `--user`, `MemoryMax=2G`, restart sem sudo; (6) primeira conversa: `/versao`, `/health`, `/chatid`, `npm run cli`.
- **2.2 Operar no dia a dia** Â· ðŸ©º Â· "DiagnÃ³stico, logs e o que fazer quando quebra"
  TÃ³picos: (1) `npm run doctor` (o que cada linha checa) e `npm run doctor -- --deep` (4 probes reais); (2) `journalctl --user -u openpcbotv3` e o dashboard em `:3142/`; (3) `/health`, `/status`, `/usage`: ler fila, Ollama, RAM, custo; (4) alertas no Telegram com dedupe (Ollama fora, RAM baixa, lease morto, zumbi, 3 falhas, orÃ§amento 70/100 %); (5) backup noturno `VACUUM INTO` + `age`/gzip, retenÃ§Ã£o 14, e restauraÃ§Ã£o; (6) quando quebra: `FALHAS.md` (uma linha por falha), restart, `/parar tudo`, garantias de memÃ³ria na coexistÃªncia (nunca descarregar modelo alheio).

### Trilha 3 Â· Usar no dia a dia (purple) â€” "Converse, delegue, lembre"
- **3.1 Comandos e conversa** Â· ðŸ’¬ Â· "Tudo que o bot entende"
  TÃ³picos: (1) mapa dos comandos por grupo (fila, custo, saÃºde, memÃ³ria, tarefas, cron, controle da conversa); (2) fila na prÃ¡tica: `/status [id]`, `/cancelar`, `/prioridade`, lanes `chat|agente|ollama|cron|io`; (3) `/tarefa add [quando] <texto>`, formatos de `quando`, lembretes, `/daily` Ã s 8h; (4) `/cron lista|on|off` e os jobs padrÃ£o (lembretes, indexar-memoria, decaimento, consolidacao-noturna, backup-noturno, daily-8h); (5) `/agentes`, `/skills`, `/novo` vs `/compress`; (6) pedir trabalho de agente: como escrever o pedido, acompanhar com `/status N`, o que volta e onde fica (`store/saidas`).
- **3.2 CÃ©rebro e conectores** Â· ðŸ§¬ Â· "MemÃ³ria que aprende com vocÃª"
  TÃ³picos: (1) o que o cÃ©rebro guarda: `memories` (FTS5 + salience), vetores bge-m3, `conversation_log`, insights; (2) `/memoria lista|buscar|salvar|esquecer` e o retrieval em 3 camadas com teto de tokens; (3) vault: `MEMORY.md` e `USER.md`, propostas automÃ¡ticas, `/memoria propostas|aprovar|descartar`; (4) consolidaÃ§Ã£o noturna: duplicatas, contradiÃ§Ãµes â†’ `superseded`, insights, `/consolidar`; (5) conectores: vÃ¡rias contas Gmail, vÃ¡rias agendas, Telegram observado (`/fontes`, `/fontes ingerir gmail|agenda`, `docs/CONECTORES.md`, credencial Google uma vez, `token_gmail_<conta>.json`); (6) o que a memÃ³ria ainda nÃ£o faz (frase inteira, nÃ£o fato extraÃ­do) e como corrigir uma memÃ³ria errada.

### Trilha 4 Â· Configurar e estender (amber) â€” "Deixe o Jarvis com a sua cara"
- **4.1 Controle da conversa** Â· ðŸŽ›ï¸ Â· "Parar, priorizar, dar voz"
  TÃ³picos: (1) interruptores `/parar tudo|agentes|<agente> [motivo]` e `/retomar`: o que bloqueia, o que continua, persistÃªncia em `prefs`, o limite de 30 s; (2) modos de fila `/fila collect|followup|steer|interrupt` com a diferenÃ§a honesta pro OpenClaw (steer nÃ£o injeta no agente; interrupt descarta resposta em voo por geraÃ§Ã£o); (3) persona em 3 camadas: `IDENTIDADE.md`, `agents/<id>/SOUL.md`, `personalidades/<nome>.md` + `/personality`; (4) `/context [detail]`: ler o custo fixo do prompt e cortar overhead; (5) `mcp_config` por agente com `--strict-mcp-config`; (6) `/ajuda <comando>` e o CHANGELOG 3.2.x como fonte.
- **4.2 Agentes, skills, custo e o que vem** Â· ðŸ§© Â· "Estenda sem quebrar"
  TÃ³picos: (1) `agents/<id>/agent.yaml` + `CLAUDE.md`: modelo (alias opus/sonnet/haiku/fable), effort, `read_only`, `cwd`; especialistas vs lead; (2) `skills/<id>/SKILL.md`: sÃ³ metadata entra no prompt, rascunhos em `skills/_rascunhos/`, as 15 skills herdadas do v2; (3) custo: tiers localâ†’baratoâ†’premium, `precos.yaml`, orÃ§amento com aviso 70 % e trava 100 %, `/usage` por tier e agente; (4) gestor do Ollama: papÃ©is, 1 modelo grande residente, preflight de RAM, `descarregar_alheios: false`, `/ollama preflight <m>`; (5) canais extras: Slack (probe OAuth, desligado atÃ© o corte), WhatsApp (recusa enquanto o v2 Ã© dono), HTTP `POST /mensagem`; (6) roadmap: fase 8 (corte, sÃ³ com ordem), fase 10 (cliente MCP no caminho Ollama, servidor MCP do ARCKHÉvox, voz no Telegram), `docs/INCORPORAR-V3.md` e o que Hermes/OpenClaw ensinaram.

## Regras de conteÃºdo (alÃ©m dos erros crÃ­ticos da skill)

- Sem travessÃ£o em nenhum texto (regra da identidade do projeto). Sem clichÃª.
- Todo comando, flag, arquivo e nÃºmero vem da fonte de verdade. Marcar variÃ¡vel com `<isto-voce-troca>`.
- Cada mÃ³dulo: 6 tÃ³picos, 500 a 800 linhas, â‰¥2 SVG futuristas inline (cor da trilha + ciano `#38bdf8`, `role="img"` + `aria-label` que ensina), â‰¥2 grids âœ“/âœ—, â‰¥1 timeline, â‰¥2 tip boxes, â‰¥1 code box copy-run com objetivo + bloco + como verificar (mÃ³dulos prÃ¡ticos: todos exceto 1.1, que ainda tem â‰¥1 code box de `/versao`).
- MÃ³dulos de fundamento (1.1, 1.2) definem cada termo na primeira vez ("Novo aqui?").
- IDs: `data-ARCKHÉ-topic="modulo-N-M#topico-K"`, `data-ARCKHÉ-module="N-M"`, `data-ARCKHÉ-block="mN-M-tK-pJ"`.
- Manifesto idÃªntico em todas as pÃ¡ginas (o `index.html` da raiz Ã© a referÃªncia; um script confere).
