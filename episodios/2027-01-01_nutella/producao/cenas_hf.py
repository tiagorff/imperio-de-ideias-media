# EP40 — Nutella: nasceu porque faltava chocolate (MODO FILME v2)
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


def card(pre, top, reveal=()):
    rows = ""
    for k, (n, s) in enumerate(NAMES):
        inner = (f'<div data-layout-ignore style="position:absolute;left:0;top:{k*116}px;height:104px;white-space:nowrap">'
                 f'<div style="font-family:Bebas;font-size:66px;line-height:66px;color:#1B1F27">{n}</div>'
                 f'<div style="font-family:MontXB;font-size:26px;line-height:34px;letter-spacing:2px;color:#7C2D12">{s}</div></div>') if k in reveal else ""
        rows += inner + f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*116+4}px;width:{(560, 600)[k]}px;height:96px"></div>'
    return (f'<div style="position:absolute;left:190px;top:{top}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:222px;margin-top:16px">{rows}</div></div></div>')

# cartão do loop aberto: como vinha a primeira versão, tarjado até o clímax
LBL = "A 1ª VERSÃO VINHA COMO:"
NAMES = [("UM BLOCO", "NADA DE POTE"), ("CORTADO COM FACA", "EM FATIAS, SOBRE O PÃO")]

CHAPTERS = [(1, 2, "PRÓLOGO", "NUTELLA"), (3, 4, "01  A FALTA", "1946"), (5, 7, "02  A AVELÃ", "ALBA"),
            (8, 9, "03  O BLOCO", "GIANDUJOT"), (10, 12, "04  O POTE", "1951–1964"), (13, 14, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *Nutella*", 2), ("nasceu porque", 2), ("faltava *chocolate*.", 2)],
 2: [("E a primeira versão", 4), ("não vinha em *pote*.", 4), ("Vinha de um jeito", 4), ("bem mais *estranho*.", 3)],
 3: [("Itália,", 1), ("*1946*.", 6), ("A guerra acabou,", 3), ("e o *cacau* ficou raro.", 5)],
 4: [("Em *Alba*,", 2), ("o confeiteiro", 2), ("*Pietro Ferrero*", 2), ("quase não tem cacau", 4), ("para os doces.", 3)],
 5: [("Mas a região tem", 4), ("*avelã* de sobra.", 3)],
 6: [("Ele mistura *avelã*,", 3), ("açúcar", 1), ("e só um pouco", 4), ("de cacau.", 2)],
 7: [("E batiza a pasta", 4), ("com um personagem", 3), ("do carnaval:", 2), ("*Giandujot*.", 1)],
 8: [("Agora vem", 2), ("a parte *estranha*.", 3)],
 9: [("O Giandujot", 2), ("era um *bloco*.", 3), ("Cortado com *faca*,", 3), ("em fatias,", 2), ("em cima do pão.", 4)],
 10: [("Em *1951*,", 4), ("a pasta fica cremosa,", 4), ("vai para o pote", 4), ("e vira *Supercrema*.", 3)],
 11: [("Em *1964*,", 4), ("o filho, Michele,", 3), ("troca o nome:", 3), ("\"*nut*\", castanha em inglês,", 4), ("mais \"*ela*\".", 2), ("*Nutella*.", 1)],
 12: [("Hoje, a Ferrero", 3), ("diz vender", 2), ("suas marcas", 2), ("em mais de", 3), ("*170 países*.", 4)],
 13: [("A falta de cacau", 4), ("virou a receita", 3), ("de um *império*.", 3)],
 14: [("Você come *Nutella*", 3), ("de colher", 2), ("ou no pão?", 3)],
}

# 1 — GANCHO / CAPA: NUTELLA nasceu porque FALTAVA CHOCOLATE (tudo no quadro 0)
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:318px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t0", 360, 200, "NUTELLA", G)
         + T("a-t1", 560, 84, "NASCEU PORQUE") + stampbox("a-s", 665, "FALTAVA CHOCOLATE", 86))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: a primeira versão não vinha em pote (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tp = c.wt("pote", a); te = c.wt("estranho", tp)
    media, hb, jb = bg("b", "pacote", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 300, 90, "A 1ª VERSÃO") + T("b-t2", 400, 100, "NÃO VINHA EM POTE", G) + card("b", 600)
    j = (j1 + jb + blur_in("#b-t", a + .05) + hide("b-t2") + pop("#b-t2", tp - .6, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{te-.9:.3f});')
    return h, j, media

# 3 — 1946: a guerra acabou e o cacau ficou raro
def s3(c):
    a, b = c.a, c.b; tg = c.wt("guerra", a); tc = c.wt("cacau", tg)
    media, hb, jb = bg("c", "posguerra", a, b)
    h1, j1 = fx("c", a)
    h = (hb + h1 + '<div class="tag" style="top:300px">ITÁLIA</div>' + T("c-0", 345, 170, '<span id="c-n">1936</span>', G)
         + T("c-1", 530, 90, "A GUERRA ACABOU") + stampbox("c-s", 650, "CACAU RARO", 100))
    j = (j1 + jb + slide("#c-w", a) + pop("#c-0", a + .05, 1.1) + yearcount("c-n", a + .1, 1936, 1946, 1.4) + hide("c-1", "c-s")
         + blur_in("#c-1", tg - .3) + stamp_in("#c-s", tc - .1))
    return h, j, media

# 4 — Alba: o confeiteiro Pietro Ferrero quase sem cacau
def s4(c):
    a, b = c.a, c.b; tp = c.wt("Pietro", a); tq = c.wt("quase", tp)
    media, hb, jb = bg("d", "confeiteiro", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + '<div class="tag" style="top:300px">ALBA · PIEMONTE</div>' + T("d-0", 345, 84, "O CONFEITEIRO")
         + letters(T("d-1", 440, 118, "PIETRO FERRERO", G), "PIETRO FERRERO") + note("d-o", 610, "quase sem cacau para os doces"))
    j = (j1 + jb + whip("#d-w", a) + blur_in("#d-0", a + .05) + hide("d-o") + lt("#d-1", tp - .3, .04) + fade("#d-o", tq, .97))
    return h, j, media

# 5 — mas a região tem avelã de sobra
def s5(c):
    a, b = c.a, c.b; ta = c.wt("avelã", a)
    media, hb, jb = bg("e", "avela", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + T("e-0", 320, 90, "MAS A REGIÃO TEM") + T("e-1", 430, 120, "AVELÃ DE SOBRA", G)
    j = j1 + jb + slide("#e-w", a) + blur_in("#e-0", a + .05) + hide("e-1") + pop("#e-1", ta - .15, 1.2)
    return h, j, media

# 6 — a receita: avelã, açúcar e só um pouco de cacau
def s6(c):
    a, b = c.a, c.b; t1 = c.wt("avelã", a); t2 = c.wt("açúcar", t1); t3 = c.wt("pouco", t2)
    media, hb, jb = bg("f", "mistura", a, b)
    h1, j1 = fx("f", a)
    h = (hb + h1 + '<div class="tag" style="top:300px">A RECEITA</div>' + T("f-1", 345, 130, "AVELÃ", G) + T("f-2", 480, 110, "+ AÇÚCAR")
         + T("f-3", 600, 72, "+ SÓ UM POUCO DE CACAU"))
    j = (j1 + jb + whip("#f-w", a, -700) + hide("f-1", "f-2", "f-3") + pop("#f-1", t1 - .1, 1.2) + blur_in("#f-2", t2 - .1) + blur_in("#f-3", t3 - .3))
    return h, j, media

# 7 — o nome: um personagem do carnaval, Giandujot
def s7(c):
    a, b = c.a, c.b; tp = c.wt("personagem", a); tg = c.wt("Giandujot", tp)
    media, hb, jb = bg("g", "carnaval", a, b)
    h1, j1 = fx("g", a)
    h = (hb + h1 + T("g-0", 300, 76, "O NOME VEM DO CARNAVAL") + letters(T("g-1", 400, 170, "GIANDUJOT", G), "GIANDUJOT")
         + note("g-o", 600, "homenagem a Gianduja, personagem do carnaval do Piemonte"))
    j = (j1 + jb + slide("#g-w", a) + hide("g-0", "g-o") + blur_in("#g-0", tp - .3) + lt("#g-1", tg - .35, .05) + fade("#g-o", tg + .6, .97))
    return h, j, media

# 8 — RE-GANCHO: agora vem a parte estranha
def s8(c):
    a, b = c.a, c.b; te = c.wt("estranha", a)
    media, hb, jb = bg("h", "faca", a, b)
    h1, j1 = fx("h", a, leak=False)
    h = hb + h1 + T("h-1", 330, 100, "AGORA VEM") + T("h-2", 440, 112, "A PARTE ESTRANHA", O)
    j = j1 + jb + blur_in("#h-1", a + .05) + hide("h-2") + pop("#h-2", te - .35, 1.3)
    return h, j, media

# 9 — CLÍMAX: era um bloco, cortado com faca, em fatias (tarjas saem)
def s9(c):
    a, b = c.a, c.b; tb = c.wt("bloco", a); tf = c.wt("faca", tb); tp = c.wt("pão", tf)
    media, hb, jb = bg("i", "fatia", a, b)
    h1, j1 = fx("i", a)
    h = (hb + h1 + T("i-0", 300, 110, "O GIANDUJOT ERA") + card("i", 440, reveal=(0, 1))
         + note("i-o", 820, "um bloco de pasta para fatiar e pôr no pão"))
    j = (j1 + jb + whip("#i-w", a) + blur_in("#i-0", a + .05) + hide("i-o")
         + f'tl.fromTo("#i-card",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a+.2:.3f});'
         + unbar("i", 0, tb - .3) + unbar("i", 1, tf - .3)
         + f'tl.to("#i-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tf+.5:.3f});tl.to("#i-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tf+.7:.3f});'
         + fade("#i-o", tp - .5, .97))
    return h, j, media

# 10 — 1951: cremosa, no pote, Supercrema
def s10(c):
    a, b = c.a, c.b; tc = c.wt("cremosa", a); ts = c.wt("Supercrema", tc)
    media, hb, jb = bg("k", "pote", a, b)
    h1, j1 = fx("k", a)
    h = (hb + h1 + T("k-0", 300, 150, "1951") + T("k-1", 470, 66, "FICA CREMOSA E VAI PRO POTE")
         + stampbox("k-s", 590, "SUPERCREMA", 110, gold=True))
    j = (j1 + jb + slide("#k-w", a) + pop("#k-0", a + .05, 1.15) + hide("k-1", "k-s") + blur_in("#k-1", tc - .3) + stamp_in("#k-s", ts - .1))
    return h, j, media

# 11 — 1964: Michele troca o nome — NUT + ELLA = NUTELLA
def s11(c):
    a, b = c.a, c.b; tm = c.wt("Michele", a); tn = c.wt("nut", tm); te = c.wt("ela", tn + .8); tN = c.wt("Nutella", te)
    media, hb, jb = bg("l", "fabrica", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-0", 300, 130, "1964") + '<div id="l-m" class="tag" style="top:440px">O FILHO, MICHELE, TROCA O NOME</div>'
         + T("l-1", 490, 110, "NUT + ELLA") + note("l-n", 610, "“nut”: castanha, em inglês")
         + T("l-2", 690, 190, "NUTELLA", G) + note("l-o", 900, "20 de abril de 1964: o primeiro pote sai da fábrica de Alba"))
    j = (j1 + jb + whip("#l-w", a) + pop("#l-0", a + .05, 1.15) + hide("l-m", "l-1", "l-n", "l-2", "l-o") + blur_in("#l-m", tm - .3)
         + blur_in("#l-1", tn - .2) + fade("#l-n", tn + .3, .97) + pop("#l-2", tN - .15, 1.25) + fade("#l-o", tN + .6, .97))
    return h, j, media

# 12 — hoje: marcas da Ferrero em mais de 170 países, segundo a empresa
def s12(c):
    a, b = c.a, c.b; tc = c.wt("cento", a)
    media, hb, jb = bg("m", "mundo", a, b)
    h1, j1 = fx("m", a)
    h = (hb + h1 + T("m-0", 310, 66, "HOJE, A FERRERO DIZ VENDER")
         + T("m-1", 410, 200, '<span id="m-n">0</span>+', G) + T("m-2", 630, 96, "PAÍSES")
         + note("m-o", 750, "marcas do grupo Ferrero, segundo a própria empresa"))
    j = (j1 + jb + slide("#m-w", a) + blur_in("#m-0", a + .05) + hide("m-1", "m-2", "m-o")
         + pop("#m-1", tc - .6, 1.2) + count("m-n", tc - .5, 0, 170, 1.0) + blur_in("#m-2", tc + .5) + fade("#m-o", tc + .9, .97))
    return h, j, media

# 13 — síntese
def s13(c):
    a, b = c.a, c.b; tr = c.wt("receita", a); ti = c.wt("império", tr)
    media, hb, jb = bg("n", "langhe", a, b)
    h1, j1 = fx("n", a, leak=False)
    h = hb + h1 + T("n-0", 320, 96, "A FALTA DE CACAU") + T("n-1", 430, 96, "VIROU A RECEITA") + T("n-2", 540, 128, "DE UM IMPÉRIO", G)
    j = j1 + jb + blur_in("#n-0", a + .05) + hide("n-1", "n-2") + blur_in("#n-1", tr - .4) + pop("#n-2", ti - .4, 1.15)
    return h, j, media

# 14 — pergunta
def s14(c):
    a, b = c.a, c.b; tc = c.wt("colher", a); tp = c.wt("pão", tc)
    media, hb, jb = bg("o", "cafe", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 320, 90, "VOCÊ COME NUTELLA") + T("o-2", 430, 140, "DE COLHER", G) + T("o-3", 580, 140, "OU NO PÃO?")
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3") + pop("#o-2", tc - .3, 1.15) + pop("#o-3", tp - .5, 1.15)
         + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
