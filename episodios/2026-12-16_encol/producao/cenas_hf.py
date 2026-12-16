# EP24 — Encol: a palavra de duas rodas (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo (marcas só em texto).
import math

IMG_W, IMG_H = 1188, 2112  # imagens 9:16 pré-escaladas (altura 2112)

CSS = """
.shot{position:absolute;inset:0;overflow:hidden}
.shot img{position:absolute;left:0;top:0;width:1188px;height:2112px;max-width:none}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,10,.62) 0%,rgba(5,6,10,.18) 24%,rgba(5,6,10,0) 40%,rgba(5,6,10,0) 50%,rgba(5,6,10,.34) 63%,rgba(5,6,10,.30) 80%,rgba(5,6,10,.42) 100%)}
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
#vig{background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.42) 100%) !important}
#capband{background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.42) 45%,rgba(0,0,0,0)) !important}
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
        # continuação: último quadro do próprio clipe, seguindo o mesmo push (sem salto)
        r = (push - 1) / (vb - a)
        h = (f'<div id="{pre}9" class="shot" style="opacity:0"><img id="{pre}9-i" src="assets/img/{name}_fim.jpg" style="width:1080px;height:1920px"></div>')
        j += cut_in(f"#{pre}9", vb) + f'tl.fromTo("#{pre}9-i",{{scale:{push}}},{{scale:{push + r * (b - vb):.4f},duration:{b-vb:.3f},ease:"none"}},{vb:.3f});'
    return media, h, j

def slide(sel, a, dx=140):
    return f'tl.fromTo("{sel}",{{x:{dx}}},{{x:0,duration:.5,ease:"expo.out"}},{a:.3f});'

def card(pre, hh, inner=""):
    return (f'<div style="position:absolute;left:190px;top:{{top}}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            + CARD.format(lbl=LBL, hh=hh, inner=inner, rid=f"{pre}-red") + '</div></div>')

def hide(*ids):
    return 'tl.set([' + ",".join(f'"#{i}"' for i in ids) + '],{opacity:0},0);'



LBL = "O MOTIVO DA QUEDA:"
VAL = '<div data-layout-ignore style="font-family:Bebas;font-size:168px;line-height:1;color:#7F1D1D;letter-spacing:.03em;white-space:nowrap;text-align:center;width:632px">BICICLETA</div>'
BOX = 'background:rgba(5,6,10,.6);padding:4px 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px'
def note(id_, top, txt):
    return f'<div id="{id_}" class="note" style="top:{top}px;line-height:1.5"><span style="{BOX}">{txt}</span></div>'

CHAPTERS = [(1, 2, "PRÓLOGO", "ENCOL"), (3, 5, "01  O IMPÉRIO", "1961"),
            (6, 7, "02  A SECA", "PLANO REAL"), (8, 8, "03  A PALAVRA", "DUAS RODAS"),
            (9, 10, "04  A QUEDA", "1999"), (11, 12, "05  A LIÇÃO", "2004"), (13, 13, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *Encol*,", 2), ("maior construtora", 2), ("do Brasil,", 2), ("deixou *42 mil*", 5), ("compradores", 1), ("*na mão*.", 2)],
 2: [("O motivo da queda", 4), ("cabe *numa palavra*.", 3), ("E tem", 2), ("*duas rodas*.", 2)],
 3: [("Goiânia,", 1), ("*1961*.", 3), ("O engenheiro", 2), ("*Pedro Paulo de Souza*", 4), ("funda a *Encol*.", 3)],
 4: [("Para vender *na planta*,", 4), ("ela aceita", 2), ("*quase tudo*:", 2), ("carro, imóvel,", 2), ("até *linha telefônica*.", 3)],
 5: [("Dá certo.", 2), ("São mais de", 3), ("*100 mil* imóveis", 3), ("construídos.", 1)],
 6: [("Aí vem", 2), ("o *Plano Real*.", 3), ("Os *juros* sobem.", 3), ("O dinheiro novo", 3), ("*seca*.", 1)],
 7: [("Agora, a palavra", 3), ("de *duas rodas*.", 3)],
 8: [("*Bicicleta*.", 1), ("O dinheiro", 2), ("do *prédio novo*", 3), ("pagava a obra", 3), ("do *prédio velho*.", 3), ("Parou de pedalar,", 3), ("*caiu*.", 1)],
 9: [("Em *1997*,", 4), ("concordata.", 1), ("Em *1999*,", 4), ("a *falência*.", 2)],
 10: [("Sobram mais de", 3), ("*700 obras* paradas", 3), ("pelo país.", 2)],
 11: [("Muitos compradores", 2), ("*pagam de novo*", 3), ("para terminar", 2), ("o próprio prédio.", 3)],
 12: [("Em *2004*,", 5), ("uma lei permite", 3), ("*separar* o dinheiro", 3), ("de *cada obra*.", 3), ("Mas é *opcional*.", 3)],
 13: [("Quem só cresce", 3), ("para *não cair*,", 3), ("um dia *cai*.", 3), ("Você compraria", 2), ("um apartamento", 2), ("*na planta*?", 2)],
}

# 1 — GANCHO / CAPA: marca + consequência desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tq = c.wt("quarenta", a); tm = c.wt("mão", tq)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:240px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.66) 0%,rgba(5,6,10,.40) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:296px;opacity:.95">BRASIL · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:345px;font-size:290px">ENCOL</div>
<div id="a-t2" class="ttl" style="top:622px;font-size:60px">A MAIOR CONSTRUTORA DO BRASIL</div>
<div id="a-t3" class="ttl" style="top:700px;font-size:200px;color:#FBBF24">42 MIL</div>
<div id="a-t4" class="ttl" style="top:893px;font-size:88px">COMPRADORES NA MÃO</div>"""
    j = (j1 + jb + f'tl.to("#a-t3",{{scale:1.08,duration:.18,ease:"power2.out"}},{tq-.05:.3f});' +
         f'tl.to("#a-t3",{{scale:1,duration:.3,ease:"power2.inOut"}},{tq+.15:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: a palavra tarjada
def s2(c):
    a, b = c.a, c.b; tp = c.wt("cabe", a); tr = c.wt("duas", tp)
    media, hb, jb = bg("b", "sombra", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + card("b", 168).replace("{top}", "330") + """
<div id="b-t" class="ttl" style="top:640px;font-size:120px">UMA PALAVRA</div>
<div id="b-t2" class="ttl" style="top:760px;font-size:150px;color:#FBBF24">DUAS RODAS</div>"""
    j = (j1 + jb + f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.15:.3f});' +
         hide("b-t", "b-t2") + blur_in("#b-t", tp - .1) + pop("#b-t2", tr - .12, 1.25))
    return h, j, media

# 3 — Goiânia, 1961
def s3(c):
    a, b = c.a, c.b; ty = c.wt("sessenta", a); tn = c.wt("Pedro", ty); tf = c.wt("funda", tn)
    media, hb, jb = bg("c", "goiania", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + """
<div id="c-y" class="ttl" style="top:310px;font-size:200px;color:#FBBF24"><span id="c-yn">1940</span></div>
<div id="c-n" class="ttl" style="top:520px;font-size:86px">PEDRO PAULO DE SOUZA</div>
<div id="c-s" class="ttl" style="top:625px;font-size:76px">FUNDA A ENCOL EM GOIÂNIA</div>"""
    h = letters(h, "PEDRO PAULO DE SOUZA")
    j = (j1 + jb + count("c-yn", a + .15, 1940, 1961, 1.2).replace("toLocaleString('pt-BR')", "toString()") +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.03,ease:"expo.out"}},{tn-.25:.3f});' +
         hide("c-s") + blur_in("#c-s", tf - .25))
    return h, j, media

# 4 — aceita quase tudo
def s4(c):
    a, b = c.a, c.b; tt = c.wt("quase", a); t1 = c.wt("carro", tt); t2 = c.wt("imóvel", t1); t3 = c.wt("linha", t2)
    media, hb, jb = bg("d", "balcao", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + """
<div id="d-t" class="ttl" style="top:310px;font-size:96px">ACEITA QUASE TUDO</div>
<div id="d-1" class="ttl" style="top:430px;font-size:92px">CARRO</div>
<div id="d-2" class="ttl" style="top:525px;font-size:92px">IMÓVEL</div>
<div id="d-3" class="ttl" style="top:620px;font-size:116px;color:#FBBF24">LINHA TELEFÔNICA</div>"""
    j = (j1 + jb + slide("#d-w", a) + hide("d-t", "d-1", "d-2", "d-3") + blur_in("#d-t", tt - .3) +
         slide("#d-1", t1 - .12, -160) + fade("#d-1", t1 - .12, 1, .2) + slide("#d-2", t2 - .12, 160) + fade("#d-2", t2 - .12, 1, .2) + stamp_in("#d-3", t3 - .1))
    return h, j, media

# 5 — mais de 100 mil imóveis
def s5(c):
    a, b = c.a, c.b; tm = c.wt("mais", a); ti = c.wt("imóveis", tm)
    media, hb, jb = bg("e", "predios", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + """
<div id="e-p" class="ttl" style="top:320px;font-size:84px">MAIS DE</div>
<div id="e-t" class="ttl" style="top:400px;font-size:230px;color:#FBBF24"><span id="e-n">0</span> MIL</div>
<div id="e-t2" class="ttl" style="top:630px;font-size:92px">IMÓVEIS CONSTRUÍDOS</div>"""
    j = (j1 + jb + whip("#e-w", a) + hide("e-p", "e-t", "e-t2") + fade("#e-p", tm - .2) + pop("#e-t", tm - .1) + count("e-n", tm - .1, 0, 100, 1.1) + blur_in("#e-t2", ti - .15))
    return h, j, media

# 6 — Plano Real, juros, dinheiro seca
def s6(c):
    a, b = c.a, c.b; tp = c.wt("Plano", a); tj = c.wt("juros", tp); ts = c.wt("seca", tj)
    media, hb, jb = bg("f", "vazio", a, b)
    h1, j1 = fx("f", a, flash=False)
    h = hb + h1 + """
<div id="f-t" class="ttl" style="top:320px;font-size:150px">PLANO REAL</div>
<div id="f-y" class="note" style="top:470px">julho de 1994</div>
<div id="f-j" class="ttl" style="top:530px;font-size:100px">JUROS SOBEM</div>
<div id="f-s" class="ttl" style="top:640px;font-size:112px;color:#FBBF24">O DINHEIRO SECA</div>"""
    j = (j1 + jb + hide("f-y", "f-j", "f-s") + blur_in("#f-t", tp - .2) + fade("#f-y", tp + .2, .95) +
         f'tl.fromTo("#f-j",{{opacity:0,y:120}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{tj-.15:.3f});' + pop("#f-s", c.wt("dinheiro", tj) + .1))
    return h, j, media

# 7 — RE-GANCHO
def s7(c):
    a, b = c.a, c.b; td = c.wt("duas", a)
    media, hb, jb = bg("i", "roda", a, b, 1.1)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + card("i", 168).replace("{top}", "330") + """
<div id="i-t2" class="ttl" style="top:650px;font-size:150px;color:#FF6B35">DUAS RODAS</div>"""
    j = (j1 + jb + hide("i-t2") + f'tl.fromTo("#i-card",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"expo.out"}},{a+.1:.3f});' +
         blur_in("#i-t2", td - .2))
    return h, j, media

# 8 — CLÍMAX: a tarja sai; a bicicleta
def s8(c):
    a, b = c.a, c.b; tn = c.wt("novo", a); tv = c.wt("pagava", tn); tp = c.wt("Parou", tv); tc = c.wt("caiu", tp)
    media, hb, jb = bg("j", "bicicleta", a, b)
    h1, j1 = fx("j", a)
    h = hb + shot("j8", "final", False) + h1 + card("j", 168, VAL).replace("{top}", "320") + """
<div id="j-p" class="ttl" style="top:630px;font-size:100px">O PRÉDIO NOVO</div>
<div id="j-v" class="ttl" style="top:735px;font-size:100px">PAGAVA O VELHO</div>""" + note("j-n", 860, "apelido usado no próprio setor") + """
<div id="j-c" class="ttl" style="top:640px;font-size:270px;color:#FF6B35">CAIU</div>"""
    j = (j1 + jb + hide("j-p", "j-v", "j-n", "j-c") +
         f'tl.to("#j-red",{{scaleX:0,duration:.4,ease:"power3.inOut"}},{a+.08:.3f});' +
         f'tl.to("#j-card",{{scale:1.07,duration:.2,ease:"power2.out"}},{a+.5:.3f});' +
         f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{a+.7:.3f});' +
         blur_in("#j-p", c.wt("prédio", a) - .1) + blur_in("#j-v", tv - .1) + fade("#j-n", a + .9, .95) +
         "".join(f'tl.to("#{i}",{{opacity:0,duration:.2,ease:"power3.in"}},{tc-.35:.3f});' for i in ("j-p", "j-v", "j-n")) +
         cut_in("#j8", tc - .04) + move("#j8-i", (.5, .62, 1.12), (.5, .62, 1.04), tc - .04, b, "power2.out") + stamp_in("#j-c", tc - .02))
    return h, j, media

# 9 — concordata e falência
def s9(c):
    a, b = c.a, c.b; tc = c.wt("concordata", a); t9 = c.wt("noventa", tc); tf = c.wt("falência", t9)
    media, hb, jb = bg("k", "tribunal", a, b)
    h1, j1 = fx("k", a, leak=False)
    h = hb + h1 + """
<div id="k-1" class="ttl" style="top:310px;font-size:120px">1997</div>
<div id="k-2" class="ttl" style="top:425px;font-size:110px">CONCORDATA</div>
<div id="k-3" class="ttl" style="top:560px;font-size:120px">1999</div>
<div id="k-4" class="ttl" style="top:705px;font-size:200px;color:#FBBF24">FALÊNCIA</div>"""
    j = (j1 + jb + blur_in("#k-1", a + .05) + hide("k-2", "k-3", "k-4") + pop("#k-2", tc - .1) + blur_in("#k-3", t9 - .1) + stamp_in("#k-4", tf - .1))
    return h, j, media

# 10 — mais de 700 obras paradas
def s10(c):
    a, b = c.a, c.b; ts = c.wt("setecentas", a); to = c.wt("obras", ts); tp = c.wt("pelo", to)
    media, hb, jb = bg("l", "esqueletos", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + """
<div id="l-p" class="ttl" style="top:310px;font-size:84px">MAIS DE</div>
<div id="l-t" class="ttl" style="top:385px;font-size:260px;color:#FBBF24"><span id="l-n">0</span></div>
<div id="l-o" class="ttl" style="top:640px;font-size:124px">OBRAS PARADAS</div>""" + note("l-nt", 780, "em 23 estados e no Distrito Federal")
    j = (j1 + jb + hide("l-o", "l-nt") + blur_in("#l-p", a + .05) + count("l-n", a + .1, 0, 700, max(.6, ts + .5 - a)) + blur_in("#l-o", to - .15) + fade("#l-nt", tp - .1, .95))
    return h, j, media

# 11 — pagam de novo
def s11(c):
    a, b = c.a, c.b; tp = c.wt("pagam", a); tt = c.wt("terminar", tp)
    media, hb, jb = bg("m", "mutirao", a, b)
    h1, j1 = fx("m", a)
    h = hb + h1 + """
<div id="m-t" class="ttl" style="top:330px;font-size:140px;color:#FBBF24">PAGAM DE NOVO</div>
<div id="m-s" class="ttl" style="top:480px;font-size:74px">PARA TERMINAR O PRÉDIO</div>""" + note("m-n", 580, "em comissões, com dinheiro do próprio bolso")
    j = (j1 + jb + hide("m-t", "m-s", "m-n") + stamp_in("#m-t", tp - .1) + blur_in("#m-s", tt - .25) + fade("#m-n", tt + .1, .95))
    return h, j, media

# 12 — Lei 10.931/2004
def s12(c):
    a, b = c.a, c.b; tl_ = c.wt("lei", a); ts = c.wt("separar", tl_); tm = c.wt("Mas", ts); to = c.wt("opcional", tm)
    media, hb, jb = bg("n", "cofres", a, b)
    h1, j1 = fx("n", a, leak=False)
    h = hb + h1 + """
<div id="n-t" class="ttl" style="top:320px;font-size:120px">LEI 10.931/2004</div>
<div id="n-s" class="ttl" style="top:450px;font-size:72px">CADA OBRA COM SEU DINHEIRO</div>
<div id="n-v" class="ttl" style="top:650px;font-size:140px;color:#FBBF24">É OPCIONAL</div>""" + note("n-nt", 540, "chama-se patrimônio de afetação:<br>pergunte antes de comprar")
    j = (j1 + jb + hide("n-t", "n-s", "n-v", "n-nt") + blur_in("#n-t", a + .3) + blur_in("#n-s", ts - .2) + stamp_in("#n-v", to - .12) + fade("#n-nt", ts + .5, .95))
    return h, j, media

# 13 — moral + pergunta
def s13(c):
    a, b = c.a, c.b; tu = c.wt("cair", a); tc = c.wt("dia", tu); tq = c.wt("Você", tc)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + """
<div id="o-q1" class="ttl" style="top:340px;font-size:84px">SÓ CRESCE PRA NÃO CAIR?</div>
<div id="o-q2" class="ttl" style="top:440px;font-size:170px;color:#FBBF24">UM DIA CAI</div>
<div id="o-p1" class="ttl" style="top:340px;font-size:112px">VOCÊ COMPRARIA</div>
<div id="o-p2" class="ttl" style="top:465px;font-size:150px;color:#FBBF24">NA PLANTA?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>"""
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .05) + pop("#o-q2", tc - .2) +
         out("#o-q1", tq - .3) + out("#o-q2", tq - .3) + blur_in("#o-p1", tq - .05) + pop("#o-p2", c.wt("planta", tq) - .1) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.0:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
