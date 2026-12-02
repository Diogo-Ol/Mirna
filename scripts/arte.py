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

# ---------------- guarda-roupa (desenhado nas coordenadas da Mirna sentada, 100x120) ----------------
def flor(cx,cy,r,pet='#fff',trc='#E2D2EE',mio='#F6C945'):
    import math
    ps=''.join(f'<ellipse cx="{cx+math.sin(a*math.pi/4)*r*.55:.2f}" cy="{cy-math.cos(a*math.pi/4)*r*.55:.2f}" rx="{r*.28:.2f}" ry="{r*.5:.2f}" transform="rotate({a*45} {cx+math.sin(a*math.pi/4)*r*.55:.2f} {cy-math.cos(a*math.pi/4)*r*.55:.2f})" fill="{pet}" stroke="{trc}" stroke-width=".5"/>' for a in range(8))
    return ps+f'<circle cx="{cx}" cy="{cy}" r="{r*.3:.2f}" fill="{mio}"/>'
ITENS={
 # cabeça
 'laco':('cabeca',f'<path d="M66 23 55 16q-3.4 7 0 14zM66 23l11-7q3.4 7 0 14z" fill="#F28DB2" stroke="#D9658F" stroke-width="1.4" stroke-linejoin="round"/><path d="M58 19.5q-1.2 3.5 0 7M74 19.5q1.2 3.5 0 7" stroke="#fff" stroke-width="1" opacity=".5" fill="none"/><circle cx="66" cy="23" r="3.4" fill="#D9658F"/>'),
 'margarida':('cabeca',flor(26,14,13)),
 'gorro':('cabeca',f'<path d="M33 27C33 11 67 11 67 27Z" fill="#9FA1FF"/><path d="M40 15.5q1 6 0 11M50 13.6v13M60 15.5q-1 6 0 11" stroke="#B5BAFF" stroke-width="2" fill="none"/><rect x="31.5" y="23.5" width="37" height="7" rx="3.5" fill="#B5BAFF"/><circle cx="50" cy="11" r="5" fill="#fff" stroke="#DCC0F2"/>'),
 'boina':('cabeca',f'<g transform="rotate(-10 50 21)"><ellipse cx="50" cy="20" rx="19" ry="7.5" fill="#E79AB4"/><ellipse cx="50" cy="23.5" rx="15" ry="3" fill="#D47C9C"/><path d="M50 12.5v-3.5" stroke="#D47C9C" stroke-width="2.4" stroke-linecap="round"/></g>'),
 'palha':('cabeca',f'<ellipse cx="50" cy="25" rx="27" ry="5.5" fill="#F2D58A" stroke="#D9B860" stroke-width="1.2"/><path d="M35 25C35 11 65 11 65 25Z" fill="#F6E2A0" stroke="#D9B860" stroke-width="1.2"/><path d="M35.4 21.4h29.2" stroke="#9FA1FF" stroke-width="3"/>'+flor(61,21,8)),
 'festa':('cabeca',f'<path d="M50 -2 61 24H39Z" fill="#AEE2FF"/><path d="M45.4 9 55 13M42.6 16 58.4 21.4M48 3 53 5" stroke="#F7A8C0" stroke-width="2.6" stroke-linecap="round"/><circle cx="50" cy="-2" r="3.6" fill="#F6C945"/>'),
 'coroa-flores':('cabeca',''.join(flor(x,y,r,p) for x,y,r,p in [(30,22,9,'#fff'),(40,16,8,'#F9CFDD'),(50,14,9,'#fff'),(60,16,8,'#DCD8FF'),(70,22,9,'#F9CFDD')])+'<path d="M35 20q-2-4 1-6M45 15q1-4 4-4M65 20q2-4-1-6" stroke="#8CCB8F" stroke-width="1.6" fill="none" stroke-linecap="round"/>'),
 'coroa':('cabeca',f'<path d="M33 27 36 10 43.5 19 50 6 56.5 19 64 10 67 27Z" fill="#F6C945" stroke="#E0A92E" stroke-width="1.4" stroke-linejoin="round"/><path d="M34 24.5h32" stroke="#E0A92E" stroke-width="1.2"/><circle cx="50" cy="19.6" r="2.8" fill="#F7A8C0"/><circle cx="41" cy="22.4" r="1.8" fill="#AEE2FF"/><circle cx="59" cy="22.4" r="1.8" fill="#AEE2FF"/><circle cx="50" cy="6" r="1.8" fill="#fff"/>'),
 'tiara-lua':('cabeca',f'<path d="M34 25q16-9 32 0" stroke="#E0A92E" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M48 9a8.5 8.5 0 1 0 6.6 13.6 6.6 6.6 0 1 1-6.6-13.6z" fill="#F6E27A" stroke="#E0A92E" stroke-width="1.1"/><path d="M38 17l1 2.2 2.2 1-2.2 1-1 2.2-1-2.2-2.2-1 2.2-1zM63 14l.8 1.8 1.8.8-1.8.8-.8 1.8-.8-1.8-1.8-.8 1.8-.8z" fill="#fff"/>'),
 # rosto
 'oculos-coracao':('rosto',f'<g fill="rgba(247,168,192,.5)" stroke="#E0679A" stroke-width="1.7" stroke-linejoin="round"><path d="M38 53.5c-8.6-4.8-8.6-12.6-3.8-13.4 1.9 0 2.9 1 3.8 2.9 1-1.9 1.9-2.9 3.8-2.9 4.8.8 4.8 8.6-3.8 13.4z"/><path d="M62 53.5c-8.6-4.8-8.6-12.6-3.8-13.4 1.9 0 2.9 1 3.8 2.9 1-1.9 1.9-2.9 3.8-2.9 4.8.8 4.8 8.6-3.8 13.4z"/></g><path d="M43 43.6q7-3 14 0" stroke="#E0679A" stroke-width="1.7" fill="none"/>'),
 'oculos-redondos':('rosto',f'<g fill="rgba(174,226,255,.35)" stroke="#7174B5" stroke-width="2"><circle cx="38" cy="46.5" r="9"/><circle cx="62" cy="46.5" r="9"/></g><path d="M47 45.5q3-2 6 0M29 45l-5-2M71 45l5-2" stroke="#7174B5" stroke-width="2" fill="none" stroke-linecap="round"/>'),
 'estrelinhas':('rosto',f'<g fill="#F6E27A"><path d="M27 60l1.4 3 3 1.4-3 1.4-1.4 3-1.4-3-3-1.4 3-1.4z"/><path d="M73 60l1.4 3 3 1.4-3 1.4-1.4 3-1.4-3-3-1.4 3-1.4z"/></g><circle cx="33" cy="64" r="1.2" fill="#fff"/><circle cx="67" cy="64" r="1.2" fill="#fff"/>'),
 # pescoço
 'sininho':('pescoco',f'<path d="M33 66q17 9 34 0" stroke="#F28DB2" stroke-width="4.6" fill="none" stroke-linecap="round"/><circle cx="50" cy="73.5" r="4.6" fill="#F6C945" stroke="#E0A92E" stroke-width="1.1"/><path d="M47 74.6h6M50 75v2.6" stroke="#B9851F" stroke-width="1.1" stroke-linecap="round"/>'),
 'cachecol':('pescoco',f'<path d="M30 65q20 10 40 0v7q-20 10-40 0z" fill="#9FA1FF"/><path d="M57 72h8.6l2.4 20h-8.6z" fill="#9FA1FF"/><path d="M36 69v6M43 71v6M50 72v6M57 71v6M64 69v6M59.6 85h8" stroke="#fff" stroke-width="1.8" stroke-linecap="round" opacity=".7"/><path d="M60 92v3M63 92v3M66 92v3" stroke="#9FA1FF" stroke-width="1.6" stroke-linecap="round"/>'),
 'colar':('pescoco',''.join(flor(x,y,6.5) for x,y in [(33,67),(39.6,71),(46.6,73.4),(53.4,73.4),(60.4,71),(67,67)])),
 'gravata':('pescoco',f'<path d="M50 70 39 63.4v13.2zM50 70l11-6.6v13.2z" fill="#B5BAFF" stroke="#7174B5" stroke-width="1.2" stroke-linejoin="round"/><circle cx="50" cy="70" r="3" fill="#7174B5"/>'),
 'bandana':('pescoco',f'<path d="M31 65q19 7 38 0L50 87z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1.2" stroke-linejoin="round"/><g fill="#fff"><circle cx="42" cy="70" r="1.4"/><circle cx="50" cy="76" r="1.4"/><circle cx="58" cy="70" r="1.4"/><circle cx="50" cy="69" r="1.1"/></g>'),
 # corpo
 'sueter':('corpo',f'<path d="M40.5 62C31 71.5 25.6 86 25.8 100H74.2C74.4 86 69 71.5 59.5 62Z" fill="#C5B3D3"/><path d="M26 97.4h48M26.2 100h47.6" stroke="#B19DC2" stroke-width="1.4"/><path d="M41 62.6q9 6.6 18 0" stroke="#B19DC2" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M50 91.4c-6-3.4-6-8.6-2.6-9.2 1.3 0 2 .6 2.6 2 .6-1.4 1.3-2 2.6-2 3.4.6 3.4 5.8-2.6 9.2z" fill="#F7A8C0"/>'),
 'mochila':('corpo',f'<path d="M37 66q-4 14 1 30M63 66q4 14-1 30" stroke="#E79AB4" stroke-width="4" fill="none" stroke-linecap="round"/><rect x="34" y="84" width="7" height="6" rx="2" fill="#F6C945"/>'),
 'asas':('corpo',f'<g opacity=".95"><path d="M45 74C30 54 6 58 10 74c3 11 18 12 35 4z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1.2"/><path d="M45 80C32 82 16 92 22 100c6 7 18 2 23-14z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1.2"/><path d="M55 74C70 54 94 58 90 74c-3 11-18 12-35 4z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1.2"/><path d="M55 80C68 82 84 92 78 100c-6 7-18 2-23-14z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1.2"/><circle cx="20" cy="70" r="2.6" fill="#fff" opacity=".7"/><circle cx="80" cy="70" r="2.6" fill="#fff" opacity=".7"/></g>'),
 'capa':('corpo',f'<path d="M36 64Q18 92 21 117H79Q82 92 64 64Z" fill="#5F61C9"/><path d="M38.6 67.4Q26 92 28 114H72Q74 92 61.4 67.4Z" fill="#F7A8C0" opacity=".5"/><path d="M36 64q14 7 28 0" stroke="#F6C945" stroke-width="2.6" fill="none" stroke-linecap="round"/><circle cx="50" cy="67.6" r="3.4" fill="#F6C945"/>'),
}
TRAS={'asas','capa'}  # desenhados atrás do corpo
# variações pras outras poses (coordenadas da pose)
VAR={
 'lado':{
  'oculos-coracao':'<path d="M69 26.4c-5.4-3-5.4-7.8-2.4-8.4 1.2 0 1.8.6 2.4 1.8.6-1.2 1.2-1.8 2.4-1.8 3 .6 3 5.4-2.4 8.4z" fill="rgba(247,168,192,.5)" stroke="#E0679A" stroke-width="1.1"/><path d="M64.6 19.6l-6 -1" stroke="#E0679A" stroke-width="1.1"/>',
  'oculos-redondos':'<circle cx="69" cy="21.4" r="5" fill="rgba(174,226,255,.35)" stroke="#7174B5" stroke-width="1.3"/><path d="M64 20.4l-6.4-1.4" stroke="#7174B5" stroke-width="1.3"/>',
  'estrelinhas':'<path d="M70 26.4l.9 1.9 1.9.9-1.9.9-.9 1.9-.9-1.9-1.9-.9 1.9-.9z" fill="#F6E27A"/>',
  'sueter':'<path d="M22 19.4H50C56.6 19.4 60.4 24 60.4 30C60.4 35.6 57 39 52 39.6H24C20 39 18 35 18.6 30C18.6 24.4 18.6 19.4 22 19.4Z" fill="#C5B3D3"/><path d="M50 21q6 2 8 8" stroke="#B19DC2" stroke-width="2.4" fill="none"/><path d="M36 33.6c-3.6-2-3.6-5.2-1.6-5.6.8 0 1.2.4 1.6 1.2.4-.8.8-1.2 1.6-1.2 2 .4 2 3.6-1.6 5.6z" fill="#F7A8C0"/>',
  'mochila':'<rect x="25" y="9.6" width="17" height="14" rx="5" fill="#E79AB4"/><rect x="28" y="15" width="11" height="6" rx="2" fill="#F6C945"/><path d="M42 14q4 4 2 12" stroke="#D47C9C" stroke-width="2" fill="none"/>',
  'asas':'<path d="M38 20C30 2 14 -2 16 10c1.6 8 10 11 22 10z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1"/><path d="M38 21C26 18 18 24 22 30c4 4 12 1 16-9z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1"/>',
  'capa':'<path d="M54 19.4C40 18 24 20 14 28c-4 6-5 12-2 17 8-3 16-4 26-4 6-6 12-14 16-21.6z" fill="#5F61C9"/><path d="M52 21C40 21 28 24 19 31c-2 4-3 7-2 10 7-2 13-3 21-3 5-5 10-11 14-17z" fill="#F7A8C0" opacity=".45"/><circle cx="54.6" cy="21.4" r="2.2" fill="#F6C945"/>'},
 'cima':{
  'sueter':'<path d="M30 28C38.6 28 42.4 36.4 42.4 46C42.4 56 38.6 61 30 61C21.4 61 17.6 56 17.6 46C17.6 36.4 21.4 28 30 28Z" fill="#C5B3D3"/><path d="M30 34V56" stroke="#B19DC2" stroke-width="2" stroke-dasharray="2 2"/>',
  'mochila':'<rect x="22" y="38" width="16" height="17" rx="5" fill="#E79AB4"/><rect x="25" y="46" width="10" height="6" rx="2" fill="#F6C945"/>',
  'capa':'<path d="M19 30C26 26 34 26 41 30C46 44 46 62 42 70H18C14 62 14 44 19 30Z" fill="#5F61C9"/><path d="M22 33C27 30 33 30 38 33C42 45 42 60 39 67H21C18 60 18 45 22 33Z" fill="#F7A8C0" opacity=".45"/>',
  'asas':'<path d="M28 40C16 24 -2 28 2 42c3 9 14 10 26 3z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1"/><path d="M28 47C18 48 6 58 11 64c5 5 14 1 17-12z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1"/><path d="M32 40C44 24 62 28 58 42c-3 9-14 10-26 3z" fill="#AEE2FF" stroke="#7FC4E8" stroke-width="1"/><path d="M32 47C42 48 54 58 49 64c-5 5-14 1-17-12z" fill="#F9CFDD" stroke="#E79AB4" stroke-width="1"/>'}}

NOMES={'laco':'Laço rosa','margarida':'Margarida na orelha','gorro':'Gorro de lã','boina':'Boina','palha':'Chapéu de palha','festa':'Chapéu de festa','coroa-flores':'Coroa de flores','coroa':'Coroa dourada','tiara-lua':'Tiara de lua',
 'oculos-coracao':'Óculos de coração','oculos-redondos':'Óculos redondos','estrelinhas':'Bochechas de estrela',
 'sininho':'Coleira de sininho','cachecol':'Cachecol lilás','colar':'Colar de margaridas','gravata':'Gravata borboleta','bandana':'Bandana',
 'sueter':'Suéter de coração','mochila':'Mochilinha','asas':'Asas de borboleta','capa':'Capa de rainha'}
# ordem de desbloqueio: a cada 2 dias um item; no selo de 30 dias, um especial
ORDEM_DOIS=['laco','sininho','oculos-coracao','margarida','bandana','gorro','cachecol','oculos-redondos','boina','colar','gravata','estrelinhas','palha','mochila','sueter']
ORDEM_MES=['coroa','asas','capa','tiara-lua','coroa-flores','festa']

def defs():
    out=[]
    for k,v in OLHOS.items():
        out.append(f'<symbol id="m{"" if k=="normal" else "-"+{"feliz":"happy","pisca":"wink","preocupada":"worried","dorme":"sleep"}[k]}" viewBox="8 2 84 84">{cabeca(v)}</symbol>')
    out.append(f'<symbol id="m-sit" viewBox="0 0 100 120">{sit()}</symbol>')
    out.append(f'<symbol id="m-curl" viewBox="0 0 140 90">{DORME}</symbol>')
    for i,(parte,svg) in ITENS.items(): out.append(f'<symbol id="r-{i}" viewBox="0 0 100 120" overflow="visible">{svg}</symbol>')
    for pose,d in VAR.items():
        vb={'lado':'0 0 80 56','cima':'0 0 60 84'}[pose]
        for i,svg in d.items(): out.append(f'<symbol id="r-{i}-{pose}" viewBox="{vb}" overflow="visible">{svg}</symbol>')
    return '\n'.join(out)

if __name__=='__main__':
    import json,sys
    print(json.dumps({'defs':defs(),'sit':sit(),'lado':LADO,'cima':CIMA,'dorme':DORME,'olhos':OLHOS,'cabeca_olhos':{k:cabeca(v) for k,v in OLHOS.items()},'itens':{k:v[0] for k,v in ITENS.items()},'tras':sorted(TRAS),'nomes':NOMES,'dois':ORDEM_DOIS,'mes':ORDEM_MES}))
