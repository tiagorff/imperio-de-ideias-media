# EP37 — Embraer x Boeing: o acordo que não saiu (MODO FILME v2)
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


def stampbox(id_, top, txt, size=100, rot=-4, gold=False):
    g = ";color:#FBBF24;border-color:#FBBF24" if gold else ""
    return (f'<div style="position:absolute;left:120px;top:{top}px;width:768px;text-align:center"><div id="{id_}" class="stamp" data-layout-allow-occlusion '
            f'style="position:relative;display:inline-block;rotate:{rot}deg;font-size:{size}px{g}">{txt}</div></div>')

def T(id_, top, size, txt, color=None):
    return f'<div id="{id_}" class="ttl" style="top:{top}px;font-size:{size}px{";color:"+color if color else ""}">{txt}</div>'
G, O = "#FBBF24", "#FF6B35"

def yearcount(id_, t, v0, v1, d):
    return count(id_, t, v0, v1, d).replace("toLocaleString('pt-BR')", "toString()")

DIM = '<div style="position:absolute;left:0;top:230px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>'
def lt(sel, t, st=.045):
    return f'tl.fromTo("{sel} .l",{{opacity:0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:{st},ease:"power2.out"}},{t:.3f});'

def unbar(pre, k, t):
    return f'tl.to("#{pre}-r{k}",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{t:.3f});'



# cartão do loop aberto: o preço da desistência, tarjado até o clímax
LBL = "O PREÇO DA DESISTÊNCIA:"
NAMES = [("US$ 150 MILHÕES", "PAGOS PELA BOEING À EMBRAER"), ("SETEMBRO DE 2024", "ACORDO ENCERRA A ARBITRAGEM")]
def card(pre, top, reveal=()):
    rows = ""
    for k, (n, s) in enumerate(NAMES):
        inner = (f'<div data-layout-ignore style="position:absolute;left:0;top:{k*116}px;height:104px;white-space:nowrap">'
                 f'<div style="font-family:Bebas;font-size:66px;line-height:66px;color:#1B1F27">{n}</div>'
                 f'<div style="font-family:MontXB;font-size:26px;line-height:34px;letter-spacing:2px;color:#7C2D12">{s}</div></div>') if k in reveal else ""
        rows += inner + f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*116+4}px;width:{(560, 600)[k]}px;height:96px"></div>'
    return (f'<div style="position:absolute;left:190px;top:{top}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:222px;margin-top:16px">{rows}</div></div></div>')


CHAPTERS = [(1, 2, "PRÓLOGO", "BOEING × EMBRAER"), (3, 4, "01  A ESTATAL", "1969"), (5, 7, "02  A VIRADA", "1990–2000"),
            (8, 8, "03  A OFERTA", "2018"), (9, 11, "04  A RUPTURA", "2020–2024"), (12, 13, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *Boeing* assinou", 3), ("para comprar a aviação", 4), ("comercial da *Embraer*.", 3), ("E *desistiu*.", 2)],
 2: [("Anos depois,", 2), ("essa desistência", 2), ("ganhou um *preço*.", 3), ("Guarde isso.", 2)],
 3: [("Em *1969*,", 7), ("o governo cria", 3), ("a *Embraer*,", 2), ("uma estatal.", 2)],
 4: [("Primeiro avião:", 2), ("o *Bandeirante*,", 2), ("do time de", 3), ("*Ozires Silva*.", 2)],
 5: [("Nos anos *90*,", 3), ("a Embraer fica", 3), ("à beira da *falência*.", 4)],
 6: [("Em *94*,", 4), ("é *privatizada*.", 2), ("E aposta", 2), ("num *jato regional*.", 3)],
 7: [("Dá certo.", 2), ("A Embraer vira", 3), ("a *3ª maior*", 3), ("do mundo", 2), ("em aviões civis.", 3)],
 8: [("Em *2018*,", 5), ("a Boeing quer", 3), ("*80%*", 3), ("da aviação comercial,", 3), ("por *US$ 4,2 bilhões*.", 7)],
 9: [("E aqui", 2), ("a história *vira*.", 3), ("Abril de *2020*,", 3), ("pandemia:", 1), ("a Boeing *rompe*.", 3)],
 10: [("Alega condições", 2), ("não cumpridas.", 2), ("A Embraer chama", 3), ("de *pretexto*", 2), ("e vai à *arbitragem*.", 4)],
 11: [("Setembro de *2024*:", 5), ("a Boeing paga", 3), ("*US$ 150 milhões*", 6), ("para encerrar a briga.", 4)],
 12: [("A Embraer segue", 3), ("*independente*.", 1)],
 13: [("O acordo que não saiu", 5), ("também teve *preço*.", 3), ("Você venderia", 2), ("a *Embraer*?", 2)],
}

# 1 — GANCHO / CAPA: Boeing + Embraer + "e desistiu" no quadro 0
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:312px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t0", 345, 150, "BOEING")
         + '<div class="tag" style="top:500px">IA COMPRAR A AVIAÇÃO COMERCIAL DA</div>' + T("a-t1", 545, 190, "EMBRAER", G)
         + stampbox("a-s", 770, "E DESISTIU", 100))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: a desistência ganhou um preço (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tp = c.wt("preço", a)
    media, hb, jb = bg("b", "pergunta", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 300, 96, "ANOS DEPOIS") + T("b-t2", 400, 110, "GANHOU UM PREÇO", G) + card("b", 600)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05) + pop("#b-t2", tp - .3, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.4:.3f});')
    return h, j, media

# 3 — 1969: o governo cria a Embraer, estatal
def s3(c):
    a, b = c.a, c.b; tg = c.wt("governo", a); te = c.wt("estatal", tg)
    media, hb, jb = bg("c", "estatal", a, b)
    h1, j1 = fx("c", a)
    h = (hb + h1 + T("c-0", 300, 150, '<span id="c-n">1960</span>') + letters(T("c-1", 470, 140, "EMBRAER", G), "EMBRAER")
         + T("c-2", 630, 96, "UMA ESTATAL") + note("c-o", 750, "criada por decreto em 19 de agosto de 1969, em São José dos Campos (SP)"))
    j = (j1 + jb + slide("#c-w", a) + pop("#c-0", a + .05, 1.1) + yearcount("c-n", a + .1, 1960, 1969, 1.4) + hide("c-2", "c-o")
         + lt("#c-1", tg) + blur_in("#c-2", te - .2) + fade("#c-o", te + .4, .97))
    return h, j, media

# 4 — Bandeirante, do time de Ozires Silva
def s4(c):
    a, b = c.a, c.b; tb = c.wt("Bandeirante", a); to = c.wt("Ozires", tb)
    media, hb, jb = bg("d", "bandeirante", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-0", 300, 90, "PRIMEIRO AVIÃO") + letters(T("d-1", 400, 140, "BANDEIRANTE", G), "BANDEIRANTE")
         + T("d-2", 570, 76, "DO TIME DE OZIRES SILVA") + note("d-o", 680, "turboélice nascido de um projeto do CTA, o centro técnico da Aeronáutica"))
    j = (j1 + jb + whip("#d-w", a) + blur_in("#d-0", a + .05) + hide("d-2", "d-o") + lt("#d-1", tb - .1, .04)
         + blur_in("#d-2", to - .3) + fade("#d-o", to + .5, .97))
    return h, j, media

# 5 — anos 90: à beira da falência
def s5(c):
    a, b = c.a, c.b; tf = c.wt("beira", a)
    media, hb, jb = bg("e", "falencia", a, b)
    h1, j1 = fx("e", a)
    h = (hb + h1 + T("e-0", 300, 170, "ANOS 90") + stampbox("e-s", 520, "À BEIRA DA FALÊNCIA", 84)
         + note("e-o", 700, "crise financeira no início da década"))
    j = (j1 + jb + slide("#e-w", a) + pop("#e-0", a + .05, 1.15) + hide("e-s", "e-o") + stamp_in("#e-s", tf - .1) + fade("#e-o", tf + .6, .97))
    return h, j, media

# 6 — 1994: privatizada; aposta no jato regional
def s6(c):
    a, b = c.a, c.b; tp = c.wt("privatizada", a); tj = c.wt("jato", tp)
    media, hb, jb = bg("f", "jato", a, b)
    h1, j1 = fx("f", a)
    h = (hb + h1 + T("f-0", 300, 96, "DEZEMBRO DE 1994") + letters(T("f-1", 410, 140, "PRIVATIZADA", G), "PRIVATIZADA")
         + T("f-2", 580, 84, "APOSTA: JATO REGIONAL") + note("f-o", 690, "o ERJ 145, entregue a partir de 1996"))
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-0", a + .05) + hide("f-2", "f-o") + lt("#f-1", tp - .15, .04)
         + blur_in("#f-2", tj - .3) + fade("#f-o", tj + .5, .97))
    return h, j, media

# 7 — dá certo: 3ª maior do mundo em aviões civis
def s7(c):
    a, b = c.a, c.b; tt = c.wt("terceira", a); tc = c.wt("civis", tt)
    media, hb, jb = bg("g", "sucesso", a, b)
    h1, j1 = fx("g", a)
    h = (hb + h1 + T("g-0", 300, 110, "DÁ CERTO") + T("g-1", 420, 210, "3ª MAIOR", G) + T("g-2", 640, 76, "DO MUNDO EM AVIÕES CIVIS")
         + note("g-o", 750, "atrás de Boeing e Airbus"))
    j = (j1 + jb + slide("#g-w", a) + pop("#g-0", a + .05, 1.1) + hide("g-1", "g-2", "g-o") + pop("#g-1", tt - .2, 1.25)
         + blur_in("#g-2", tt + .6) + fade("#g-o", tc - .2, .97))
    return h, j, media

# 8 — 2018: Boeing quer 80% da aviação comercial por US$ 4,2 bi
def s8(c):
    a, b = c.a, c.b; to = c.wt("oitenta", a); tq = c.wt("quatro", to)
    media, hb, jb = bg("h", "oferta", a, b)
    h1, j1 = fx("h", a)
    h = (hb + h1 + T("h-0", 300, 92, "2018: A BOEING QUER") + T("h-1", 420, 210, '<span id="h-n">0</span>%', G)
         + T("h-2", 640, 76, "DA AVIAÇÃO COMERCIAL") + stampbox("h-s", 750, "US$ 4,2 BILHÕES", 96) + note("h-o", 920, "acordo assinado no início de 2019"))
    j = (j1 + jb + whip("#h-w", a) + blur_in("#h-0", a + .05) + hide("h-1", "h-2", "h-s", "h-o") + pop("#h-1", to - .2, 1.2)
         + count("h-n", to - .15, 0, 80, .8) + blur_in("#h-2", to + .9) + stamp_in("#h-s", tq - .05) + fade("#h-o", tq + 1.4, .97))
    return h, j, media

# 9 — RE-GANCHO: e aqui a história vira; abril de 2020, a Boeing rompe
def s9(c):
    a, b = c.a, c.b; tv = c.wt("vira", a); ta = c.wt("Abril", tv); tr = c.wt("rompe", ta)
    media, hb, jb = bg("i", "pandemia", a, b)
    h1, j1 = fx("i", a, leak=False)
    h = (hb + h1 + T("i-1", 300, 96, "E AQUI") + T("i-2", 400, 130, "A HISTÓRIA VIRA", O)
         + '<div id="i-3" class="tag" style="top:580px">ABRIL DE 2020 · PANDEMIA</div>' + stampbox("i-s", 650, "A BOEING ROMPE", 100))
    j = (j1 + jb + hide("i-2", "i-3", "i-s") + blur_in("#i-1", a + .05) + pop("#i-2", tv - .3, 1.3)
         + blur_in("#i-3", ta - .1) + stamp_in("#i-s", tr - .1))
    return h, j, media

# 10 — versões: condições não cumpridas × pretexto; arbitragem
def s10(c):
    a, b = c.a, c.b; te = c.wt("Embraer", a); tp = c.wt("pretexto", te); tb = c.wt("arbitragem", tp)
    media, hb, jb = bg("k", "arbitragem", a, b, clip=1.2)
    h1, j1 = fx("k", a)
    h = (hb + h1 + T("k-0", 300, 84, "A BOEING ALEGA:") + T("k-1", 390, 72, "CONDIÇÕES NÃO CUMPRIDAS")
         + T("k-2", 510, 84, "A EMBRAER RESPONDE:") + T("k-3", 600, 120, "PRETEXTO", G) + stampbox("k-s", 760, "ARBITRAGEM", 96))
    j = (j1 + jb + slide("#k-w", a) + blur_in("#k-0", a + .05) + blur_in("#k-1", a + .5) + hide("k-2", "k-3", "k-s")
         + blur_in("#k-2", te - .3) + pop("#k-3", tp - .15, 1.2) + stamp_in("#k-s", tb - .1))
    return h, j, media

# 11 — CLÍMAX: setembro de 2024, US$ 150 milhões (cartão destarjado)
def s11(c):
    a, b = c.a, c.b; tc = c.wt("cento", a); te = c.wt("encerrar", tc)
    media, hb, jb = bg("l", "pagamento", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + T("l-0", 300, 110, "A BOEING PAGA") + card("l", 450, reveal=(0, 1)) + note("l-o", 850, "valor informado pela Embraer em comunicado à SEC")
    j = (j1 + jb + whip("#l-w", a) + blur_in("#l-0", a + .05) + hide("l-o")
         + f'tl.fromTo("#l-card",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a+.2:.3f});'
         + unbar("l", 0, tc - .1) + unbar("l", 1, te - .2)
         + f'tl.to("#l-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{te+.5:.3f});tl.to("#l-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{te+.7:.3f});'
         + fade("#l-o", te + .9, .97))
    return h, j, media

# 12 — a Embraer segue independente
def s12(c):
    a, b = c.a, c.b; ti = c.wt("independente", a)
    media, hb, jb = bg("m", "decolagem", a, b)
    h1, j1 = fx("m", a)
    h = hb + h1 + T("m-0", 300, 120, "A EMBRAER") + T("m-1", 430, 120, "SEGUE INDEPENDENTE", G)
    j = j1 + jb + slide("#m-w", a) + blur_in("#m-0", a + .05) + hide("m-1") + pop("#m-1", ti - .3, 1.15)
    return h, j, media

# 13 — síntese + pergunta
def s13(c):
    a, b = c.a, c.b; tt = c.wt("também", a); tv = c.wt("Você", tt); te = c.wt("Embraer", tv)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 310, 84, "O ACORDO QUE NÃO SAIU") + T("o-2", 410, 96, "TAMBÉM TEVE PREÇO") + T("o-3", 590, 96, "VOCÊ VENDERIA")
         + T("o-4", 700, 150, "A EMBRAER?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3", "o-4") + blur_in("#o-2", tt - .15) + blur_in("#o-3", tv - .1) + pop("#o-4", te - .3, 1.15)
         + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
