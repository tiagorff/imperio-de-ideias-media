# EP36 — Swatch: o relógio de plástico e a crise do quartzo (MODO FILME v2)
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


# cartão do loop aberto: o segredo do nome, tarjado até o clímax
LBL = "O SEGREDO DO NOME:"
NAMES = [("SECOND + WATCH", "SEGUNDO + RELÓGIO"), ("UM 2º RELÓGIO", "PARA TER VÁRIOS")]
def card(pre, top, reveal=()):
    rows = ""
    for k, (n, s) in enumerate(NAMES):
        inner = (f'<div data-layout-ignore style="position:absolute;left:0;top:{k*116}px;height:104px;white-space:nowrap">'
                 f'<div style="font-family:Bebas;font-size:66px;line-height:66px;color:#1B1F27">{n}</div>'
                 f'<div style="font-family:MontXB;font-size:28px;line-height:34px;letter-spacing:2px;color:#7C2D12">{s}</div></div>') if k in reveal else ""
        rows += inner + f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*116+4}px;width:{(560, 500)[k]}px;height:96px"></div>'
    return (f'<div style="position:absolute;left:190px;top:{top}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:222px;margin-top:16px">{rows}</div></div></div>')


CHAPTERS = [(1, 2, "PRÓLOGO", "SWATCH"), (3, 6, "01  A CRISE DO QUARTZO", "1969–1985"), (7, 8, "02  O RELÓGIO DE PLÁSTICO", "1983"),
            (9, 10, "03  O NOME", "1983"), (11, 12, "04  O RESULTADO", "1983–1998"), (13, 13, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("O *Swatch*,", 2), ("um relógio de plástico,", 4), ("ajudou a salvar", 3), ("a relojoaria *suíça*.", 3)],
 2: [("E o *segredo*", 3), ("estava no próprio *nome*.", 4)],
 3: [("Em *1969*,", 7), ("a japonesa Seiko", 3), ("lança o *Astron*,", 3), ("um relógio a quartzo.", 4)],
 4: [("Na Suíça, o setor tinha", 5), ("*90 mil* empregos.", 3), ("15 anos depois,", 3), ("uns *30 mil*.", 3)],
 5: [("Os dois maiores grupos", 4), ("do país", 2), ("quase foram *liquidados*.", 3)],
 6: [("Na fábrica ETA,", 3), ("Elmar Mock e Jacques Müller", 5), ("fazem o *contrário*.", 3)],
 7: [("Caixa de *plástico*", 3), ("e só *51 peças*.", 6), ("Os relógios comuns", 3), ("tinham quase o *dobro*.", 4)],
 8: [("Março de *1983*,", 5), ("Zurique.", 1), ("12 modelos,", 2), ("por menos de *50 francos*.", 5)],
 9: [("E agora,", 2), ("a parte do *nome*.", 4)],
 10: [("Swatch junta", 2), ("*second e watch*:", 3), ("um *segundo relógio*.", 3), ("Para ter vários.", 3)],
 11: [("*1 milhão* vendidos", 3), ("no primeiro ano.", 3), ("Em *1992*,", 4), ("*100 milhões*.", 2)],
 12: [("Os grupos viram um só,", 5), ("de *Nicolas Hayek*:", 3), ("hoje, Swatch Group,", 3), ("dono da *Omega*.", 3)],
 13: [("Um relógio barato", 3), ("ajudou a salvar os *caros*.", 5), ("Você teria", 2), ("um *segundo relógio*?", 3)],
}

# 1 — GANCHO / CAPA: marca + relógio de plástico + "ajudou a salvar a relojoaria suíça" no quadro 0
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:308px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 356, 200, "SWATCH", G)
         + T("a-t0", 570, 72, "UM RELÓGIO DE PLÁSTICO") + T("a-t2", 660, 72, "AJUDOU A SALVAR") + stampbox("a-s", 770, "A RELOJOARIA SUÍÇA", 80))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: o segredo estava no nome (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tn = c.wt("nome", a)
    media, hb, jb = bg("b", "pergunta", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 300, 96, "E O SEGREDO") + T("b-t2", 400, 110, "ESTAVA NO NOME", G) + card("b", 600)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05) + pop("#b-t2", tn - .3, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.4:.3f});')
    return h, j, media

# 3 — 1969: Seiko lança o Astron, a quartzo
def s3(c):
    a, b = c.a, c.b; ts = c.wt("Seiko", a); tq = c.wt("quartzo", ts)
    media, hb, jb = bg("c", "astron", a, b, clip=1.4)
    h1, j1 = fx("c", a)
    h = (hb + h1 + T("c-0", 300, 150, '<span id="c-n">1960</span>') + letters(T("c-1", 470, 130, "SEIKO ASTRON", G), "SEIKO ASTRON")
         + T("c-2", 620, 84, "RELÓGIO A QUARTZO") + note("c-o", 730, "lançado pela japonesa Seiko em dezembro de 1969"))
    j = (j1 + jb + slide("#c-w", a) + pop("#c-0", a + .05, 1.1) + yearcount("c-n", a + .1, 1960, 1969, 1.2) + hide("c-2", "c-o")
         + lt("#c-1", ts - .1) + blur_in("#c-2", tq - .4) + fade("#c-o", tq + .3, .97))
    return h, j, media

# 4 — empregos: 90 mil → ~30 mil
def s4(c):
    a, b = c.a, c.b; tt = c.wt("trinta", a)
    media, hb, jb = bg("d", "empregos", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-1", 300, 76, "EMPREGOS NA RELOJOARIA") + T("d-2", 420, 200, '<span id="d-n">90.000</span>', G)
         + T("d-3", 650, 84, "15 ANOS DEPOIS") + note("d-o", 760, "de 90 mil por volta de 1970 para 30 a 33 mil em 1984–85, segundo estimativas"))
    j = (j1 + jb + whip("#d-w", a) + blur_in("#d-1", a + .05) + pop("#d-2", a + .4, 1.15) + hide("d-3", "d-o")
         + blur_in("#d-3", tt - 1.3) + count("d-n", tt - .5, 90000, 30000, 1.0) + fade("#d-o", tt + .4, .97))
    return h, j, media

# 5 — os dois maiores grupos quase liquidados
def s5(c):
    a, b = c.a, c.b; tq = c.wt("quase", a)
    media, hb, jb = bg("e", "liquidacao", a, b)
    h1, j1 = fx("e", a)
    h = (hb + h1 + T("e-0", 300, 96, "OS 2 MAIORES GRUPOS") + letters(T("e-1", 420, 140, "ASUAG E SSIH", G), "ASUAG E SSIH")
         + stampbox("e-s", 610, "QUASE LIQUIDADOS", 96) + note("e-o", 790, "bancos suíços chamam um consultor para decidir o futuro"))
    j = (j1 + jb + slide("#e-w", a) + blur_in("#e-0", a + .05) + lt("#e-1", a + .5, .05) + hide("e-s", "e-o")
         + stamp_in("#e-s", tq - .05) + fade("#e-o", tq + .8, .97))
    return h, j, media

# 6 — ETA: Mock e Müller fazem o contrário
def s6(c):
    a, b = c.a, c.b; te = c.wt("Elmar", a); tj = c.wt("Jacques", te); tc = c.wt("contrário", tj)
    media, hb, jb = bg("f", "eta", a, b, clip=2.2)
    h1, j1 = fx("f", a)
    h = (hb + h1 + T("f-0", 300, 96, "NA FÁBRICA ETA") + letters(T("f-1", 420, 110, "ELMAR MOCK"), "ELMAR MOCK")
         + letters(T("f-2", 540, 110, "JACQUES MÜLLER"), "JACQUES MÜLLER") + T("f-3", 690, 110, "FAZEM O CONTRÁRIO", G)
         + note("f-o", 820, "engenheiros da fabricante suíça de mecanismos"))
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-0", a + .05) + lt("#f-1", te - .1) + lt("#f-2", tj - .1) + hide("f-3", "f-o")
         + pop("#f-3", tc - .2, 1.2) + fade("#f-o", tc + .5, .97))
    return h, j, media

# 7 — plástico e só 51 peças (contador)
def s7(c):
    a, b = c.a, c.b; tc = c.wt("cinquenta", a); tr = c.wt("relógios", tc)
    media, hb, jb = bg("g", "pecas", a, b)
    h1, j1 = fx("g", a)
    h = (hb + h1 + T("g-1", 300, 90, "CAIXA DE PLÁSTICO E SÓ") + T("g-2", 410, 240, '<span id="g-n">100</span>', G) + T("g-3", 660, 110, "PEÇAS")
         + note("g-o", 790, "os relógios comuns da época tinham de 91 a 100 peças"))
    j = (j1 + jb + slide("#g-w", a) + blur_in("#g-1", a + .05) + hide("g-2", "g-3", "g-o") + pop("#g-2", tc - .5, 1.25)
         + count("g-n", tc - .45, 100, 51, .8) + blur_in("#g-3", tc + .4) + fade("#g-o", tr - .1, .97))
    return h, j, media

# 8 — Zurique, março de 1983: 12 modelos, menos de 50 francos
def s8(c):
    a, b = c.a, c.b; tz = c.wt("Zurique", a); td = c.wt("Doze", tz); tm = c.wt("menos", td)
    media, hb, jb = bg("h", "zurique", a, b)
    h1, j1 = fx("h", a)
    h = (hb + h1 + T("h-0", 300, 110, "MARÇO DE 1983") + letters(T("h-1", 420, 170, "ZURIQUE", G), "ZURIQUE")
         + T("h-2", 620, 90, "12 MODELOS") + stampbox("h-s", 730, "MENOS DE 50 FRANCOS", 76) + note("h-o", 880, "de 39,90 a 49,90 francos suíços"))
    j = (j1 + jb + whip("#h-w", a) + pop("#h-0", a + .05, 1.1) + hide("h-2", "h-s", "h-o") + lt("#h-1", tz - .1, .05)
         + blur_in("#h-2", td - .1) + stamp_in("#h-s", tm - .05) + fade("#h-o", tm + .7, .97))
    return h, j, media

# 9 — RE-GANCHO: e agora, a parte do nome (o cartão volta, ainda tarjado)
def s9(c):
    a, b = c.a, c.b; tp = c.wt("parte", a)
    media, hb, jb = bg("i", "nome", a, b)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + T("i-1", 300, 110, "E AGORA,") + T("i-2", 410, 130, "A PARTE DO NOME", O) + card("i", 620)
    j = (j1 + jb + hide("i-2") + blur_in("#i-1", a + .05) + pop("#i-2", tp - .2, 1.3)
         + f'tl.fromTo("#i-card",{{y:260,opacity:0,rotate:-6}},{{y:0,opacity:1,rotate:0,duration:.55,ease:"expo.out"}},{a+.3:.3f});')
    return h, j, media

# 10 — CLÍMAX: Swatch = second + watch (o cartão é destarjado)
def s10(c):
    a, b = c.a, c.b; ts = c.wt("second", a); tu = c.wt("segundo", ts)
    media, hb, jb = bg("k", "segundo", a, b, clip=1.0)
    h1, j1 = fx("k", a)
    h = hb + h1 + T("k-0", 300, 120, "SWATCH =") + card("k", 450, reveal=(0, 1)) + note("k-o", 850, "a ideia: um relógio extra, além do principal")
    j = (j1 + jb + whip("#k-w", a) + blur_in("#k-0", a + .05) + hide("k-o")
         + f'tl.fromTo("#k-card",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a+.2:.3f});'
         + unbar("k", 0, ts - .1) + unbar("k", 1, tu - .1)
         + f'tl.to("#k-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tu+.5:.3f});tl.to("#k-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tu+.7:.3f});'
         + fade("#k-o", tu + .9, .97))
    return h, j, media

# 11 — consequência: 1 milhão no 1º ano; 100 milhões em 1992
def s11(c):
    a, b = c.a, c.b; tn = c.wt("noventa", a)
    media, hb, jb = bg("l", "milhoes", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-1", 300, 170, '<span id="l-n">0</span> MILHÃO', G) + T("l-0", 490, 84, "NO PRIMEIRO ANO")
         + T("l-2", 630, 110, "1992") + T("l-3", 750, 110, '<span id="l-m">1</span> MILHÕES'))
    j = (j1 + jb + slide("#l-w", a) + pop("#l-1", a + .05, 1.1) + count("l-n", a + .05, 0, 1, .5) + blur_in("#l-0", a + .6)
         + hide("l-2", "l-3") + pop("#l-2", tn - .1, 1.15) + blur_in("#l-3", tn + .4) + count("l-m", tn + .4, 1, 100, 1.0))
    return h, j, media

# 12 — Hayek, SMH → Swatch Group, dono da Omega
def s12(c):
    a, b = c.a, c.b; tn = c.wt("Nicolas", a); th = c.wt("hoje", tn); to = c.wt("Omega", th)
    media, hb, jb = bg("m", "grupo", a, b)
    h1, j1 = fx("m", a)
    h = (hb + h1 + T("m-0", 300, 96, "ASUAG + SSIH = SMH") + letters(T("m-1", 420, 130, "NICOLAS HAYEK", G), "NICOLAS HAYEK")
         + T("m-2", 590, 96, "HOJE: SWATCH GROUP") + stampbox("m-s", 710, "DONO DA OMEGA", 96) + note("m-o", 880, "e também de Longines e Tissot"))
    j = (j1 + jb + slide("#m-w", a) + blur_in("#m-0", a + .05) + hide("m-2", "m-s", "m-o") + lt("#m-1", tn - .1, .05)
         + blur_in("#m-2", th - .1) + stamp_in("#m-s", to - .3) + fade("#m-o", to + .6, .97))
    return h, j, media

# 13 — síntese + pergunta
def s13(c):
    a, b = c.a, c.b; ta = c.wt("ajudou", a); tv = c.wt("Você", ta); ts = c.wt("segundo", tv)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 310, 90, "UM RELÓGIO BARATO") + T("o-2", 410, 84, "AJUDOU A SALVAR OS CAROS") + T("o-3", 590, 90, "VOCÊ TERIA UM")
         + T("o-4", 690, 130, "SEGUNDO RELÓGIO?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3", "o-4") + blur_in("#o-2", ta - .15) + blur_in("#o-3", tv - .1) + pop("#o-4", ts - .3, 1.15)
         + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
