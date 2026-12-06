# EP14 — Theranos: a fortuna que a Forbes zerou (MODO FILME)
# Imagens geradas por IA (ElevenLabs krea-3, 9:16) + câmera virtual. Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "2003 — 2022"), (3, 5, "01  A PROMESSA", "2003"),
            (6, 8, "02  O DINHEIRO", "2014 — 2015"), (9, 10, "03  O DELATOR", "2014 — 2015"),
            (11, 14, "04  A QUEDA", "2016 — 2022")]

CHUNKS = {
 1: [("A *Forbes* calculou", 3), ("que essa mulher tinha", 4), ("*US$ 4,5 bilhões*.", 6), ("Depois, recalculou:", 2), ("*zero*.", 1)],
 2: [("E quem a derrubou", 4), ("tinha um sobrenome", 3), ("que ela *conhecia bem*.", 4)],
 3: [("Elizabeth Holmes", 2), ("larga Stanford", 2), ("e, aos *19 anos*,", 4), ("funda a *Theranos*.", 3)],
 4: [("A promessa:", 2), ("*todos os exames*", 3), ("com poucas gotas de sangue.", 5)],
 5: [("A máquina tem nome.", 4), ("*Edison*.", 1)],
 6: [("A família do *Walmart*", 4), ("põe *US$ 150 milhões*.", 5), ("Rupert Murdoch,", 2), ("*US$ 125 milhões*.", 5)],
 7: [("Em *2014*,", 5), ("a Theranos vale", 3), ("*US$ 9 bilhões*.", 4)],
 8: [("Só que a Edison", 4), ("*não entrega*.", 2), ("Segundo o Wall Street Journal,", 5), ("*pouquíssimos* exames", 2), ("rodavam nela.", 2)],
 9: [("E aqui a história *vira*.", 5), ("Quem levou as queixas", 4), ("aos reguladores?", 2)],
 10: [("*Tyler Shultz*,", 2), ("ex-funcionário.", 1), ("Neto de *George Shultz*,", 4), ("conselheiro", 1), ("da própria Theranos.", 3)],
 11: [("Em *2016*,", 5), ("a Forbes corta", 3), ("a fortuna dela", 3), ("para *zero*.", 2)],
 12: [("Investidores perdem", 2), ("mais de *US$ 600 milhões*.", 4), ("Holmes é condenada", 3), ("por *fraude*:", 2), ("mais de *11 anos* de prisão.", 6)],
 13: [("Uma promessa", 2), ("pode valer *bilhões*.", 3), ("Até alguém *conferir*.", 3)],
 14: [("E você,", 2), ("teria investido", 2), ("na *Theranos*?", 2)],
}
IMG_W, IMG_H = 1193, 2112  # imagens 9:16 pré-escaladas (altura 2112)

CSS = """
.shot{position:absolute;inset:0;overflow:hidden}
.shot img{position:absolute;left:0;top:0;width:1193px;height:2112px;max-width:none}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,10,.80) 0%,rgba(5,6,10,.15) 30%,rgba(5,6,10,.1) 48%,rgba(5,6,10,.86) 74%,rgba(5,6,10,.96) 100%)}
.leak{position:absolute;inset:-20%;background:radial-gradient(ellipse at 85% 30%,rgba(255,140,60,.55),rgba(255,107,53,0) 55%);mix-blend-mode:screen;opacity:0}
.flash{position:absolute;inset:0;background:#FFF6E6;opacity:0}
.ttl{position:absolute;left:120px;width:768px;text-align:center;font-family:Bebas;letter-spacing:.04em;line-height:.95;color:#F9FAFB;text-shadow:0 6px 30px rgba(0,0,0,.9);white-space:nowrap}
.tag{position:absolute;left:120px;width:768px;text-align:center;font-family:MontSB;font-size:28px;letter-spacing:4px;color:#F9FAFB;text-shadow:0 2px 12px rgba(0,0,0,.95);white-space:nowrap}
.note{position:absolute;left:120px;width:768px;text-align:center;font-family:MontMD;font-size:28px;line-height:1.3;color:#E5E7EB;text-shadow:0 2px 10px rgba(0,0,0,.95)}
.stamp{position:absolute;border:8px solid #F9FAFB;border-radius:10px;color:#F9FAFB;font-family:Bebas;font-size:110px;letter-spacing:6px;padding:0 26px;line-height:1.05;white-space:nowrap;background:rgba(5,6,10,.4)}
.paper{background:linear-gradient(180deg,#F3EBDD,#E6DCC8);border-radius:6px;padding:24px 34px;box-shadow:0 30px 60px rgba(0,0,0,.65)}
.ptag{font-family:MontXB;font-size:30px;color:#1B1F27;letter-spacing:2px;white-space:nowrap}
.redact{position:absolute;background:#0B0D12;border-radius:4px;transform-origin:right center}
"""

def cam(f, fy, s):
    """posição da imagem para centralizar o ponto (f, fy) com zoom s, sem deixar borda vazia"""
    x = 540 - f * IMG_W * s; y = 960 - fy * IMG_H * s
    x = min(0, max(1080 - IMG_W * s, x)); y = min(0, max(1920 - IMG_H * s, y))
    return dict(x=round(x), y=round(y), scale=s)

def move(sel, a, b, t0, t1, ease="sine.inOut"):
    A, B = cam(*a), cam(*b)
    return (f'tl.set("{sel}",{{transformOrigin:"0 0",x:{A["x"]},y:{A["y"]},scale:{A["scale"]}}},{t0:.3f});'
            f'tl.to("{sel}",{{x:{B["x"]},y:{B["y"]},scale:{B["scale"]},duration:{t1 - t0:.3f},ease:"{ease}"}},{t0:.3f});')

def cut_in(sel, t):
    return f'tl.set("{sel}",{{opacity:1}},{t:.3f});'

def shot(id_, img, visible=True):
    return f'<div class="shot" id="{id_}" style="opacity:{1 if visible else 0}"><img id="{id_}-i" src="assets/img/{img}.jpg"></div>'

def fx(pre, a, leak=True, flash=True):
    h = f'<div class="shade"></div><div id="{pre}-lk" class="leak"></div><div id="{pre}-fl" class="flash"></div>'
    j = f'tl.fromTo("#{pre}-fl",{{opacity:.5}},{{opacity:0,duration:.18,ease:"power2.out"}},{a:.3f});' if flash else ""
    if leak:
        j += f'tl.fromTo("#{pre}-lk",{{opacity:.9,x:-60}},{{opacity:0,x:60,duration:.9,ease:"power2.out"}},{a:.3f});'
    return h, j

def weave(sel, a, b, amp=2.2):
    out, t, k = [], a, 0
    while t < b - .1:
        dx = round(amp * math.sin(k * 2.7), 2); dy = round(amp * .7 * math.cos(k * 1.9), 2)
        out.append(f'tl.to("{sel}",{{x:{dx},y:{dy},duration:.09,ease:"none"}},{t:.3f});'); t += .09; k += 1
    return "".join(out)

def blur_in(sel, t, d=.45):
    return f'tl.fromTo("{sel}",{{opacity:0,y:26,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:{d},ease:"expo.out"}},{t:.3f});'

def pop(sel, t, s0=1.15):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:{s0}}},{{opacity:1,scale:1,duration:.35,ease:"expo.out"}},{t:.3f});'

def out(sel, t):
    return f'tl.to("{sel}",{{opacity:0,y:-30,duration:.22,ease:"power3.in"}},{t:.3f});'

def count(id_, t, v0, v1, d, fmt="br"):
    f = "Math.round(o.v).toLocaleString('pt-BR')"
    return (f'(function(){{var o={{v:{v0}}};tl.to(o,{{v:{v1},duration:{d},ease:"power2.out",'
            f'onUpdate:function(){{document.getElementById("{id_}").textContent={f};}}}},{t:.3f});}})();')

def frame(pre, shots, a, b):
    return f'<div id="{pre}-w" style="position:absolute;inset:-10px">{shots}</div>'


def letters(h, txt):
    return h.replace('>' + txt + '<', '>' + "".join(f'<span class="l" style="display:inline-block">{ch if ch != " " else "&nbsp;"}</span>' for ch in txt) + '<')

def fade(sel, t, op=1, d=.4):
    return f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:{op},duration:{d}}},{t:.3f});'

def stamp_in(sel, t):
    return f'tl.fromTo("{sel}",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.out"}},{t:.3f});'

def whip(sel, a, dx=700):
    return f'tl.fromTo("{sel}",{{x:{dx},filter:"blur(26px)"}},{{x:0,filter:"blur(0px)",duration:.35,ease:"expo.out"}},{a:.3f});'


CARD = '''<div class="ptag">{lbl}</div>
<div style="position:relative;height:{hh}px;margin-top:12px">{inner}<div id="{rid}" class="redact" data-layout-ignore style="left:0;top:0;width:680px;height:{hh}px"></div></div>'''

# 1 — GANCHO (capa): o frasco de sangue; FORBES + US$ 4,5 BILHÕES desde o quadro 0; carimbo ZERO
def s1(c):
    a, b = c.a, c.b; tz = c.wt("zero", 4.0)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = frame("a", shot("a1", "vial"), a, b) + h1 + '''
<div class="tag" style="top:318px;opacity:.85">CASO THERANOS · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:370px;font-size:180px;letter-spacing:.05em">FORBES</div>
<div id="a-t2" class="ttl" style="top:575px;font-size:76px">AVALIOU A FORTUNA DELA EM</div>
<div id="a-t3" class="ttl" style="top:665px;font-size:132px;color:#FBBF24">US$ 4,5 BILHÕES</div>
<div style="position:absolute;left:330px;top:840px;rotate:-6deg"><div id="a-st" class="stamp">DEPOIS: ZERO</div></div>'''
    h = h.replace('class="stamp">DEPOIS', 'class="stamp" style="font-size:96px">DEPOIS')
    j = (j1 + move("#a1-i", (.5, .5, 1.25), (.5, .5, 1.08), a, b, "power1.out") +
         f'tl.fromTo("#a1-i",{{filter:"brightness(.7)"}},{{filter:"brightness(1)",duration:1.2,ease:"sine.out"}},{a:.3f});' +
         f'tl.set("#a-st",{{opacity:0}},0);' + stamp_in("#a-st", tz - .05) +
         f'tl.to("#a-t3",{{opacity:.45,duration:.25}},{tz:.3f});' +
         weave("#a-w", a, b))
    return h, j

# 2 — LOOP ABERTO: o frasco escurece; ficha "QUEM A DERRUBOU" tarjada
def s2(c):
    a, b = c.a, c.b; ts = c.wt("sobrenome", a)
    h1, j1 = fx("b", a)
    h = frame("b", shot("b1", "vial"), a, b) + h1 + '''
<div id="b-t" class="ttl" style="top:350px;font-size:100px">QUEM A DERRUBOU TINHA</div>
<div id="b-t2" class="ttl" style="top:450px;font-size:130px;color:#FBBF24">UM SOBRENOME</div>
<div style="position:absolute;left:160px;top:680px;width:760px;rotate:-2deg"><div id="b-card" class="paper">''' + CARD.format(lbl="QUEM LEVOU AS QUEIXAS:", hh=100, inner="", rid="b-red") + '''</div></div>'''
    j = (j1 + whip("#b1", a, -700) + move("#b1-i", (.5, .5, 1.1), (.5, .45, 1.6), a, b, "power2.inOut") +
         f'tl.to("#b1-i",{{filter:"brightness(.45)",duration:{b-a:.3f}}},{a:.3f});' +
         blur_in("#b-t", a + .1) + pop("#b-t2", ts - .15) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.7:.3f});' +
         weave("#b-w", a, b))
    return h, j

# 3 — 2003: o campus; STANFORD, 19 ANOS, THERANOS letra a letra
def s3(c):
    a, b = c.a, c.b; tdz = c.wt("dezenove", a); tt = c.wt("Theranos", tdz)
    h1, j1 = fx("c", a)
    h = frame("c", shot("c1", "campus"), a, b) + h1 + '''
<div id="c-tg" class="tag" style="top:330px">CALIFÓRNIA · 2003</div>
<div id="c-n" class="ttl" style="top:380px;font-size:120px">ELIZABETH HOLMES</div>
<div id="c-s" class="note" style="top:510px">larga a Universidade Stanford</div>
<div id="c-y" class="ttl" style="top:580px;font-size:150px;color:#FBBF24"><span id="c-yn">0</span> ANOS</div>
<div id="c-t" class="ttl" style="top:750px;font-size:150px">THERANOS</div>'''
    h = letters(h, "THERANOS")
    j = (j1 + move("#c1-i", (.5, .45, 1.45), (.5, .6, 1.15), a, b, "sine.inOut") +
         fade("#c-tg", a + .1) + blur_in("#c-n", a + .2) + blur_in("#c-s", c.wt("Stanford", a) - .2) +
         fade("#c-y", tdz - .3, 1, .2) + count("c-yn", tdz - .25, 0, 19, .6) +
         f'tl.fromTo("#c-t .l",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.05,ease:"expo.out"}},{tt-.1:.3f});' +
         weave("#c-w", a, b))
    return h, j

# 4 — a promessa: uma gota de sangue no dedo
def s4(c):
    a, b = c.a, c.b; tt = c.wt("todos", a); tg = c.wt("gotas", tt)
    h1, j1 = fx("d", a)
    h = frame("d", shot("d1", "finger"), a, b) + h1 + '''
<div id="d-tg" class="tag" style="top:330px">A PROMESSA</div>
<div id="d-t" class="ttl" style="top:390px;font-size:130px">TODOS OS EXAMES</div>
<div id="d-g" class="ttl" style="top:520px;font-size:110px;color:#FBBF24">COM POUCAS GOTAS</div>
<div id="d-n" class="note" style="top:650px">uma picada no dedo, em vez de tubos de sangue</div>'''
    j = (j1 + whip("#d1", a) + move("#d1-i", (.4, .4, 1.2), (.45, .38, 1.55), a, b, "power2.inOut") +
         fade("#d-tg", a + .05) + blur_in("#d-t", tt - .2) + pop("#d-g", tg - .3) + blur_in("#d-n", tt + .6) +
         weave("#d-w", a, b))
    return h, j

# 5 — a máquina: EDISON letra a letra
def s5(c):
    a, b = c.a, c.b; te = c.wt("Edison", a)
    h1, j1 = fx("e", a)
    h = frame("e", shot("e1", "edison"), a, b) + h1 + '''
<div id="e-tg" class="tag" style="top:330px">A MÁQUINA TEM NOME</div>
<div id="e-t" class="ttl" style="top:380px;font-size:200px;color:#FBBF24">EDISON</div>'''
    h = letters(h, "EDISON")
    j = (j1 + whip("#e1", a, -700) + move("#e1-i", (.55, .55, 1.5), (.55, .6, 1.25), a, b, "power2.out") +
         fade("#e-tg", a + .05) +
         f'tl.fromTo("#e-t .l",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,stagger:.06,ease:"expo.out"}},{te-.15:.3f});' +
         weave("#e-w", a, b))
    return h, j

# 6 — o dinheiro: WALMART 150 MI e MURDOCH 125 MI
def s6(c):
    a, b = c.a, c.b; tc = c.wt("cento", a); tr = c.wt("Rupert", tc); tc2 = c.wt("cento", tr)
    h1, j1 = fx("f", a)
    h = frame("f", shot("f1", "boardroom"), a, b) + h1 + '''
<div id="f-tg" class="tag" style="top:330px">QUEM INVESTIU</div>
<div id="f-w1" style="position:absolute;left:120px;top:390px;width:768px;text-align:center">
<div class="tag" style="position:static;width:auto">FAMÍLIA DO WALMART</div>
<div style="font-family:Bebas;font-size:150px;line-height:1;color:#FBBF24;text-shadow:0 6px 30px rgba(0,0,0,.9)">US$ <span id="f-n1">0</span> MI</div></div>
<div id="f-w2" style="position:absolute;left:120px;top:640px;width:768px;text-align:center">
<div class="tag" style="position:static;width:auto">RUPERT MURDOCH</div>
<div style="font-family:Bebas;font-size:150px;line-height:1;color:#F9FAFB;text-shadow:0 6px 30px rgba(0,0,0,.9)">US$ <span id="f-n2">0</span> MI</div></div>
<div id="f-n" class="note" style="top:880px">valores segundo Fortune e CNBC (2018)</div>'''
    j = (j1 + whip("#f1", a) + move("#f1-i", (.5, .55, 1.35), (.5, .6, 1.1), a, b, "sine.inOut") +
         fade("#f-tg", a + .05) +
         f'tl.fromTo("#f-w1",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{a+.2:.3f});' + count("f-n1", tc - .2, 0, 150, .8) +
         f'tl.fromTo("#f-w2",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{tr-.2:.3f});' + count("f-n2", tc2 - .2, 0, 125, .8) +
         fade("#f-n", a + 1.0, .9) + weave("#f-w", a, b))
    return h, j

# 7 — 2014: valor de US$ 9 bilhões
def s7(c):
    a, b = c.a, c.b; tn = c.wt("nove", a)
    h1, j1 = fx("g", a)
    h = frame("g", shot("g1", "boardroom"), a, b) + h1 + '''
<div id="g-y" class="ttl" style="top:340px;font-size:150px">2014</div>
<div id="g-t" class="ttl" style="top:500px;font-size:100px">A THERANOS VALE</div>
<div id="g-v" class="ttl" style="top:600px;font-size:180px;color:#FBBF24">US$ <span id="g-n">0</span> BI</div>
<div id="g-nt" class="note" style="top:800px">valor implícito na rodada de investidores de 2014</div>'''
    j = (j1 + move("#g1-i", (.75, .3, 1.6), (.6, .35, 1.3), a, b, "power2.inOut") +
         f'tl.to("#g1-i",{{filter:"brightness(.7)",duration:1}},{a:.3f});' +
         blur_in("#g-y", a + .05) + blur_in("#g-t", a + .5) + fade("#g-v", tn - .35, 1, .2) + count("g-n", tn - .3, 0, 9, .8) +
         blur_in("#g-nt", tn + .3) + weave("#g-w", a, b))
    return h, j

# 8 — a sala escondida: máquinas comuns; NÃO ENTREGA (laranja: a virada começa)
def s8(c):
    a, b = c.a, c.b; tn = c.wt("entrega", a); tp = c.wt("pouquíssimos", tn)
    h1, j1 = fx("h", a)
    h = frame("h", shot("h1", "machines"), a, b) + h1 + '''
<div id="h-t" class="ttl" style="top:340px;font-size:110px">SÓ QUE A EDISON</div>
<div style="position:absolute;left:250px;top:470px;rotate:-5deg"><div id="h-st" class="stamp" style="border-color:#FF6B35;color:#FF6B35">NÃO ENTREGA</div></div>
<div id="h-n1" class="ttl" style="top:700px;font-size:84px;color:#FBBF24">POUQUÍSSIMOS EXAMES</div>
<div id="h-n2" class="note" style="top:800px">eram feitos na máquina própria, segundo o Wall Street Journal (out. 2015)</div>'''
    j = (j1 + whip("#h1", a, -700) + move("#h1-i", (.3, .5, 1.1), (.6, .45, 1.35), a, b, "sine.inOut") +
         blur_in("#h-t", a + .05) + stamp_in("#h-st", tn - .1) + pop("#h-n1", tp - .15) + blur_in("#h-n2", tp + .4) +
         weave("#h-w", a, b))
    return h, j

# 9 — RE-GANCHO: o rapaz no escuro, a ficha tarjada volta
def s9(c):
    a, b = c.a, c.b; tq = c.wt("Quem", a)
    h1, j1 = fx("i", a, leak=False)
    h = frame("i", shot("i1", "whistle"), a, b) + h1 + '''
<div id="i-t2" class="ttl" style="top:350px;font-size:96px;color:#FBBF24">E AQUI A HISTÓRIA VIRA</div>
<div id="i-t" class="ttl" style="top:470px;font-size:90px">QUEM LEVOU AS QUEIXAS?</div>
<div style="position:absolute;left:160px;top:680px;width:760px;rotate:-2deg"><div id="i-card" class="paper">''' + CARD.format(lbl="QUEM LEVOU AS QUEIXAS:", hh=100, inner="", rid="i-red") + '''</div></div>'''
    j = (j1 + move("#i1-i", (.3, .45, 1.6), (.3, .5, 1.75), a, b, "none") +
         f'tl.fromTo("#i1-i",{{filter:"brightness(.3)"}},{{filter:"brightness(.6)",duration:{b-a:.3f},ease:"sine.in"}},{a:.3f});' +
         pop("#i-t2", a + .05, 1.2) + blur_in("#i-t", tq - .2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{tq+.3:.3f});' +
         weave("#i-w", a, b, 1.5))
    return h, j

# 10 — CLÍMAX: a tarja sai: TYLER SHULTZ; NETO DE GEORGE SHULTZ, CONSELHEIRO DA THERANOS
def s10(c):
    a, b = c.a, c.b; tg = c.wt("George", a); tc = c.wt("conselheiro", tg)
    h1, j1 = fx("j", a)
    inner = '<div style="font-family:Bebas;font-size:110px;line-height:.95;color:#1B1F27;white-space:nowrap">TYLER SHULTZ</div>'
    h = frame("j", shot("j1", "whistle"), a, b) + h1 + '''
<div style="position:absolute;left:160px;top:340px;width:760px;rotate:-2deg"><div id="j-card" class="paper">''' + CARD.format(lbl="QUEM LEVOU AS QUEIXAS:", hh=105, inner=inner, rid="j-red") + '''
<div style="font-family:MontSB;font-size:28px;color:#374151;margin-top:6px">ex-funcionário da Theranos</div></div></div>
<div id="j-k" class="ttl" style="top:700px;font-size:96px">NETO DE GEORGE SHULTZ</div>
<div id="j-q" class="ttl" style="top:800px;font-size:96px;color:#FBBF24">CONSELHEIRO DA THERANOS</div>
<div id="j-n" class="note" style="top:920px">ex-secretário de Estado dos EUA · CBS, Inc., WSJ</div>'''
    j = (j1 + whip("#j1", a) + move("#j1-i", (.5, .4, 1.35), (.4, .45, 1.15), a, b, "power2.inOut") +
         f'tl.to("#j1-i",{{filter:"brightness(.7)",duration:.5}},{a:.3f});' +
         f'tl.fromTo("#j-card",{{opacity:.6}},{{opacity:1,duration:.3}},{a:.3f});' +
         f'tl.to("#j-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{a+.05:.3f});' +
         blur_in("#j-k", tg - .5) + pop("#j-q", tc - .15, 1.2) + fade("#j-n", tc + .5, .9) +
         weave("#j-w", a, b))
    return h, j

# 11 — 2016: a rotativa; a Forbes zera a fortuna (contador 4,5 → 0)
def s11(c):
    a, b = c.a, c.b; tf = c.wt("Forbes", a); tz = c.wt("zero", tf)
    h1, j1 = fx("k", a)
    h = frame("k", shot("k1", "press"), a, b) + h1 + '''
<div id="k-y" class="ttl" style="top:340px;font-size:150px">2016</div>
<div id="k-t" class="ttl" style="top:500px;font-size:86px">FORBES REVISA A FORTUNA</div>
<div id="k-v" class="ttl" style="top:610px;font-size:180px;color:#FBBF24">US$ <span id="k-n">4,5</span> BI</div>'''
    j = (j1 + whip("#k1", a, -700) + move("#k1-i", (.5, .3, 1.3), (.5, .6, 1.3), a, b, "none") +
         blur_in("#k-y", a + .05) + blur_in("#k-t", tf - .2) + fade("#k-v", tf + .1, 1, .2) +
         f'(function(){{var o={{v:4.5}};tl.to(o,{{v:0,duration:1.0,ease:"power2.in",onUpdate:function(){{document.getElementById("k-n").textContent=o.v<0.05?"0":o.v.toFixed(1).replace(".",",");}}}},{tz-1.0:.3f});}})();' +
         weave("#k-w", a, b))
    return h, j

# 12 — o tribunal: +US$ 600 MI perdidos; CONDENADA, +11 ANOS
def s12(c):
    a, b = c.a, c.b; ts = c.wt("seiscentos", a); tc = c.wt("condenada", ts); to = c.wt("onze", tc)
    h1, j1 = fx("l", a)
    h = frame("l", shot("l1", "court"), a, b) + h1 + '''
<div id="l-tg" class="tag" style="top:330px">INVESTIDORES PERDEM</div>
<div id="l-v" class="ttl" style="top:380px;font-size:130px;color:#FBBF24">+ US$ 600 MI</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:230px;top:600px;rotate:-6deg"><div id="l-st" class="stamp" data-layout-allow-occlusion>CONDENADA</div></div>
<div id="l-o" class="ttl" style="top:800px;font-size:110px">+ DE 11 ANOS DE PRISÃO</div>
<div id="l-n" class="note" style="top:920px">fraude contra investidores · sentença em 18/11/2022</div>'''
    j = (j1 + whip("#l1", a) + move("#l1-i", (.45, .75, 1.35), (.45, .7, 1.1), a, b, "power2.inOut") +
         fade("#l-tg", a + .05) + pop("#l-v", ts - .15) +
         f'tl.to("#l-v",{{opacity:0,duration:.25}},{tc-.4:.3f});tl.to("#l-tg",{{opacity:0,duration:.25}},{tc-.4:.3f});' +
         stamp_in("#l-st", tc - .05) + blur_in("#l-o", to - .2) + fade("#l-n", to + .5, .9) +
         weave("#l-w", a, b))
    return h, j

# 13 — moral: o laboratório abandonado
def s13(c):
    a, b = c.a, c.b; tb = c.wt("bilhões", a); tc = c.wt("conferir", tb)
    h1, j1 = fx("m", a, leak=False)
    h = frame("m", shot("m1", "empty"), a, b) + h1 + '''
<div id="m-t1" class="ttl" style="top:380px;font-size:100px">UMA PROMESSA PODE</div>
<div id="m-t2" class="ttl" style="top:475px;font-size:120px">VALER BILHÕES</div>
<div id="m-t3" class="ttl" style="top:640px;font-size:100px">ATÉ ALGUÉM</div>
<div id="m-t4" class="ttl" style="top:735px;font-size:150px;color:#FBBF24">CONFERIR</div>'''
    j = (j1 + move("#m1-i", (.5, .5, 1.3), (.5, .55, 1.05), a, b, "power2.out") +
         f'tl.to("#m1-i",{{filter:"brightness(.55)",duration:1}},{a:.3f});' +
         blur_in("#m-t1", a + .05) + blur_in("#m-t2", tb - .3) + blur_in("#m-t3", c.wt("Até", tb) - .1) + pop("#m-t4", tc - .15) +
         weave("#m-w", a, b))
    return h, j

# 14 — pergunta final; volta ao frasco
def s14(c):
    a, b = c.a, c.b; tt = c.wt("Theranos", a)
    h1, j1 = fx("n", a, leak=False)
    h = frame("n", shot("n1", "vial"), a, b) + h1 + '''
<div id="n-t1" class="ttl" style="top:400px;font-size:110px">E VOCÊ, TERIA</div>
<div id="n-t2" class="ttl" style="top:505px;font-size:150px;color:#FBBF24">INVESTIDO</div>
<div id="n-t3" class="ttl" style="top:650px;font-size:110px">NA THERANOS?</div>
<div id="n-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + move("#n1-i", (.5, .45, 1.5), (.5, .5, 1.0), a, b, "power2.out") +
         f'tl.to("#n1-i",{{filter:"brightness(.6)",duration:1.5}},{a:.3f});' +
         blur_in("#n-t1", a + .05) + pop("#n-t2", c.wt("investido", a) - .1) + blur_in("#n-t3", tt - .1) +
         f'tl.to("#n-b",{{opacity:.8,duration:.6}},{b-2.0:.3f});' + weave("#n-w", a, b))
    return h, j

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
