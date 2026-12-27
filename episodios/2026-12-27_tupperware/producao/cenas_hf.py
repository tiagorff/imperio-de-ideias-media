# EP35 — Tupperware e Brownie Wise (MODO FILME v2)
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


# cartão do loop aberto: o que ela recebeu, tarjado até o clímax
LBL = "QUANTO ELA GANHOU NO FINAL:"
NAMES = [("NENHUMA AÇÃO", "DA EMPRESA"), ("1 ANO DE SALÁRIO", "DEMITIDA EM 1958")]
def card(pre, top, reveal=()):
    rows = ""
    for k, (n, s) in enumerate(NAMES):
        inner = (f'<div data-layout-ignore style="position:absolute;left:0;top:{k*116}px;height:104px;white-space:nowrap">'
                 f'<div style="font-family:Bebas;font-size:66px;line-height:66px;color:#1B1F27">{n}</div>'
                 f'<div style="font-family:MontXB;font-size:28px;line-height:34px;letter-spacing:2px;color:#7C2D12">{s}</div></div>') if k in reveal else ""
        rows += inner + f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*116+4}px;width:{(560, 620)[k]}px;height:96px"></div>'
    return (f'<div style="position:absolute;left:190px;top:{top}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:222px;margin-top:16px">{rows}</div></div></div>')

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


CHAPTERS = [(1, 2, "PRÓLOGO", "TUPPERWARE"), (3, 7, "01  O POTE E A VENDEDORA", "1946–1950"), (8, 9, "02  O AUGE", "1951–1954"),
            (10, 12, "03  A QUEDA", "1958"), (13, 13, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *Tupperware*", 2), ("encalhava nas lojas.", 3), ("Até que uma mãe", 4), ("divorciada", 1), ("*mudou tudo*.", 2)],
 2: [("Guarde isto:", 2), ("quanto ela *ganhou*", 3), ("no final?", 2)],
 3: [("Anos *40*.", 2), ("Earl Tupper", 2), ("cria um pote", 3), ("com tampa *hermética*.", 3)],
 4: [("Só que a tampa", 4), ("precisava *arrotar*", 2), ("o ar.", 2), ("E os clientes", 3), ("*devolviam*.", 1)],
 5: [("Em *Detroit*,", 2), ("Brownie Wise", 2), ("vende em reuniões", 3), ("nas *casas*.", 2)],
 6: [("Ela mostra o truque", 4), ("ao *vivo*.", 2), ("E joga o pote longe:", 5), ("*não quebra*.", 2)],
 7: [("A equipe dela", 3), ("vende *mais*", 2), ("que as lojas.", 3)],
 8: [("Em *1951*,", 4), ("Tupper tira o pote", 4), ("das lojas.", 2), ("E Brownie vira", 3), ("*vice-presidente*.", 1)],
 9: [("Em *1954*,", 4), ("vira a primeira mulher", 4), ("na capa da", 3), ("*Business Week*.", 2)],
 10: [("E aqui", 2), ("a história *vira*.", 3), ("Em *1958*,", 4), ("Tupper a demite.", 3)],
 11: [("A resposta:", 2), ("*nenhuma ação*", 2), ("da empresa.", 2), ("Só um ano", 3), ("de *salário*.", 2)],
 12: [("Meses depois,", 2), ("ele vende a Tupperware", 4), ("por *US$ 16 milhões*.", 5), ("E apaga o nome dela", 5), ("da empresa.", 2)],
 13: [("Quem constrói a venda", 4), ("nem sempre é *dono*.", 4), ("Você aceitaria crescer", 3), ("sem ser *sócio*?", 3)],
}

def lt(sel, t, st=.045):
    return f'tl.fromTo("{sel} .l",{{opacity:0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:{st},ease:"power2.out"}},{t:.3f});'

def unbar(pre, k, t):
    return f'tl.to("#{pre}-r{k}",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{t:.3f});'

# 1 — GANCHO / CAPA: marca + "encalhava" + a mãe que mudou tudo, no quadro 0
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:308px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 362, 170, "TUPPERWARE", G)
         + T("a-t0", 560, 84, "ENCALHAVA NAS LOJAS") + T("a-t2", 664, 76, "ATÉ QUE UMA MÃE") + stampbox("a-s", 780, "MUDOU TUDO", 96))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: quanto ela ganhou no final (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tq = c.wt("quanto", a)
    media, hb, jb = bg("b", "pergunta", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 300, 96, "QUANTO ELA") + T("b-t2", 400, 110, "GANHOU NO FINAL?", G) + card("b", 600)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", tq - .15) + pop("#b-t2", tq + .35, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.3:.3f});')
    return h, j, media

# 3 — anos 40: Earl Tupper cria o pote com tampa hermética
def s3(c):
    a, b = c.a, c.b; te = c.wt("Earl", a); th = c.wt("hermética.", te)
    media, hb, jb = bg("c", "tupper", a, b)
    h1, j1 = fx("c", a)
    h = (hb + h1 + T("c-0", 300, 130, 'ANOS <span id="c-n">30</span>') + letters(T("c-1", 460, 130, "EARL TUPPER", G), "EARL TUPPER")
         + T("c-2", 610, 84, "CRIA UM POTE HERMÉTICO") + note("c-o", 730, "de polietileno, com tampa que veda o ar"))
    j = (j1 + jb + slide("#c-w", a) + blur_in("#c-0", a + .05) + yearcount("c-n", a + .1, 30, 40, .9) + hide("c-2", "c-o")
         + lt("#c-1", te - .1) + blur_in("#c-2", th - .5) + fade("#c-o", th + .1, .97))
    return h, j, media

# 4 — a tampa precisava "arrotar"; os clientes devolviam
def s4(c):
    a, b = c.a, c.b; ta = c.wt("arrotar", a); td = c.wt("devolviam.", ta)
    media, hb, jb = bg("d", "tampa", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-1", 300, 110, "SÓ QUE A TAMPA") + stampbox("d-s", 440, "PRECISAVA “ARROTAR”", 76)
         + T("d-3", 620, 96, "OS CLIENTES DEVOLVIAM") + note("d-o", 740, "achavam que a tampa não servia"))
    j = (j1 + jb + whip("#d-w", a) + blur_in("#d-1", a + .05) + hide("d-s", "d-3", "d-o") + stamp_in("#d-s", ta - .1)
         + blur_in("#d-3", td - .4) + fade("#d-o", td + .3, .97))
    return h, j, media

# 5 — Detroit: Brownie Wise vende em reuniões nas casas
def s5(c):
    a, b = c.a, c.b; tb = c.wt("Brownie", a); tr = c.wt("reuniões", tb)
    media, hb, jb = bg("e", "detroit", a, b)
    h1, j1 = fx("e", a)
    h = (hb + h1 + T("e-0", 300, 110, "DETROIT") + letters(T("e-1", 430, 150, "BROWNIE WISE", G), "BROWNIE WISE")
         + T("e-2", 600, 80, "VENDE NAS SALAS DE CASA") + note("e-o", 710, "divorciada, criando o filho sozinha"))
    j = (j1 + jb + slide("#e-w", a) + blur_in("#e-0", a + .05) + hide("e-2", "e-o") + lt("#e-1", tb - .1, .05)
         + blur_in("#e-2", tr - .2) + fade("#e-o", tr + .5, .97))
    return h, j, media

# 6 — o truque ao vivo: joga o pote longe, não quebra
def s6(c):
    a, b = c.a, c.b; tj = c.wt("joga", a); tn = c.wt("não", tj)
    media, hb, jb = bg("f", "truque", a, b)
    h1, j1 = fx("f", a)
    h = (hb + h1 + T("f-1", 300, 110, "O TRUQUE AO VIVO") + T("f-2", 420, 84, "ELA JOGA O POTE LONGE") + stampbox("f-s", 560, "NÃO QUEBRA", 120, gold=True))
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-1", a + .05) + hide("f-2", "f-s") + blur_in("#f-2", tj - .15) + stamp_in("#f-s", tn - .05))
    return h, j, media

# 7 — a equipe dela vende mais que as lojas
def s7(c):
    a, b = c.a, c.b; tm = c.wt("mais", a)
    media, hb, jb = bg("g", "equipe", a, b)
    h1, j1 = fx("g", a)
    h = (hb + h1 + T("g-1", 300, 100, "A EQUIPE DELA VENDE") + T("g-2", 410, 200, "MAIS", G) + T("g-3", 610, 100, "QUE AS LOJAS")
         + note("g-o", 730, "vendedoras de porta em porta, festa a festa"))
    j = (j1 + jb + slide("#g-w", a) + blur_in("#g-1", a + .05) + hide("g-2", "g-3", "g-o") + pop("#g-2", tm - .1, 1.25)
         + blur_in("#g-3", tm + .25) + fade("#g-o", tm + .7, .97))
    return h, j, media

# 8 — 1951: fora das lojas; Brownie vira vice-presidente (virada: laranja)
def s8(c):
    a, b = c.a, c.b; tt = c.wt("tira", a); tv = c.wt("vice-presidente.", tt)
    media, hb, jb = bg("h", "lojas", a, b)
    h1, j1 = fx("h", a)
    h = (hb + h1 + T("h-0", 300, 150, '<span id="h-n">1946</span>') + stampbox("h-s", 470, "FORA DAS LOJAS", 96)
         + T("h-1", 650, 80, "SÓ EM FESTAS EM CASA") + T("h-2", 760, 70, "BROWNIE VIRA") + T("h-3", 836, 110, "VICE-PRESIDENTE", O))
    j = (j1 + jb + whip("#h-w", a) + pop("#h-0", a + .05, 1.1) + yearcount("h-n", a + .1, 1946, 1951, 1.0) + hide("h-s", "h-1", "h-2", "h-3")
         + stamp_in("#h-s", tt - .05) + blur_in("#h-1", tt + .8) + blur_in("#h-2", tv - .8) + pop("#h-3", tv - .1, 1.15))
    return h, j, media

# 9 — 1954: primeira mulher na capa da Business Week
def s9(c):
    a, b = c.a, c.b; tp = c.wt("primeira", a); tb = c.wt("Business", tp)
    media, hb, jb = bg("i", "revista", a, b)
    h1, j1 = fx("i", a)
    h = (hb + h1 + T("i-0", 300, 150, "1954") + T("i-1", 470, 90, "A PRIMEIRA MULHER") + T("i-2", 570, 70, "NA CAPA DA REVISTA")
         + letters(T("i-3", 660, 130, "BUSINESS WEEK", G), "BUSINESS WEEK"))
    j = (j1 + jb + slide("#i-w", a) + pop("#i-0", a + .05, 1.1) + hide("i-1", "i-2") + blur_in("#i-1", tp - .1) + blur_in("#i-2", tb - .6)
         + lt("#i-3", tb - .1, .04))
    return h, j, media

# 10 — RE-GANCHO: e aqui a história vira. 1958: Tupper a demite
def s10(c):
    a, b = c.a, c.b; tv = c.wt("vira.", a); t8 = c.wt("oito,", tv); td = c.wt("demite.", t8)
    media, hb, jb = bg("j", "demite", a, b)
    h1, j1 = fx("j", a, leak=False)
    h = (hb + h1 + T("j-1", 300, 110, "E AQUI A HISTÓRIA") + T("j-2", 410, 180, "VIRA", O) + T("j-3", 640, 130, "1958")
         + stampbox("j-s", 790, "DEMITIDA", 110) + note("j-o", 960, "sem nenhum motivo explicado"))
    j = (j1 + jb + hide("j-2", "j-3", "j-s", "j-o") + blur_in("#j-1", a + .05) + pop("#j-2", tv - .2, 1.3)
         + blur_in("#j-3", t8 - .6) + stamp_in("#j-s", td - .05) + fade("#j-o", td + .4, .97))
    return h, j, media

# 11 — CLÍMAX: a resposta (o cartão é destarjado)
def s11(c):
    a, b = c.a, c.b; tn = c.wt("nenhuma", a); ts = c.wt("Só", tn)
    media, hb, jb = bg("k", "resposta", a, b)
    h1, j1 = fx("k", a)
    h = hb + h1 + T("k-0", 300, 110, "A RESPOSTA") + card("k", 440, reveal=(0, 1)) + note("k-o", 840, "ela não era dona de nenhuma parte da Tupperware")
    j = (j1 + jb + whip("#k-w", a) + blur_in("#k-0", a + .05) + hide("k-o")
         + f'tl.fromTo("#k-card",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a+.2:.3f});'
         + unbar("k", 0, tn - .1) + unbar("k", 1, ts - .1)
         + f'tl.to("#k-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{ts+.5:.3f});tl.to("#k-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{ts+.7:.3f});'
         + fade("#k-o", ts + .8, .97))
    return h, j, media

# 12 — consequência: Tupper vende por US$ 16 milhões e apaga o nome dela
def s12(c):
    a, b = c.a, c.b; td = c.wt("dezesseis", a); tap = c.wt("apaga", td)
    media, hb, jb = bg("l", "venda", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-0", 300, 84, "MESES DEPOIS, ELE VENDE") + T("l-1", 420, 124, 'US$ <span id="l-n">0</span> MILHÕES', G)
         + note("l-o", 580, "Tupper vende a empresa à Rexall Drug, em 1958") + stampbox("l-s", 720, "NOME DELA APAGADO", 84))
    j = (j1 + jb + slide("#l-w", a) + blur_in("#l-0", a + .05) + hide("l-1", "l-o", "l-s") + blur_in("#l-1", td - .3)
         + count("l-n", td - .3, 0, 16, .9) + fade("#l-o", td + .9, .97) + stamp_in("#l-s", tap - .05))
    return h, j, media

# 13 — síntese + pergunta
def s13(c):
    a, b = c.a, c.b; tn = c.wt("nem", a); tv = c.wt("Você", tn); ts = c.wt("sócio?", tv)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 310, 84, "QUEM CONSTRÓI A VENDA") + T("o-2", 410, 100, "NEM SEMPRE É DONO") + T("o-3", 590, 84, "VOCÊ ACEITARIA CRESCER")
         + T("o-4", 690, 140, "SEM SER SÓCIO?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3", "o-4") + blur_in("#o-2", tn - .15) + blur_in("#o-3", tv - .1) + pop("#o-4", ts - .4, 1.15)
         + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
