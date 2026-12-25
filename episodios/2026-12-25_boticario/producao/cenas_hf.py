# EP33 — O Boticário: os frascos do Silvio Santos (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo (marca só em texto).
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


# cartão do loop aberto: quantos frascos ele comprou, tarjado até o clímax
LBL = "FRASCOS COMPRADOS DO SILVIO:"
def card(pre, top, reveal=False):
    inner = ('<div data-layout-ignore style="position:absolute;left:0;top:0;height:140px;line-height:150px;white-space:nowrap;'
             'font-family:Bebas;font-size:120px;letter-spacing:.02em;color:#7C2D12">70.000</div>') if reveal else ""
    bars = f'<div id="{pre}-r0" class="redact" data-layout-ignore style="left:0;top:2px;width:612px;height:134px"></div>'
    return (f'<div style="position:absolute;left:190px;top:{top}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:140px;margin-top:14px">{inner}{bars}</div></div></div>')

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

CHAPTERS = [(1, 2, "PRÓLOGO", "O BOTICÁRIO"), (3, 7, "01  A FARMÁCIA", "1977"), (8, 11, "02  OS FRASCOS", "FIM DOS ANOS 70"),
            (12, 13, "03  A EXPANSÃO", "1980–HOJE"), (14, 14, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("O primeiro perfume", 3), ("d'*O Boticário*", 2), ("saiu em frascos", 3), ("do *Silvio Santos*.", 3)],
 2: [("E a quantidade", 3), ("que ele comprou", 3), ("parecia *loucura*", 2), ("para uma farmácia.", 3)],
 3: [("Curitiba, *1977*.", 7), ("O farmacêutico", 2), ("*Miguel Krigsner*", 2), ("abre uma farmácia", 3), ("de manipulação.", 2)],
 4: [("O capital:", 2), ("cerca de *US$ 3 mil*,", 5), ("emprestados de um tio.", 4)],
 5: [("Segundo ele,", 2), ("tinha dia em que", 4), ("o caixa fechava", 3), ("com *cinco receitas*.", 3)],
 6: [("Numa batedeira,", 2), ("passa a fazer *cremes*", 4), ("para os clientes.", 3)],
 7: [("Faltava um perfume.", 3), ("E faltavam *frascos*.", 3)],
 8: [("E aqui", 2), ("a história *vira*.", 3)],
 9: [("*Silvio Santos*", 2), ("tinha desistido", 2), ("de lançar uma marca", 4), ("de perfumes.", 2), ("E queria vender", 3), ("os *vidros*.", 2)],
 10: [("Krigsner compra *tudo*:", 3), ("*70 mil frascos*", 3), ("em forma de ânfora,", 4), ("pagos em parcelas.", 3)],
 11: [("Neles nasce", 2), ("o *Acqua Fresca*,", 3), ("o primeiro perfume", 3), ("da marca.", 2)],
 12: [("Depois, uma loja", 3), ("no *aeroporto*.", 2), ("Em *1980*,", 2), ("a primeira franquia,", 3), ("em Brasília.", 2)],
 13: [("Hoje são quase", 3), ("*4 mil lojas*:", 3), ("a maior rede", 3), ("de beleza *do mundo*,", 4), ("segundo a Euromonitor.", 3)],
 14: [("Uma sobra de estoque", 4), ("virou um *império*.", 3), ("Você teria comprado", 3), ("os *70 mil*?", 3)],
}

# 1 — GANCHO / CAPA: marca + Silvio Santos no quadro 0
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:308px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 358, 160, "O BOTICÁRIO", G)
         + T("a-t0", 540, 80, "O 1º PERFUME SAIU EM") + T("a-t2", 640, 80, "FRASCOS QUE ERAM DO") + stampbox("a-s", 760, "SILVIO SANTOS", 96))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: quantos frascos (tarjado)
def s2(c):
    a, b = c.a, c.b; tq = c.wt("quantidade", a); tl_ = c.wt("loucura", tq)
    media, hb, jb = bg("b", "pilha", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 310, 96, "QUANTOS ELE COMPROU?") + T("b-t2", 430, 110, "PARECIA LOUCURA", G) + card("b", 620)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", tq - .1) + pop("#b-t2", tl_ - .1, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tl_+.3:.3f});')
    return h, j, media

# 3 — personagem: Curitiba 1977, Miguel Krigsner, farmácia de manipulação
def s3(c):
    a, b = c.a, c.b; tm = c.wt("Miguel", a); tf = c.wt("farmácia", tm)
    media, hb, jb = bg("c", "farmacia", a, b)
    h1, j1 = fx("c", a)
    h = (hb + h1 + T("c-0", 300, 130, 'CURITIBA, <span id="c-n">1970</span>') + letters(T("c-1", 460, 120, "MIGUEL KRIGSNER", G), "MIGUEL KRIGSNER")
         + T("c-2", 600, 80, "FARMÁCIA DE MANIPULAÇÃO") + note("c-o", 710, "farmacêutico, abre o próprio negócio em 1977"))
    j = (j1 + jb + slide("#c-w", a) + blur_in("#c-0", a + .05) + yearcount("c-n", a + .1, 1970, 1977, 1.2) + hide("c-2", "c-o")
         + f'tl.fromTo("#c-1 .l",{{opacity:0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:.045,ease:"power2.out"}},{tm-.1:.3f});'
         + blur_in("#c-2", tf - .15) + fade("#c-o", tm + .9, .97))
    return h, j, media

# 4 — o capital: cerca de US$ 3 mil, emprestados de um tio
def s4(c):
    a, b = c.a, c.b; tt = c.wt("três", a); ttio = c.wt("emprestados", tt)
    media, hb, jb = bg("d", "capital", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-1", 300, 110, "O CAPITAL") + T("d-2", 440, 190, 'US$ <span id="d-n">0</span> MIL', G)
         + T("d-3", 660, 84, "EMPRESTADOS DE UM TIO") + note("d-o", 780, "cerca de · segundo perfil de Krigsner (2015)"))
    j = (j1 + jb + whip("#d-w", a) + blur_in("#d-1", a + .05) + hide("d-2", "d-3", "d-o") + pop("#d-2", tt - .1, 1.15)
         + yearcount("d-n", tt - .1, 0, 3, .6) + blur_in("#d-3", ttio - .15) + fade("#d-o", tt + .5, .97))
    return h, j, media

# 5 — o caixa com cinco receitas (fala atribuída)
def s5(c):
    a, b = c.a, c.b; tc = c.wt("caixa", a); t5 = c.wt("cinco", tc)
    media, hb, jb = bg("e", "caixa", a, b)
    h1, j1 = fx("e", a)
    h = (hb + h1 + '<div id="e-0" class="tag" style="top:300px">SEGUNDO KRIGSNER</div>' + T("e-1", 360, 96, "TINHA DIA EM QUE O CAIXA")
         + T("e-2", 470, 96, "FECHAVA COM") + T("e-3", 570, 260, '<span id="e-n">0</span>', G) + T("e-4", 830, 96, "RECEITAS"))
    j = (j1 + jb + slide("#e-w", a) + fade("#e-0", a + .05, .95) + blur_in("#e-1", a + .2) + hide("e-2", "e-3", "e-4") + blur_in("#e-2", tc - .1)
         + pop("#e-3", t5 - .1, 1.2) + yearcount("e-n", t5 - .1, 0, 5, .5) + blur_in("#e-4", t5 + .35))
    return h, j, media

# 6 — a batedeira: cremes para os clientes
def s6(c):
    a, b = c.a, c.b; tc = c.wt("cremes", a)
    media, hb, jb = bg("f", "batedeira", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + T("f-1", 300, 120, "NUMA BATEDEIRA") + T("f-2", 450, 170, "CREMES", G) + note("f-o", 650, "feitos ali mesmo, para os clientes da farmácia")
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-1", a + .05) + hide("f-2", "f-o") + pop("#f-2", tc - .1, 1.25) + fade("#f-o", a + .5, .97))
    return h, j, media

# 7 — faltava um perfume, faltavam frascos
def s7(c):
    a, b = c.a, c.b; tf = c.wt("faltavam", a)
    media, hb, jb = bg("g", "faltava", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + T("g-1", 300, 110, "FALTAVA UM PERFUME") + stampbox("g-s", 470, "E FALTAVAM FRASCOS", 96)
    j = j1 + jb + slide("#g-w", a) + blur_in("#g-1", a + .05) + hide("g-s") + stamp_in("#g-s", tf - .05)
    return h, j, media

# 8 — RE-GANCHO: e aqui a história vira
def s8(c):
    a, b = c.a, c.b; tv = c.wt("vira", a)
    media, hb, jb = bg("h", "vira", a, b)
    h1, j1 = fx("h", a, leak=False)
    h = hb + h1 + T("h-1", 310, 120, "E AQUI A HISTÓRIA") + T("h-2", 440, 200, "VIRA", O) + card("h", 700)
    j = (j1 + jb + hide("h-2") + blur_in("#h-1", a + .02) + pop("#h-2", tv - .1, 1.3)
         + f'tl.fromTo("#h-card",{{y:260,opacity:0,rotate:6}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tv+.2:.3f});')
    return h, j, media

# 9 — Silvio Santos desistiu dos perfumes e quer vender os vidros
def s9(c):
    a, b = c.a, c.b; td = c.wt("desistido", a); tv = c.wt("vender", td)
    media, hb, jb = bg("i", "silvio", a, b)
    h1, j1 = fx("i", a)
    h = (hb + h1 + letters(T("i-1", 300, 150, "SILVIO SANTOS", G), "SILVIO SANTOS") + T("i-2", 470, 84, "DESISTE DA MARCA") + T("i-3", 560, 84, "DE PERFUMES")
         + stampbox("i-s", 700, "VENDE OS VIDROS", 104) + note("i-o", 900, "a marca se chamaria Chanson, segundo Krigsner"))
    j = (j1 + jb + whip("#i-w", a)
         + f'tl.fromTo("#i-1 .l",{{opacity:0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:.045,ease:"power2.out"}},{a+.02:.3f});'
         + hide("i-2", "i-3", "i-s", "i-o") + blur_in("#i-2", td - .15) + blur_in("#i-3", td + .3) + fade("#i-o", td + .8, .97) + stamp_in("#i-s", tv - .05))
    return h, j, media

# 10 — CLÍMAX: compra tudo, 70 mil frascos em ânfora, parcelado
def s10(c):
    a, b = c.a, c.b; tt = c.wt("tudo", a); ts = c.wt("setenta", tt); tp = c.wt("pagos", ts)
    media, hb, jb = bg("j", "compra", a, b)
    h1, j1 = fx("j", a)
    h = (hb + h1 + T("j-0", 300, 84, "KRIGSNER COMPRA TUDO") + card("j", 440, reveal=True) + note("j-o", 700, "frascos em forma de ânfora")
         + T("j-1", 800, 96, "PAGOS EM PARCELAS"))
    j = (j1 + jb + blur_in("#j-0", tt - .25) + hide("j-o", "j-1")
         + f'tl.fromTo("#j-card",{{scale:1.2,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{tt+.1:.3f});'
         + f'tl.to("#j-r0",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{ts-.05:.3f});'
         + f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{ts+.4:.3f});tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{ts+.6:.3f});'
         + fade("#j-o", ts + .9, .97) + blur_in("#j-1", tp - .15))
    return h, j, media

# 11 — nasce o Acqua Fresca
def s11(c):
    a, b = c.a, c.b; ta = c.wt("Acqua", a); tp = c.wt("primeiro", ta)
    media, hb, jb = bg("k", "acqua", a, b)
    h1, j1 = fx("k", a)
    h = (hb + h1 + DIM + T("k-0", 300, 90, "DENTRO DELES NASCE") + letters(T("k-1", 410, 170, "ACQUA FRESCA", G), "ACQUA FRESCA")
         + T("k-2", 610, 84, "O PRIMEIRO PERFUME DA MARCA") + note("k-o", 720, "a primeira deo colônia d'O Boticário"))
    j = (j1 + jb + slide("#k-w", a) + blur_in("#k-0", a + .05) + hide("k-2", "k-o")
         + f'tl.fromTo("#k-1 .l",{{opacity:0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:.05,ease:"power2.out"}},{ta-.1:.3f});'
         + blur_in("#k-2", tp - .15) + fade("#k-o", ta + .7, .97))
    return h, j, media

# 12 — aeroporto e primeira franquia (Brasília, 1980)
def s12(c):
    a, b = c.a, c.b; to = c.wt("oitenta", a); tf = c.wt("franquia", to); tb = c.wt("Brasília", tf)
    media, hb, jb = bg("l", "aeroporto", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-1", 300, 90, "UMA LOJA NO AEROPORTO") + note("l-o", 400, "Afonso Pena, na Grande Curitiba")
         + T("l-2", 500, 150, '<span id="l-n">1977</span>') + T("l-3", 660, 120, "1ª FRANQUIA", G) + T("l-4", 790, 100, "BRASÍLIA"))
    j = (j1 + jb + whip("#l-w", a) + blur_in("#l-1", a + .05) + fade("#l-o", a + .5, .97) + hide("l-2", "l-3", "l-4")
         + pop("#l-2", to - .3, 1.1) + yearcount("l-n", to - .3, 1977, 1980, .7) + pop("#l-3", tf - .1, 1.2) + blur_in("#l-4", tb - .1))
    return h, j, media

# 13 — hoje: quase 4 mil lojas, maior rede de beleza do mundo (Euromonitor)
def s13(c):
    a, b = c.a, c.b; tq = c.wt("quatro", a); tm = c.wt("maior", tq)
    media, hb, jb = bg("m", "hoje", a, b)
    h1, j1 = fx("m", a)
    h = (hb + h1 + T("m-1", 300, 130, "HOJE") + T("m-2", 450, 104, 'QUASE <span id="m-n">0</span> MIL LOJAS') + T("m-3", 620, 110, "Nº 1 DO MUNDO", G)
         + T("m-4", 740, 70, "EM LOJAS DE BELEZA") + note("m-o", 840, "em número de lojas · ranking Euromonitor 2025"))
    j = (j1 + jb + slide("#m-w", a) + blur_in("#m-1", a + .05) + hide("m-2", "m-3", "m-4", "m-o") + pop("#m-2", tq - .3, 1.1)
         + yearcount("m-n", tq - .3, 0, 4, .6) + pop("#m-3", tm - .1, 1.2) + blur_in("#m-4", tm + .3) + fade("#m-o", tm + .8, .97))
    return h, j, media

# 14 — síntese + pergunta
def s14(c):
    a, b = c.a, c.b; tvi = c.wt("virou", a); tv = c.wt("Você", tvi)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 310, 92, "UMA SOBRA DE ESTOQUE") + T("o-2", 410, 110, "VIROU UM IMPÉRIO") + T("o-3", 590, 96, "VOCÊ TERIA COMPRADO") + T("o-4", 700, 150, "OS 70 MIL?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3", "o-4") + blur_in("#o-2", tvi - .15) + blur_in("#o-3", tv - .1) + pop("#o-4", tv + .6, 1.15)
         + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
