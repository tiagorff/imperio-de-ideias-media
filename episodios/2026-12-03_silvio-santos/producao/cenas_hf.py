# EP11 — Silvio Santos: antes do SBT, a rua. Motor HyperFrames, estrutura do EP10 / exemplo_ep05.py.
# Conteúdo entre y 300 e 1090; legenda em 1140. Um destaque dourado por tela; laranja só na virada (cena 8) e no clímax (cena 11).

CHAPTERS = [(1, 2, "PRÓLOGO", "ANOS 40 — 2024"), (3, 7, "01  A RUA", "ANOS 40 — 50"), (8, 11, "02  O BAÚ", "FIM DOS ANOS 50"),
            (12, 14, "03  O IMPÉRIO", "1963 — 2024")]

CHUNKS = {
 1: [("Antes do *SBT*,", 3), ("Silvio Santos", 2), ("vendia na *rua*.", 3)],
 2: [("E o programa", 3), ("que o fez famoso", 4), ("nasceu como *propaganda*.", 3), ("De quê?", 2)],
 3: [("Rio, anos *40*.", 3), ("Senor Abravanel,", 2), ("filho de imigrantes,", 3), ("vira *camelô*.", 2)],
 4: [("Vende *capinhas*", 2), ("de título de eleitor", 4), ("e canetas.", 2)],
 5: [("Um *fiscal* de camelôs", 4), ("o leva a um teste", 5), ("na Rádio Guanabara.", 3)],
 6: [("Ele *vence*.", 2), ("E larga o rádio:", 4), ("na rua,", 2), ("ganhava *mais*.", 2)],
 7: [("Nas barcas para Niterói,", 4), ("vende anúncios,", 2), ("bebidas e *bingo*.", 3)],
 8: [("Mas aqui a história", 4), ("*vira*.", 1), ("Manoel de Nóbrega", 3), ("pede ajuda.", 2)],
 9: [("O *Baú da Felicidade*", 4), ("dele ia mal.", 3), ("Silvio entra para salvá-lo,", 4), ("e acaba *dono*.", 3)],
 10: [("Com o dinheiro do Baú,", 5), ("compra *2 horas*", 3), ("na TV Paulista.", 3)],
 11: [("Esse é o segredo:", 4), ("o programa era", 3), ("a *vitrine* do Baú.", 4)],
 12: [("Em *1963*,", 4), ("nasce o Programa", 3), ("Silvio Santos.", 2), ("Em *1981*,", 4), ("o SBT.", 2)],
 13: [("Morreu em *2024*,", 8), ("dono de umas", 3), ("*30* empresas.", 2)],
 14: [("Ele não vendia", 3), ("programas.", 1), ("A TV era o *balcão*.", 5), ("Que vitrine genial", 3), ("você já viu?", 3)],
}

CSS = """
.line *{fill:none;stroke-linecap:round;stroke-linejoin:round}
.stamp{position:absolute;border:8px solid var(--ink);border-radius:10px;color:var(--ink);font-family:Bebas;font-size:100px;letter-spacing:6px;padding:0 26px;line-height:1.05;white-space:nowrap}
.lt,.wd{display:inline-block;white-space:pre}
.card .meta{font-size:28px;letter-spacing:2px}
.foot{position:absolute;left:120px;width:768px;text-align:center;font-family:MontMD;font-size:28px;color:#C9CED6;letter-spacing:1px}
.lbl{position:absolute;font-family:Bebas;letter-spacing:3px;color:#C9CED6;text-align:center}
.box{position:absolute;border:5px solid #F9FAFB;border-radius:10px;font-family:Bebas;font-size:50px;letter-spacing:3px;color:#F9FAFB;text-align:center;line-height:96px;height:96px;background:#0B0D12}
"""

def blur_in(sel, t, d=.2):
    return f'tl.fromTo("{sel}",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:{d}}},{t:.3f});'

def rise(sel, t, y=70, d=.6):
    return f'tl.fromTo("{sel}",{{y:{y},opacity:0}},{{y:0,opacity:1,duration:{d},ease:"expo.out"}},{t:.3f});'

def draw(sel, t, d=1.4, st=.06):
    return f'tl.fromTo("{sel}",{{strokeDasharray:1,strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d},stagger:{st},ease:"power2.inOut"}},{t:.3f});'

def stamp_in(sel, t, s=1.6):
    return f'tl.fromTo("{sel}",{{scale:{s},opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},{t:.3f});'

def counter(id_, v0, v1, t, d=1.2, fmt="Math.round(o.v)"):
    return (f'(function(){{const o={{v:{v0}}};const el=document.getElementById("{id_}");'
            f'tl.to(o,{{v:{v1},duration:{d},ease:"power2.out",onUpdate:()=>{{el.textContent={fmt}}}}},{t:.3f});}})();')

def letters(s):
    return "".join(f'<span class="lt">{ch}</span>' for ch in s)

def svg(id_, vb, w, left, top, body, sw=5, col="#F9FAFB"):
    return (f'<svg id="{id_}" class="line" viewBox="{vb}" width="{w}" style="position:absolute;left:{left}px;top:{top}px;overflow:visible" '
            f'stroke="{col}" stroke-width="{sw}">{body}</svg>')

# ficha do loop aberto: "PROPAGANDA DE:" com o anunciante sob a tarja até o clímax (cena 11)
def ficha(pre, top, rot=-1.5, extra=""):
    ig = "data-layout-ignore" if pre != "z" else ""
    return f'''<div style="position:absolute;left:150px;top:{top}px;width:708px;rotate:{rot}deg"><div id="{pre}-card" data-layout-allow-overlap class="card" style="position:relative;height:330px;padding:28px 40px">
  <div class="meta">PROGRAMA SILVIO SANTOS · DOMINGO</div><hr>
  <div style="font-family:MontXB;font-size:34px">PROPAGANDA DE:</div>
  <div style="position:relative;height:130px;margin-top:22px"><div id="{pre}-val" {ig} class="bebas" style="font-size:92px;line-height:1;position:absolute;top:14px;left:0;width:628px;text-align:center;color:#1B1F27;white-space:nowrap">BAÚ DA FELICIDADE</div>
  <div id="{pre}-bar" class="redact" style="left:-6px;top:-4px;width:640px;height:130px"></div></div>
{extra}</div></div>'''

# traço técnico
TRAY = ('<path pathLength="1" d="M-220,0 L220,0 L190,70 L-190,70 Z"/>'
        '<path pathLength="1" d="M-200,0 L-200,-20 M200,0 L200,-20"/>'
        '<path pathLength="1" d="M-150,-10 L-60,-10 L-60,-60 L-150,-60 Z M-40,-10 L50,-10 L50,-60 L-40,-60 Z"/>'
        '<path pathLength="1" d="M80,-14 L180,-44 M80,-24 L180,-54"/>'
        '<path pathLength="1" d="M-180,70 L-210,200 M180,70 L210,200"/>')
TITULO = ('<path pathLength="1" d="M-170,-110 L170,-110 L170,110 L-170,110 Z"/>'
          '<path pathLength="1" d="M-140,-70 L60,-70 M-140,-30 L100,-30 M-140,10 L40,10"/>'
          '<path pathLength="1" d="M-140,60 L-40,60 M30,60 L140,60"/>'
          '<path pathLength="1" d="M90,-90 L140,-90 L140,-40 L90,-40 Z"/>')
PEN = '<path pathLength="1" d="M-20,-150 L20,-150 L20,110 L0,150 L-20,110 Z M-20,-100 L20,-100 M8,-150 L8,-190"/>'
MIC = ('<path pathLength="1" d="M-50,-120 C-50,-170 50,-170 50,-120 L50,-10 C50,40 -50,40 -50,-10 Z"/>'
       '<path pathLength="1" d="M-50,-90 L50,-90 M-50,-60 L50,-60 M-50,-30 L50,-30"/>'
       '<path pathLength="1" d="M-80,-20 C-80,70 80,70 80,-20 M0,45 L0,120 M-60,120 L60,120"/>')
FERRY = ('<path pathLength="1" d="M-250,40 L250,40 L210,110 L-210,110 Z"/>'
         '<path pathLength="1" d="M-180,40 L-180,-30 L180,-30 L180,40"/>'
         '<path pathLength="1" d="M-140,-5 L-100,-5 M-60,-5 L-20,-5 M20,-5 L60,-5 M100,-5 L140,-5"/>'
         '<path pathLength="1" d="M-40,-30 L-40,-110 L20,-110 L20,-30"/>'
         '<path pathLength="1" d="M60,-60 L110,-85 L110,-35 Z"/>'
         '<path pathLength="1" d="M-300,150 C-240,130 -180,170 -120,150 C-60,130 0,170 60,150 C120,130 180,170 240,150 C270,140 290,150 300,150"/>')
CHEST = ('<path pathLength="1" d="M-200,-20 L200,-20 L200,150 L-200,150 Z"/>'
         '<path pathLength="1" d="M-200,-20 C-200,-130 200,-130 200,-20"/>'
         '<path pathLength="1" d="M-30,-20 L30,-20 L30,40 L-30,40 Z M0,5 L0,22"/>'
         '<path pathLength="1" d="M-120,-95 L-120,150 M120,-95 L120,150"/>')
TV = ('<path pathLength="1" d="M-190,-120 L190,-120 L190,140 L-190,140 Z"/>'
      '<path pathLength="1" d="M-160,-95 L110,-95 L110,115 L-160,115 Z"/>'
      '<circle pathLength="1" cx="150" cy="-50" r="16"/><circle pathLength="1" cx="150" cy="10" r="16"/>'
      '<path pathLength="1" d="M-40,-120 L-100,-200 M40,-120 L100,-200 M-130,140 L-150,190 M130,140 L150,190"/>')

# 1 — capa e gancho: SBT + "Silvio Santos vendia na rua" + ficha tarjada, já no quadro 0
def s_hook(c):
    a = c.a; tr = c.wt("rua", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.2"></div>
<div id="h-0" class="abs bebas ink shadow" style="top:300px;font-size:80px;line-height:1">ANTES DO</div>
<div id="h-m" class="abs bebas ink shadow" style="top:370px;font-size:250px;line-height:1;letter-spacing:.1em">SBT</div>
<div id="h-1" class="abs bebas ink shadow" style="top:610px;font-size:84px;line-height:1;white-space:nowrap">SILVIO SANTOS</div>
<div id="h-2" class="abs bebas gold shadow" style="top:700px;font-size:110px;line-height:1;white-space:nowrap">VENDIA NA RUA</div>
<div style="position:absolute;left:170px;top:850px;width:668px;rotate:-3deg">
  <div id="h-tag" style="background:#0B0D12;border:5px solid var(--ink);border-radius:10px;padding:18px 30px 14px;text-align:center">
    <div style="font-family:MontXB;font-size:30px;letter-spacing:3px;color:var(--ink)">O PROGRAMA ERA PROPAGANDA DE</div>
    <div style="position:relative;height:84px;margin-top:8px"><div class="redact" style="left:30px;top:4px;width:540px;height:76px;background:#2A303B"></div></div>
  </div>
</div>'''
    j = (f'tl.fromTo("#h-tag",{{y:14}},{{y:0,duration:.6,ease:"expo.out"}},0.05);' +
         f'tl.fromTo("#h-2",{{scale:1.06}},{{scale:1,duration:.4,ease:"expo.out"}},{tr-.2:.3f});')
    return h, j

# 2 — loop aberto: a ficha com o anunciante tarjado
def s_teaser(c):
    a = c.a; tp = c.wt("propaganda", a); tq = c.wt("quê", tp)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="t-1" class="abs bebas ink shadow" style="top:316px;font-size:96px;white-space:nowrap">NASCEU COMO PROPAGANDA</div>
{ficha("t", 480)}
<div style="position:absolute;left:330px;top:920px;rotate:-4deg"><div id="t-st" class="stamp" style="font-size:86px;background:#0B0D12">DE QUÊ?</div></div>'''
    j = (blur_in("#t-1", tp - .3) + rise("#t-card", a + .15, 90, .7) + stamp_in("#t-st", tq - .15, 1.5))
    return h, j

# 3 — Rio, anos 40: Senor Abravanel vira camelô (tabuleiro se desenha)
def s_rio(c):
    a = c.a; ts = c.wt("Senor", a); tc = c.wt("camelô", ts)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div><div class="grid" style="opacity:.3"></div>
<div id="r-l" class="abs bebas ink shadow" style="top:316px;font-size:110px">RIO · ANOS 40</div>
<div id="r-n" class="abs bebas ink shadow" style="top:460px;font-size:100px;white-space:nowrap">{letters("SENOR ABRAVANEL")}</div>
<div id="r-s" class="abs" style="top:570px;font-family:MontMD;font-size:34px;color:#C9CED6">filho de imigrantes · nascido em 1930</div>
{svg("r-svg", "-230 -70 460 280", 440, 320, 660, TRAY)}
<div id="r-c" class="abs bebas gold shadow" style="top:960px;font-size:130px">CAMELÔ</div>'''
    j = (blur_in("#r-l", a + .05) +
         f'tl.fromTo("#r-n .lt",{{opacity:.15,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.04}},{ts-.1:.3f});' +
         blur_in("#r-s", ts + .6) + draw("#r-svg *", ts + .5, 1.3, .08) +
         f'tl.fromTo("#r-c",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{tc-.15:.3f});')
    return h, j

# 4 — capinhas de título de eleitor e canetas
def s_capinhas(c):
    a = c.a; tt = c.wt("título", a); tc = c.wt("canetas", tt)
    h = f'''<div class="bg"></div>
{svg("k-1", "-180 -120 360 240", 400, 150, 380, TITULO)}
{svg("k-2", "-30 -200 60 360", 70, 720, 360, PEN, 6)}
<div id="k-t" class="abs bebas gold shadow" style="top:700px;font-size:96px;line-height:1">CAPINHAS DE<br>TÍTULO DE ELEITOR</div>
<div id="k-c" class="abs bebas ink shadow" style="top:910px;font-size:80px">E CANETAS</div>
<div id="k-f" class="foot" style="top:1020px">Às vésperas da eleição de 1945–46 (as fontes divergem)</div>'''
    j = (draw("#k-1 *", a + .05, 1.0, .08) + rise("#k-t", tt - .3, 50, .5) + draw("#k-2 *", tc - .5, .7) +
         blur_in("#k-c", tc - .1) + blur_in("#k-f", tt + .4))
    return h, j

# 5 — o fiscal leva o camelô à Rádio Guanabara
def s_fiscal(c):
    a = c.a; tl_ = c.wt("leva", a); tg = c.wt("Guanabara", tl_)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div>
<div id="f-1" class="box" style="left:120px;top:360px;width:330px">FISCAL</div>
<svg id="f-ar" class="line" viewBox="0 0 160 60" width="150" style="position:absolute;left:465px;top:378px;overflow:visible" stroke="#FBBF24" stroke-width="7">
 <path pathLength="1" d="M5,30 L150,30 M120,5 L150,30 L120,55"/></svg>
<div id="f-2" class="box" style="left:628px;top:360px;width:260px">TESTE</div>
{svg("f-mic", "-90 -170 180 300", 170, 455, 520, MIC, 6)}
<div id="f-r" class="abs bebas gold shadow" style="top:850px;font-size:120px;white-space:nowrap">RÁDIO GUANABARA</div>
<div id="f-f" class="foot" style="top:1000px">Era quem reprimia os camelôs no centro (BBC Brasil)</div>'''
    j = (rise("#f-1", a + .05, 40, .5) + blur_in("#f-f", a + .4) + draw("#f-ar *", tl_ - .2, .4) + rise("#f-2", tl_ + .1, 40, .5) +
         draw("#f-mic *", tl_ + .2, 1.0, .06) + blur_in("#f-r", tg - .2))
    return h, j

# 6 — vence o concurso e larga o rádio: na rua ganhava mais
def s_vence(c):
    a = c.a; tl_ = c.wt("larga", a); tm = c.wt("mais", tl_ + .5)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div style="position:absolute;left:250px;top:330px;rotate:-4deg"><div id="v-st" class="stamp" style="font-size:110px;background:#0B0D12">VENCEU</div></div>
<div id="v-r" class="abs bebas ink" style="top:560px;font-size:120px">RÁDIO</div>
<svg id="v-x" class="line" viewBox="0 0 400 20" width="400" style="position:absolute;left:340px;top:610px;overflow:visible" stroke="#F9FAFB" stroke-width="10"><path pathLength="1" d="M0,10 L400,10"/></svg>
<div id="v-u" class="abs bebas gold shadow" style="top:760px;font-size:130px;white-space:nowrap">NA RUA, GANHAVA MAIS</div>
<div id="v-f" class="foot" style="top:960px">Segundo as biografias, ficou pouco tempo na rádio</div>'''
    j = (stamp_in("#v-st", a + .1, 1.6) + blur_in("#v-r", tl_ - .2) + draw("#v-x *", tl_ + .3, .35) +
         f'tl.to("#v-r",{{opacity:.35,duration:.3,ease:"power2.inOut"}},{tl_+.5:.3f});' +
         rise("#v-u", tm - .6, 50, .5) + blur_in("#v-f", tm + .1))
    return h, j

# 7 — as barcas Rio–Niterói: anúncios, bebidas e bingo
def s_barcas(c):
    a = c.a; ta = c.wt("anúncios", a); tb = c.wt("bebidas", ta); tg = c.wt("bingo", tb)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.2"></div>
<div id="b-l" class="abs bebas ink shadow" style="top:316px;font-size:100px">RIO ⇄ NITERÓI</div>
{svg("b-svg", "-300 -120 600 290", 620, 230, 470, FERRY)}
<div id="b-1" class="lbl" style="left:120px;top:830px;width:256px;font-size:64px;color:#F9FAFB">ANÚNCIOS</div>
<div id="b-2" class="lbl" style="left:376px;top:830px;width:256px;font-size:64px;color:#F9FAFB">BEBIDAS</div>
<div id="b-3" class="lbl gold" style="left:632px;top:830px;width:256px;font-size:64px;color:#FBBF24">BINGO</div>
<div id="b-f" class="foot" style="top:950px">Alto-falantes, música e anúncios na travessia</div>'''
    j = (blur_in("#b-l", a + .05) + draw("#b-svg *", a + .2, 1.4, .06) + rise("#b-1", ta - .1, 30, .4) +
         rise("#b-2", tb - .1, 30, .4) + rise("#b-3", tg - .1, 30, .4) + blur_in("#b-f", ta + .3))
    return h, j

# 8 — re-gancho: a tela escurece, VIRA em laranja; Manoel de Nóbrega pede ajuda
def s_vira(c):
    a = c.a; tv = c.wt("vira", a); tm = c.wt("Manoel", tv)
    h = f'''<div class="bg" style="background:#030407"></div>
<div id="x-w" style="position:absolute;inset:0">
<div id="x-1" class="abs bebas ink" style="top:420px;font-size:96px">MAS AQUI A HISTÓRIA</div>
<div id="x-2" class="abs bebas orange shadow" style="top:540px;font-size:250px">VIRA</div></div>
<div id="x-n" class="abs bebas ink shadow" style="top:460px;font-size:110px;white-space:nowrap">{letters("MANOEL DE NÓBREGA")}</div>
<div id="x-s" class="abs" style="top:590px;font-family:MontMD;font-size:34px;color:#C9CED6">o radialista, criador do Baú</div>
<div style="position:absolute;left:290px;top:720px;rotate:-3deg"><div id="x-st" class="stamp" style="font-size:96px;background:#0B0D12">PEDE AJUDA</div></div>'''
    j = (blur_in("#x-1", a + .05, .25) +
         f'tl.fromTo("#x-2",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tv-.15:.3f});' +
         f'tl.to("#x-w",{{opacity:0,duration:.2,ease:"power3.in"}},{tm-.35:.3f});' +
         f'tl.fromTo("#x-n .lt",{{opacity:0,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.035}},{tm-.15:.3f});' +
         blur_in("#x-s", tm + .5) + stamp_in("#x-st", c.wt("pede", tm) - .1, 1.5))
    return h, j

# 9 — o Baú da Felicidade ia mal; Silvio entra e acaba dono
def s_bau(c):
    a = c.a; tm = c.wt("mal", a); td = c.wt("dono", tm)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="u-t" class="abs bebas gold shadow" style="top:316px;font-size:120px;white-space:nowrap">BAÚ DA FELICIDADE</div>
{svg("u-svg", "-210 -140 420 300", 420, 330, 500, CHEST, 6)}
<div style="position:absolute;left:560px;top:470px;rotate:6deg"><div id="u-st" class="stamp" style="font-size:72px;background:#0B0D12">IA MAL</div></div>
<div id="u-d" class="abs bebas ink shadow" style="top:880px;font-size:110px">SILVIO VIRA DONO</div>
<div id="u-f" class="foot" style="top:1010px">Presente ou compra? As fontes divergem.</div>'''
    j = (blur_in("#u-t", a + .05) + draw("#u-svg *", a + .2, 1.2, .08) + stamp_in("#u-st", tm - .1, 1.6) +
         rise("#u-d", td - .4, 50, .5) + blur_in("#u-f", td + .2))
    return h, j

# 10 — com o dinheiro do Baú, compra 2 horas na TV Paulista
def s_tv(c):
    a = c.a; td = c.wt("duas", a); tp = c.wt("Paulista", td)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.25"></div>
{svg("w-svg", "-200 -210 400 410", 300, 390, 310, TV, 6)}
<div id="w-n" class="abs bebas gold shadow" style="top:640px;font-size:170px">2 HORAS</div>
<div id="w-p" class="abs bebas ink shadow" style="top:840px;font-size:100px">NA TV PAULISTA</div>
<div id="w-f" class="foot" style="top:960px">Horário comprado com o dinheiro do Baú</div>'''
    j = (draw("#w-svg *", a + .05, 1.1, .05) + blur_in("#w-n", td - .2) +
         blur_in("#w-p", tp - .3) + blur_in("#w-f", tp + .3))
    return h, j

# 11 — clímax: a tarja sai — PROPAGANDA DE: BAÚ DA FELICIDADE
def s_revela(c):
    a = c.a; tv = c.wt("vitrine", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#2A0F06 55%,#07090F)"></div>
<div id="z-t" class="abs bebas ink shadow" style="top:316px;font-size:90px;white-space:nowrap">O PROGRAMA ERA A VITRINE</div>
{ficha("z", 480, -1)}
<div id="z-f" class="foot" style="top:900px">O programa servia de vitrine do Baú (Correio Braziliense; BBC Brasil)</div>'''
    j = (blur_in("#z-t", a + .05) + f'tl.fromTo("#z-card",{{scale:1.04}},{{scale:1,duration:.4,ease:"expo.out"}},{a+.05:.3f});' +
         f'tl.to("#z-bar",{{scaleX:0,duration:.45,ease:"power3.in"}},{tv-.4:.3f});' +
         f'tl.fromTo("#z-val",{{color:"#1B1F27"}},{{color:"#C2410C",duration:.3}},{tv+.1:.3f});' + blur_in("#z-f", tv + .2))
    return h, j

# 12 — linha do tempo: 1963 Programa Silvio Santos → 1981 SBT
def s_linha(c):
    a = c.a; to = c.wt("oitenta", a + 1.5); ts = c.wt("SBT", to)
    h = f'''<div class="bg"></div>
<svg id="l-ln" class="line" viewBox="0 0 768 40" width="768" style="position:absolute;left:120px;top:640px;overflow:visible" stroke="#6B7280" stroke-width="6">
 <path pathLength="1" d="M20,20 L748,20"/></svg>
<div id="l-d1" style="position:absolute;left:192px;top:642px;width:36px;height:36px;border-radius:50%;background:#F9FAFB"></div>
<div id="l-d2" style="position:absolute;left:762px;top:642px;width:36px;height:36px;border-radius:50%;background:#FBBF24"></div>
<div id="l-y1" class="lbl" style="left:110px;top:440px;width:200px;font-size:120px;color:#F9FAFB">1963</div>
<div id="l-t1" class="lbl" style="left:110px;top:720px;width:260px;font-size:48px;line-height:1.05;color:#F9FAFB;text-align:left">PROGRAMA<br>SILVIO SANTOS</div>
<div id="l-y2" class="lbl" style="left:680px;top:440px;width:200px;font-size:120px;color:#F9FAFB">1981</div>
<div id="l-t2" class="lbl" style="left:640px;top:710px;width:248px;font-size:150px;line-height:1;color:#FBBF24;text-align:right">SBT</div>
<div id="l-f" class="foot" style="top:960px">Antes, em 1976, a TVS no Rio (canal 11)</div>'''
    j = (draw("#l-ln *", a + .05, 1.0) + stamp_in("#l-d1", a + .2, 2) + blur_in("#l-y1", a + .2) + rise("#l-t1", a + 1.0, 30, .5) +
         stamp_in("#l-d2", to - .2, 2) + blur_in("#l-y2", to - .2) +
         f'tl.fromTo("#l-t2",{{opacity:0,scale:1.2}},{{opacity:1,scale:1,duration:.45,ease:"expo.out"}},{ts-.15:.3f});' + blur_in("#l-f", to + .4))
    return h, j

# 13 — 2024: morreu aos 93, dono de umas 30 empresas
def s_2024(c):
    a = c.a; tt = c.wt("trinta", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="m-y" class="abs bebas ink shadow" style="top:330px;font-size:110px">1930 — 2024</div>
<div id="m-p" class="abs bebas ink" style="top:500px;font-size:70px">DONO DE CERCA DE</div>
<div id="m-n" class="abs bebas gold shadow" style="top:580px;font-size:260px;line-height:1"><span id="m-c">0</span></div>
<div id="m-e" class="abs bebas ink" style="top:840px;font-size:90px">EMPRESAS</div>
<div id="m-f" class="foot" style="top:970px">Morreu em 17 de agosto de 2024, aos 93 anos</div>'''
    j = (blur_in("#m-y", a + .05) + blur_in("#m-f", a + .5) + blur_in("#m-p", tt - .8) + blur_in("#m-n", tt - .4) +
         counter("m-c", 0, 30, tt - .4, 1.0) + rise("#m-e", tt + .3, 30, .4))
    return h, j

# 14 — frase-síntese + pergunta + assinatura
def s_final(c):
    a = c.a; tb = c.wt("balcão", a); tq = c.wt("Que", tb)
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="y-w" style="position:absolute;inset:0">
<div id="y-1" class="abs bebas ink" style="top:360px;font-size:76px;line-height:1;white-space:nowrap">ELE NÃO VENDIA PROGRAMAS</div>
<div id="y-2" class="abs bebas gold shadow" style="top:520px;font-size:150px;line-height:1">A TV ERA<br>O BALCÃO</div></div>
<div id="q-1" class="abs bebas ink" style="top:420px;font-size:110px;line-height:1">QUE VITRINE GENIAL</div>
<div id="q-2" class="abs bebas gold shadow" style="top:540px;font-size:130px;line-height:1">VOCÊ JÁ VIU?</div>
<div id="q-s" class="abs bebas" style="top:1010px;font-size:44px;letter-spacing:10px;color:#C9CED6">IMPÉRIO DE IDEIAS</div>'''
    j = (rise("#y-1", a + .1, 50, .5) +
         f'tl.fromTo("#y-2",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:.45,ease:"expo.out"}},{tb-.5:.3f});' +
         f'tl.to("#y-w",{{opacity:0,filter:"blur(8px)",duration:.25,ease:"power3.in"}},{tq-.3:.3f});' +
         f'tl.set("#q-1,#q-2",{{opacity:0}},{a:.3f});' + blur_in("#q-1", tq - .05) + rise("#q-2", tq + .5, 50, .5) +
         blur_in("#q-s", tq + 1.0, .3))
    return h, j

SCENES = [s_hook, s_teaser, s_rio, s_capinhas, s_fiscal, s_vence, s_barcas, s_vira, s_bau, s_tv, s_revela, s_linha, s_2024, s_final]
