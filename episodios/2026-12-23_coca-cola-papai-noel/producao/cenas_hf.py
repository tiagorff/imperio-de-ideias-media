# EP31 — Coca-Cola e o Papai Noel (MODO FILME v2)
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


# cartão do loop aberto: o dono do rosto, tarjado até o clímax
LBL = "O DONO DO ROSTO:"
def card(pre, top, reveal=False):
    inner = ('<div data-layout-ignore style="position:absolute;left:0;top:0;height:140px;line-height:150px;white-space:nowrap;'
             'font-family:Bebas;font-size:124px;letter-spacing:.02em;color:#B91C1C">LOU PRENTISS</div>') if reveal else ""
    bars = f'<div id="{pre}-r0" class="redact" data-layout-ignore style="left:0;top:2px;width:606px;height:134px"></div>'
    return (f'<div style="position:absolute;left:200px;top:{top}px;width:680px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:140px;margin-top:14px">{inner}{bars}</div></div></div>')

def stampbox(id_, top, txt, size=100, rot=-4, gold=False):
    g = ";color:#FBBF24;border-color:#FBBF24" if gold else ""
    return (f'<div style="position:absolute;left:120px;top:{top}px;width:768px;text-align:center"><div id="{id_}" class="stamp" data-layout-allow-occlusion '
            f'style="position:relative;display:inline-block;rotate:{rot}deg;font-size:{size}px{g}">{txt}</div></div>')

def T(id_, top, size, txt, color=None):
    return f'<div id="{id_}" class="ttl" style="top:{top}px;font-size:{size}px{";color:"+color if color else ""}">{txt}</div>'
G, O = "#FBBF24", "#FF6B35"

CHAPTERS = [(1, 2, "PRÓLOGO", "COCA-COLA"), (3, 5, "01  O PROBLEMA", "ANOS 20"), (6, 7, "02  A ENCOMENDA", "1931"),
            (8, 10, "03  O ROSTO", "O MODELO"), (11, 12, "04  O LEGADO", "1931–1964"), (13, 13, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *Coca-Cola*", 2), ("não inventou", 2), ("o Papai Noel", 3), ("de *vermelho*.", 2), ("Fez algo", 2), ("mais *esperto*.", 2)],
 2: [("E o *rosto*", 3), ("que o mundo", 3), ("reconhece", 1), ("pertencia a", 2), ("um homem *comum*.", 3)],
 3: [("*Anos 20*.", 2), ("Refrigerante gelado", 2), ("vende no *calor*.", 3), ("No inverno,", 2), ("as vendas *caem*.", 3)],
 4: [("A Coca-Cola", 2), ("já anunciava", 2), ("no *Natal*,", 2), ("com um Papai Noel", 4), ("*sério*.", 1)],
 5: [("E o *vermelho*", 3), ("nem era novidade:", 3), ("*Thomas Nast*", 2), ("já pintava assim", 3), ("no *século 19*.", 3)],
 6: [("Em *1931*,", 7), ("a agência D'Arcy", 3), ("quer um Papai Noel", 4), ("*caloroso*.", 1)],
 7: [("Chama o ilustrador", 3), ("*Haddon Sundblom*.", 2)],
 8: [("Agora vem", 2), ("a parte que", 3), ("quase *ninguém*", 2), ("conhece.", 1)],
 9: [("O *modelo* era", 3), ("*Lou Prentiss*,", 2), ("um vendedor", 2), ("aposentado,", 1), ("amigo do pintor.", 3)],
 10: [("Quando Prentiss", 2), ("morreu,", 1), ("Sundblom pintou", 2), ("olhando no", 2), ("*espelho*.", 1), ("O Papai Noel", 3), ("virou *ele*.", 2)],
 11: [("De *1931*", 4), ("a *1964*,", 4), ("foram *33 anos*", 5), ("de anúncios.", 2)],
 12: [("A Coca-Cola", 2), ("não *criou*", 2), ("o Papai Noel.", 3), ("Ajudou a *fixar*", 3), ("o rosto dele.", 3)],
 13: [("Que *marca*", 2), ("você liga", 2), ("ao Natal?", 2)],
}

def yearcount(id_, t, v0, v1, d):
    return count(id_, t, v0, v1, d).replace("toLocaleString('pt-BR')", "toString()")

DIM = '<div style="position:absolute;left:0;top:230px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>'

# 1 — GANCHO / CAPA: marca + contradição no quadro 0
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:296px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 360, 180, "COCA-COLA", G)
         + T("a-t0", 560, 92, "NÃO INVENTOU O") + T("a-t2", 650, 92, "PAPAI NOEL VERMELHO") + stampbox("a-s", 790, "FEZ ALGO MAIS ESPERTO", 54))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: o dono do rosto, tarjado
def s2(c):
    a, b = c.a, c.b; tr = c.wt("reconhece", a); tc = c.wt("comum", tr)
    media, hb, jb = bg("b", "homem", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 310, 104, "O ROSTO MAIS FAMOSO") + card("b", 460) + T("b-t2", 740, 120, "UM HOMEM COMUM", G)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tr-.3:.3f});' + pop("#b-t2", tc - .1, 1.2))
    return h, j, media

# 3 — anos 20: o inverno derruba as vendas
def s3(c):
    a, b = c.a, c.b; tg = c.wt("gelado", a); ti = c.wt("inverno", tg); tc = c.wt("caem", ti)
    media, hb, jb = bg("c", "inverno", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + T("c-1", 300, 170, "ANOS 20") + T("c-2", 480, 80, "GELADO VENDE NO CALOR") + T("c-3", 590, 130, "NO INVERNO", G) + stampbox("c-s", 750, "VENDAS CAEM", 96)
    j = (j1 + jb + whip("#c-w", a) + blur_in("#c-1", a + .05) + hide("c-2", "c-3", "c-s") + blur_in("#c-2", tg - .2) + pop("#c-3", ti - .1, 1.2) + stamp_in("#c-s", tc - .05))
    return h, j, media

# 4 — os anúncios de Natal já existiam: Papai Noel sério
def s4(c):
    a, b = c.a, c.b; tn = c.wt("Natal", a); ts = c.wt("sério", tn)
    media, hb, jb = bg("d", "serio", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + T("d-1", 300, 88, "ANÚNCIOS DE NATAL") + T("d-2", 410, 80, "COM UM PAPAI NOEL") + T("d-3", 510, 220, "SÉRIO", G) + note("d-o", 780, "os primeiros, nos anos 1920, eram severos")
    j = (j1 + jb + slide("#d-w", a) + hide("d-1", "d-2", "d-3", "d-o") + blur_in("#d-1", tn - .3) + blur_in("#d-2", tn + .5) + pop("#d-3", ts - .1, 1.3) + fade("#d-o", ts + .3, .97))
    return h, j, media

# 5 — o vermelho já existia: Thomas Nast
def s5(c):
    a, b = c.a, c.b; tt = c.wt("Thomas", a); td = c.wt("dezenove", tt)
    media, hb, jb = bg("e", "nast", a, b)
    h1, j1 = fx("e", a, leak=False)
    h = hb + h1 + T("e-1", 300, 120, "O VERMELHO") + T("e-2", 420, 90, "NEM ERA NOVIDADE") + T("e-3", 530, 150, "THOMAS NAST", G) + T("e-4", 700, 90, "SÉCULO XIX") + note("e-o", 820, "ilustrador da revista Harper's Weekly")
    j = (j1 + jb + blur_in("#e-1", a + .05) + hide("e-2", "e-3", "e-4", "e-o") + blur_in("#e-2", a + .7) + pop("#e-3", tt - .1, 1.25) + blur_in("#e-4", td - .2) + fade("#e-o", tt + .8, .97))
    return h, j, media

# 6 — 1931: a agência D'Arcy quer um Papai Noel caloroso
def s6(c):
    a, b = c.a, c.b; td = c.wt("D'Arcy", a); tc = c.wt("caloroso", td)
    media, hb, jb = bg("f", "agencia", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + T("f-1", 300, 170, '<span id="f-n">1925</span>') + T("f-2", 480, 96, "AGÊNCIA D'ARCY") + T("f-3", 590, 80, "QUER UM PAPAI NOEL") + T("f-4", 680, 150, "CALOROSO", G)
    j = (j1 + jb + whip("#f-w", a) + yearcount("f-n", a + .05, 1925, 1931, 1.2) + hide("f-2", "f-3", "f-4") + blur_in("#f-2", td - .15) + blur_in("#f-3", td + .4) + pop("#f-4", tc - .1, 1.25))
    return h, j, media

# 7 — o ilustrador: Haddon Sundblom
def s7(c):
    a, b = c.a, c.b; th = c.wt("Haddon", a)
    media, hb, jb = bg("g", "sundblom", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + T("g-1", 320, 90, "O ILUSTRADOR") + letters(T("g-2", 430, 130, "HADDON SUNDBLOM", G), "HADDON SUNDBLOM")
    j = (j1 + jb + slide("#g-w", a) + blur_in("#g-1", a + .05)
         + f'tl.fromTo("#g-2 .l",{{opacity:.0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:.045,ease:"power2.out"}},{th-.1:.3f});')
    return h, j, media

# 8 — RE-GANCHO: a parte que quase ninguém conhece
def s8(c):
    a, b = c.a, c.b; tq = c.wt("quase", a)
    media, hb, jb = bg("h", "vira", a, b)
    h1, j1 = fx("h", a, leak=False)
    h = hb + h1 + T("h-1", 310, 120, "AGORA VEM A PARTE") + T("h-2", 440, 96, "QUE QUASE NINGUÉM CONHECE", O) + card("h", 600)
    h = h.replace('font-size:96px;color:#FF6B35">QUE', 'font-size:78px;color:#FF6B35">QUE')
    j = (j1 + jb + hide("h-2") + blur_in("#h-1", a + .02) + pop("#h-2", tq - .25)
         + f'tl.fromTo("#h-card",{{y:260,opacity:0,rotate:6}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tq+.2:.3f});')
    return h, j, media

# 9 — CLÍMAX: Lou Prentiss revelado
def s9(c):
    a, b = c.a, c.b; tv = c.wt("vendedor", a); tam = c.wt("amigo", tv)
    media, hb, jb = bg("i", "prentiss", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + card("i", 330, reveal=True) + note("i-o", 600, "segundo a The Coca-Cola Company") + T("i-1", 700, 96, "VENDEDOR APOSENTADO") + T("i-2", 810, 120, "AMIGO DO PINTOR", G)
    j = (j1 + jb + hide("i-o", "i-1", "i-2") + f'tl.fromTo("#i-card",{{scale:1.2,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a:.3f});'
         + f'tl.to("#i-r0",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{a+.4:.3f});'
         + f'tl.to("#i-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{a+.85:.3f});tl.to("#i-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{a+1.05:.3f});'
         + fade("#i-o", a + 1.3, .97) + blur_in("#i-1", tv - .2) + pop("#i-2", tam - .1, 1.2))
    return h, j, media

# 10 — o espelho: o Papai Noel virou o pintor
def s10(c):
    a, b = c.a, c.b; te = c.wt("espelho", a); tv = c.wt("virou", te)
    media, hb, jb = bg("j", "espelho", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + T("j-1", 300, 84, "QUANDO PRENTISS MORREU") + T("j-2", 410, 96, "SUNDBLOM PINTOU NO") + T("j-3", 520, 170, "ESPELHO", G) + T("j-4", 730, 84, "O PAPAI NOEL VIROU ELE")
    j = (j1 + jb + whip("#j-w", a) + blur_in("#j-1", a + .05) + hide("j-2", "j-3", "j-4") + blur_in("#j-2", te - .9) + pop("#j-3", te - .1, 1.3) + blur_in("#j-4", tv - .4))
    return h, j, media

# 11 — 1931–1964: 33 anos de anúncios
def s11(c):
    a, b = c.a, c.b; tf = c.wt("foram", a + 1); tn = c.wt("anúncios", tf)
    media, hb, jb = bg("k", "revistas", a, b)
    h1, j1 = fx("k", a)
    h = (hb + h1 + T("k-1", 300, 120, "1931 – 1964") + T("k-2", 450, 220, '<span id="k-n">0</span> ANOS', G) + T("k-3", 690, 96, "DE ANÚNCIOS")
         + note("k-o", 820, "em revistas como Saturday Evening Post, National Geographic e The New Yorker"))
    j = (j1 + jb + slide("#k-w", a) + blur_in("#k-1", a + .05) + hide("k-2", "k-3", "k-o") + pop("#k-2", tf - .1, 1.15) + yearcount("k-n", tf - .1, 0, 33, 1.0)
         + blur_in("#k-3", tn - .2) + fade("#k-o", tn + .2, .97))
    return h, j, media

# 12 — síntese: não criou, ajudou a fixar
def s12(c):
    a, b = c.a, c.b; ta = c.wt("Ajudou", a); tr = c.wt("rosto", ta)
    media, hb, jb = bg("l", "sala", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + T("l-1", 300, 130, "A COCA-COLA") + T("l-2", 430, 76, "NÃO CRIOU O PAPAI NOEL") + T("l-3", 560, 110, "AJUDOU A FIXAR") + T("l-4", 680, 150, "O ROSTO DELE", G)
    j = (j1 + jb + whip("#l-w", a) + blur_in("#l-1", a + .05) + hide("l-2", "l-3", "l-4") + blur_in("#l-2", a + .7) + blur_in("#l-3", ta - .1) + pop("#l-4", tr - .1, 1.2))
    return h, j, media

# 13 — pergunta
def s13(c):
    a, b = c.a, c.b; tv = c.wt("você", a)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-p1", 340, 150, "QUE MARCA") + T("o-p2", 500, 110, "VOCÊ LIGA AO NATAL?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + hide("o-p2") + blur_in("#o-p1", a + .05) + pop("#o-p2", tv - .05) + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-1.35:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
