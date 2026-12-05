# EP13 — McDonald's: os irmãos, o vendedor e o nome (MODO FILME)
# Imagens de época geradas por IA (ElevenLabs krea-3, 9:16) + câmera virtual. Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "1940 — 1961"), (3, 4, "01  OS IRMÃOS", "1940 — 1948"),
            (5, 7, "02  O VENDEDOR", "1954"), (8, 10, "03  A COMPRA", "1961"),
            (11, 14, "04  O FUNDADOR", "HOJE")]

CHUNKS = {
 1: [("O *McDonald's* leva", 3), ("o nome de dois irmãos.", 5), ("Mas ficou com", 3), ("um vendedor de batedeiras.", 4)],
 2: [("E no fim,", 3), ("os irmãos perderam", 3), ("o direito ao *próprio nome*.", 5)],
 3: [("San Bernardino, Califórnia,", 3), ("*1940*.", 4), ("Richard e Maurice McDonald", 4), ("abrem uma lanchonete.", 3)],
 4: [("Em *1948*,", 4), ("cardápio de *9 itens*.", 4), ("Hambúrguer a *15 centavos*.", 4)],
 5: [("Em 1954,", 4), ("um vendedor de batedeiras,", 4), ("*Ray Kroc*,", 2), ("recebe um pedido:", 3), ("*8 máquinas*.", 2)],
 6: [("Vai conferir.", 2), ("E vira *agente de franquias*", 5), ("dos irmãos.", 2)],
 7: [("Kroc leva", 2), ("*1,9%*", 5), ("das vendas.", 2), ("Os irmãos, *meio*.", 3)],
 8: [("Em 1961,", 4), ("ele compra *tudo*:", 3), ("*US$ 2,7 milhões*.", 6)],
 9: [("Mas os irmãos guardam", 4), ("a lanchonete original.", 3), ("E aqui a história *vira*.", 5)],
 10: [("Sem o nome,", 3), ("ela vira *The Big M*.", 5), ("E Kroc abre um McDonald's", 5), ("a *um quarteirão*.", 3)],
 11: [("Anos depois,", 2), ("a dos irmãos *fecha*.", 4)],
 12: [("Hoje, a empresa chama", 4), ("Kroc de *fundador*.", 3)],
 13: [("Os irmãos criaram o sistema.", 5), ("Kroc criou o *império*.", 4)],
 14: [("Pra você,", 2), ("quem *fundou* o McDonald's?", 4)],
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

# 1 — GANCHO (capa): a lanchonete ao anoitecer; McDONALD'S grande desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tv = c.wt("vendedor", 2.5)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = frame("a", shot("a1", "stand"), a, b) + h1 + '''
<div class="tag" style="top:318px;opacity:.85">SAN BERNARDINO · 1948 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:376px;font-size:172px;letter-spacing:.03em">McDONALD'S</div>
<div id="a-t2" class="ttl" style="top:580px;font-size:96px">O NOME É DE 2 IRMÃOS</div>
<div id="a-q" class="tag" style="top:700px;font-size:30px">QUEM FICOU COM ELE</div>
<div id="a-t3" class="ttl" style="top:745px;font-size:82px;color:#FBBF24">UM VENDEDOR DE BATEDEIRAS</div>'''
    j = (j1 + move("#a1-i", (.45, .55, 1.15), (.45, .58, 1.04), a, b, "power1.out") +
         f'tl.fromTo("#a1-i",{{filter:"brightness(.75)"}},{{filter:"brightness(1)",duration:1.2,ease:"sine.out"}},{a:.3f});' +
         f'tl.fromTo("#a-t3",{{scale:1.06}},{{scale:1,duration:.35,ease:"expo.out"}},{tv-.1:.3f});' +
         weave("#a-w", a, b))
    return h, j

# 2 — LOOP ABERTO: a lanchonete escurece; ficha "O QUE ACONTECEU COM O NOME" tarjada
def s2(c):
    a, b = c.a, c.b; tn = c.wt("perderam", a)
    h1, j1 = fx("b", a)
    h = frame("b", shot("b1", "stand"), a, b) + h1 + '''
<div id="b-t" class="ttl" style="top:350px;font-size:110px">PERDERAM O PRÓPRIO</div>
<div id="b-t2" class="ttl" style="top:450px;font-size:150px;color:#FBBF24">NOME</div>
<div style="position:absolute;left:160px;top:700px;width:760px;rotate:-2deg"><div id="b-card" class="paper">
<div class="ptag">O NOVO NOME DA LANCHONETE:</div>
<div style="position:relative;height:100px;margin-top:12px"><div class="redact" data-layout-ignore style="left:0;top:0;width:680px;height:100px"></div></div></div></div>'''
    j = (j1 + whip("#b1", a, -700) + move("#b1-i", (.45, .5, 1.0), (.45, .5, 1.4), a, b, "power2.inOut") +
         f'tl.to("#b1-i",{{filter:"brightness(.5)",duration:{b-a:.3f}}},{a:.3f});' +
         blur_in("#b-t", tn - .3) + pop("#b-t2", c.wt("nome", tn) - .15) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.6:.3f});' +
         weave("#b-w", a, b))
    return h, j

# 3 — 1940: San Bernardino; os nomes dos irmãos letra a letra
def s3(c):
    a, b = c.a, c.b; tq = c.wt("quarenta", a); tr = c.wt("Richard", tq)
    h1, j1 = fx("c", a)
    h = frame("c", shot("c1", "stand"), a, b) + h1 + '''
<div id="c-tg" class="tag" style="top:330px">SAN BERNARDINO, CALIFÓRNIA</div>
<div id="c-y" class="ttl" style="top:380px;font-size:200px;color:#FBBF24">1940</div>
<div id="c-n1" class="ttl" style="top:610px;font-size:100px">RICHARD E MAURICE</div>
<div id="c-n2" class="ttl" style="top:705px;font-size:120px">McDONALD</div>
<div id="c-n" class="note" style="top:850px">Os irmãos abrem uma lanchonete de churrasco com garçonetes nos carros</div>'''
    h = letters(h, "McDONALD")
    j = (j1 + move("#c1-i", (.6, .5, 1.5), (.4, .5, 1.25), a, b, "sine.inOut") +
         fade("#c-tg", a + .2) +
         f'(function(){{var o={{v:1900}};tl.to(o,{{v:1940,duration:.9,ease:"power2.out",onUpdate:function(){{document.getElementById("c-y").textContent=Math.round(o.v);}}}},{tq-1.0:.3f});}})();' +
         blur_in("#c-n1", tr - .2) +
         f'tl.fromTo("#c-n2 .l",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.05,ease:"expo.out"}},{tr+.5:.3f});' +
         blur_in("#c-n", tr + 1.2) + weave("#c-w", a, b))
    return h, j

# 4 — 1948: a cozinha vira linha de montagem; corte para os hambúrgueres
def s4(c):
    a, b = c.a, c.b; tn = c.wt("nove", a); th = c.wt("Hambúrguer", tn)
    h1, j1 = fx("d", a)
    h = frame("d", shot("d1", "cozinha") + shot("d2", "burgers", False), a, b) + h1 + '''
<div id="d-y" class="ttl" style="top:330px;font-size:150px">1948</div>
<div id="d-tg" class="tag" style="top:480px">SISTEMA "SPEEDEE": COZINHA EM LINHA</div>
<div id="d-i" class="ttl" style="top:600px;font-size:110px">9 ITENS NO CARDÁPIO</div>
<div id="d-p" class="ttl" style="top:720px;font-size:150px;color:#FBBF24">15 CENTAVOS</div>'''
    j = (j1 + whip("#d1", a) + move("#d1-i", (.5, .35, 1.0), (.5, .55, 1.25), a, th - .1, "sine.inOut") +
         cut_in("#d2", th - .1) + move("#d2-i", (.45, .45, 1.35), (.45, .5, 1.2), th - .1, b, "power2.out") +
         blur_in("#d-y", a + .1) + fade("#d-tg", a + .5) +
         pop("#d-i", tn - .1) + pop("#d-p", c.wt("quinze", th) - .1, 1.25) + weave("#d-w", a, b))
    return h, j

# 5 — 1954: as batedeiras; RAY KROC; contador 0→8
def s5(c):
    a, b = c.a, c.b; tk = c.wt("Ray", a); to = c.wt("oito", tk)
    h1, j1 = fx("e", a)
    h = frame("e", shot("e1", "batedeiras"), a, b) + h1 + '''
<div id="e-y" class="ttl" style="top:330px;font-size:150px">1954</div>
<div id="e-tg" class="tag" style="top:480px">VENDEDOR DE BATEDEIRAS DE MILK-SHAKE</div>
<div id="e-k" class="ttl" style="top:540px;font-size:140px">RAY KROC</div>
<div id="e-o" class="ttl" style="top:720px;font-size:130px;color:#FBBF24"><span id="e-n">0</span> MÁQUINAS</div>
<div id="e-nt" class="note" style="top:860px">Kroc tinha 52 anos. Os irmãos encomendaram oito Multimixers</div>'''
    h = letters(h, "RAY KROC")
    j = (j1 + whip("#e1", a, -700) + move("#e1-i", (.3, .5, 1.3), (.7, .45, 1.3), a, b, "sine.inOut") +
         blur_in("#e-y", a + .1) + fade("#e-tg", a + .6) +
         f'tl.fromTo("#e-k .l",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.05,ease:"expo.out"}},{tk-.1:.3f});' +
         fade("#e-o", to - .4, 1, .2) + count("e-n", to - .35, 0, 8, .7) + blur_in("#e-nt", to + .4) +
         weave("#e-w", a, b))
    return h, j

# 6 — o vendedor diante da fila; AGENTE DE FRANQUIAS
def s6(c):
    a, b = c.a, c.b; tf = c.wt("agente", a)
    h1, j1 = fx("f", a)
    h = frame("f", shot("f1", "vendedor"), a, b) + h1 + '''
<div id="f-t" class="ttl" style="top:360px;font-size:110px">VAI CONFERIR</div>
<div id="f-t2" class="ttl" style="top:480px;font-size:120px;color:#FBBF24">AGENTE DE FRANQUIAS</div>'''
    j = (j1 + whip("#f1", a) + move("#f1-i", (.35, .78, 1.45), (.5, .74, 1.7), a, b, "sine.inOut") +
         blur_in("#f-t", a + .1) + pop("#f-t2", tf - .1) + weave("#f-w", a, b))
    return h, j

# 7 — o contrato: KROC 1,9% × IRMÃOS 0,5%
def s7(c):
    a, b = c.a, c.b; tv = c.wt("vírgula", a); tm = c.wt("meio", tv)
    h1, j1 = fx("g", a)
    h = frame("g", shot("g1", "contrato"), a, b) + h1 + '''
<div id="g-tg" class="tag" style="top:330px">O ACORDO DAS FRANQUIAS</div>
<div id="g-k" style="position:absolute;left:120px;top:400px;width:370px;text-align:center">
<div style="font-family:Bebas;font-size:180px;line-height:1;color:#FBBF24;text-shadow:0 6px 30px rgba(0,0,0,.9)">1,9%</div>
<div style="font-family:MontSB;font-size:30px;letter-spacing:4px;color:#F9FAFB;text-shadow:0 2px 12px rgba(0,0,0,.95)">KROC</div></div>
<div id="g-i" style="position:absolute;left:518px;top:400px;width:370px;text-align:center">
<div style="font-family:Bebas;font-size:180px;line-height:1;color:#F9FAFB;text-shadow:0 6px 30px rgba(0,0,0,.9)">0,5%</div>
<div style="font-family:MontSB;font-size:30px;letter-spacing:4px;color:#F9FAFB;text-shadow:0 2px 12px rgba(0,0,0,.95)">OS IRMÃOS</div></div>
<div id="g-n" class="note" style="top:700px">sobre as vendas brutas das franquias (Entrepreneur; Wikipedia)</div>'''
    j = (j1 + move("#g1-i", (.3, .75, 1.4), (.4, .72, 1.2), a, b, "power1.inOut") +
         fade("#g-tg", a + .1) +
         f'tl.fromTo("#g-k",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{tv-.4:.3f});' +
         f'tl.fromTo("#g-i",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{tm-.5:.3f});' +
         blur_in("#g-n", tm + .1) + weave("#g-w", a, b))
    return h, j

# 8 — 1961: o cheque; contador US$ 2,7 milhões
def s8(c):
    a, b = c.a, c.b; tt = c.wt("tudo", a); td = c.wt("dois", tt)
    h1, j1 = fx("h", a)
    h = frame("h", shot("h1", "cheque"), a, b) + h1 + '''
<div id="h-y" class="ttl" style="top:330px;font-size:150px">1961</div>
<div id="h-t" class="ttl" style="top:480px;font-size:110px">KROC COMPRA TUDO</div>
<div id="h-v" class="ttl" style="top:600px;font-size:150px;color:#FBBF24">US$ <span id="h-n">0,0</span> MI</div>
<div id="h-nt" class="note" style="top:760px">Calculado para dar US$ 1 milhão a cada irmão, depois dos impostos</div>'''
    j = (j1 + whip("#h1", a, -700) + move("#h1-i", (.5, .4, 1.35), (.5, .5, 1.1), a, b, "power2.inOut") +
         blur_in("#h-y", a + .1) + blur_in("#h-t", tt - .5) + fade("#h-v", td - .3, 1, .2) +
         f'(function(){{var o={{v:0}};tl.to(o,{{v:2.7,duration:1.0,ease:"power2.out",onUpdate:function(){{document.getElementById("h-n").textContent=o.v.toFixed(1).replace(".",",");}}}},{td-.25:.3f});}})();' +
         blur_in("#h-nt", td + 1.0) + weave("#h-w", a, b))
    return h, j

# 9 — RE-GANCHO: a lanchonete original na penumbra; a ficha tarjada volta
def s9(c):
    a, b = c.a, c.b; tv = c.wt("vira", c.wt("história", a))
    h1, j1 = fx("i", a, leak=False)
    h = frame("i", shot("i1", "stand"), a, b) + h1 + '''
<div id="i-t" class="ttl" style="top:340px;font-size:100px">ELES GUARDAM A ORIGINAL</div>
<div id="i-t2" class="ttl" style="top:450px;font-size:150px;color:#FBBF24">E AQUI A HISTÓRIA VIRA</div>
<div style="position:absolute;left:160px;top:700px;width:760px;rotate:-2deg"><div id="i-card" class="paper">
<div class="ptag">O NOVO NOME DA LANCHONETE:</div>
<div style="position:relative;height:100px;margin-top:12px"><div class="redact" data-layout-ignore style="left:0;top:0;width:680px;height:100px"></div></div></div></div>'''
    j = (j1 + move("#i1-i", (.45, .55, 1.6), (.45, .55, 1.75), a, b, "none") +
         f'tl.fromTo("#i1-i",{{filter:"brightness(.35)"}},{{filter:"brightness(.7)",duration:{b-a:.3f},ease:"sine.in"}},{a:.3f});' +
         blur_in("#i-t", a + .1) + pop("#i-t2", c.wt("aqui", a) - .1, 1.2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.8:.3f});' +
         weave("#i-w", a, b, 1.5))
    h = h.replace('font-size:150px;color:#FBBF24">E AQUI', 'font-size:110px;color:#FBBF24">E AQUI')
    return h, j

# 10 — CLÍMAX: a tarja sai: THE BIG M; o McDonald's de Kroc a um quarteirão
def s10(c):
    a, b = c.a, c.b; tb = c.wt("Big", a); tq = c.wt("quarteirão", tb)
    h1, j1 = fx("j", a)
    h = frame("j", shot("j1", "rua"), a, b) + h1 + '''
<div id="j-t" class="ttl" style="top:330px;font-size:100px">SEM O DIREITO AO NOME</div>
<div style="position:absolute;left:160px;top:460px;width:760px;rotate:-2deg"><div id="j-card" class="paper">
<div class="ptag">O NOVO NOME DA LANCHONETE:</div>
<div style="position:relative;height:110px;margin-top:12px">
<div style="font-family:Bebas;font-size:120px;line-height:.95;color:#C2410C;white-space:nowrap">THE BIG M</div>
<div id="j-red" class="redact" data-layout-ignore style="left:0;top:0;width:680px;height:110px"></div></div></div></div>
<div id="j-k" class="ttl" style="top:725px;font-size:86px">KROC ABRE UM McDONALD'S</div>
<div id="j-q" class="ttl" style="top:815px;font-size:110px;color:#FBBF24">A UM QUARTEIRÃO</div>
<div id="j-n" class="note" style="top:950px;font-size:28px">History.com; Entrepreneur; Wikipedia</div>'''
    j = (j1 + whip("#j1", a) + move("#j1-i", (.35, .6, 1.4), (.6, .55, 1.25), a, b, "power2.inOut") +
         blur_in("#j-t", a + .05) +
         f'tl.fromTo("#j-card",{{opacity:.6}},{{opacity:1,duration:.3}},{a:.3f});' +
         f'tl.to("#j-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tb-.45:.3f});' +
         blur_in("#j-k", c.wt("Kroc", tb) - .2) + pop("#j-q", tq - .15, 1.25) + fade("#j-n", tq + .2, .9) +
         weave("#j-w", a, b))
    return h, j

# 11 — anos depois: a lanchonete dos irmãos fecha
def s11(c):
    a, b = c.a, c.b; tf = c.wt("fecha", a)
    h1, j1 = fx("k", a, leak=False)
    h = frame("k", shot("k1", "fechada"), a, b) + h1 + '''
<div id="k-t" class="ttl" style="top:360px;font-size:110px">A DOS IRMÃOS</div>
<div style="position:absolute;left:290px;top:520px;rotate:-6deg"><div id="k-st" class="stamp">FECHADA</div></div>'''
    j = (j1 + move("#k1-i", (.5, .5, 1.3), (.5, .55, 1.05), a, b, "power2.out") +
         f'tl.to("#k1-i",{{filter:"saturate(.5)",duration:1.5}},{a:.3f});' +
         blur_in("#k-t", a + .1) + stamp_in("#k-st", tf - .05) + weave("#k-w", a, b))
    return h, j

# 12 — hoje: a empresa chama Kroc de fundador
def s12(c):
    a, b = c.a, c.b; tf = c.wt("fundador", a)
    h1, j1 = fx("l", a)
    h = frame("l", shot("l1", "imperio"), a, b) + h1 + '''
<div id="l-tg" class="tag" style="top:330px">HISTÓRIA OFICIAL DO McDONALD'S</div>
<div id="l-t" class="ttl" style="top:380px;font-size:110px">RAY KROC</div>
<div id="l-t2" class="ttl" style="top:480px;font-size:150px;color:#FBBF24">"FUNDADOR"</div>
<div id="l-n" class="note" style="top:650px">A mesma linha do tempo registra: 1940, a lanchonete dos irmãos</div>'''
    j = (j1 + f'tl.fromTo("#l1",{{opacity:0}},{{opacity:1,duration:.4}},{a:.3f});' +
         move("#l1-i", (.5, .3, 1.5), (.5, .45, 1.2), a, b, "power2.inOut") +
         fade("#l-tg", a + .1) + blur_in("#l-t", a + .3) + pop("#l-t2", tf - .1, 1.2) + blur_in("#l-n", tf + .5) +
         weave("#l-w", a, b))
    return h, j

# 13 — moral: sistema × império
def s13(c):
    a, b = c.a, c.b; tk = c.wt("Kroc", a); ti = c.wt("império", tk)
    h1, j1 = fx("m", a, leak=False)
    h = frame("m", shot("m1", "cozinha"), a, b) + h1 + '''
<div id="m-t1" class="ttl" style="top:380px;font-size:100px">OS IRMÃOS CRIARAM</div>
<div id="m-t2" class="ttl" style="top:475px;font-size:120px">O SISTEMA</div>
<div id="m-t3" class="ttl" style="top:640px;font-size:100px">KROC CRIOU</div>
<div id="m-t4" class="ttl" style="top:735px;font-size:130px;color:#FBBF24">O IMPÉRIO</div>'''
    j = (j1 + move("#m1-i", (.5, .45, 1.3), (.5, .5, 1.05), a, b, "power2.out") +
         f'tl.to("#m1-i",{{filter:"brightness(.5)",duration:1}},{a:.3f});' +
         blur_in("#m-t1", a + .05) + blur_in("#m-t2", a + .6) + blur_in("#m-t3", tk - .2) + pop("#m-t4", ti - .15) +
         weave("#m-w", a, b))
    return h, j

# 14 — pergunta final; a câmera sobe sobre a estrada
def s14(c):
    a, b = c.a, c.b
    h1, j1 = fx("n", a, leak=False)
    h = frame("n", shot("n1", "imperio"), a, b) + h1 + '''
<div id="n-t1" class="ttl" style="top:400px;font-size:110px">PRA VOCÊ, QUEM</div>
<div id="n-t2" class="ttl" style="top:505px;font-size:150px;color:#FBBF24">FUNDOU</div>
<div id="n-t3" class="ttl" style="top:650px;font-size:110px">O McDONALD'S?</div>
<div id="n-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + move("#n1-i", (.5, .6, 1.4), (.5, .5, 1.0), a, b, "power2.out") +
         f'tl.to("#n1-i",{{filter:"brightness(.6)",duration:1.5}},{a:.3f});' +
         blur_in("#n-t1", a + .05) + pop("#n-t2", c.wt("fundou", a) - .1) + blur_in("#n-t3", c.wt("fundou", a) + .2) +
         f'tl.to("#n-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});' + weave("#n-w", a, b))
    return h, j

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
