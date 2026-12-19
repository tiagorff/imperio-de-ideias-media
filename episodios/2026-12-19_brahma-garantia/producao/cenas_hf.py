# EP27 — Brahma, Garantia e o sonho da Anheuser-Busch (MODO FILME v2)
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



CARD = '''<div class="ptag">{lbl}</div><div style="position:relative;height:282px;margin-top:14px">{inner}{bars}</div>'''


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

def card(pre, top, inner=""):
    """carta com três linhas tarjadas (#pre-r0..2); inner = as linhas escritas por baixo"""
    bars = "".join(f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*94}px;width:{w}px;height:84px"></div>' for k, w in enumerate((560, 632, 470)))
    return (f'<div style="position:absolute;left:190px;top:{top}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            + CARD.format(lbl=LBL, inner=inner, bars=bars) + '</div></div>')

def hide(*ids):
    return 'tl.set([' + ",".join(f'"#{i}"' for i in ids) + '],{opacity:0},0);'


BOX = 'background:rgba(5,6,10,.6);padding:4px 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px'
def note(id_, top, txt):
    return f'<div id="{id_}" class="note" style="top:{top}px;line-height:1.5"><span style="{BOX}">{txt}</span></div>'

# cartão do loop aberto: o sonho do chefe, tarjado até o clímax
LBL = "O SONHO, SEGUNDO TELLES:"
ROWS = (("COMPRAR A", 400), ("ANHEUSER-BUSCH", 600))
def card(pre, top, reveal=False):
    inner = "".join(f'<div data-layout-ignore style="position:absolute;left:0;top:{k*104}px;height:94px;line-height:100px;white-space:nowrap">'
                    f'<span style="font-family:Bebas;font-size:92px;letter-spacing:.02em;color:{"#7F1D1D" if k == 1 else "#1B1F27"};vertical-align:middle">{n}</span></div>'
                    for k, (n, w) in enumerate(ROWS)) if reveal else ""
    bars = "".join(f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*104+5}px;width:{w}px;height:84px"></div>'
                   for k, (n, w) in enumerate(ROWS))
    return (f'<div style="position:absolute;left:200px;top:{top}px;width:680px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:200px;margin-top:14px">{inner}{bars}</div></div></div>')

CHAPTERS = [(1, 2, "PRÓLOGO", "BRAHMA"), (3, 4, "01  O BANCO", "RIO, 1971"),
            (5, 6, "02  A CERVEJA", "1989"), (7, 9, "03  A VIRADA", "1997–1999"),
            (10, 11, "04  O SONHO", "2008"), (12, 12, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *Brahma*", 2), ("foi comprada", 2), ("por *banqueiros*", 2), ("que não entendiam", 3), ("nada de *cerveja*.", 3)],
 2: [("E o novo *chefe*", 4), ("tinha um *sonho*", 3), ("que contava *rindo*.", 3)],
 3: [("Em *1971*,", 4), ("*Jorge Paulo Lemann*", 3), ("abre a corretora", 3), ("*Garantia*,", 1), ("no Rio.", 2)],
 4: [("*Marcel Telles*", 2), ("e *Beto Sicupira*", 3), ("viram *sócios*.", 2)],
 5: [("Em *1989*,", 4), ("eles compram", 2), ("a *Brahma*,", 2), ("que *perdia mercado*.", 3)],
 6: [("Telles larga o *banco*", 4), ("pra comandar", 2), ("a *cervejaria*:", 2), ("corta *custos*", 2), ("e paga *bônus*", 3), ("por *meta*.", 2)],
 7: [("Mas aqui", 2), ("a história *vira*.", 3), ("A *crise asiática*", 3), ("custa ao Garantia", 3), ("*US$ 110 milhões*.", 6)],
 8: [("Em *1998*,", 4), ("o banco", 2), ("é *vendido*.", 2), ("A cerveja *fica*.", 3)],
 9: [("Em *1999*,", 4), ("a Brahma se une", 4), ("à *Antarctica*.", 2), ("Nasce a *Ambev*.", 3)],
 10: [("E o *sonho*?", 3), ("Segundo Telles:", 2), ("um dia, comprar", 3), ("a *Anheuser-Busch*,", 2), ("dona da *Budweiser*.", 3)],
 11: [("Em *2008*,", 5), ("já com os belgas", 4), ("da *Interbrew*,", 2), ("compram:", 1), ("*US$ 52 bilhões*.", 6)],
 12: [("O banco foi vendido.", 4), ("O *sonho*, não.", 3), ("Que sonho seu", 3), ("você conta *rindo*?", 3)],
}

# 1 — GANCHO / CAPA: marca + tensão desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tn = c.wt("nada", a)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:230px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:296px;opacity:.95">A ORIGEM DA AMBEV · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:345px;font-size:250px">BRAHMA</div>
<div id="a-t0" class="ttl" style="top:590px;font-size:90px">COMPRADA POR</div>
<div id="a-t2" class="ttl" style="top:685px;font-size:140px;color:#FBBF24">BANQUEIROS</div>
<div id="a-t3" class="ttl" style="top:840px;font-size:70px">SEM ENTENDER DE CERVEJA</div>"""
    tb = c.wt("banqueiros", a)
    j = (j1 + jb + hide("a-t3") + blur_in("#a-t3", tn - .2) +
         f'tl.to("#a-t2",{{scale:1.05,duration:.18,ease:"power2.out"}},{tb-.05:.3f});' +
         f'tl.to("#a-t2",{{scale:1,duration:.3,ease:"power2.inOut"}},{tb+.15:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: o sonho, tarjado
def s2(c):
    a, b = c.a, c.b; ts = c.wt("sonho", a); tr = c.wt("rindo", ts)
    media, hb, jb = bg("b", "sonho", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + """
<div id="b-t" class="ttl" style="top:310px;font-size:110px">O NOVO CHEFE</div>
""" + card("b", 450) + """
<div id="b-t2" class="ttl" style="top:790px;font-size:110px;color:#FBBF24">ELE CONTAVA RINDO</div>"""
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05) +
         f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{ts-.25:.3f});' +
         pop("#b-t2", tr - .15, 1.2))
    return h, j, media

# 3 — 1971: a corretora
def s3(c):
    a, b = c.a, c.b; tj = c.wt("Jorge", a); tg = c.wt("Garantia", tj); tr = c.wt("Rio", tg)
    media, hb, jb = bg("c", "corretora", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + """
<div id="c-y" class="ttl" style="top:300px;font-size:150px"><span id="c-yn">1965</span></div>
<div id="c-n" class="ttl" style="top:455px;font-size:96px">JORGE PAULO LEMANN</div>
<div id="c-s" class="ttl" style="top:560px;font-size:84px">ABRE A CORRETORA</div>
<div id="c-v" class="ttl" style="top:665px;font-size:160px;color:#FBBF24">GARANTIA</div>""" + note("c-o", 830, "Rio de Janeiro")
    h = letters(h, "JORGE PAULO LEMANN")
    j = (j1 + jb + count("c-yn", a + .05, 1965, 1971, .8).replace("toLocaleString('pt-BR')", "toString()") +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.03,ease:"expo.out"}},{tj-.1:.3f});' +
         hide("c-s", "c-o", "c-v") + blur_in("#c-s", tg - .55) + pop("#c-v", tg - .1) + fade("#c-o", tr - .2, .97))
    return h, j, media

# 4 — os sócios
def s4(c):
    a, b = c.a, c.b; tb = c.wt("Beto", a); ts = c.wt("sócios", tb)
    media, hb, jb = bg("d", "socios", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + """
<div id="d-1" class="ttl" style="top:320px;font-size:120px">MARCEL TELLES</div>
<div id="d-2" class="ttl" style="top:445px;font-size:120px">BETO SICUPIRA</div>
<div id="d-3" class="ttl" style="top:580px;font-size:130px;color:#FBBF24">VIRAM SÓCIOS</div>"""
    j = (j1 + jb + slide("#d-w", a) + hide("d-2", "d-3") + blur_in("#d-1", a + .02) + blur_in("#d-2", tb - .15) + stamp_in("#d-3", ts - .2))
    return h, j, media

# 5 — 1989: compram a Brahma
def s5(c):
    a, b = c.a, c.b; tc = c.wt("compram", a); tb = c.wt("Brahma", tc); tp = c.wt("perdia", tb)
    media, hb, jb = bg("e", "cervejaria", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + """
<div id="e-y" class="ttl" style="top:300px;font-size:150px"><span id="e-yn">1971</span></div>
<div id="e-1" class="ttl" style="top:450px;font-size:90px">COMPRAM A</div>
<div id="e-2" class="ttl" style="top:535px;font-size:220px;color:#FBBF24">BRAHMA</div>
<div style="position:absolute;left:0;top:800px;width:1080px;text-align:center"><div id="e-s" class="stamp" data-layout-allow-occlusion style="display:inline-block;rotate:-5deg;font-size:76px">PERDIA MERCADO</div></div>""" + note("e-o", 980, "compra feita pelos sócios do Garantia")
    j = (j1 + jb + whip("#e-w", a) + count("e-yn", a + .05, 1971, 1989, .8).replace("toLocaleString('pt-BR')", "toString()") +
         hide("e-1", "e-2", "e-s", "e-o") + blur_in("#e-1", tc - .2) + pop("#e-2", tb - .1, 1.25) + stamp_in("#e-s", tp - .1) + fade("#e-o", tc - .1, .97))
    return h, j, media

# 6 — Telles na cervejaria
def s6(c):
    a, b = c.a, c.b; tc = c.wt("cervejaria", a); tk = c.wt("custos", tc); tm = c.wt("bônus", tk)
    media, hb, jb = bg("f", "fabrica", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + """
<div id="f-1" class="ttl" style="top:315px;font-size:88px">TELLES LARGA O BANCO</div>
<div id="f-2" class="ttl" style="top:410px;font-size:88px">E VAI PARA A FÁBRICA</div>
<div id="f-3" class="ttl" style="top:545px;font-size:120px">− CUSTOS</div>
<div id="f-4" class="ttl" style="top:675px;font-size:108px;color:#FBBF24">+ BÔNUS POR META</div>""" + note("f-o", 815, "aos 39 anos")
    j = (j1 + jb + hide("f-2", "f-3", "f-4", "f-o") + blur_in("#f-1", a + .05) + blur_in("#f-2", tc - .5) + fade("#f-o", tc, .97) +
         stamp_in("#f-3", tk - .25) + pop("#f-4", tm - .15))
    return h, j, media

# 7 — RE-GANCHO + crise asiática
def s7(c):
    a, b = c.a, c.b; tc = c.wt("crise", a); tz = c.wt("cento", tc)
    media, hb, jb = bg("g", "crise", a, b)
    h1, j1 = fx("g", a, leak=False)
    h = hb + h1 + """
<div id="g-q1" class="ttl" style="top:360px;font-size:130px">MAS AQUI</div>
<div id="g-q2" class="ttl" style="top:490px;font-size:120px;color:#FBBF24">A HISTÓRIA VIRA</div>
<div id="g-1" class="ttl" style="top:315px;font-size:120px">CRISE ASIÁTICA</div>
<div id="g-2" class="ttl" style="top:450px;font-size:210px;color:#FBBF24">US$ <span id="g-n">0</span></div>
<div id="g-3" class="ttl" style="top:665px;font-size:96px">MILHÕES DE PERDA</div>""" + note("g-o", 790, "prejuízo do Garantia em 1997")
    j = (j1 + jb + hide("g-1", "g-2", "g-3", "g-o") + blur_in("#g-q1", a + .02) + pop("#g-q2", c.wt("vira", a) - .2) +
         out("#g-q1", tc - .3) + out("#g-q2", tc - .3) + blur_in("#g-1", tc - .05) +
         pop("#g-2", tz - .15) + count("g-n", tz - .15, 0, 110, .9) + blur_in("#g-3", c.wt("milhões", tz) - .1) + fade("#g-o", tz + .4, .97))
    return h, j, media

# 8 — 1998: banco vendido, a cerveja fica (virada em laranja)
def s8(c):
    a, b = c.a, c.b; tv = c.wt("vendido", a); tf = c.wt("cerveja", tv)
    media, hb, jb = bg("h", "venda", a, b)
    h1, j1 = fx("h", a)
    h = hb + h1 + """
<div id="h-y" class="ttl" style="top:300px;font-size:150px">1998</div>
<div id="h-1" class="ttl" style="top:450px;font-size:120px">BANCO VENDIDO</div>""" + note("h-o", 580, "ao Credit Suisse First Boston, por US$ 675 milhões") + """
<div id="h-2" class="ttl" style="top:720px;font-size:150px;color:#FF6B35">A CERVEJA FICA</div>"""
    j = (j1 + jb + hide("h-1", "h-o", "h-2") + blur_in("#h-y", a + .05) + stamp_in("#h-1", tv - .15) + fade("#h-o", tv + .3, .97) + pop("#h-2", tf - .1, 1.3))
    return h, j, media

# 9 — 1999: nasce a Ambev
def s9(c):
    a, b = c.a, c.b; tb = c.wt("Brahma", a); tt = c.wt("Antarctica", tb); tm = c.wt("Ambev", tt)
    media, hb, jb = bg("i", "fusao", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + """
<div id="i-y" class="ttl" style="top:300px;font-size:150px">1999</div>
<div id="i-1" class="ttl" style="top:450px;font-size:96px">BRAHMA + ANTARCTICA</div>
<div id="i-2" class="ttl" style="top:560px;font-size:260px;color:#FBBF24">AMBEV</div>"""
    j = (j1 + jb + hide("i-1", "i-2") + blur_in("#i-y", a + .05) + blur_in("#i-1", tb - .2) + pop("#i-2", tm - .1, 1.3))
    return h, j, media

# 10 — CLÍMAX: o sonho, revelado
def s10(c):
    a, b = c.a, c.b; tc = c.wt("comprar", a); ta = c.wt("Anheuser", tc); tw = c.wt("Budweiser", ta)
    media, hb, jb = bg("j", "eua", a, b)
    h1, j1 = fx("j", a, leak=False)
    h = hb + h1 + '<div id="j-y" class="ttl" style="top:300px;font-size:130px">E O SONHO?</div>' + card("j", 450, reveal=True) + """
<div id="j-b" class="ttl" style="top:790px;font-size:110px;color:#FBBF24">DONA DA BUDWEISER</div>""" + note("j-n", 920, "relato de Telles no livro Sonho Grande")
    rv = lambda k, t: f'tl.to("#j-r{k}",{{scaleX:0,duration:.35,ease:"power3.inOut"}},{t:.3f});'
    j = (j1 + jb + hide("j-b", "j-n") + blur_in("#j-y", a + .05) +
         f'tl.fromTo("#j-card",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"expo.out"}},{a+.5:.3f});' +
         rv(0, tc - .15) + rv(1, ta - .15) + fade("#j-n", ta + .3, .97) + pop("#j-b", tw - .1) +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{ta+.2:.3f});' + f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{ta+.4:.3f});')
    return h, j, media

# 11 — 2008: US$ 52 bilhões
def s11(c):
    a, b = c.a, c.b; ti = c.wt("Interbrew", a); tz = c.wt("cinquenta", ti)
    media, hb, jb = bg("k", "compra", a, b)
    h1, j1 = fx("k", a)
    h = hb + h1 + """
<div id="k-y" class="ttl" style="top:300px;font-size:150px"><span id="k-yn">1999</span></div>
<div id="k-1" class="ttl" style="top:450px;font-size:84px">JÁ UNIDA À INTERBREW</div>
<div id="k-2" class="ttl" style="top:545px;font-size:230px;color:#FBBF24">US$ <span id="k-n">0</span></div>
<div id="k-3" class="ttl" style="top:775px;font-size:110px">BILHÕES</div>""" + note("k-o", 895, "InBev = Ambev + Interbrew (2004)")
    j = (j1 + jb + count("k-yn", a + .05, 1999, 2008, .8).replace("toLocaleString('pt-BR')", "toString()") +
         hide("k-1", "k-2", "k-3", "k-o") + blur_in("#k-1", ti - .3) + fade("#k-o", ti + .2, .97) +
         pop("#k-2", tz - .15) + count("k-n", tz - .15, 0, 52, 1.0) + blur_in("#k-3", c.wt("bilhões", tz) - .1))
    return h, j, media

# 12 — moral + pergunta
def s12(c):
    a, b = c.a, c.b; ts = c.wt("sonho", a + .5); tq = c.wt("Que", ts); tr = c.wt("rindo", tq)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + """
<div id="o-q1" class="ttl" style="top:340px;font-size:88px">O BANCO FOI VENDIDO.</div>
<div id="o-q2" class="ttl" style="top:450px;font-size:150px;color:#FBBF24">O SONHO, NÃO.</div>
<div id="o-p1" class="ttl" style="top:340px;font-size:120px">QUE SONHO SEU</div>
<div id="o-p2" class="ttl" style="top:465px;font-size:110px">VOCÊ CONTA</div>
<div id="o-p3" class="ttl" style="top:580px;font-size:170px;color:#FBBF24">RINDO?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>"""
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2", "o-p3") + blur_in("#o-q1", a + .05) + pop("#o-q2", ts - .2) +
         out("#o-q1", tq - .27) + out("#o-q2", tq - .27) + blur_in("#o-p1", tq - .02) + blur_in("#o-p2", c.wt("conta", tq) - .15) + pop("#o-p3", tr - .15) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
