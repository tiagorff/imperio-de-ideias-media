# EP15 — LEGO: o fogo, o excesso e a palavra "não" (MODO FILME)
# Imagens geradas por IA (ElevenLabs krea-3, 9:16) + câmera virtual. Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "1932 — 2024"), (3, 5, "01  O FOGO", "1932 — 1960"),
            (6, 7, "02  O EXCESSO", "ANOS 90 — 2003"), (8, 10, "03  A PALAVRA", "2004"),
            (11, 13, "04  O TIJOLO", "2005 — 2024")]

CHUNKS = {
 1: [("A *LEGO* sobreviveu ao fogo.", 5), ("Mas quase *quebrou*", 3), ("por excesso de ideias.", 4)],
 2: [("E a salvação coube", 4), ("numa palavra", 2), ("de *três letras*.", 3)],
 3: [("Em *1932*,", 4), ("o carpinteiro dinamarquês", 3), ("*Ole Kirk Christiansen*", 3), ("faz brinquedos de madeira.", 4)],
 4: [("Em *1942*,", 4), ("o fogo destrói a fábrica.", 5), ("Ele *reconstrói*.", 2)],
 5: [("Em *1960*,", 2), ("outro fogo queima o estoque.", 5), ("A LEGO aposta", 3), ("no *tijolinho de plástico*.", 4)],
 6: [("O tijolo vira *mania*.", 4), ("Até que a LEGO", 4), ("quer ser *tudo*:", 3), ("parques, games, roupas.", 3)],
 7: [("Em *2003*,", 5), ("fica quase sem caixa.", 4), ("À beira da *falência*.", 4)],
 8: [("E aqui a história *vira*.", 5)],
 9: [("Em *2004*,", 5), ("assume *Jørgen Knudstorp*.", 3)],
 10: [("E a palavra", 3), ("que salva a LEGO", 4), ("é: *não*.", 2)],
 11: [("*Não* aos parques: vendidos.", 4), ("*Não* a peças demais.", 4), ("De volta ao *tijolo*.", 4)],
 12: [("Em *2024*,", 7), ("vira a maior fabricante", 4), ("de *brinquedos do mundo*.", 4)],
 13: [("Às vezes,", 2), ("crescer é *cortar*.", 3), ("Que marca precisa", 3), ("ouvir um *não*?", 3)],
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

# 1 — GANCHO (capa): tijolos entre brasas; LEGO + SOBREVIVEU AO FOGO + MAS QUASE QUEBROU desde o quadro 0
def s1(c):
    a, b = c.a, c.b; te = c.wt("excesso", 2.5)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = frame("a", shot("a1", "fogo"), a, b) + h1 + '''
<div class="tag" style="top:318px;opacity:.85">CASO LEGO · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:360px;font-size:240px;letter-spacing:.06em">LEGO</div>
<div id="a-t2" class="ttl" style="top:600px;font-size:84px">SOBREVIVEU AO FOGO</div>
<div id="a-t3" class="ttl" style="top:690px;font-size:112px;color:#FBBF24">MAS QUASE QUEBROU</div>
<div data-layout-allow-overlap style="position:absolute;left:170px;top:870px;rotate:-5deg"><div id="a-st" class="stamp" style="font-size:70px">POR EXCESSO DE IDEIAS</div></div>'''
    j = (j1 + move("#a1-i", (.45, .55, 1.3), (.45, .6, 1.12), a, b, "power1.out") +
         f'tl.fromTo("#a1-i",{{filter:"brightness(.75)"}},{{filter:"brightness(1)",duration:1.2,ease:"sine.out"}},{a:.3f});' +
         f'tl.set("#a-st",{{opacity:0}},0);' + stamp_in("#a-st", te - .1) +
         weave("#a-w", a, b))
    return h, j

# 2 — LOOP ABERTO: o envelope lacrado; ficha "A PALAVRA QUE SALVOU A LEGO" tarjada
def s2(c):
    a, b = c.a, c.b; tp = c.wt("palavra", a)
    h1, j1 = fx("b", a)
    h = frame("b", shot("b1", "envelope"), a, b) + h1 + '''
<div id="b-t" class="ttl" style="top:350px;font-size:100px">A SALVAÇÃO COUBE</div>
<div id="b-t2" class="ttl" style="top:450px;font-size:120px;color:#FBBF24">NUMA PALAVRA</div>
<div style="position:absolute;left:160px;top:680px;width:760px;rotate:-2deg"><div id="b-card" class="paper">''' + CARD.format(lbl="A PALAVRA QUE SALVOU A LEGO:", hh=120, inner="", rid="b-red") + '''
<div style="font-family:MontSB;font-size:28px;color:#374151;margin-top:6px">3 letras</div></div></div>'''
    j = (j1 + whip("#b1", a, -700) + move("#b1-i", (.5, .55, 1.1), (.45, .6, 1.5), a, b, "power2.inOut") +
         blur_in("#b-t", a + .1) + pop("#b-t2", tp - .15) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tp+.3:.3f});' +
         weave("#b-w", a, b))
    return h, j

# 3 — 1932: a oficina de carpinteiro em Billund (patinhos de madeira)
def s3(c):
    a, b = c.a, c.b; to = c.wt("Ole", a); tb = c.wt("brinquedos", to)
    h1, j1 = fx("c", a)
    h = frame("c", shot("c1", "oficina"), a, b) + h1 + '''
<div id="c-tg" class="tag" style="top:330px">BILLUND, DINAMARCA</div>
<div id="c-y" class="ttl" style="top:380px;font-size:180px;color:#FBBF24"><span id="c-yn">1900</span></div>
<div id="c-n" class="ttl" style="top:580px;font-size:84px">OLE KIRK CHRISTIANSEN</div>
<div id="c-s" class="note" style="top:680px">carpinteiro · começa a fazer brinquedos de madeira</div>'''
    h = letters(h, "OLE KIRK CHRISTIANSEN")
    yr = (f'(function(){{var o={{v:1900}};tl.to(o,{{v:1932,duration:.9,ease:"power2.out",onUpdate:function(){{'
          f'document.getElementById("c-yn").textContent=String(Math.round(o.v));}}}},{a+.05:.3f});}})();')
    j = (j1 + move("#c1-i", (.62, .22, 1.7), (.6, .3, 1.45), a, b, "sine.inOut") +
         fade("#c-tg", a + .1) + yr +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{to-.15:.3f});' +
         blur_in("#c-s", to + .3) + weave("#c-w", a, b))
    return h, j

# 4 — 1942: a fábrica em chamas
def s4(c):
    a, b = c.a, c.b; tf = c.wt("fogo", a); tr = c.wt("reconstrói", tf)
    h1, j1 = fx("d", a)
    h = frame("d", shot("d1", "incendio"), a, b) + h1 + '''
<div id="d-y" class="ttl" style="top:340px;font-size:170px;color:#FBBF24">1942</div>
<div id="d-t" class="ttl" style="top:520px;font-size:90px">O FOGO DESTRÓI A FÁBRICA</div>
<div data-layout-allow-overlap style="position:absolute;left:250px;top:690px;rotate:-4deg"><div id="d-st" class="stamp" style="font-size:90px">ELE RECONSTRÓI</div></div>
<div id="d-n" class="note" style="top:900px">incêndio na noite de 20 de março de 1942 · fonte: LEGO</div>'''
    j = (j1 + whip("#d1", a) + move("#d1-i", (.5, .45, 1.45), (.5, .5, 1.15), a, b, "power2.out") +
         blur_in("#d-y", a + .05) + blur_in("#d-t", tf - .3) + stamp_in("#d-st", tr - .1) + fade("#d-n", a + .5, .9) +
         weave("#d-w", a, b, 3.2))
    return h, j

# 5 — 1960: outro fogo queima o estoque de madeira; corte para o tijolinho de plástico
def s5(c):
    a, b = c.a, c.b; ta = c.wt("aposta", a); tt = c.wt("tijolinho", ta)
    h1, j1 = fx("e", a)
    h = frame("e", shot("e1", "incendio") + shot("e2", "plastico", False), a, b) + h1 + '''
<div id="e-y" class="ttl" style="top:340px;font-size:150px">1960</div>
<div id="e-t" class="ttl" style="top:490px;font-size:80px">OUTRO FOGO QUEIMA O ESTOQUE</div>
<div id="e-n" class="note" style="top:590px">o estoque de brinquedos de madeira</div>
<div id="e-p1" class="ttl" style="top:380px;font-size:96px">A LEGO APOSTA NO</div>
<div id="e-p2" class="ttl" style="top:480px;font-size:150px;color:#FBBF24">TIJOLINHO</div>
<div id="e-p3" class="ttl" style="top:630px;font-size:96px">DE PLÁSTICO</div>'''
    j = (j1 + move("#e1-i", (.5, .7, 1.6), (.5, .6, 1.4), a, ta, "sine.inOut") +
         f'tl.set("#e1-i",{{filter:"brightness(.55) saturate(.6)"}},{a:.3f});' +
         blur_in("#e-y", a + .05) + blur_in("#e-t", a + .4) + fade("#e-n", a + .9, .9) +
         out("#e-y", ta - .3) + out("#e-t", ta - .3) + out("#e-n", ta - .3) +
         cut_in("#e2", ta - .1) +
         move("#e2-i", (.35, .5, 1.35), (.4, .52, 1.15), ta - .1, b, "power2.out") +
         f'tl.set(["#e-p1","#e-p2","#e-p3"],{{opacity:0}},0);' + blur_in("#e-p1", ta - .05) + pop("#e-p2", tt - .15) + blur_in("#e-p3", tt + .2) +
         weave("#e-w", a, b))
    return h, j

# 6 — o tijolo vira mania; a LEGO quer ser tudo: parques, games, roupas
def s6(c):
    a, b = c.a, c.b; tq = c.wt("quer", a); tp = c.wt("parques", tq); tg = c.wt("games", tp); tr = c.wt("roupas", tg)
    h1, j1 = fx("f", a)
    chip = '<div id="{i}" style="font-family:Bebas;font-size:90px;line-height:1;color:#F9FAFB;text-shadow:0 6px 30px rgba(0,0,0,.9)">{t}</div>'
    h = frame("f", shot("f1", "parque"), a, b) + h1 + '''
<div id="f-t" class="ttl" style="top:340px;font-size:110px">O TIJOLO VIRA MANIA</div>
<div id="f-q" class="ttl" style="top:470px;font-size:90px">ATÉ QUE A LEGO QUER SER</div>
<div id="f-u" class="ttl" style="top:570px;font-size:150px;color:#FBBF24">TUDO</div>
<div style="position:absolute;left:120px;top:740px;width:768px;display:flex;justify-content:center;gap:36px">''' + chip.format(i="f-c1", t="PARQUES") + chip.format(i="f-c2", t="GAMES") + chip.format(i="f-c3", t="ROUPAS") + '''</div>'''
    j = (j1 + whip("#f1", a, -700) + move("#f1-i", (.6, .3, 1.4), (.45, .45, 1.15), a, b, "sine.inOut") +
         blur_in("#f-t", a + .05) + blur_in("#f-q", tq - .4) + pop("#f-u", c.wt("tudo", tq) - .1) +
         f'tl.set(["#f-c1","#f-c2","#f-c3"],{{opacity:0}},0);' +
         pop("#f-c1", tp - .1, 1.4) + pop("#f-c2", tg - .1, 1.4) + pop("#f-c3", tr - .1, 1.4) +
         weave("#f-w", a, b))
    return h, j

# 7 — 2003: a sala vazia; QUASE SEM CAIXA; carimbo À BEIRA DA FALÊNCIA
def s7(c):
    a, b = c.a, c.b; tc = c.wt("caixa", a); tf = c.wt("falência", tc)
    h1, j1 = fx("g", a)
    h = frame("g", shot("g1", "crise"), a, b) + h1 + '''
<div id="g-y" class="ttl" style="top:340px;font-size:170px;color:#FBBF24">2003</div>
<div id="g-t" class="ttl" style="top:530px;font-size:110px">QUASE SEM CAIXA</div>
<div data-layout-allow-overlap style="position:absolute;left:170px;top:690px;rotate:-5deg"><div id="g-st" class="stamp" style="font-size:80px">À BEIRA DA FALÊNCIA</div></div>
<div id="g-n" class="note" style="top:900px">segundo Wharton (2012) e Roland Berger (2019)</div>'''
    j = (j1 + whip("#g1", a) + move("#g1-i", (.3, .45, 1.2), (.4, .55, 1.45), a, b, "sine.inOut") +
         f'tl.to("#g1-i",{{filter:"brightness(.6) saturate(.6)",duration:1.2}},{a:.3f});' +
         blur_in("#g-y", a + .05) + blur_in("#g-t", tc - .4) + stamp_in("#g-st", tf - .1) + fade("#g-n", tc - .2, .9) +
         weave("#g-w", a, b))
    return h, j

# 8 — RE-GANCHO: escurece; o envelope e a ficha tarjada voltam
def s8(c):
    a, b = c.a, c.b
    h1, j1 = fx("h", a, leak=False)
    h = frame("h", shot("h1", "envelope"), a, b) + h1 + '''
<div id="h-t" class="ttl" style="top:360px;font-size:100px;color:#FBBF24">E AQUI A HISTÓRIA VIRA</div>
<div style="position:absolute;left:160px;top:620px;width:760px;rotate:-2deg"><div id="h-card" class="paper">''' + CARD.format(lbl="A PALAVRA QUE SALVOU A LEGO:", hh=120, inner="", rid="h-red") + '''</div></div>'''
    j = (j1 + move("#h1-i", (.45, .6, 1.6), (.45, .6, 1.75), a, b, "none") +
         f'tl.fromTo("#h1-i",{{filter:"brightness(.25)"}},{{filter:"brightness(.55)",duration:{b-a:.3f},ease:"sine.in"}},{a:.3f});' +
         pop("#h-t", a + .02, 1.2) +
         f'tl.fromTo("#h-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.4:.3f});' +
         weave("#h-w", a, b, 1.5))
    return h, j

# 9 — 2004: o novo presidente à janela, de costas
def s9(c):
    a, b = c.a, c.b; tj = c.wt("Jørgen", a)
    h1, j1 = fx("i", a)
    h = frame("i", shot("i1", "ceo"), a, b) + h1 + '''
<div id="i-y" class="ttl" style="top:340px;font-size:150px">2004</div>
<div id="i-tg" class="tag" style="top:500px">ASSUME A PRESIDÊNCIA</div>
<div id="i-n" class="ttl" style="top:550px;font-size:96px;color:#FBBF24">JØRGEN VIG KNUDSTORP</div>
<div id="i-s" class="note" style="top:660px">35 anos · o primeiro de fora da família</div>'''
    h = letters(h, "JØRGEN VIG KNUDSTORP")
    j = (j1 + whip("#i1", a, -700) + move("#i1-i", (.5, .35, 1.5), (.5, .5, 1.2), a, b, "power2.inOut") +
         blur_in("#i-y", a + .05) + fade("#i-tg", c.wt("assume", a) - .2) +
         f'tl.fromTo("#i-n .l",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{tj-.15:.3f});' +
         blur_in("#i-s", tj - .1) + weave("#i-w", a, b))
    return h, j

# 10 — CLÍMAX: a tarja sai: NÃO (laranja: a virada)
def s10(c):
    a, b = c.a, c.b; tn = c.wt("não", a + 1.2)
    h1, j1 = fx("j", a)
    inner = '<div style="font-family:Bebas;font-size:130px;line-height:.92;color:#C2410C;white-space:nowrap">NÃO</div>'
    h = frame("j", shot("j1", "nao"), a, b) + h1 + '''
<div id="j-t" class="ttl" style="top:350px;font-size:76px">A PALAVRA QUE SALVA A LEGO</div>
<div style="position:absolute;left:160px;top:520px;width:760px;rotate:-2deg"><div id="j-card" class="paper">''' + CARD.format(lbl="A PALAVRA QUE SALVOU A LEGO:", hh=120, inner=inner, rid="j-red").replace('left:0;top:0;width:680px;height:120px','left:0;top:-22px;width:680px;height:142px') + '''</div></div>'''
    j = (j1 + whip("#j1", a) + move("#j1-i", (.45, .5, 1.35), (.42, .45, 1.15), a, b, "power2.inOut") +
         f'tl.to("#j1-i",{{filter:"brightness(.75)",duration:.5}},{a:.3f});' +
         blur_in("#j-t", a + .05) +
         f'tl.to("#j-red",{{scaleX:0,duration:.4,ease:"power3.inOut"}},{tn-.25:.3f});' +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tn-.05:.3f});' +
         f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tn+.15:.3f});' +
         weave("#j-w", a, b))
    return h, j

# 11 — os "nãos": parques vendidos, peças demais; de volta ao tijolo (mãos de criança)
def s11(c):
    a, b = c.a, c.b; tp = c.wt("peças", a); tv = c.wt("volta", tp)
    h1, j1 = fx("k", a)
    h = frame("k", shot("k1", "nao") + shot("k2", "maos", False), a, b) + h1 + '''
<div id="k-1" class="ttl" style="top:340px;font-size:110px"><span style="color:#FF6B35">NÃO</span> AOS PARQUES</div>
<div id="k-1n" class="note" style="top:450px">controle da Legoland vendido em 2005</div>
<div id="k-2" class="ttl" style="top:530px;font-size:110px"><span style="color:#FF6B35">NÃO</span> A PEÇAS DEMAIS</div>
<div id="k-3" class="ttl" style="top:700px;font-size:130px;color:#FBBF24">DE VOLTA AO TIJOLO</div>'''
    j = (j1 + move("#k1-i", (.45, .5, 1.15), (.5, .45, 1.4), a, tv, "sine.inOut") +
         f'tl.to("#k1-i",{{filter:"brightness(.55)",duration:.6}},{a:.3f});' +
         blur_in("#k-1", a + .02) + fade("#k-1n", a + .6, .9) + blur_in("#k-2", tp - .4) +
         cut_in("#k2", tv - .25) + move("#k2-i", (.45, .45, 1.35), (.45, .5, 1.15), tv - .25, b, "power2.out") +
         f'tl.set("#k-3",{{opacity:0}},0);' + pop("#k-3", tv - .15) + weave("#k-w", a, b))
    return h, j

# 12 — 2024: o armazém sem fim; maior fabricante de brinquedos do mundo; US$ 10,8 bi
def s12(c):
    a, b = c.a, c.b; tm = c.wt("maior", a); tb = c.wt("brinquedos", tm)
    h1, j1 = fx("l", a)
    h = frame("l", shot("l1", "armazem"), a, b) + h1 + '''
<div id="l-y" class="ttl" style="top:340px;font-size:150px">2024</div>
<div id="l-t1" class="ttl" style="top:500px;font-size:96px">A MAIOR FABRICANTE</div>
<div id="l-t2" class="ttl" style="top:590px;font-size:96px">DE BRINQUEDOS DO MUNDO</div>
<div id="l-v" class="ttl" style="top:720px;font-size:150px;color:#FBBF24">US$ <span id="l-n">0</span> BI</div>
<div id="l-n2" class="note" style="top:880px">vendas de 2024 · LEGO e Bloomberg</div>'''
    cnt = (f'(function(){{var o={{v:0}};tl.to(o,{{v:10.8,duration:.9,ease:"power2.out",onUpdate:function(){{'
           f'document.getElementById("l-n").textContent=o.v.toFixed(1).replace(".",",");}}}},{tb-.2:.3f});}})();')
    j = (j1 + whip("#l1", a, -700) + move("#l1-i", (.5, .6, 1.5), (.5, .5, 1.15), a, b, "power2.out") +
         blur_in("#l-y", a + .05) + blur_in("#l-t1", tm - .3) + blur_in("#l-t2", tb - .3) +
         fade("#l-v", tb - .25, 1, .2) + cnt + fade("#l-n2", tm, .9) + weave("#l-w", a, b))
    return h, j

# 13 — moral + pergunta: o tijolo vermelho sozinho
def s13(c):
    a, b = c.a, c.b; tc = c.wt("cortar", a); tq = c.wt("Que", tc)
    h1, j1 = fx("m", a, leak=False)
    h = frame("m", shot("m1", "tijolo"), a, b) + h1 + '''
<div id="m-t1" class="ttl" style="top:380px;font-size:110px">ÀS VEZES, CRESCER</div>
<div id="m-t2" class="ttl" style="top:490px;font-size:170px;color:#FBBF24">É CORTAR</div>
<div id="m-q1" class="ttl" style="top:380px;font-size:110px">QUE MARCA PRECISA</div>
<div id="m-q2" class="ttl" style="top:490px;font-size:150px;color:#FBBF24">OUVIR UM NÃO?</div>
<div id="m-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + move("#m1-i", (.5, .55, 1.4), (.5, .6, 1.05), a, b, "power2.out") +
         f'tl.to("#m1-i",{{filter:"brightness(.8)",duration:1}},{a:.3f});' +
         blur_in("#m-t1", a + .05) + pop("#m-t2", tc - .2) +
         out("#m-t1", tq - .35) + out("#m-t2", tq - .35) +
         f'tl.set(["#m-q1","#m-q2"],{{opacity:0}},0);' + blur_in("#m-q1", tq - .1) + pop("#m-q2", c.wt("ouvir", tq) - .1) +
         f'tl.to("#m-b",{{opacity:.8,duration:.6}},{b-2.6:.3f});' + weave("#m-w", a, b))
    return h, j

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
