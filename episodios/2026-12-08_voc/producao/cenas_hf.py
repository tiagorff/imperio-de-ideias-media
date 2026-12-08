# EP16 — Companhia Holandesa das Índias Orientais: a primeira ação e a bolsa que nasceu de um problema (MODO FILME)
# Imagens geradas por IA (ElevenLabs krea-3, 9:16) + câmera virtual. Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "1602 — HOJE"), (3, 6, "01  A COMPANHIA", "1602"),
            (7, 9, "02  O PROBLEMA", "1602"), (10, 12, "03  A SAÍDA", "1602 — 1611"),
            (13, 14, "04  O FIM", "1799")]

CHUNKS = {
 1: [("Petrobras, Apple, Vale:", 3), ("comprar ação", 2), ("parece coisa *moderna*.", 3)],
 2: [("Mas tudo começou", 3), ("em *1602*.", 5), ("Com um *problema*.", 3)],
 3: [("Na Holanda,", 2), ("várias companhias brigam", 3), ("pelas *especiarias*", 2), ("da Ásia.", 2)],
 4: [("O governo junta", 3), ("todas numa só:", 3), ("a *Companhia*", 2), ("das Índias Orientais.", 3)],
 5: [("E faz algo ousado:", 4), ("qualquer morador", 2), ("pode virar *sócio*.", 3)],
 6: [("Só em Amsterdã,", 3), ("*1.143* pessoas", 7), ("investem.", 1)],
 7: [("Mas há um *detalhe*.", 4)],
 8: [("O dinheiro fica *preso*", 4), ("na companhia por anos.", 4), ("Não dá para *sacar*.", 4)],
 9: [("E aqui a história *vira*.", 5)],
 10: [("Quem quer o dinheiro", 4), ("de volta", 2), ("*vende a sua parte*", 4), ("para outra pessoa.", 3)],
 11: [("Nasce o *comércio de ações*.", 5), ("Em *1611*,", 5), ("ganha até um prédio:", 4), ("a *bolsa de Amsterdã*.", 4)],
 12: [("Os primeiros dividendos?", 3), ("Pagos em *especiarias*.", 3)],
 13: [("A VOC vira uma potência", 5), ("de *guerra colonial*.", 3), ("E acaba", 2), ("em *1799*.", 7)],
 14: [("A empresa *morreu*.", 3), ("A ideia de vender", 4), ("pedaços dela, *não*.", 3), ("Você compraria", 2), ("uma ação", 2), ("que não pode *sacar*?", 4)],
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
<div style="position:relative;height:{hh}px;margin-top:12px">{inner}<div id="{rid}" class="redact" data-layout-ignore style="left:0;top:0;width:640px;height:{hh}px"></div></div>'''

LBL = "A SAÍDA PARA O PROBLEMA:"

# 1 — GANCHO (capa): o recibo de ação à luz de vela; PETROBRAS · APPLE · VALE + TUDO COMEÇOU EM 1602 desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tm = c.wt("moderna", a)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = frame("a", shot("a1", "papel"), a, b) + h1 + '''
<div class="tag" style="top:318px;opacity:.85">AMSTERDÃ, 1602 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:370px;font-size:150px;letter-spacing:.06em">PETROBRAS</div>
<div id="a-t2" class="ttl" style="top:510px;font-size:150px;letter-spacing:.06em">APPLE · VALE</div>
<div id="a-t3" class="ttl" style="top:690px;font-size:100px;color:#FBBF24">TUDO COMEÇOU EM 1602</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:200px;top:850px;rotate:-5deg"><div id="a-st" data-layout-allow-occlusion class="stamp" style="font-size:76px">COM UM PROBLEMA</div></div>'''
    j = (j1 + move("#a1-i", (.45, .55, 1.35), (.45, .6, 1.12), a, b, "power1.out") +
         f'tl.fromTo("#a1-i",{{filter:"brightness(.75)"}},{{filter:"brightness(1)",duration:1.2,ease:"sine.out"}},{a:.3f});' +
         f'tl.to("#a-st",{{scale:1.06,duration:.18,ease:"power2.out"}},{tm-.1:.3f});' +
         f'tl.to("#a-st",{{scale:1,duration:.3,ease:"power2.inOut"}},{tm+.1:.3f});' +
         weave("#a-w", a, b))
    return h, j

# 2 — LOOP ABERTO: o livro-caixa; ficha com o problema tarjado
def s2(c):
    a, b = c.a, c.b; tp = c.wt("problema", a)
    h1, j1 = fx("b", a)
    h = frame("b", shot("b1", "livro"), a, b) + h1 + '''
<div id="b-t" class="ttl" style="top:350px;font-size:100px">TUDO COMEÇOU EM</div>
<div id="b-t2" class="ttl" style="top:450px;font-size:170px;color:#FBBF24">1602</div>
<div style="position:absolute;left:160px;top:690px;width:700px;rotate:-2deg"><div id="b-card" class="paper">''' + CARD.format(lbl=LBL, hh=120, inner="", rid="b-red") + '''</div></div>'''
    j = (j1 + whip("#b1", a, -700) + move("#b1-i", (.5, .5, 1.1), (.45, .55, 1.45), a, b, "power2.inOut") +
         blur_in("#b-t", a + .05) + pop("#b-t2", c.wt("seiscentos", a) - .2) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tp-.3:.3f});' +
         weave("#b-w", a, b))
    return h, j

# 3 — várias companhias brigam pelas especiarias
def s3(c):
    a, b = c.a, c.b; te = c.wt("especiarias", a)
    h1, j1 = fx("c", a)
    h = frame("c", shot("c1", "especiarias"), a, b) + h1 + '''
<div id="c-tg" class="tag" style="top:330px">HOLANDA · INÍCIO DO SÉCULO XVII</div>
<div id="c-t" class="ttl" style="top:380px;font-size:100px">VÁRIAS COMPANHIAS</div>
<div id="c-t2" class="ttl" style="top:480px;font-size:100px">BRIGAM PELAS</div>
<div id="c-t3" class="ttl" style="top:580px;font-size:150px;color:#FBBF24">ESPECIARIAS</div>
<div id="c-n" class="note" style="top:740px">pimenta, noz-moscada, cravo e macis da Ásia</div>'''
    j = (j1 + move("#c1-i", (.5, .3, 1.5), (.55, .55, 1.2), a, b, "sine.inOut") +
         fade("#c-tg", a + .1) + blur_in("#c-t", a + .25) + blur_in("#c-t2", c.wt("brigam", a) - .2) +
         pop("#c-t3", te - .15) + fade("#c-n", te + .3, .95) + weave("#c-w", a, b))
    return h, j

# 4 — o governo junta todas: a Companhia das Índias Orientais (VOC)
def s4(c):
    a, b = c.a, c.b; tc = c.wt("Companhia", a + 1)
    h1, j1 = fx("d", a)
    h = frame("d", shot("d1", "conselho"), a, b) + h1 + '''
<div id="d-t" class="ttl" style="top:340px;font-size:96px">O GOVERNO JUNTA TODAS</div>
<div id="d-n1" class="ttl" style="top:470px;font-size:110px;color:#FBBF24">COMPANHIA DAS</div>
<div id="d-n2" class="ttl" style="top:570px;font-size:110px;color:#FBBF24">ÍNDIAS ORIENTAIS</div>
<div id="d-s" class="tag" style="top:700px">VOC · CARTA DE 20 DE MARÇO DE 1602</div>
<div id="d-s2" class="note" style="top:750px">monopólio do comércio holandês com a Ásia</div>'''
    h = letters(letters(h, "COMPANHIA DAS"), "ÍNDIAS ORIENTAIS")
    j = (j1 + whip("#d1", a) + move("#d1-i", (.4, .55, 1.45), (.45, .5, 1.15), a, b, "power2.out") +
         blur_in("#d-t", a + .05) +
         f'tl.fromTo("#d-n1 .l,#d-n2 .l",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.03,ease:"expo.out"}},{tc-.15:.3f});' +
         fade("#d-s", tc + .6) + blur_in("#d-s2", tc + .9) + weave("#d-w", a, b))
    return h, j

# 5 — qualquer morador pode virar sócio (a fila de gente comum)
def s5(c):
    a, b = c.a, c.b; tq = c.wt("qualquer", a); ts = c.wt("sócio", tq)
    h1, j1 = fx("e", a)
    h = frame("e", shot("e1", "fila"), a, b) + h1 + '''
<div id="e-t" class="ttl" style="top:350px;font-size:96px">ALGO OUSADO:</div>
<div id="e-t2" class="ttl" style="top:460px;font-size:96px">QUALQUER MORADOR</div>
<div id="e-t3" class="ttl" style="top:560px;font-size:150px;color:#FBBF24">VIRA SÓCIO</div>
<div id="e-n" class="note" style="top:720px">artigo 10 da carta de fundação da VOC</div>'''
    j = (j1 + whip("#e1", a, -700) + move("#e1-i", (.5, .55, 1.15), (.5, .45, 1.4), a, b, "sine.inOut") +
         blur_in("#e-t", a + .05) + blur_in("#e-t2", tq - .15) + pop("#e-t3", ts - .3) + fade("#e-n", ts, .95) +
         weave("#e-w", a, b))
    return h, j

# 6 — Amsterdã: 1.143 investidores (contador)
def s6(c):
    a, b = c.a, c.b; tm = c.wt("mil", a)
    h1, j1 = fx("f", a)
    h = frame("f", shot("f1", "porto"), a, b) + h1 + '''
<div id="f-tg" class="tag" style="top:340px">SÓ EM AMSTERDÃ</div>
<div id="f-v" class="ttl" style="top:390px;font-size:220px;color:#FBBF24"><span id="f-n">0</span></div>
<div id="f-t" class="ttl" style="top:600px;font-size:100px">PESSOAS INVESTEM</div>
<div id="f-s" class="note" style="top:710px">mais de 3,5 milhões de florins, em 1602</div>'''
    j = (j1 + move("#f1-i", (.55, .35, 1.45), (.5, .55, 1.15), a, b, "power2.inOut") +
         fade("#f-tg", a + .05) + fade("#f-v", tm - .2, 1, .2) + count("f-n", tm - .15, 0, 1143, 1.2) +
         blur_in("#f-t", c.wt("pessoas", tm) - .2) + fade("#f-s", c.wt("investem", tm), .95) + weave("#f-w", a, b))
    return h, j

# 7 — mas há um detalhe (os navios partem)
def s7(c):
    a, b = c.a, c.b
    h1, j1 = fx("g", a)
    h = frame("g", shot("g1", "partida"), a, b) + h1 + '''
<div id="g-t" class="ttl" style="top:380px;font-size:110px">MAS HÁ UM</div>
<div id="g-t2" class="ttl" style="top:490px;font-size:160px;color:#FBBF24">DETALHE</div>'''
    j = (j1 + whip("#g1", a) + move("#g1-i", (.4, .5, 1.3), (.5, .5, 1.15), a, b, "power2.out") +
         blur_in("#g-t", a + .02, .3) + pop("#g-t2", c.wt("detalhe", a) - .1) + weave("#g-w", a, b, 3))
    return h, j

# 8 — o dinheiro fica preso: o cofre trancado
def s8(c):
    a, b = c.a, c.b; tp = c.wt("preso", a); ts = c.wt("sacar", tp)
    h1, j1 = fx("h", a)
    h = frame("h", shot("h1", "cofre"), a, b) + h1 + '''
<div id="h-t" class="ttl" style="top:350px;font-size:100px">O DINHEIRO FICA</div>
<div id="h-t2" class="ttl" style="top:450px;font-size:170px;color:#FBBF24">PRESO</div>
<div id="h-n" class="note" style="top:630px">o capital ficava na companhia por anos</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:190px;top:760px;rotate:-5deg"><div id="h-st" data-layout-allow-occlusion class="stamp" style="font-size:84px">NÃO DÁ PARA SACAR</div></div>'''
    j = (j1 + move("#h1-i", (.5, .6, 1.1), (.45, .62, 1.5), a, b, "sine.inOut") +
         f'tl.to("#h1-i",{{filter:"brightness(.7) saturate(.7)",duration:1}},{a:.3f});' +
         blur_in("#h-t", a + .05) + pop("#h-t2", tp - .15) + fade("#h-n", tp + .5, .95) +
         f'tl.set("#h-st",{{opacity:0}},0);' + stamp_in("#h-st", ts - .5) + weave("#h-w", a, b))
    return h, j

# 9 — RE-GANCHO: escurece; a ficha tarjada volta
def s9(c):
    a, b = c.a, c.b
    h1, j1 = fx("i", a, leak=False)
    h = frame("i", shot("i1", "livro"), a, b) + h1 + '''
<div id="i-t" class="ttl" style="top:360px;font-size:100px;color:#FBBF24">E AQUI A HISTÓRIA VIRA</div>
<div style="position:absolute;left:160px;top:600px;width:700px;rotate:-2deg"><div id="i-card" class="paper">''' + CARD.format(lbl=LBL, hh=120, inner="", rid="i-red") + '''</div></div>'''
    j = (j1 + move("#i1-i", (.45, .6, 1.6), (.45, .6, 1.75), a - .5, b, "none") +
         f'tl.fromTo("#i1-i",{{filter:"brightness(.25)"}},{{filter:"brightness(.55)",duration:{b-a+.5:.3f},ease:"sine.in"}},{a-.5:.3f});' +
         pop("#i-t", a + .02, 1.2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.3:.3f});' +
         weave("#i-w", a, b, 1.5))
    return h, j

# 10 — CLÍMAX: na ponte, um papel passa de mão; a tarja sai: VENDER A SUA PARTE (laranja = virada)
def s10(c):
    a, b = c.a, c.b; tv = c.wt("vende", a)
    h1, j1 = fx("j", a)
    inner = ('<div style="font-family:Bebas;font-size:84px;line-height:.95;color:#C2410C;white-space:nowrap">VENDER A SUA PARTE</div>'
             '<div style="font-family:MontXB;font-size:30px;color:#1B1F27;white-space:nowrap;margin-top:6px">PARA OUTRA PESSOA</div>')
    h = frame("j", shot("j1", "ponte"), a, b) + h1 + '''
<div id="j-t" class="ttl" style="top:350px;font-size:90px">QUEM QUER O DINHEIRO</div>
<div id="j-t2" class="ttl" style="top:440px;font-size:90px">DE VOLTA...</div>
<div style="position:absolute;left:160px;top:560px;width:700px;rotate:-2deg"><div id="j-card" class="paper">''' + CARD.format(lbl=LBL, hh=130, inner=inner, rid="j-red") + '''</div></div>'''
    j = (j1 + whip("#j1", a) + move("#j1-i", (.5, .5, 1.4), (.5, .48, 1.15), a, b, "power2.inOut") +
         f'tl.to("#j1-i",{{filter:"brightness(.8)",duration:.5}},{a:.3f});' +
         blur_in("#j-t", a + .05) + blur_in("#j-t2", c.wt("volta", a) - .2) +
         f'tl.to("#j-red",{{scaleX:0,duration:.4,ease:"power3.inOut"}},{tv-.25:.3f});' +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tv-.05:.3f});' +
         f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tv+.15:.3f});' +
         weave("#j-w", a, b))
    return h, j

# 11 — nasce o comércio de ações; 1611: o prédio da bolsa de Amsterdã
def s11(c):
    a, b = c.a, c.b; ty = c.wt("seiscentos", a + 1) - .3; tb = c.wt("bolsa", ty)
    h1, j1 = fx("k", a)
    h = frame("k", shot("k1", "ponte") + shot("k2", "beurs", False), a, b) + h1 + '''
<div id="k-1" class="ttl" style="top:380px;font-size:110px">NASCE O</div>
<div id="k-2" class="ttl" style="top:490px;font-size:130px;color:#FBBF24">COMÉRCIO DE AÇÕES</div>
<div id="k-y" class="ttl" style="top:340px;font-size:170px"><span id="k-yn">1602</span></div>
<div id="k-b1" class="ttl" style="top:520px;font-size:96px">A BOLSA DE</div>
<div id="k-b2" class="ttl" style="top:610px;font-size:150px;color:#FBBF24">AMSTERDÃ</div>
<div id="k-n" class="note" style="top:780px">prédio de Hendrick de Keyser, aberto em 1611</div>'''
    yr = (f'(function(){{var o={{v:1602}};tl.to(o,{{v:1611,duration:.7,ease:"power2.out",onUpdate:function(){{'
          f'document.getElementById("k-yn").textContent=String(Math.round(o.v));}}}},{ty:.3f});}})();')
    j = (j1 + move("#k1-i", (.5, .45, 1.2), (.55, .5, 1.5), a, ty, "sine.inOut") +
         f'tl.to("#k1-i",{{filter:"brightness(.6)",duration:.5}},{a:.3f});' +
         blur_in("#k-1", a + .02) + pop("#k-2", c.wt("comércio", a) - .15) +
         out("#k-1", ty - .25) + out("#k-2", ty - .25) +
         cut_in("#k2", ty - .1) + move("#k2-i", (.5, .3, 1.4), (.5, .5, 1.1), ty - .1, b, "power2.out") +
         f'tl.set(["#k-y","#k-b1","#k-b2","#k-n"],{{opacity:0}},0);' + fade("#k-y", ty - .1, 1, .2) + yr +
         blur_in("#k-b1", tb - .3) + pop("#k-b2", c.wt("Amsterdã", tb) - .15) + fade("#k-n", tb, .95) +
         weave("#k-w", a, b))
    return h, j

# 12 — os primeiros dividendos: pagos em especiarias
def s12(c):
    a, b = c.a, c.b; tp = c.wt("Pagos", a)
    h1, j1 = fx("l", a)
    h = frame("l", shot("l1", "especiarias"), a, b) + h1 + '''
<div id="l-t" class="ttl" style="top:360px;font-size:84px">OS PRIMEIROS DIVIDENDOS?</div>
<div id="l-t2" class="ttl" style="top:480px;font-size:100px">PAGOS EM</div>
<div id="l-t3" class="ttl" style="top:580px;font-size:160px;color:#FBBF24">ESPECIARIAS</div>
<div id="l-n" class="note" style="top:750px">macis, pimenta e cravo no lugar de dinheiro</div>'''
    j = (j1 + whip("#l1", a, -700) + move("#l1-i", (.45, .7, 1.7), (.5, .6, 1.3), a, b, "power2.out") +
         blur_in("#l-t", a + .05) + blur_in("#l-t2", tp - .2) + pop("#l-t3", c.wt("especiarias", tp) - .15) +
         fade("#l-n", tp + .5, .95) + weave("#l-w", a, b))
    return h, j

# 13 — potência de guerra colonial; corte para o escritório vazio: 1799
def s13(c):
    a, b = c.a, c.b; tg = c.wt("guerra", a); ta = c.wt("acaba", tg)
    h1, j1 = fx("m", a)
    h = frame("m", shot("m1", "guerra") + shot("m2", "fim", False), a, b) + h1 + '''
<div id="m-t" class="ttl" style="top:360px;font-size:100px">A VOC VIRA UMA POTÊNCIA</div>
<div id="m-t2" class="ttl" style="top:470px;font-size:130px;color:#FBBF24">DE GUERRA COLONIAL</div>
<div id="m-n" class="note" style="top:620px">conquistas e massacres na Ásia, como nas ilhas Banda, em 1621</div>
<div id="m-y" class="ttl" style="top:380px;font-size:200px;color:#FBBF24">1799</div>
<div id="m-e" class="ttl" style="top:600px;font-size:100px">A VOC É DISSOLVIDA</div>'''
    j = (j1 + move("#m1-i", (.5, .5, 1.4), (.45, .5, 1.15), a, ta, "sine.inOut") +
         blur_in("#m-t", a + .05) + pop("#m-t2", tg - .2) + fade("#m-n", tg + .5, .95) +
         out("#m-t", ta - .3) + out("#m-t2", ta - .3) + out("#m-n", ta - .3) +
         cut_in("#m2", ta - .15) + move("#m2-i", (.8, .5, 1.45), (.78, .5, 1.3), ta - .15, b, "power2.out") +
         f'tl.to("#m2-i",{{filter:"brightness(.75) saturate(.6)",duration:.6}},{ta:.3f});' +
         f'tl.set(["#m-y","#m-e"],{{opacity:0}},0);' + pop("#m-y", c.wt("setecentos", ta) - .3) + blur_in("#m-e", c.wt("nove", ta) - .1) +
         weave("#m-w", a, b, 3))
    return h, j

# 14 — moral + pergunta: de volta ao papel à luz de vela
def s14(c):
    a, b = c.a, c.b; ti = c.wt("ideia", a); tv = c.wt("Você", ti)
    h1, j1 = fx("n", a, leak=False)
    h = frame("n", shot("n1", "papel"), a, b) + h1 + '''
<div id="n-t1" class="ttl" style="top:380px;font-size:110px">A EMPRESA MORREU</div>
<div id="n-t2" class="ttl" style="top:500px;font-size:150px;color:#FBBF24">A IDEIA, NÃO</div>
<div id="n-q1" class="ttl" style="top:360px;font-size:96px">VOCÊ COMPRARIA</div>
<div id="n-q2" class="ttl" style="top:460px;font-size:96px">UMA AÇÃO QUE</div>
<div id="n-q3" class="ttl" style="top:560px;font-size:130px;color:#FBBF24">NÃO PODE SACAR?</div>
<div id="n-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + move("#n1-i", (.5, .5, 1.5), (.5, .58, 1.08), a, b, "power2.out") +
         f'tl.to("#n1-i",{{filter:"brightness(.7)",duration:1}},{a:.3f});' +
         blur_in("#n-t1", a + .05) + f'tl.set("#n-t2",{{opacity:0}},0);' + pop("#n-t2", c.wt("não", ti) - .2) +
         out("#n-t1", tv - .35) + out("#n-t2", tv - .35) +
         f'tl.set(["#n-q1","#n-q2","#n-q3"],{{opacity:0}},0);' + blur_in("#n-q1", tv - .1) + blur_in("#n-q2", c.wt("uma", tv) - .1) +
         pop("#n-q3", c.wt("pode", tv) - .3) +
         f'tl.to("#n-b",{{opacity:.8,duration:.6}},{b-2.6:.3f});' + weave("#n-w", a, b))
    return h, j

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
