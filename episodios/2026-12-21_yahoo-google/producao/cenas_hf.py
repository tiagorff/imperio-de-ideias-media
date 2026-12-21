# EP29 — Yahoo x Google: a chance perdida duas vezes (MODO FILME v2)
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


# cartão do loop aberto: o preço da conta, tarjado até o clímax
LBL = "O PREÇO DA CONTA:"
def card(pre, top, reveal=False):
    inner = ('<div data-layout-ignore style="position:absolute;left:0;top:0;height:140px;line-height:150px;white-space:nowrap;'
             'font-family:Bebas;font-size:138px;letter-spacing:.02em;color:#C2410C">US$ 4,48 BI</div>') if reveal else ""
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

CHAPTERS = [(1, 2, "PRÓLOGO", "YAHOO x GOOGLE"), (3, 5, "01  A PRIMEIRA CHANCE", "1994–1998"),
            (6, 8, "02  A SEGUNDA CHANCE", "2000–2002"), (9, 9, "03  A VIRADA", "2008"),
            (10, 11, "04  A CONTA", "2017"), (12, 12, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("O *Yahoo*", 2), ("deixou o *Google*", 3), ("escapar.", 1), ("*Duas vezes*.", 2)],
 2: [("A *conta*", 2), ("veio depois,", 2), ("num *preço*", 2), ("que parece piada.", 3)],
 3: [("*Stanford*, 1994:", 4), ("dois estudantes", 2), ("criam uma", 2), ("*lista de sites*.", 3), ("Nasce o *Yahoo*.", 3)],
 4: [("Quatro anos depois,", 3), ("outros dois", 2), ("estudantes oferecem", 2), ("sua *tecnologia*", 2), ("de *busca*:", 2), ("*1 milhão* de dólares.", 4)],
 5: [("O Yahoo", 2), ("diz *não*.", 2), ("Os dois criam", 3), ("a própria empresa:", 3), ("*Google*.", 1)],
 6: [("Em *2000*,", 3), ("o Yahoo coloca", 3), ("o *Google*", 2), ("no próprio site.", 3), ("E *paga* por isso.", 4)],
 7: [("Em *2002*,", 5), ("tenta *comprar*", 2), ("o rival:", 2), ("oferece cerca de", 3), ("*3 bilhões*.", 2)],
 8: [("Segundo a", 2), ("revista *Wired*,", 2), ("a própria equipe", 3), ("avisa: vale", 2), ("pelo menos *5*.", 3), ("Não há *acordo*.", 3)],
 9: [("Mas aqui", 2), ("a história *vira*.", 3), ("A *Microsoft*", 2), ("oferece *44 bilhões*", 5), ("pelo Yahoo.", 2), ("Ele *recusa*.", 2)],
 10: [("E em *2017*,", 6), ("o Yahoo", 2), ("é *vendido*.", 2), ("Por *menos*", 2), ("de *quatro e meio*.", 4)],
 11: [("*Menos*", 1), ("do que valia", 3), ("o *Google*,", 2), ("*15 anos* antes.", 3)],
 12: [("Às vezes,", 2), ("*caro* é", 2), ("o negócio", 2), ("que você *não faz*.", 4), ("Que *chance*", 2), ("você perdeu?", 2)],
}

# 1 — GANCHO / CAPA
def s1(c):
    a, b = c.a, c.b; te = c.wt("escapar", a); td = c.wt("Duas", te)
    media, hb, jb = bg("a", "porta", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + '<div style="position:absolute;left:0;top:230px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>'
         '<div class="tag" style="top:296px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 345, 250, "YAHOO") + T("a-t0", 590, 96, "DEIXOU ESCAPAR O")
         + T("a-t2", 690, 210, "GOOGLE", G) + stampbox("a-s", 915, "2 VEZES", 100))
    j = (j1 + jb + hide("a-s") + f'tl.to("#a-t2",{{scale:1.05,duration:.18,ease:"power2.out"}},{te-.05:.3f});'
         + f'tl.to("#a-t2",{{scale:1,duration:.3,ease:"power2.inOut"}},{te+.15:.3f});' + stamp_in("#a-s", td - .1))
    return h, j, media

# 2 — LOOP ABERTO: o preço tarjado
def s2(c):
    a, b = c.a, c.b; tp = c.wt("preço", a); tj = c.wt("parece", tp)
    media, hb, jb = bg("b", "envelope", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 310, 108, "A CONTA VEIO DEPOIS") + card("b", 460) + T("b-t2", 740, 120, "PARECE PIADA", G)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.6:.3f});' + pop("#b-t2", tj - .1, 1.2))
    return h, j, media

# 3 — Stanford, 1994
def s3(c):
    a, b = c.a, c.b; tl_ = c.wt("lista", a); ty = c.wt("Yahoo", tl_)
    media, hb, jb = bg("c", "stanford", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + T("c-1", 300, 130, "STANFORD, 1994") + T("c-2", 440, 96, "UMA LISTA DE SITES") + T("c-3", 550, 230, "YAHOO", G) + note("c-o", 790, "criado por Jerry Yang e David Filo")
    j = (j1 + jb + whip("#c-w", a) + blur_in("#c-1", a + .05) + hide("c-2", "c-3", "c-o") + blur_in("#c-2", tl_ - .3) + pop("#c-3", ty - .15, 1.3) + fade("#c-o", tl_ - .1, .97))
    return h, j, media

# 4 — 1998: a oferta de US$ 1 milhão
def s4(c):
    a, b = c.a, c.b; tt = c.wt("tecnologia", a); tm = c.wt("milhão", tt)
    media, hb, jb = bg("d", "oferta", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + T("d-y", 300, 160, '<span id="d-yn">1994</span>') + T("d-2", 465, 92, "TECNOLOGIA DE BUSCA") + T("d-3", 570, 150, "US$ 1 MILHÃO", G) + note("d-o", 735, "pela venda ou licença: as fontes divergem")
    j = (j1 + jb + slide("#d-w", a) + count("d-yn", a + .05, 1994, 1998, .8).replace("toLocaleString('pt-BR')", "toString()")
         + hide("d-2", "d-3", "d-o") + blur_in("#d-2", tt - .2) + pop("#d-3", tm - .3, 1.25) + fade("#d-o", tm + .1, .97))
    return h, j, media

# 5 — o não e o Google
def s5(c):
    a, b = c.a, c.b; tn = c.wt("não", a); tc = c.wt("criam", tn); tg = c.wt("Google", tc)
    media, hb, jb = bg("e", "garagem", a, b)
    h1, j1 = fx("e", a, leak=False)
    h = hb + h1 + stampbox("e-s", 310, "NÃO", 170, -5) + T("e-1", 560, 96, "NASCE A PRÓPRIA EMPRESA") + T("e-2", 660, 230, "GOOGLE", G) + note("e-o", 895, "Larry Page e Sergey Brin, 1998")
    h = h.replace("font-size:96px\">NASCE A", "font-size:84px\">NASCE A")
    j = j1 + jb + hide("e-s", "e-1", "e-2", "e-o") + stamp_in("#e-s", tn - .1) + blur_in("#e-1", tc - .1) + pop("#e-2", tg - .15, 1.3) + fade("#e-o", tc + .4, .97)
    return h, j, media

# 6 — 2000: o Yahoo coloca o Google no próprio site
def s6(c):
    a, b = c.a, c.b; tg = c.wt("Google", a); tp = c.wt("paga", tg)
    media, hb, jb = bg("f", "servidores", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + T("f-1", 300, 160, "2000") + T("f-2", 465, 92, "A BUSCA DO YAHOO") + T("f-3", 565, 92, "PASSA A SER GOOGLE") + T("f-4", 690, 130, "E ELE PAGA", G) + note("f-o", 835, "cerca de US$ 7 milhões por ano")
    j = (j1 + jb + slide("#f-w", a) + blur_in("#f-1", a + .05) + hide("f-2", "f-3", "f-4", "f-o") + blur_in("#f-2", tg - .7) + blur_in("#f-3", tg - .1) + pop("#f-4", tp - .15) + fade("#f-o", tp + .2, .97))
    return h, j, media

# 7 — 2002: a oferta
def s7(c):
    a, b = c.a, c.b; tc = c.wt("comprar", a); tb = c.wt("três", tc)
    media, hb, jb = bg("g", "cheque", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + T("g-1", 300, 160, '<span id="g-n">2000</span>') + T("g-2", 465, 96, "OFERTA PELO GOOGLE") + T("g-3", 575, 150, "US$ 3 BILHÕES", G) + note("g-o", 740, "valor aproximado, na gestão de Terry Semel")
    j = (j1 + jb + whip("#g-w", a) + count("g-n", a + .05, 2000, 2002, .6).replace("toLocaleString('pt-BR')", "toString()") + hide("g-2", "g-3", "g-o")
         + blur_in("#g-2", tc - .1) + pop("#g-3", tb - .2, 1.25) + fade("#g-o", tb + .1, .97))
    return h, j, media

# 8 — vale pelo menos cinco; sem acordo
def s8(c):
    a, b = c.a, c.b; te = c.wt("equipe", a); tv = c.wt("vale", te); t5 = c.wt("cinco", tv); ta = c.wt("Não", t5)
    media, hb, jb = bg("h", "equipe", a, b)
    h1, j1 = fx("h", a)
    h = hb + h1 + T("h-1", 300, 96, "A EQUIPE AVISA: VALE") + T("h-2", 400, 96, "PELO MENOS") + T("h-3", 500, 160, "US$ 5 BILHÕES", G) + note("h-o", 670, "relato da revista Wired, 2007") + stampbox("h-s", 770, "SEM ACORDO", 110)
    h = h.replace("font-size:160px;color:#FBBF24\">US$ 5", "font-size:148px;color:#FBBF24\">US$ 5")
    j = (j1 + jb + hide("h-1", "h-2", "h-3", "h-o", "h-s") + fade("#h-o", a + .5, .97) + blur_in("#h-1", te - .2) + blur_in("#h-2", tv - .05) + pop("#h-3", t5 - .2, 1.25) + stamp_in("#h-s", ta - .05))
    return h, j, media

# 9 — RE-GANCHO: Microsoft, 2008
def s9(c):
    a, b = c.a, c.b; tv = c.wt("vira", a); tm = c.wt("Microsoft", tv); tq = c.wt("quarenta", tm); tr = c.wt("recusa", tq)
    media, hb, jb = bg("i", "recusa", a, b)
    h1, j1 = fx("i", a, leak=False)
    h = (hb + h1 + T("i-q1", 340, 130, "MAS AQUI") + T("i-q2", 470, 130, "A HISTÓRIA VIRA", O) + T("i-1", 300, 110, "2008: MICROSOFT") + T("i-2", 420, 90, "OFERECE PELO YAHOO")
         + T("i-3", 520, 170, 'US$ <span id="i-n">0</span> BI', G) + note("i-o", 700, "US$ 44,6 bilhões, em fevereiro de 2008") + stampbox("i-s", 800, "RECUSADA", 120))
    j = (j1 + jb + hide("i-1", "i-2", "i-3", "i-o", "i-s") + blur_in("#i-q1", a + .02) + pop("#i-q2", tv - .2) + out("#i-q1", tm - .4) + out("#i-q2", tm - .4)
         + blur_in("#i-1", tm - .12) + blur_in("#i-2", tm + .35) + pop("#i-3", tq - .1, 1.2) + count("i-n", tq - .1, 0, 44, .9) + fade("#i-o", tq + .7, .97) + stamp_in("#i-s", tr - .1))
    return h, j, media

# 10 — CLÍMAX: vendido, e o preço revelado
def s10(c):
    a, b = c.a, c.b; tv = c.wt("vendido", a); tp = c.wt("Por", tv)
    media, hb, jb = bg("j", "vazio", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + T("j-1", 295, 160, "2017") + card("j", 480, reveal=True) + note("j-o", 760, "negócio de internet do Yahoo, vendido à Verizon")
    j = (j1 + jb + blur_in("#j-1", a + .05) + hide("j-o") + f'tl.fromTo("#j-card",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"expo.out"}},{a+.7:.3f});'
         + fade("#j-o", tv, .97) + f'tl.to("#j-r0",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tp-.05:.3f});'
         + f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tp+.4:.3f});tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tp+.6:.3f});')
    return h, j, media

# 11 — menos do que valia o Google
def s11(c):
    a, b = c.a, c.b; tg = c.wt("Google", a)
    media, hb, jb = bg("k", "balanca", a, b)
    h1, j1 = fx("k", a, leak=False, flash=False)
    h = hb + h1 + T("k-1", 300, 80, "YAHOO, 2017") + T("k-2", 375, 130, "US$ 4,48 BI") + T("k-3", 540, 80, "GOOGLE, 2002", G) + T("k-4", 615, 170, "US$ 5 BI", G) + note("k-o", 800, "estimativa da equipe do Yahoo, segundo a Wired")
    j = (j1 + jb + blur_in("#k-1", a + .02) + blur_in("#k-2", a + .1) + hide("k-3", "k-4", "k-o") + blur_in("#k-3", tg - .35) + pop("#k-4", tg - .2, 1.25) + fade("#k-o", tg, .97))
    return h, j, media

# 12 — moral + pergunta
def s12(c):
    a, b = c.a, c.b; tc = c.wt("caro", a); tn = c.wt("não", tc); tq = c.wt("Que", tn + .3); tp = c.wt("perdeu", tq)
    media, hb, jb = bg("o", "trem", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-q1", 340, 110, "CARO É O NEGÓCIO") + T("o-q2", 455, 110, "QUE VOCÊ NÃO FAZ", G) + T("o-p1", 340, 150, "QUE CHANCE") + T("o-p2", 490, 150, "VOCÊ PERDEU?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .1) + pop("#o-q2", tn - .4) + out("#o-q1", tq - .25) + out("#o-q2", tq - .25)
         + blur_in("#o-p1", tq) + pop("#o-p2", tp - .3) + f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-1.9:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
