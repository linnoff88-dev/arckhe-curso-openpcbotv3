# Curso: openpcbot v3, seu Jarvis local

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


Curso completo sobre o [openpcbotv3](https://github.com/inematds/openpcbotv3): o que Ã©, como instalar e operar, como usar no dia a dia e como configurar e estender. Formato INEMA.CLUB v2 (dark Ã¢mbar com camada de aprendizagem: progresso, marcar lido, dÃºvidas, anotaÃ§Ãµes, minha jornada, temas).

**No ar:** https://inematds.github.io/curso-openpcbotv3/

## Trilhas

| # | Trilha | MÃ³dulos |
|---|---|---|
| 1 | Fundamentos | 1.1 O que Ã© o openpcbot v3 Â· 1.2 O caminho de uma mensagem |
| 2 | Instalar e operar | 2.1 Subir o v3 Â· 2.2 Operar no dia a dia |
| 3 | Usar no dia a dia | 3.1 Comandos e conversa Â· 3.2 CÃ©rebro e conectores |
| 4 | Configurar e estender | 4.1 Controle da conversa Â· 4.2 Agentes, skills, custo e o que vem |

8 mÃ³dulos, 48 tÃ³picos, cerca de 6 horas. ConteÃºdo espelha a versÃ£o **3.2.3** do projeto (2026-09-14); a fonte de verdade Ã© o `README.md` e o `CHANGELOG.md` do openpcbotv3.

## Como rodar local

Abra `index.html` no navegador. NÃ£o hÃ¡ build nem servidor: HTML + Tailwind via CDN + JS inline; funciona em `file://`.

## Estrutura

```
index.html            landing (mapa do curso, progresso, minha jornada)
curso/trilhaN/        index.html (mapa da trilha, cards, modais) + modulo-N-1.html, modulo-N-2.html
assets/               learn.css, learn.js (camada de aprendizagem)
capa/capa.png         capa oficial 1280x720
manifest.json         estrutura do curso (o mesmo JSON embutido em toda pÃ¡gina)
scripts/verificar.py  checagem mecÃ¢nica dos erros crÃ­ticos do formato
PLANO-CURSO.md        plano tÃ³pico a tÃ³pico
```

## ManutenÃ§Ã£o

Mudou o projeto? Atualize o mÃ³dulo correspondente e rode `python3 scripts/verificar.py` antes do push. O manifesto embutido precisa ser idÃªntico em todas as pÃ¡ginas (o script confere).

<!-- inema-backlink:v1 -->
## Mais no INEMA.CLUB

- [Ficha completa deste curso](https://www.inema.club/cursos/274-openpcbot-v3-seu-jarvis-local-instalar-usar-e-configurar/)
- [Guia: como aprender inteligÃªncia artificial](https://www.inema.club/aprender-inteligencia-artificial/)
- [Todos os cursos](https://www.inema.club/cursos/)
<!-- /inema-backlink:v1 -->

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>