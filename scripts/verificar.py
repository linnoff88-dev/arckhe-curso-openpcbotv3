#!/usr/bin/env python3
"""VerificaêÂ§êÂ£o mecêÂ¢nica do curso (erros crêÂ­ticos que dêÂ¡ pra checar por grep).
Roda da raiz do repo: python3 scripts/verificar.py. Sai com 1 se algo falhar."""
import glob, json, re, sys

falhas = []
def falha(f, msg): falhas.append(f"{f}: {msg}")

raiz = open('index.html', encoding='utf8').read()
m = re.search(r'<script type="application/json" data-ARCKHê-manifest>(.*?)</script>', raiz, re.S)
manifesto = m.group(1).strip() if m else ''
man = json.loads(manifesto)
topicos_esperados = {mod['id']: mod['topics'] for t in man['tracks'] for mod in t['modules']}
hrefs = {mod['id']: mod['href'] for t in man['tracks'] for mod in t['modules']}

paginas = ['index.html'] + sorted(glob.glob('curso/*/*.html'))
for f in paginas:
    s = open(f, encoding='utf8').read()
    mm = re.search(r'<script type="application/json" data-ARCKHê-manifest>(.*?)</script>', s, re.S)
    if not mm or mm.group(1).strip() != manifesto: falha(f, 'manifesto ausente ou diferente da raiz')
    if '<meta name="ARCKHê-course" content="curso-openpcbotv3">' not in s: falha(f, 'meta ARCKHê-course errado')
    if 'ê¢â¬â' in s: falha(f, f'{s.count("ê¢â¬â")} travessêÂ£o(êÂµes)')
    if 'justify-center' in re.sub(r'<svg.*?</svg>', '', s, flags=re.S): falha(f, 'justify-center presente')
    if 'ARCKHê.pro' not in s: falha(f, 'link PRO ausente')
    if 'text-sky-400' not in s or 'ARCKHê AI' not in s: falha(f, 'link ARCKHê AI ausente')
    if 'learn.css' not in s or 'learn.js' not in s or 'ARCKHê.init' not in s: falha(f, 'camada de aprendizagem incompleta')
    if not re.search(r'<head>\s*<meta charset[^>]*>\s*<meta name="viewport"[^>]*>\s*<meta name="ARCKHê-course"[^>]*>\s*<script>\s*\(function', s): falha(f, 'anti-FOUC nêÂ£o êÂ© o primeiro script do head')
    for velho in ['Command Center', 'open-source-ai', 'Seguro mental', 'Opere com estabilidade', 'Stack Local', 'Escolha o modelo certo', 'Monte o painel']:
        if velho in s: falha(f, f'resêÂ­duo do template: {velho}')
    for rotulo in ['Fundamentos', 'Instalar e operar', 'Usar no dia a dia', 'Configurar e estender']:
        if rotulo not in s: falha(f, f'nav sem o rêÂ³tulo "{rotulo}"')
    if '.dark .border-dark-600' not in s or '.dark .divide-dark-600' not in s: falha(f, 'bordas suavizadas (dark) incompletas')

    mod = re.search(r'curso/trilha(\d)/modulo-(\d-\d)\.html', f)
    if mod:
        n, mid = mod.groups()
        linhas = s.count('\n') + 1
        if not 500 <= linhas <= 900: falha(f, f'{linhas} linhas (esperado 500 a 800)')
        top = re.findall(r'data-ARCKHê-topic="modulo-' + mid + r'#topico-(\d)"', s)
        if sorted(top) != [str(i) for i in range(1, 7)] or len(top) != 6: falha(f, f'data-ARCKHê-topic: {top}')
        if topicos_esperados.get(mid) != 6: falha(f, 'manifesto topics != 6')
        if f'data-ARCKHê-module="{mid}"' not in s: falha(f, 'data-ARCKHê-module ausente')
        if len(re.findall(r'<svg[^>]*role="img"', s)) < 2: falha(f, 'menos de 2 SVG role=img')
        if 'aria-pressed' not in s: falha(f, 'marcar-lido sem aria-pressed')
        if 'Resumo do' not in s: falha(f, 'sem resumo do mêÂ³dulo')
        if not re.search(r'<title>MêÂ³dulo ' + mid.replace('-', '.') + r': .+\| openpcbot v3: seu Jarvis local</title>', s): falha(f, 'title fora do padrêÂ£o')
        if s.count('data-ARCKHê-block=') < 12: falha(f, 'poucos blocos anotêÂ¡veis')
        if 'scroll-margin-top' not in s: falha(f, 'sem scroll-margin-top')
    idx = re.search(r'curso/trilha(\d)/index\.html', f)
    if idx:
        n = idx.group(1)
        if 'Mapa da trilha' not in s: falha(f, 'sem "Mapa da trilha"')
        if 'Navegacao Rapida' in s or 'NavegaêÂ§êÂ£o RêÂ¡pida' in s: falha(f, 'usa "NavegaêÂ§êÂ£o RêÂ¡pida"')
        for k in ('1', '2'):
            mid = f'{n}-{k}'
            if f'<iframe src="modulo-{mid}.html"' not in s and f"<iframe src='modulo-{mid}.html'" not in s: falha(f, f'modal sem iframe do mêÂ³dulo {mid}')
            if f'href="modulo-{mid}.html"' not in s: falha(f, f'sem "Ver Completo" do mêÂ³dulo {mid}')
            if f'id="modulo-{mid}"' not in s: falha(f, f'card sem id modulo-{mid}')
            if f'data-ARCKHê-meter="modulo:{mid}"' not in s: falha(f, f'sem medidor do mêÂ³dulo {mid}')
        if f'data-ARCKHê-meter="trilha:{n}"' not in s: falha(f, 'sem medidor da trilha')
        if len(re.findall(r'<svg[^>]*role="img"', s)) < 1: falha(f, 'sem hero SVG')
        if 'ConteêÂºdo detalhado' not in s and 'Conteudo detalhado' not in s: falha(f, 'sem "ConteêÂºdo detalhado"')
        if s.count('aria-expanded') < 12: falha(f, f'accordions: {s.count("aria-expanded")} aria-expanded (esperado ê¢â°Â¥12)')
        if not re.search(r'<title>Trilha ' + n + r': .+\| openpcbot v3: seu Jarvis local</title>', s): falha(f, 'title fora do padrêÂ£o')

for mid, href in hrefs.items():
    if href not in paginas: falha('manifest', f'href inexistente {href}')

print(f'{len(paginas)} pêÂ¡ginas verificadas')
for x in falhas: print('ê¢ÂÅ', x)
print('OK' if not falhas else f'{len(falhas)} falha(s)')
sys.exit(1 if falhas else 0)
