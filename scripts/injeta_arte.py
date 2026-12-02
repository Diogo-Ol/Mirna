# Coloca a arte de scripts/arte.py dentro de public/index.html (entre marcadores). Pode rodar quantas vezes quiser.
import re, json, math, sys
sys.path.insert(0, 'scripts')
import arte as A
p = 'public/index.html'; s = open(p).read()

def borda():  # medalhão serrilhado do selo de 30 dias
    n, cx, cy, r1, r2 = 20, 60, 60, 49, 55
    pts = []
    for k in range(n):
        a0, a1 = 2*math.pi*k/n, 2*math.pi*(k+1)/n; am = (a0+a1)/2
        if not pts: pts.append(f'M{cx+r1*math.sin(a0):.1f} {cy-r1*math.cos(a0):.1f}')
        pts.append(f'Q{cx+r2*math.sin(am):.1f} {cy-r2*math.cos(am):.1f} {cx+r1*math.sin(a1):.1f} {cy-r1*math.cos(a1):.1f}')
    return ''.join(pts) + 'Z'
EXTRA = (f'<symbol id="selo-borda" viewBox="0 0 120 142"><path d="{borda()}" fill="url(#g-ouro)" stroke="#E0A92E" stroke-width="1.5"/><circle cx="60" cy="60" r="45" fill="none" stroke="#FFF3C4" stroke-width="1.2" stroke-dasharray="2 3"/></symbol>'
 '<linearGradient id="g-ouro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0B3"/><stop offset=".55" stop-color="#F6C945"/><stop offset="1" stop-color="#E0A92E"/></linearGradient>'
 '<radialGradient id="g-noite" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#5A4BA8"/><stop offset="1" stop-color="#2F3060"/></radialGradient>'
 '<linearGradient id="g-lua" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF8D6"/><stop offset="1" stop-color="#F6D65A"/></linearGradient>'
 '<symbol id="i-trofeu" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M7 6H4.5a2.5 2.5 0 0 0 2.6 4M17 6h2.5a2.5 2.5 0 0 1-2.6 4M12 14v4M8 20h8"/></g></symbol>'
 '<symbol id="i-gato" viewBox="0 0 24 24"><path d="M4.6 13.4c0-3 .5-6.4 1.6-9.4l4.3 3.4c1-.3 2-.3 3 0L17.8 4c1.1 3 1.6 6.4 1.6 9.4 0 4-3.4 6.8-7.4 6.8s-7.4-2.8-7.4-6.8z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><circle cx="9.4" cy="13.2" r="1.2" fill="currentColor"/><circle cx="14.6" cy="13.2" r="1.2" fill="currentColor"/></symbol>')

# 1) símbolos: tira os antigos da Mirna e dos acessórios, põe os novos entre marcadores
if '<!--ARTE-->' not in s:
    for i in ['ears','m','m-happy','m-sleep','m-worried','m-wink','m-sit','m-curl','a-laco','a-flor','a-oculos','a-cachecol','a-coroa','a-capa','a-lua']:
        s, n = re.subn(r'\s*<symbol id="%s".*?</symbol>' % re.escape(i), '', s, count=1, flags=re.S)
    s = s.replace('<symbol id="daisy"', '<!--ARTE--><!--/ARTE-->\n<symbol id="daisy"', 1)
s = re.sub(r'<!--ARTE-->.*?<!--/ARTE-->', lambda m: '<!--ARTE-->' + A.defs() + EXTRA + '<!--/ARTE-->', s, count=1, flags=re.S)

# 2) a Mirna andarilha (todas as poses, com camadas de roupa atrás/frente)
olhos = ''.join(f'<g class="o o-{k}">{v}</g>' for k, v in A.OLHOS.items() if k != 'dorme')
gato = (f'<div class="cs"><svg class="sit" viewBox="0 0 100 120" overflow="visible"><g class="rt"></g>{A.CORPO}{A.cabeca(olhos)}<g class="rf"></g></svg>'
        '<svg class="crw"><use href="#crown"/></svg>'
        f'<svg class="topv" viewBox="0 0 60 84" overflow="visible"><g class="rt"></g>{A.CIMA}<g class="rf"></g></svg>'
        f'<svg class="walk" viewBox="0 0 80 56" overflow="visible"><g class="rt"></g>{A.LADO}<g class="rf"></g></svg>'
        f'<svg class="curl" viewBox="0 0 140 90" overflow="visible"><g class="rt"></g>{A.DORME}<g class="rf"></g></svg></div>')
s = re.sub(r'<div id="cat" title="Mirna"[^>]*>.*?(<div class="bub" id="bub">)', lambda m: '<div id="cat" title="Mirna" data-h="normal">' + gato + m.group(1), s, count=1, flags=re.S)

# 3) catálogo do guarda-roupa pro JavaScript
cat = {'itens': {k: [v[0], A.NOMES[k]] for k, v in A.ITENS.items()}, 'dois': A.ORDEM_DOIS, 'mes': A.ORDEM_MES, 'tras': sorted(A.TRAS),
       'var': {pose: sorted(d) for pose, d in A.VAR.items()}}
js = 'const ARTE=' + json.dumps(cat, ensure_ascii=False) + ';'
if 'const ARTE=' in s: s = re.sub(r'const ARTE=\{.*?\};', lambda m: js, s, count=1)
else: s = s.replace('const historico=()=>', js + '\nconst historico=()=>', 1)
open(p, 'w').write(s); print('arte injetada:', len(A.ITENS), 'itens')
