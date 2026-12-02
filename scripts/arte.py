# Arte da Mirna (gerada em <defs>). Fonte única: este arquivo -> scripts/injeta_arte.py coloca no index.html.
P='#2A2433'; S='#1a1520'; L='#3a3346'; Y='#F6E27A'; R='#F7A8C0'; W='#8C84A8'

CABECA_PATH='M23 47C22 35 23 20 27 8C33 13 39 19 44 24C48 23 52 23 56 24C61 19 67 13 73 8C77 20 78 35 77 47C77 63 65 73 50 73C35 73 23 63 23 47Z'
def cabeca(olhos):
    return (f'<path d="{CABECA_PATH}" fill="{P}" stroke="{P}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M30 16C33 20 36 23 39 25L31 30ZM70 16C67 20 64 23 61 25L69 30Z" fill="{R}"/>'
            f'<ellipse cx="30" cy="57" rx="4.2" ry="2.4" fill="{R}" opacity=".35"/><ellipse cx="70" cy="57" rx="4.2" ry="2.4" fill="{R}" opacity=".35"/>'
            + olhos +
            f'<path d="M47.5 55.5h5L50 58.6z" fill="{R}"/><path d="M47 59.6q1.5 1.6 3 0q1.5 1.6 3 0" stroke="{W}" stroke-width="1.1" fill="none" stroke-linecap="round"/>'
            f'<path d="M9 52 26 54M9 59.5 26 58.3M91 52 74 54M91 59.5 74 58.3" stroke="{W}" stroke-width="1.3" stroke-linecap="round"/>')
OLHOS={
 'normal':f'<g class="blink" style="transform-box:fill-box;transform-origin:center"><circle cx="38" cy="46" r="7.6" fill="{Y}"/><circle cx="62" cy="46" r="7.6" fill="{Y}"/><g class="pup"><ellipse cx="38" cy="47" rx="2.8" ry="5.4" fill="{S}"/><ellipse cx="62" cy="47" rx="2.8" ry="5.4" fill="{S}"/><circle cx="40.6" cy="43.2" r="1.8" fill="#fff"/><circle cx="64.6" cy="43.2" r="1.8" fill="#fff"/></g></g>',
 'feliz':f'<path d="M31 48.5q7-8 14 0M55 48.5q7-8 14 0" stroke="{Y}" stroke-width="3.8" stroke-linecap="round" fill="none"/>',
 'pisca':f'<circle cx="38" cy="46" r="7.6" fill="{Y}"/><ellipse cx="38" cy="47" rx="2.8" ry="5.4" fill="{S}"/><circle cx="40.6" cy="43.2" r="1.8" fill="#fff"/><path d="M55 48.5q7-8 14 0" stroke="{Y}" stroke-width="3.8" stroke-linecap="round" fill="none"/>',
 'preocupada':f'<circle cx="38" cy="45" r="8.4" fill="{Y}"/><circle cx="62" cy="45" r="8.4" fill="{Y}"/><circle cx="38" cy="42" r="3" fill="{S}"/><circle cx="62" cy="42" r="3" fill="{S}"/><path d="M29 33l13-3.5M71 33l-13-3.5" stroke="{W}" stroke-width="2.2" stroke-linecap="round"/><path d="M84 27c3.5 5 5 7.6 5 10a5 5 0 0 1-10 0c0-2.4 1.5-5 5-10z" fill="#AEE2FF"/>',
 'dorme':f'<path d="M31 46q7 6 14 0M55 46q7 6 14 0" stroke="{W}" stroke-width="3.2" stroke-linecap="round" fill="none"/>',
}
CORPO=(f'<path class="tail" d="M67 110C86 112 94 97 88 85C85 79 80 81 82 87" fill="none" stroke="{P}" stroke-width="7.5" stroke-linecap="round"/>'
       f'<path d="M40 61C30 71 24 88 25 104C25 111 29 115 35 115H65C71 115 75 111 75 104C76 88 70 71 60 61Z" fill="{P}"/>'
       f'<path d="M43.5 95C43.5 103 43.5 109 44.5 114M56.5 95C56.5 103 56.5 109 55.5 114" stroke="{S}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
       f'<path d="M44 76Q50 84 56 76" stroke="{L}" stroke-width="2" fill="none" stroke-linecap="round"/>')
def sit(olhos='normal'): return CORPO+cabeca(OLHOS[olhos])

# andando de lado (80x56, virada pra direita)
def perna(x,cl,cor): return f'<path class="leg {cl}" d="M{x} 33h6.6v15.5a3.3 3.3 0 0 1-6.6 0z" fill="{cor}"/>'
LADO=(f'<path class="wtail" d="M18 27C9 24 6 15 10 7" fill="none" stroke="{P}" stroke-width="6" stroke-linecap="round"/>'
      + perna(27,'b',S)+perna(52,'',S)
      + f'<path d="M15 30C15 22 22 18 32 18H50C57 18 61.5 23 61.5 30C61.5 37 56.5 41 49.5 41H28C20.5 41 15 37 15 30Z" fill="{P}"/>'
      + perna(20,'',P)+perna(45,'b',P)
      + f'<g class="wcab"><path d="M52 25C51 18 53 11 56 4.5L62 10.6C64 10 66 10 68 10.6L73.5 3.6C76.5 10 77.5 17 76.5 24C76.5 31 71 36 64 36C57 36 52 31 52 25Z" fill="{P}" stroke="{P}" stroke-width="2" stroke-linejoin="round"/>'
      f'<path d="M57.4 8.6l.8-2.4 2.6 3.2zM70.4 8l1.6-2.2.6 3.4z" fill="{R}"/>'
      f'<circle cx="69" cy="21" r="3.7" fill="{Y}"/><ellipse cx="69.8" cy="21.4" rx="1.3" ry="2.6" fill="{S}"/><circle cx="70.6" cy="19.6" r=".9" fill="#fff"/>'
      f'<path d="M75 25.6h2.6l-1.3 1.8z" fill="{R}"/><ellipse cx="71" cy="27.6" rx="2.2" ry="1.2" fill="{R}" opacity=".35"/>'
      f'<path d="M72 29.5l8-1M72 31.5l8 1" stroke="{W}" stroke-width="1.1" stroke-linecap="round"/></g>')
# vista de cima (60x84, cabeça pra cima)
CIMA=(f'<path class="ttail" d="M30 63c0 8 6 12 3 19" fill="none" stroke="{P}" stroke-width="5.5" stroke-linecap="round"/>'
      f'<ellipse class="legv" cx="17.5" cy="36" rx="4.6" ry="6.2" fill="{S}"/><ellipse class="legv b" cx="42.5" cy="36" rx="4.6" ry="6.2" fill="{S}"/>'
      f'<ellipse class="legv b" cx="18.5" cy="57" rx="4.6" ry="6.2" fill="{S}"/><ellipse class="legv" cx="41.5" cy="57" rx="4.6" ry="6.2" fill="{S}"/>'
      f'<path d="M30 26C39.5 26 44 35.5 44 46.5C44 58.5 39 65.5 30 65.5C21 65.5 16 58.5 16 46.5C16 35.5 20.5 26 30 26Z" fill="{P}"/>'
      f'<path d="M30 33V58" stroke="{L}" stroke-width="2.4" stroke-linecap="round"/>'
      f'<path d="M18 21C17 14 19 8.4 21.4 3L26.4 8.2C28.4 7.6 31.6 7.6 33.6 8.2L38.6 3C41 8.4 43 14 42 21C42 28 37 32 30 32C23 32 18 28 18 21Z" fill="{P}" stroke="{P}" stroke-width="2" stroke-linejoin="round"/>'
      f'<path d="M22.6 7.6l.8 3.2 2.2-1.2zM37.4 7.6l-.8 3.2-2.2-1.2z" fill="{R}"/>'
      f'<path d="M24 27.6q6 3.8 12 0" stroke="{L}" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
      f'<path d="M17 18 9 16.4M17 21.4l-8 1M43 18l8-1.6M43 21.4l8 1" stroke="{W}" stroke-width="1.1" stroke-linecap="round"/>')
# dormindo enroladinha (140x90)
DORME=(f'<ellipse cx="80" cy="63" rx="46" ry="21.5" fill="{P}"/>'
       f'<path d="M124 67C132 85 86 89 50 82" fill="none" stroke="{P}" stroke-width="9" stroke-linecap="round"/>'
       f'<path d="M66 50Q80 46 96 52" stroke="{L}" stroke-width="2" fill="none" stroke-linecap="round"/>'
       f'<g class="cab-dorme" transform="translate(6 14) scale(.68)">{cabeca(OLHOS["dorme"])}</g>'
       f'<text x="72" y="24" font-family="Fredoka,Nunito" font-weight="600" font-size="16" fill="#9FA1FF">z</text><text x="84" y="13" font-family="Fredoka,Nunito" font-weight="600" font-size="12" fill="#B5BAFF">z</text>')

# ---------------- guarda-roupa ----------------
# REGRA DO GUARDA-ROUPA (vale pra todo item, hoje e daqui pra frente):
# 1. Camadas fixas em toda pose:  tras (atrás do corpo) -> corpo -> meio (vestido no corpo, POR BAIXO da cabeça) -> cabeça -> topo (na cabeça/rosto).
#    Pescoço e corpo usam 'meio' (o queixo cobre a parte de cima da gola); asas/capa de frente usam 'tras'.
# 2. Peças de PESCOÇO e CORPO são desenhadas sob medida pra cada pose (sit, lado, cima, dorme), seguindo o contorno da Mirna.
#    Se uma pose não tem desenho, a peça some nela (nunca aparece torta).
# 3. Peças de CABEÇA e ROSTO ficam presas na cabeça: em 'lado' entram no grupo da cabeça (balançam junto ao andar);
#    sem desenho próprio, reaproveitam o desenho 'sit' reposicionado pela cabeça daquela pose.
# 4. Roupa de corpo que cobre a Mirna usa o MESMO contorno do corpo (clipPath), pra cobrir de verdade.
CORPO_SIT='M40 61C30 71 24 88 25 104C25 111 29 115 35 115H65C71 115 75 111 75 104C76 88 70 71 60 61Z'
CORPO_LADO='M15 30C15 22 22 18 32 18H50C57 18 61.5 23 61.5 30C61.5 37 56.5 41 49.5 41H28C20.5 41 15 37 15 30Z'
CORPO_CIMA='M30 26C39.5 26 44 35.5 44 46.5C44 58.5 39 65.5 30 65.5C21 65.5 16 58.5 16 46.5C16 35.5 20.5 26 30 26Z'
def flor(cx,cy,r,pet='#fff',trc='#E2D2EE',mio='#F6C945'):
    import math
    ps=''.join(f'<ellipse cx="{cx+math.sin(a*math.pi/4)*r*.55:.2f}" cy="{cy-math.cos(a*math.pi/4)*r*.55:.2f}" rx="{r*.28:.2f}" ry="{r*.5:.2f}" transform="rotate({a*45} {cx+math.sin(a*math.pi/4)*r*.55:.2f} {cy-math.cos(a*math.pi/4)*r*.55:.2f})" fill="{pet}" stroke="{trc}" stroke-width=".5"/>' for a in range(8))
    return ps+f'<circle cx="{cx}" cy="{cy}" r="{r*.3:.2f}" fill="{mio}"/>'
def gola(cor,y=68,alt=6,extra=''):  # faixa que abraça o pescoço logo abaixo do queixo (o queixo cobre o topo)
    return f'<path d="M32 {y}Q50 {y+10} 68 {y}L68.6 {y+alt}Q50 {y+alt+10} 31.4 {y+alt}Z" fill="{cor}"/>'+extra
def gola_lado(cor,extra=''):  # anel inclinado no pescoço, de perfil
    return f'<path d="M52 18.5Q48.6 28 54 37.4L59.4 35.6Q54.4 28 57 17.6Z" fill="{cor}"/>'+extra
def gola_cima(cor,extra=''):
    return f'<path d="M20 27.6Q30 33.6 40 27.6L40.4 31.4Q30 37.6 19.6 31.4Z" fill="{cor}"/>'+extra
SUETER='#C5B3D3'; SUETER2='#B19DC2'
ITENS={
 # ===== cabeça (topo) =====
 'laco':{'parte':'cabeca','sit':{'topo':'<path d="M66 23 55 16q-3.4 7 0 14zM66 23l11-7q3.4 7 0 14z" fill="#F28DB2" stroke="#D9658F" stroke-width="1.4" stroke-linejoin="round"/><path d="M58 19.5q-1.2 3.5 0 7M74 19.5q1.2 3.5 0 7" stroke="#fff" stroke-width="1" opacity=".5" fill="none"/><circle cx="66" cy="23" r="3.4" fill="#D9658F"/>'}},
 'margarida':{'parte':'cabeca','sit':{'topo':flor(27,15,13)}},
 'gorro':{'parte':'cabeca','sit':{'topo':'<path d="M33 27C33 11 67 11 67 27Z" fill="#9FA1FF"/><path d="M40 15.5q1 6 0 11M50 13.6v13M60 15.5q-1 6 0 11" stroke="#B5BAFF" stroke-width="2" fill="none"/><rect x="31.5" y="23.5" width="37" height="7" rx="3.5" fill="#B5BAFF"/><circle cx="50" cy="11" r="5" fill="#fff" stroke="#DCC0F2"/>'}},
 'boina':{'parte':'cabeca','sit':{'topo':'<g transform="rotate(-10 50 21)"><ellipse cx="50" cy="20" rx="19" ry="7.5" fill="#E79AB4"/><ellipse cx="50" cy="23.5" rx="15" ry="3" fill="#D47C9C"/><path d="M50 12.5v-3.5" stroke="#D47C9C" stroke-width="2.4" stroke-linecap="round"/></g>'}},
 'palha':{'parte':'cabeca','sit':{'topo':'<ellipse cx="50" cy="25" rx="27" ry="5.5" fill="#F2D58A" stroke="#D9B860" stroke-width="1.2"/><path d="M35 25C35 11 65 11 65 25Z" fill="#F6E2A0" stroke="#D9B860" stroke-width="1.2"/><path d="M35.4 21.4h29.2" stroke="#9FA1FF" stroke-width="3"/>'+flor(61,21,8)}},
 'festa':{'parte':'cabeca','sit':{'topo':'<path d="M50 -2 61 24H39Z" fill="#AEE2FF"/><path d="M45.4 9 55 13M42.6 16 58.4 21.4M48 3 53 5" stroke="#F7A8C0" stroke-width="2.6" stroke-linecap="round"/><circle cx="50" cy="-2" r="3.6" fill="#F6C945"/>'}},
 'coroa-flores':{'parte':'cabeca','sit':{'topo':''.join(flor(x,y,r,p) for x,y,r,p in [(30,22,9,'#fff'),(40,16,8,'#F9CFDD'),(50,14,9,'#fff'),(60,16,8,'#DCD8FF'),(70,22,9,'#F9CFDD')])+'<path d="M35 20q-2-4 1-6M45 15q1-4 4-4M65 20q2-4-1-6" stroke="#8CCB8F" stroke-width="1.6" fill="none" stroke-linecap="round"/>'}},
 'coroa':{'parte':'cabeca','sit':{'topo':'<path d="M33 27 36 10 43.5 19 50 6 56.5 19 64 10 67 27Z" fill="#F6C945" stroke="#E0A92E" stroke-width="1.4" stroke-linejoin="round"/><path d="M34 24.5h32" stroke="#E0A92E" stroke-width="1.2"/><circle cx="50" cy="19.6" r="2.8" fill="#F7A8C0"/><circle cx="41" cy="22.4" r="1.8" fill="#AEE2FF"/><circle cx="59" cy="22.4" r="1.8" fill="#AEE2FF"/><circle cx="50" cy="6" r="1.8" fill="#fff"/>'}},
 'tiara-lua':{'parte':'cabeca','sit':{'topo':'<path d="M34 25q16-9 32 0" stroke="#E0A92E" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M48 9a8.5 8.5 0 1 0 6.6 13.6 6.6 6.6 0 1 1-6.6-13.6z" fill="#F6E27A" stroke="#E0A92E" stroke-width="1.1"/><path d="M38 17l1 2.2 2.2 1-2.2 1-1 2.2-1-2.2-2.2-1 2.2-1zM63 14l.8 1.8 1.8.8-1.8.8-.8 1.8-.8-1.8-1.8-.8 1.8-.8z" fill="#fff"/>'}},
 # ===== rosto (topo) =====
 'oculos-coracao':{'parte':'rosto','sit':{'topo':'<g fill="rgba(247,168,192,.5)" stroke="#E0679A" stroke-width="1.7" stroke-linejoin="round"><path d="M38 53.5c-8.6-4.8-8.6-12.6-3.8-13.4 1.9 0 2.9 1 3.8 2.9 1-1.9 1.9-2.9 3.8-2.9 4.8.8 4.8 8.6-3.8 13.4z"/><path d="M62 53.5c-8.6-4.8-8.6-12.6-3.8-13.4 1.9 0 2.9 1 3.8 2.9 1-1.9 1.9-2.9 3.8-2.9 4.8.8 4.8 8.6-3.8 13.4z"/></g><path d="M43 43.6q7-3 14 0" stroke="#E0679A" stroke-width="1.7" fill="none"/>'},
   'lado':{'topo':'<path d="M69 26.4c-5.4-3-5.4-7.8-2.4-8.4 1.2 0 1.8.6 2.4 1.8.6-1.2 1.2-1.8 2.4-1.8 3 .6 3 5.4-2.4 8.4z" fill="rgba(247,168,192,.5)" stroke="#E0679A" stroke-width="1.1"/><path d="M64.6 19.6l-6-1" stroke="#E0679A" stroke-width="1.1"/>'}},
 'oculos-redondos':{'parte':'rosto','sit':{'topo':'<g fill="rgba(174,226,255,.35)" stroke="#7174B5" stroke-width="2"><circle cx="38" cy="46.5" r="9"/><circle cx="62" cy="46.5" r="9"/></g><path d="M47 45.5q3-2 6 0M29 45l-5-2M71 45l5-2" stroke="#7174B5" stroke-width="2" fill="none" stroke-linecap="round"/>'},
   'lado':{'topo':'<circle cx="69" cy="21.4" r="5" fill="rgba(174,226,255,.35)" stroke="#7174B5" stroke-width="1.3"/><path d="M64 20.4l-6.4-1.4" stroke="#7174B5" stroke-width="1.3"/>'}},
 'estrelinhas':{'parte':'rosto','sit':{'topo':'<g fill="#F6E27A"><path d="M27 60l1.4 3 3 1.4-3 1.4-1.4 3-1.4-3-3-1.4 3-1.4z"/><path d="M73 60l1.4 3 3 1.4-3 1.4-1.4 3-1.4-3-3-1.4 3-1.4z"/></g><circle cx="33" cy="64" r="1.2" fill="#fff"/><circle cx="67" cy="64" r="1.2" fill="#fff"/>'},
   'lado':{'topo':'<path d="M70 26.4l.9 1.9 1.9.9-1.9.9-.9 1.9-.9-1.9-1.9-.9 1.9-.9z" fill="#F6E27A"/>'}},
 # ===== pescoço (meio: por baixo do queixo) =====
 'sininho':{'parte':'pescoco',
   'sit':{'meio':gola('#F28DB2',extra='<g transform="translate(0 2)"><path d="M45.6 79.4a4.4 4.4 0 0 1 8.8 0v2.6h-8.8z" fill="#F6C945" stroke="#E0A92E" stroke-width="1"/><circle cx="50" cy="83" r="1.4" fill="#B9851F"/></g>')},
   'lado':{'meio':gola_lado('#F28DB2','<circle cx="57.4" cy="39" r="2.6" fill="#F6C945" stroke="#E0A92E" stroke-width=".7"/>')},
   'cima':{'meio':gola_cima('#F28DB2')}},
 'cachecol':{'parte':'pescoco',
   'sit':{'meio':'<path d="M30.6 66Q50 78 69.4 66L70.4 75Q50 88 29.6 75Z" fill="#9FA1FF"/><path d="M58 77.6h8.6l2 21h-8.6z" fill="#9FA1FF"/><path d="M36 71.6v6M43 74v6.6M50 75v6.6M57 74v6.6M64 71.6v6M59.6 88h8" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".7"/><path d="M61 98.6v3M64 98.6v3M67 98.6v3" stroke="#9FA1FF" stroke-width="1.6" stroke-linecap="round"/>'},
   'lado':{'meio':gola_lado('#9FA1FF','<path d="M53 28 44.4 41.6l3.8 1.6 8.4-12.4z" fill="#9FA1FF"/><path d="M47 39.4l3 1.2" stroke="#fff" stroke-width="1" opacity=".7"/>')},
   'cima':{'meio':gola_cima('#9FA1FF','<path d="M36 31l5 9-3 1-4.6-8.6z" fill="#9FA1FF"/>')}},
 'colar':{'parte':'pescoco',
   'sit':{'meio':''.join(flor(x,y,6.4) for x,y in [(34.4,71),(40.6,75.6),(47,78),(53,78),(59.4,75.6),(65.6,71)])},
   'lado':{'meio':''.join(flor(x,y,4) for x,y in [(53.6,24),(53.4,29.6),(55.4,34.6),(58.4,38)])},
   'cima':{'meio':''.join(flor(x,y,4) for x,y in [(22,30),(30,34),(38,30)])}},
 'gravata':{'parte':'pescoco',
   'sit':{'meio':gola('#7174B5',y=69,alt=3.6,extra='<path d="M50 80.4 39 74v12.8zM50 80.4l11-6.4v12.8z" fill="#B5BAFF" stroke="#7174B5" stroke-width="1.2" stroke-linejoin="round"/><circle cx="50" cy="80.4" r="3" fill="#7174B5"/>')},
   'lado':{'meio':gola_lado('#7174B5','<path d="M58 38.6l-3.6-3 0 6zM58 38.6l3.6-3 0 6z" fill="#B5BAFF" stroke="#7174B5" stroke-width=".8"/>')}},
 'bandana':{'parte':'pescoco',
   'sit':{'meio':'<path d="M31.6 67Q50 77 68.4 67L50 95z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1.2" stroke-linejoin="round"/><g fill="#fff"><circle cx="42" cy="75" r="1.4"/><circle cx="50" cy="83" r="1.4"/><circle cx="58" cy="75" r="1.4"/><circle cx="50" cy="75.6" r="1.1"/></g>'},
   'lado':{'meio':'<path d="M53.6 19Q50.4 28 55 36.6L62 45 59.6 34Q56.8 27 58 18z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width=".8"/><circle cx="58" cy="38" r=".9" fill="#fff"/>'},
   'cima':{'meio':gola_cima('#AEE2FF')}},
 # ===== corpo (meio = vestido por cima do corpo; tras = atrás do corpo) =====
 'sueter':{'parte':'corpo',
   'sit':{'meio':f'<g clip-path="url(#clip-corpo-sit)"><rect x="20" y="58" width="60" height="44" fill="{SUETER}"/><path d="M20 97h60M20 100h60" stroke="{SUETER2}" stroke-width="1.4"/><path d="M38 64Q50 75 62 64" stroke="{SUETER2}" stroke-width="5" fill="none"/></g><path d="M50 92c-6-3.4-6-8.6-2.6-9.2 1.3 0 2 .6 2.6 2 .6-1.4 1.3-2 2.6-2 3.4.6 3.4 5.8-2.6 9.2z" fill="#F7A8C0"/>'},
   'lado':{'meio':f'<g clip-path="url(#clip-corpo-lado)"><rect x="10" y="14" width="56" height="30" fill="{SUETER}"/><path d="M16 38.4h44" stroke="{SUETER2}" stroke-width="1.2"/></g><path d="M53 19.4Q50.4 28 55 36" stroke="{SUETER2}" stroke-width="3.4" fill="none"/><path d="M36 33.6c-3.6-2-3.6-5.2-1.6-5.6.8 0 1.2.4 1.6 1.2.4-.8.8-1.2 1.6-1.2 2 .4 2 3.6-1.6 5.6z" fill="#F7A8C0"/>'},
   'cima':{'meio':f'<g clip-path="url(#clip-corpo-cima)"><rect x="10" y="24" width="40" height="44" fill="{SUETER}"/><path d="M14 60h32" stroke="{SUETER2}" stroke-width="1.4"/></g><path d="M30 34V56" stroke="{SUETER2}" stroke-width="1.6" stroke-dasharray="2 2"/>'},
   'dorme':{'meio':f'<g clip-path="url(#clip-corpo-dorme)"><rect x="30" y="38" width="100" height="50" fill="{SUETER}"/><path d="M30 78h100" stroke="{SUETER2}" stroke-width="1.6"/></g>'}},
 'mochila':{'parte':'corpo',
   'sit':{'meio':'<path d="M37.4 66Q33.6 82 36.4 99M62.6 66Q66.4 82 63.6 99" stroke="#E79AB4" stroke-width="4.2" fill="none" stroke-linecap="round"/><rect x="33.6" y="84" width="6" height="5" rx="1.6" fill="#F6C945"/><rect x="60.4" y="84" width="6" height="5" rx="1.6" fill="#F6C945"/>'},
   'lado':{'meio':'<rect x="25" y="10.6" width="17" height="14" rx="5" fill="#E79AB4"/><rect x="28" y="16" width="11" height="6" rx="2" fill="#F6C945"/><path d="M42 15q5 6 2 14" stroke="#D47C9C" stroke-width="2.2" fill="none" stroke-linecap="round"/>'},
   'cima':{'meio':'<rect x="22" y="38" width="16" height="17" rx="5" fill="#E79AB4"/><rect x="25" y="46" width="10" height="6" rx="2" fill="#F6C945"/><path d="M23 36q-3-4 0-7M37 36q3-4 0-7" stroke="#D47C9C" stroke-width="2" fill="none"/>'}},
 'asas':{'parte':'corpo',
   'sit':{'tras':'<g class="asa-f"><path d="M44 76C29 56 5 60 9 76c3 11 18 12 35 4z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1.2"/><path d="M44 82C31 84 15 94 21 102c6 7 18 2 23-14z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1.2"/></g><g class="asa-f asa-d"><path d="M56 76C71 56 95 60 91 76c-3 11-18 12-35 4z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1.2"/><path d="M56 82C69 84 85 94 79 102c-6 7-18 2-23-14z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1.2"/></g>'},
   'lado':{'tras':'<path d="M46 20C42 6 30 -2 24 4c-5 6 4 15 22 17z" fill="#9ED3F2" stroke="#7FC4E8" stroke-width=".8"/>',
           'meio':'<g class="asa-l"><path d="M42 20.6C36 6 22 0 17 6.4c-4.4 6 5 14.6 25 15z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1"/><path d="M42 22C32 19.4 21 24 23.4 30.4c2.4 5 12 2.4 18.6-8.4z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1"/><path d="M40 20.6C34 12 26 8 21 8.6" stroke="#fff" stroke-width="1" fill="none" opacity=".7"/></g>'},
   'cima':{'meio':'<g class="asa-c"><path d="M27 40C15 24-3 28 1 42c3 9 14 10 26 3z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1"/><path d="M27 47C17 48 5 58 10 64c5 5 14 1 17-12z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1"/></g><g class="asa-c asa-d"><path d="M33 40C45 24 63 28 59 42c-3 9-14 10-26 3z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1"/><path d="M33 47C43 48 55 58 50 64c-5 5-14 1-17-12z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1"/></g>'},
   'dorme':{'meio':'<path d="M84 46C76 30 60 26 58 36c-1 6 10 10 26 10z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1"/><path d="M84 47C74 44 64 48 66 54c2 4 11 3 18-7z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1"/>'}},
 'capa':{'parte':'corpo',
   'sit':{'tras':'<path d="M35 64Q17 92 20 117H80Q83 92 65 64Z" fill="#5F61C9"/><path d="M38 67.4Q25 92 27 114H73Q75 92 62 67.4Z" fill="#F7A8C0" opacity=".45"/>',
          'meio':'<path d="M33 66Q50 76 67 66" stroke="#F6C945" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="50" cy="73.6" r="3.6" fill="#F6C945" stroke="#E0A92E" stroke-width=".8"/>'},
   'lado':{'meio':'<path d="M57 18.6C46 14.6 27 15 17 21.6C12.4 26.6 12.6 35 17 42.6L23.6 44C29 37.6 41 33.4 55 30.6Z" fill="#5F61C9"/><path d="M53 20.6C44 18.4 29 19 20.4 24.6C17.6 28.4 17.4 34 19.6 38.6C26 34.6 38 31 51 28.6Z" fill="#7F82E8" opacity=".55"/><circle cx="56.4" cy="22" r="2.4" fill="#F6C945"/>'},
   'cima':{'meio':'<path d="M19 30C26 26 34 26 41 30C46 44 46 62 42 70H18C14 62 14 44 19 30Z" fill="#5F61C9"/><path d="M22 33C27 30 33 30 38 33C42 45 42 60 39 67H21C18 60 18 45 22 33Z" fill="#7F82E8" opacity=".5"/><circle cx="30" cy="30" r="2.2" fill="#F6C945"/>'},
   'dorme':{'meio':'<path d="M50 50C64 40 100 40 120 52C126 60 124 70 118 76C96 66 70 64 46 70C42 62 44 55 50 50Z" fill="#5F61C9"/><path d="M56 51C70 44 98 45 114 54" stroke="#7F82E8" stroke-width="3" fill="none" opacity=".7"/>'}},
}
NOMES={'laco':'Laço rosa','margarida':'Margarida na orelha','gorro':'Gorro de lã','boina':'Boina','palha':'Chapéu de palha','festa':'Chapéu de festa','coroa-flores':'Coroa de flores','coroa':'Coroa dourada','tiara-lua':'Tiara de lua',
 'oculos-coracao':'Óculos de coração','oculos-redondos':'Óculos redondos','estrelinhas':'Bochechas de estrela',
 'sininho':'Coleira de sininho','cachecol':'Cachecol lilás','colar':'Colar de margaridas','gravata':'Gravata borboleta','bandana':'Bandana',
 'sueter':'Suéter de coração','mochila':'Mochilinha','asas':'Asas de borboleta','capa':'Capa de rainha'}
ORDEM_DOIS=['laco','sininho','oculos-coracao','margarida','bandana','gorro','cachecol','oculos-redondos','boina','colar','gravata','estrelinhas','palha','mochila','sueter']
ORDEM_MES=['coroa','asas','capa','tiara-lua','coroa-flores','festa']
# ===== presentes (já liberados, fora das conquistas) =====
NATAL='#E25C6E'; NATAL2='#C9435A'; PINHO='#7CC49A'; PINHO2='#5FA97E'
def zigue(x0,x1,y,a=2.6,p=4):  # faixa em zigue-zague do suéter natalino
    d=f'M{x0} {y}'+''.join(f'l{p/2} {-a if k%2==0 else a}' for k in range(int((x1-x0)/(p/2))))
    return f'<path d="{d}" stroke="#fff" stroke-width="1.3" fill="none" stroke-linejoin="round"/>'
def floco(cx,cy,r,cor='#fff',w=1.3):
    return f'<path d="M{cx} {cy-r}v{2*r}M{cx-r*.87:.2f} {cy-r/2:.2f}l{r*1.73:.2f} {r}M{cx-r*.87:.2f} {cy+r/2:.2f}l{r*1.73:.2f} {-r}" stroke="{cor}" stroke-width="{w}" stroke-linecap="round"/>'
ITENS['gorro-noel']={'parte':'cabeca','sit':{'topo':f'<path d="M33 27C33 13 44 5.6 56 7.6C66.4 9.4 74.6 18 78.6 31.4L73.4 32.6C70.6 24.6 67 20 64.4 19.6C66.4 21.6 67 24.4 67 27Z" fill="{NATAL}"/><path d="M56 7.6C66.4 9.4 74.6 18 78.6 31.4L75.8 32C72 21 66 13.4 57 10.6Z" fill="{NATAL2}" opacity=".6"/><rect x="31" y="22.6" width="38" height="8.4" rx="4.2" fill="#fff" stroke="#E6DDF0"/><circle cx="76.6" cy="33.6" r="5.4" fill="#fff" stroke="#E6DDF0"/><path d="M38 25.4q-4.4-3.6-8.6-.8 3.4 3.8 8.6.8zM38 25.4q1.4-5.4-2.6-8-1.8 4.6 2.6 8z" fill="{PINHO}" stroke="{PINHO2}" stroke-width=".7"/><circle cx="39.6" cy="27" r="1.9" fill="{NATAL}"/><circle cx="42.4" cy="25.4" r="1.7" fill="{NATAL}"/>'}}
ITENS['cachecol-natal']={'parte':'pescoco',**{pose:{c:v.replace('#9FA1FF',NATAL) for c,v in d.items()} for pose,d in ITENS['cachecol'].items() if pose!='parte'}}
ITENS['sueter-natal']={'parte':'corpo',
   'sit':{'meio':f'<g clip-path="url(#clip-corpo-sit)"><rect x="20" y="58" width="60" height="44" fill="{PINHO}"/><rect x="20" y="77" width="60" height="8" fill="{NATAL}"/>{zigue(20,80,82.6)}<path d="M20 97h60M20 100h60" stroke="{PINHO2}" stroke-width="1.4"/><path d="M38 64Q50 75 62 64" stroke="{NATAL}" stroke-width="5" fill="none"/></g>{floco(50,92.4,4.2)}'},
   'lado':{'meio':f'<g clip-path="url(#clip-corpo-lado)"><rect x="10" y="14" width="56" height="30" fill="{PINHO}"/><rect x="10" y="24" width="56" height="5.6" fill="{NATAL}"/>{zigue(10,66,28,1.6,3)}<path d="M16 38.4h44" stroke="{PINHO2}" stroke-width="1.2"/></g><path d="M53 19.4Q50.4 28 55 36" stroke="{NATAL}" stroke-width="3.4" fill="none"/>{floco(36,34.4,2.4,w=1)}'},
   'cima':{'meio':f'<g clip-path="url(#clip-corpo-cima)"><rect x="10" y="24" width="40" height="44" fill="{PINHO}"/><rect x="10" y="42" width="40" height="6" fill="{NATAL}"/>{zigue(10,50,46.4,1.8,3)}<path d="M14 60h32" stroke="{PINHO2}" stroke-width="1.4"/></g>'},
   'dorme':{'meio':f'<g clip-path="url(#clip-corpo-dorme)"><rect x="30" y="38" width="100" height="50" fill="{PINHO}"/><rect x="30" y="58" width="100" height="8" fill="{NATAL}"/>{zigue(30,130,63.6)}<path d="M30 78h100" stroke="{PINHO2}" stroke-width="1.6"/></g>'}}
NOMES.update({'gorro-noel':'Gorro de Noel','cachecol-natal':'Cachecol de Natal','sueter-natal':'Suéter natalino'})
PRESENTE=['gorro-noel','cachecol-natal','sueter-natal']
VB={'sit':'0 0 100 120','lado':'0 0 80 56','cima':'0 0 60 84','dorme':'0 0 140 90'}
DORME_CORPO='M34 63a46 21.5 0 1 0 92 0a46 21.5 0 1 0-92 0Z'

def defs():
    out=[]
    for k,v in OLHOS.items():
        out.append(f'<symbol id="m{"" if k=="normal" else "-"+{"feliz":"happy","pisca":"wink","preocupada":"worried","dorme":"sleep"}[k]}" viewBox="8 2 84 84">{cabeca(v)}</symbol>')
    out.append(f'<symbol id="m-sit" viewBox="0 0 100 120">{sit()}</symbol>')
    out.append(f'<symbol id="m-corpo" viewBox="0 0 100 120" overflow="visible">{CORPO}</symbol>')
    out.append(f'<symbol id="m-cab" viewBox="0 0 100 120" overflow="visible">{cabeca(OLHOS["normal"])}</symbol>')
    out.append(f'<symbol id="m-curl" viewBox="0 0 140 90">{DORME}</symbol>')
    for pose,d in [('sit',CORPO_SIT),('lado',CORPO_LADO),('cima',CORPO_CIMA),('dorme',DORME_CORPO)]:
        out.append(f'<clipPath id="clip-corpo-{pose}"><path d="{d}"/></clipPath>')
    for i,it in ITENS.items():
        for pose in ('sit','lado','cima','dorme'):
            for cam,svg in it.get(pose,{}).items():
                out.append(f'<symbol id="r-{i}-{pose}-{cam}" viewBox="{VB[pose]}" overflow="visible">{svg}</symbol>')
    return '\n'.join(out)

def catalogo():  # o que o app precisa saber: parte, nome e quais camadas existem em cada pose
    return {'itens':{i:[it['parte'],NOMES[i]] for i,it in ITENS.items()},'dois':ORDEM_DOIS,'mes':ORDEM_MES,'presente':PRESENTE,
            'pecas':{i:{pose:sorted(it[pose]) for pose in ('sit','lado','cima','dorme') if pose in it} for i,it in ITENS.items()}}

if __name__=='__main__':
    import json,sys
    print(json.dumps(catalogo(),ensure_ascii=False)[:400])
