# EP19 — Henry Ford: os fracassos antes da Ford (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "FORD"), (3, 5, "01  1º FRACASSO", "1899"),
            (6, 7, "02  A SEGUNDA CHANCE", "1901"), (8, 11, "03  A VIRADA", "1902"),
            (12, 14, "04  A TERCEIRA", "1903")]

CHUNKS = {
 1: [("Antes da *Ford*,", 3), ("Henry Ford", 2), ("*fracassou*.", 1), ("Duas vezes.", 2)],
 2: [("E uma dessas empresas", 4), ("virou outra", 2), ("*marca famosa*.", 2)],
 3: [("Detroit,", 1), ("*1899*.", 6), ("Ford quer", 2), ("fabricar *carros*.", 2)],
 4: [("Investidores põem", 2), ("*US$ 150 mil*", 5), ("na primeira", 2), ("empresa dele.", 2)],
 5: [("Os carros saem", 3), ("devagar e com *defeito*.", 4), ("Em menos de 2 anos,", 5), ("ela *fecha*.", 2)],
 6: [("Ford não *desiste*.", 3), ("Monta um carro", 3), ("de corrida", 2), ("e vence o *favorito*.", 4)],
 7: [("Com a fama,", 3), ("nasce a segunda:", 3), ("a *Henry Ford Company*.", 4)],
 8: [("Mas agora vem a parte", 5), ("que *ninguém esperava*.", 3)],
 9: [("Em *1902*,", 5), ("Ford briga", 2), ("com os sócios", 3), ("e *sai*.", 2)],
 10: [("Os sócios chamam", 3), ("*Henry Leland*", 2), ("para avaliar", 2), ("o que sobrou.", 3), ("Ele convence todos", 3), ("a *continuar*.", 2)],
 11: [("E a empresa ganha", 4), ("um novo nome:", 3), ("*Cadillac*.", 1)],
 12: [("Em *1903*,", 5), ("aos 39 anos,", 5), ("nasce a", 2), ("*Ford Motor Company*.", 3)],
 13: [("5 anos depois,", 3), ("vem o *Modelo T*.", 4), ("Mais de *15 milhões*", 4), ("vendidos.", 1)],
 14: [("O fracasso de Ford", 4), ("virou a *Cadillac*.", 3), ("Você tentaria", 2), ("uma *terceira vez*?", 3)],
}
IMG_W, IMG_H = 1188, 2112  # imagens 9:16 pré-escaladas (altura 2112)

CSS = """
.shot{position:absolute;inset:0;overflow:hidden}
.shot img{position:absolute;left:0;top:0;width:1188px;height:2112px;max-width:none}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,10,.62) 0%,rgba(5,6,10,.18) 24%,rgba(5,6,10,0) 40%,rgba(5,6,10,0) 52%,rgba(5,6,10,.55) 70%,rgba(5,6,10,.82) 100%)}
.vwrap{position:absolute;inset:0;overflow:hidden}
.vwrap video{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}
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


def vclip(pre, name, a, b, track=0):
    """clipe animado na raiz: wrapper fixo (câmera via GSAP em #pre-cam) + <video> temporizado, mudo"""
    return (f'<div id="{pre}-w" class="vwrap" style="z-index:0"><div id="{pre}-cam" style="position:absolute;inset:0">'
            f'<video id="{pre}-v" class="clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="{track}" muted playsinline src="assets/vid/{name}.mp4"></video>'
            '</div></div>')


LBL = "A EMPRESA QUE ELE DEIXOU VIROU:"
CLIP = 4.9  # duração útil de cada clipe Kling (5 s)
def bg(pre, name, a, b, push=1.06, clip=None):
    """clipe animado por baixo da cena; se a fala passa de CLIP, corta para a imagem parada do mesmo plano com push curto"""
    vb = min(b, a + (clip or CLIP))
    # quadro parado por baixo do clipe (mesma imagem do 1º quadro): se o vídeo demorar a decodificar no render, nunca fica preto
    ph = (f'<div id="{pre}-ph" class="clip" data-start="{a:.3f}" data-duration="{vb-a:.3f}" data-track-index="4" style="position:absolute;inset:0;z-index:0;overflow:hidden">'
          f'<img src="assets/img/{name}.jpg" style="position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover"></div>')
    media = ph + vclip(pre, name, a, vb)
    h, j = "", f'tl.fromTo("#{pre}-cam",{{scale:1.0}},{{scale:{push},duration:{vb-a:.3f},ease:"none"}},{a:.3f});'
    if b - vb > .05:
        h = shot(f"{pre}9", name, False)
        j += cut_in(f"#{pre}9", vb) + move(f"#{pre}9-i", (.5, .5, 1.0), (.5, .45, 1.08), vb, b, "power2.out")
    return media, h, j

def slide(sel, a, dx=140):
    return f'tl.fromTo("{sel}",{{x:{dx}}},{{x:0,duration:.5,ease:"expo.out"}},{a:.3f});'

def card(pre, hh, inner=""):
    return (f'<div style="position:absolute;left:190px;top:{{top}}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            + CARD.format(lbl=LBL, hh=hh, inner=inner, rid=f"{pre}-red") + '</div></div>')

MARCA = '<div data-layout-ignore style="font-family:Bebas;font-size:120px;line-height:1;color:#7F1D1D;letter-spacing:.08em;white-space:nowrap;text-align:center;width:632px">CADILLAC</div>'

# 1 — GANCHO / CAPA: FORD grande + "Henry Ford fracassou duas vezes" desde o quadro 0
def s1(c):
    a, b = c.a, c.b; td = c.wt("Duas", a)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + '''
<div style="position:absolute;left:0;top:270px;width:1080px;height:760px;background:radial-gradient(ellipse at 50% 50%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.35) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:312px;opacity:.9">DETROIT, 1899–1903 · DRAMATIZAÇÃO</div>
<div class="ttl" style="top:350px;font-size:120px">ANTES DA</div>
<div id="a-t1" class="ttl" style="top:450px;font-size:300px;letter-spacing:.08em">FORD</div>
<div id="a-t3" class="ttl" style="top:740px;font-size:86px;color:#FBBF24">HENRY FORD FRACASSOU</div>
<div id="a-t4" class="ttl" style="top:840px;font-size:120px">2 VEZES</div>'''
    j = (j1 + jb + f'tl.fromTo("#a-t4",{{scale:1}},{{scale:1.08,duration:.18,ease:"power2.out"}},{td-.05:.3f});' +
         f'tl.to("#a-t4",{{scale:1,duration:.3,ease:"power2.inOut"}},{td+.15:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: uma das empresas virou outra marca famosa (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tm = c.wt("marca", a)
    media, hb, jb = bg("b", "sombra", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + '''
<div id="b-t" class="ttl" style="top:340px;font-size:96px">UMA DESSAS EMPRESAS</div>
<div id="b-t2" class="ttl" style="top:440px;font-size:130px;color:#FBBF24">VIROU OUTRA MARCA</div>''' + card("b", 130).replace("{top}", "660")
    j = (j1 + jb + blur_in("#b-t", a + .05) + pop("#b-t2", c.wt("virou", a) - .15) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tm:.3f});')
    return h, j, media

# 3 — Detroit, 1899
def s3(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); tf = c.wt("fabricar", tm)
    media, hb, jb = bg("c", "detroit", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + '''
<div id="c-tg" class="tag" style="top:330px">DETROIT · ESTADOS UNIDOS</div>
<div id="c-y" class="ttl" style="top:380px;font-size:220px;color:#FBBF24"><span id="c-yn">1890</span></div>
<div id="c-t" class="ttl" style="top:620px;font-size:100px">FORD QUER FABRICAR CARROS</div>'''
    j = (j1 + jb + fade("#c-tg", a + .1) + f'tl.set("#c-y",{{opacity:0}},0);' + fade("#c-y", tm - .2, 1, .2) +
         count("c-yn", tm - .15, 1890, 1899, .9).replace("toLocaleString('pt-BR')", "toString()") +
         f'tl.set("#c-t",{{opacity:0}},0);' + blur_in("#c-t", tf - .3))
    return h, j, media

# 4 — US$ 150 mil na primeira empresa
def s4(c):
    a, b = c.a, c.b; tc = c.wt("cento", a); tp = c.wt("primeira", tc)
    media, hb, jb = bg("d", "dinheiro", a, b)
    h1, j1 = fx("d", a, flash=False)
    h = hb + h1 + '''
<div id="d-t" class="ttl" style="top:340px;font-size:96px">INVESTIDORES PÕEM</div>
<div id="d-v" class="ttl" style="top:460px;font-size:165px;color:#FBBF24">US$ <span id="d-n">0</span> MIL</div>
<div id="d-s" class="note" style="top:670px">na Detroit Automobile Company,<br>a primeira empresa dele</div>'''
    j = (j1 + jb + blur_in("#d-t", a + .05) + f'tl.set(["#d-v","#d-s"],{{opacity:0}},0);' + fade("#d-v", tc - .25, 1, .2) +
         count("d-n", tc - .2, 0, 150, .9) + fade("#d-s", tp - .3, .95))
    return h, j, media

# 5 — carros lentos e com defeito; fecha em menos de 2 anos
def s5(c):
    a, b = c.a, c.b; td = c.wt("defeito", a); tf = c.wt("fecha", td)
    media, hb, jb = bg("e", "defeito", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + '''
<div id="e-t" class="ttl" style="top:340px;font-size:100px">DEVAGAR E COM DEFEITO</div>
<div id="e-t2" class="ttl" style="top:460px;font-size:84px">EM MENOS DE 2 ANOS</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:300px;top:580px;rotate:-6deg"><div id="e-st" data-layout-allow-occlusion class="stamp" style="font-size:130px">FECHA</div></div>'''
    j = (j1 + jb + f'tl.set(["#e-t","#e-t2","#e-st"],{{opacity:0}},0);' + blur_in("#e-t", c.wt("devagar", a) - .2) +
         blur_in("#e-t2", c.wt("menos", td) - .2) + stamp_in("#e-st", tf - .05))
    return h, j, media

# 6 — a corrida: vence o favorito (Grosse Pointe, 10/10/1901)
def s6(c):
    a, b = c.a, c.b; tc = c.wt("corrida", a); tv = c.wt("vence", tc)
    media, hb, jb = bg("f", "corrida", a, b)
    h1, j1 = fx("f", a, flash=False)
    h = hb + h1 + '''
<div id="f-t" class="ttl" style="top:340px;font-size:110px">FORD NÃO DESISTE</div>
<div id="f-tg" class="tag" style="top:470px">GROSSE POINTE · OUTUBRO DE 1901</div>
<div id="f-t2" class="ttl" style="top:520px;font-size:160px;color:#FBBF24">VENCE O FAVORITO</div>
<div id="f-s" class="note" style="top:700px">Alexander Winton, o favorito da prova</div>'''
    h = letters(h, "VENCE O FAVORITO")
    j = (j1 + jb + whip("#f-w", a) + blur_in("#f-t", a + .05) + f'tl.set(["#f-tg","#f-s"],{{opacity:0}},0);' + fade("#f-tg", tc - .2) +
         f'tl.fromTo("#f-t2 .l",{{opacity:0,x:60}},{{opacity:1,x:0,duration:.3,stagger:.035,ease:"expo.out"}},{tv-.2:.3f});' +
         fade("#f-s", tv + .6, .95))
    return h, j, media

# 7 — nasce a segunda: Henry Ford Company
def s7(c):
    a, b = c.a, c.b; th = c.wt("Henry", a)
    media, hb, jb = bg("g", "fabrica", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + '''
<div id="g-t" class="ttl" style="top:340px;font-size:90px">COM A FAMA, NASCE A 2ª</div>
<div id="g-tg" class="tag" style="top:470px">NOVEMBRO DE 1901</div>
<div id="g-n" class="ttl" style="top:520px;font-size:130px;color:#FBBF24">HENRY FORD COMPANY</div>'''
    h = letters(h, "HENRY FORD COMPANY")
    j = (j1 + jb + blur_in("#g-t", a + .05) + f'tl.set("#g-tg",{{opacity:0}},0);' + fade("#g-tg", th - .4) +
         f'tl.fromTo("#g-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{th-.2:.3f});')
    return h, j, media

# 8 — RE-GANCHO: sala escura, o cartão tarjado volta
def s8(c):
    a, b = c.a, c.b
    media, hb, jb = bg("i", "virada", a, b, 1.1)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + '''
<div id="i-t" class="ttl" style="top:340px;font-size:96px">AGORA VEM A PARTE</div>
<div id="i-t2" class="ttl" style="top:430px;font-size:110px;color:#FBBF24">QUE NINGUÉM ESPERAVA</div>''' + card("i", 130).replace("{top}", "640")
    j = (j1 + jb + pop("#i-t", a + .02, 1.2) + f'tl.set("#i-t2",{{opacity:0}},0);' + blur_in("#i-t2", c.wt("ninguém", a) - .2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.4:.3f});')
    return h, j, media

# 9 — 1902: briga com os sócios e sai
def s9(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); ts = c.wt("sai", c.wt("sócios", tm) + .1)
    media, hb, jb = bg("j", "saida", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + '''
<div id="j-y" class="ttl" style="top:340px;font-size:200px;color:#FBBF24">1902</div>
<div id="j-t" class="ttl" style="top:560px;font-size:82px">FORD BRIGA COM OS SÓCIOS</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:340px;top:680px;rotate:5deg"><div id="j-st" data-layout-allow-occlusion class="stamp" style="font-size:120px">E SAI</div></div>'''
    j = (j1 + jb + f'tl.set(["#j-y","#j-t","#j-st"],{{opacity:0}},0);' + pop("#j-y", tm - .1) +
         blur_in("#j-t", c.wt("briga", tm) - .3) + stamp_in("#j-st", ts - .05))
    return h, j, media

# 10 — Henry Leland avalia o que sobrou e convence a continuar
def s10(c):
    a, b = c.a, c.b; th = c.wt("Leland", a); tc = c.wt("convence", th)
    media, hb, jb = bg("k", "leland", a, b)
    h1, j1 = fx("k", a)
    h = hb + h1 + '''
<div id="k-tg" class="tag" style="top:330px">OS SÓCIOS CHAMAM UM ENGENHEIRO</div>
<div id="k-t" class="ttl" style="top:380px;font-size:150px;color:#FBBF24">HENRY LELAND</div>
<div id="k-n" class="note" style="top:560px">para avaliar o que sobrou<br>antes de vender tudo</div>
<div id="k-t2" class="ttl" style="top:700px;font-size:84px">E CONVENCE A CONTINUAR</div>'''
    h = letters(h, "HENRY LELAND")
    j = (j1 + jb + fade("#k-tg", a + .05) +
         f'tl.fromTo("#k-t .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.04,ease:"expo.out"}},{th-.45:.3f});' +
         f'tl.set(["#k-n","#k-t2"],{{opacity:0}},0);' + fade("#k-n", th + .5, .95) + blur_in("#k-t2", tc - .2))
    return h, j, media

# 11 — CLÍMAX: a tarja sai — CADILLAC (laranja = virada)
def s11(c):
    a, b = c.a, c.b; tc = c.wt("Cadillac", a)
    media, hb, jb = bg("l", "cadillac", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + '''
<div id="l-t" class="ttl" style="top:330px;font-size:90px">E GANHA UM NOVO NOME</div>''' + card("l", 130, MARCA).replace("{top}", "450") + '''
<div id="l-s" class="ttl" style="top:720px;font-size:84px;color:#FF6B35">A EMPRESA QUE FORD DEIXOU</div>
<div id="l-n" class="note" style="top:810px">Cadillac Automobile Company, agosto de 1902</div>'''
    j = (j1 + jb + blur_in("#l-t", a + .05) +
         f'tl.fromTo("#l-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"expo.out"}},{a+.15:.3f});' +
         f'tl.to("#l-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tc-.3:.3f});' +
         f'tl.to("#l-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tc+.1:.3f});' +
         f'tl.to("#l-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tc+.3:.3f});' +
         f'tl.set(["#l-s","#l-n"],{{opacity:0}},0);' + pop("#l-s", tc + .5) + fade("#l-n", tc + .9, .95))
    return h, j, media

# 12 — 1903, aos 39 anos: Ford Motor Company
def s12(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); ta = c.wt("trinta", tm); tf = c.wt("Motor", ta) - .3
    media, hb, jb = bg("m", "fmc", a, b)
    h1, j1 = fx("m", a)
    h = hb + h1 + '''
<div id="m-tg" class="tag" style="top:330px">16 DE JUNHO DE 1903</div>
<div id="m-y" class="ttl" style="top:380px;font-size:120px">AOS <span id="m-n">0</span> ANOS</div>
<div id="m-t" class="ttl" style="top:520px;font-size:130px;color:#FBBF24">FORD MOTOR COMPANY</div>'''
    h = letters(h, "FORD MOTOR COMPANY")
    j = (j1 + jb + fade("#m-tg", tm - .1) + f'tl.set("#m-y",{{opacity:0}},0);' + fade("#m-y", ta - .25, 1, .2) +
         count("m-n", ta - .2, 0, 39, .7) +
         f'tl.fromTo("#m-t .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{tf:.3f});')
    return h, j, media

# 13 — Modelo T, 1908: mais de 15 milhões
def s13(c):
    a, b = c.a, c.b; tq = c.wt("quinze", a)
    media, hb, jb = bg("n", "modelot", a, b)
    h1, j1 = fx("n", a, flash=False)
    h = hb + h1 + '''
<div id="n-tg" class="tag" style="top:330px">1908–1927</div>
<div id="n-t" class="ttl" style="top:380px;font-size:150px">MODELO T</div>
<div id="n-u" class="ttl" style="top:560px;font-size:80px">MAIS DE</div>
<div id="n-v" class="ttl" style="top:640px;font-size:190px;color:#FBBF24"><span id="n-n">0</span> MILHÕES</div>
<div id="n-s" class="note" style="top:850px">de carros vendidos</div>'''
    j = (j1 + jb + slide("#n-w", a) + fade("#n-tg", a + .05) + blur_in("#n-t", c.wt("Modelo", a) - .2) +
         f'tl.set(["#n-u","#n-v","#n-s"],{{opacity:0}},0);' + fade("#n-u", tq - .5, 1, .2) + fade("#n-v", tq - .25, 1, .2) +
         count("n-n", tq - .2, 0, 15, .8) + fade("#n-s", tq + .6, .95))
    return h, j, media

# 14 — moral + pergunta
def s14(c):
    a, b = c.a, c.b; tv = c.wt("Você", a)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + '''
<div id="o-t1" class="ttl" style="top:380px;font-size:90px">O FRACASSO DE FORD</div>
<div id="o-t2" class="ttl" style="top:480px;font-size:130px;color:#FBBF24">VIROU A CADILLAC</div>
<div id="o-q1" class="ttl" style="top:400px;font-size:110px">VOCÊ TENTARIA</div>
<div id="o-q2" class="ttl" style="top:510px;font-size:150px;color:#FBBF24">UMA 3ª VEZ?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + jb + blur_in("#o-t1", a + .05) + f'tl.set("#o-t2",{{opacity:0}},0);' + pop("#o-t2", c.wt("virou", a) - .1) +
         out("#o-t1", tv - .4) + out("#o-t2", tv - .4) +
         f'tl.set(["#o-q1","#o-q2"],{{opacity:0}},0);' + blur_in("#o-q1", tv - .2) + pop("#o-q2", c.wt("terceira", tv) - .2) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
