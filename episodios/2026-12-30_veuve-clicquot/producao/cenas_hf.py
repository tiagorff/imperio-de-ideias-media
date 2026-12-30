# EP38 — Veuve Clicquot: a viúva do champanhe (MODO FILME v2)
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

# cartão do loop aberto: o segredo da viúva, tarjado até o clímax
LBL = "O SEGREDO DA VIÚVA:"
NAMES = [("MESA DE REMUAGE", "GARRAFAS DE CABEÇA PARA BAIXO"), ("1816", "CRIADA COM O CHEFE DE ADEGA")]

CHAPTERS = [(1, 2, "PRÓLOGO", "VEUVE CLICQUOT"), (3, 5, "01  A VIÚVA", "1805"), (6, 7, "02  A APOSTA", "1814"),
            (8, 10, "03  O SEGREDO", "1816"), (11, 12, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("*Veuve Clicquot*", 2), ("quer dizer", 2), ('"viúva Clicquot".', 2), ("E essa viúva", 3), ("mudou o *champanhe*.", 3)],
 2: [("O segredo cabia", 3), ("numa *mesa*", 2), ("cheia de furos.", 3), ("Guarde isso.", 2)],
 3: [("Reims, *1805*.", 5), ("*Barbe-Nicole*", 1), ("fica viúva", 2), ("aos *27 anos*.", 5)],
 4: [("O sogro quer", 3), ("fechar o negócio.", 3), ("Ela pede", 2), ("para *comandar*.", 2)],
 5: [("Na França", 2), ("de *Napoleão*,", 2), ("entre as mulheres,", 3), ("só *viúvas*", 2), ("podiam ter", 2), ("negócio próprio.", 2)],
 6: [("Só que a *guerra*", 4), ("fecha os mercados.", 3), ("A casa beira", 3), ("a *falência*.", 2)],
 7: [("*1814*:", 4), ("ela manda", 2), ("*23 mil garrafas*", 5), ("à *Rússia*,", 2), ("antes dos rivais.", 3)],
 8: [("E aqui", 2), ("a história *vira*.", 3), ("O champanhe da época", 4), ("era *turvo*,", 2), ("cheio de borra.", 3)],
 9: [("*1816*:", 4), ("com seu chefe", 3), ("de adega,", 2), ("ela cria", 2), ("a *mesa de remuage*.", 4)],
 10: [("Garrafas de *ponta-cabeça*,", 3), ("giradas aos poucos.", 3), ("A borra desce,", 3), ("o vinho *clareia*.", 3)],
 11: [("Ela morre", 2), ("aos *88 anos*,", 5), ("como a", 2), ("*grande dama* do champanhe.", 4)],
 12: [("A marca ainda carrega", 4), ("a palavra *viúva*.", 3), ("Você apostaria", 2), ("*tudo* como ela?", 3)],
}

# 1 — GANCHO / CAPA: VEUVE CLICQUOT = "VIÚVA CLICQUOT" no quadro 0
def s1(c):
    a, b = c.a, c.b; tm = c.wt("mudou", a)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:312px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t0", 350, 170, "VEUVE")
         + T("a-t1", 510, 190, "CLICQUOT", G) + '<div class="tag" style="top:705px">QUER DIZER</div>'
         + stampbox("a-s", 760, "VIÚVA CLICQUOT", 96) + T("a-t2", 960, 72, "E ELA MUDOU O CHAMPANHE"))
    j = j1 + jb + hide("a-t2") + blur_in("#a-t2", tm - .2)
    return h, j, media

# 2 — LOOP ABERTO: o segredo cabia numa mesa cheia de furos (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tm = c.wt("mesa", a)
    media, hb, jb = bg("b", "segredo", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 300, 96, "O SEGREDO CABIA") + T("b-t2", 400, 110, "NUMA MESA COM FUROS", G) + card("b", 600)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05) + pop("#b-t2", tm - .2, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.4:.3f});')
    return h, j, media

# 3 — Reims, 1805: Barbe-Nicole viúva aos 27
def s3(c):
    a, b = c.a, c.b; tb = c.wt("Barbe-Nicole", a); tv = c.wt("vinte", tb)
    media, hb, jb = bg("c", "viuva", a, b)
    h1, j1 = fx("c", a)
    h = (hb + h1 + '<div class="tag" style="top:300px">REIMS · FRANÇA</div>' + T("c-0", 345, 150, '<span id="c-n">1795</span>')
         + letters(T("c-1", 510, 130, "BARBE-NICOLE", G), "BARBE-NICOLE") + T("c-2", 660, 96, "VIÚVA AOS 27")
         + note("c-o", 780, "o marido, François Clicquot, morre em outubro de 1805"))
    j = (j1 + jb + slide("#c-w", a) + pop("#c-0", a + .05, 1.1) + yearcount("c-n", a + .1, 1795, 1805, 1.3) + hide("c-2", "c-o")
         + lt("#c-1", tb - .1, .04) + blur_in("#c-2", tv - .4) + fade("#c-o", tv + .5, .97))
    return h, j, media

# 4 — o sogro quer fechar; ela pede para comandar
def s4(c):
    a, b = c.a, c.b; tf = c.wt("fechar", a); tc = c.wt("comandar", tf)
    media, hb, jb = bg("d", "sogro", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-0", 300, 96, "O SOGRO QUER") + stampbox("d-s", 420, "FECHAR", 110)
         + T("d-1", 620, 84, "ELA PEDE PARA") + T("d-2", 710, 140, "COMANDAR", G)
         + note("d-o", 880, "Philippe Clicquot falava em liquidar a empresa"))
    j = (j1 + jb + whip("#d-w", a) + blur_in("#d-0", a + .05) + hide("d-s", "d-1", "d-2", "d-o") + stamp_in("#d-s", tf - .1)
         + blur_in("#d-1", tc - .7) + pop("#d-2", tc - .15, 1.2) + fade("#d-o", tf + .4, .97))
    return h, j, media

# 5 — França de Napoleão: entre as mulheres, só viúvas tinham negócio próprio
def s5(c):
    a, b = c.a, c.b; ts = c.wt("viúvas", a); tn = c.wt("negócio", ts)
    media, hb, jb = bg("e", "lei", a, b)
    h1, j1 = fx("e", a)
    h = (hb + h1 + T("e-0", 300, 96, "FRANÇA DE NAPOLEÃO") + '<div id="e-t" class="tag" style="top:420px">ENTRE AS MULHERES</div>'
         + T("e-1", 470, 190, "SÓ VIÚVAS", G) + T("e-2", 680, 84, "PODIAM TER NEGÓCIO")
         + note("e-o", 790, "pelo Código Napoleônico, casadas e solteiras não tinham essa liberdade"))
    j = (j1 + jb + slide("#e-w", a) + blur_in("#e-0", a + .05) + hide("e-t", "e-1", "e-2", "e-o") + blur_in("#e-t", ts - .9)
         + pop("#e-1", ts - .15, 1.25) + blur_in("#e-2", tn - .4) + fade("#e-o", tn + .5, .97))
    return h, j, media

# 6 — a guerra fecha os mercados; beira a falência
def s6(c):
    a, b = c.a, c.b; tf = c.wt("beira", a)
    media, hb, jb = bg("f", "guerra", a, b)
    h1, j1 = fx("f", a)
    h = (hb + h1 + T("f-0", 300, 110, "A GUERRA FECHA") + T("f-1", 420, 110, "OS MERCADOS") + stampbox("f-s", 600, "À BEIRA DA FALÊNCIA", 84)
         + note("f-o", 780, "bloqueios navais e veto russo a produtos franceses"))
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-0", a + .05) + blur_in("#f-1", a + .5) + hide("f-s", "f-o")
         + stamp_in("#f-s", tf - .1) + fade("#f-o", a + 1.2, .97))
    return h, j, media

# 7 — 1814: 23 mil garrafas à Rússia, antes dos rivais
def s7(c):
    a, b = c.a, c.b; tv = c.wt("vinte", a); tr = c.wt("Rússia", tv); ta = c.wt("antes", tr)
    media, hb, jb = bg("g", "russia", a, b)
    h1, j1 = fx("g", a)
    h = (hb + h1 + T("g-0", 300, 100, "1814: ELA ARRISCA") + T("g-1", 420, 210, '<span id="g-n">0</span> MIL', G)
         + T("g-2", 640, 84, "GARRAFAS PARA A RÚSSIA") + stampbox("g-s", 760, "ANTES DOS RIVAIS", 88)
         + note("g-o", 940, "em dois carregamentos, da safra de 1811"))
    j = (j1 + jb + slide("#g-w", a) + blur_in("#g-0", a + .05) + hide("g-1", "g-2", "g-s", "g-o") + pop("#g-1", tv - .2, 1.2)
         + count("g-n", tv - .1, 0, 23, .9) + blur_in("#g-2", tr - .5) + stamp_in("#g-s", ta - .05) + fade("#g-o", ta + .7, .97))
    return h, j, media

# 8 — RE-GANCHO: e aqui a história vira; o champanhe era turvo
def s8(c):
    a, b = c.a, c.b; tv = c.wt("vira", a); tc = c.wt("champanhe", tv); tt = c.wt("turvo", tc)
    media, hb, jb = bg("h", "turvo", a, b)
    h1, j1 = fx("h", a, leak=False)
    h = (hb + h1 + T("h-1", 300, 96, "E AQUI") + T("h-2", 400, 130, "A HISTÓRIA VIRA", O)
         + '<div id="h-3" class="tag" style="top:580px">O CHAMPANHE DA ÉPOCA ERA</div>' + stampbox("h-s", 640, "TURVO", 120)
         + note("h-o", 840, "cheio de borra: restos de levedura dentro da garrafa"))
    j = (j1 + jb + hide("h-2", "h-3", "h-s", "h-o") + blur_in("#h-1", a + .05) + pop("#h-2", tv - .3, 1.3)
         + blur_in("#h-3", tc - .2) + stamp_in("#h-s", tt - .1) + fade("#h-o", tt + .6, .97))
    return h, j, media

# 9 — CLÍMAX: 1816, a mesa de remuage (cartão destarjado)
def s9(c):
    a, b = c.a, c.b; tc = c.wt("chefe", a); tm = c.wt("mesa", tc)
    media, hb, jb = bg("i", "mesa", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + T("i-0", 300, 110, "1816: ELA CRIA") + card("i", 450, reveal=(0, 1)) + note("i-o", 850, "com o chefe de adega Antoine de Müller")
    j = (j1 + jb + whip("#i-w", a) + blur_in("#i-0", a + .05) + hide("i-o")
         + f'tl.fromTo("#i-card",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a+.2:.3f});'
         + unbar("i", 0, tc - .2) + unbar("i", 1, tm - .1)
         + f'tl.to("#i-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tm+.6:.3f});tl.to("#i-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tm+.8:.3f});'
         + fade("#i-o", tc + .3, .97))
    return h, j, media

# 10 — como funciona: garrafas de ponta-cabeça, a borra desce, o vinho clareia
def s10(c):
    a, b = c.a, c.b; tg = c.wt("giradas", a); tb = c.wt("borra", tg); tc = c.wt("clareia", tb)
    media, hb, jb = bg("k", "garrafas", a, b)
    h1, j1 = fx("k", a)
    h = (hb + h1 + T("k-0", 300, 110, "DE PONTA-CABEÇA") + T("k-1", 420, 84, "GIRADAS AOS POUCOS")
         + T("k-2", 540, 84, "A BORRA DESCE") + T("k-3", 640, 150, "O VINHO CLAREIA", G)
         + note("k-o", 830, "a borra junta no gargalo e é retirada"))
    j = (j1 + jb + slide("#k-w", a) + blur_in("#k-0", a + .05) + hide("k-1", "k-2", "k-3", "k-o") + blur_in("#k-1", tg - .2)
         + blur_in("#k-2", tb - .3) + pop("#k-3", tc - .3, 1.2) + fade("#k-o", tb + .2, .97))
    return h, j, media

# 11 — consequência: morre aos 88, a grande dama do champanhe
def s11(c):
    a, b = c.a, c.b; to = c.wt("oitenta", a); tg = c.wt("grande", to)
    media, hb, jb = bg("l", "grandedama", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-0", 300, 96, "MORRE EM 1866, AOS") + T("l-1", 410, 190, '<span id="l-n">27</span> ANOS')
         + T("l-2", 630, 96, "A GRANDE DAMA", G) + T("l-3", 730, 96, "DO CHAMPANHE")
         + note("l-o", 860, "hoje a Veuve Clicquot pertence ao grupo LVMH"))
    j = (j1 + jb + whip("#l-w", a) + blur_in("#l-0", a + .05) + hide("l-1", "l-2", "l-3", "l-o") + pop("#l-1", to - .2, 1.15)
         + yearcount("l-n", to - .15, 27, 88, 1.0) + pop("#l-2", tg - .2, 1.2) + blur_in("#l-3", tg + .3) + fade("#l-o", tg + .9, .97))
    return h, j, media

# 12 — síntese + pergunta
def s12(c):
    a, b = c.a, c.b; tv = c.wt("viúva", a); tq = c.wt("Você", tv); tt = c.wt("tudo", tq)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 310, 84, "A MARCA AINDA CARREGA") + T("o-2", 415, 116, "A PALAVRA VIÚVA", G)
         + T("o-3", 610, 96, "VOCÊ APOSTARIA TUDO") + T("o-4", 710, 120, "COMO ELA?")
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3", "o-4") + pop("#o-2", tv - .3, 1.15) + blur_in("#o-3", tq - .1)
         + pop("#o-4", tt - .1, 1.15) + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
