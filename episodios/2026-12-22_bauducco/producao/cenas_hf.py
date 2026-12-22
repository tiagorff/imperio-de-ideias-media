# EP30 — Bauducco: a dívida e a massa-mãe (MODO FILME v2)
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


# cartão do loop aberto: o que veio na bagagem, tarjado até o clímax
LBL = "O SEGREDO NA BAGAGEM:"
def card(pre, top, reveal=False):
    inner = ('<div data-layout-ignore style="position:absolute;left:0;top:0;height:140px;line-height:150px;white-space:nowrap;'
             'font-family:Bebas;font-size:138px;letter-spacing:.02em;color:#C2410C">MASSA-MÃE</div>') if reveal else ""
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

CHAPTERS = [(1, 2, "PRÓLOGO", "BAUDUCCO"), (3, 5, "01  A DÍVIDA", "1948"), (6, 7, "02  A APOSTA", "1952"),
            (8, 10, "03  O SEGREDO", "A BAGAGEM"), (11, 12, "04  O IMPÉRIO", "1960–HOJE"), (13, 13, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *Bauducco*", 2), ("nasceu de uma", 3), ("*dívida* que", 2), ("ninguém pagou.", 2)],
 2: [("E o *segredo* dela", 4), ("veio na bagagem,", 3), ("enrolado num", 2), ("*pano molhado*.", 2)],
 3: [("Em *1948*,", 7), ("Carlo Bauducco", 2), ("chega a *São Paulo*.", 4)],
 4: [("Ele não veio", 3), ("fazer *doce*.", 2), ("Veio *cobrar* máquinas", 3), ("mandadas ao Brasil", 3), ("e *nunca pagas*.", 3)],
 5: [("Segundo o filho,", 3), ("*Luigi*,", 1), ("recuperou só", 2), ("*parte* do dinheiro.", 3)],
 6: [("Só que ele nota:", 4), ("no *Natal* paulistano,", 3), ("quase *ninguém*", 2), ("come *panetone*.", 2)],
 7: [("Ele se muda", 3), ("de vez.", 2), ("Em *52*,", 4), ("abre uma doceria", 3), ("no *Brás*.", 2)],
 8: [("Agora vem", 2), ("a parte *curiosa*:", 3), ("o que estava", 3), ("na *bagagem*.", 2)],
 9: [("Uma *massa*", 2), ("*fermentada* italiana,", 2), ("num pano úmido.", 3), ("A *mãe*", 2), ("de todos os panetones.", 4)],
 10: [("Segundo a empresa,", 3), ("todo panetone", 2), ("*Bauducco* ainda", 2), ("nasce dessa", 2), ("mesma *massa*.", 2)],
 11: [("Nos anos *60*,", 3), ("vem a fábrica", 3), ("em *Guarulhos*.", 2), ("Depois, o", 2), ("*Chocottone*.", 1)],
 12: [("Hoje, são", 2), ("mais de", 2), ("*75 milhões*", 4), ("de panetones", 2), ("por ano.", 2)],
 13: [("Ele veio cobrar", 3), ("uma *dívida*.", 2), ("E encontrou", 2), ("um *mercado*", 2), ("que ninguém via.", 3), ("Você *enxergaria*?", 2)],
}

def yearcount(id_, t, v0, v1, d):
    return count(id_, t, v0, v1, d).replace("toLocaleString('pt-BR')", "toString()")

# 1 — GANCHO / CAPA: marca + dívida no quadro 0
def s1(c):
    a, b = c.a, c.b; tn = c.wt("ninguém", a)
    media, hb, jb = bg("a", "mala", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + '<div style="position:absolute;left:0;top:230px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>'
         '<div class="tag" style="top:296px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 360, 190, "BAUDUCCO", G) + T("a-t0", 580, 92, "NASCEU DE UMA DÍVIDA")
         + stampbox("a-s", 720, "NUNCA PAGA", 110))
    j = j1 + jb + hide("a-s") + stamp_in("#a-s", tn - .1)
    return h, j, media

# 2 — LOOP ABERTO: o segredo tarjado
def s2(c):
    a, b = c.a, c.b; tb = c.wt("bagagem", a); tp = c.wt("pano", tb)
    media, hb, jb = bg("b", "pano", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 310, 108, "O SEGREDO DA MARCA") + card("b", 460) + T("b-t2", 740, 110, "NUM PANO MOLHADO", G)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tb-.4:.3f});' + pop("#b-t2", tp - .1, 1.2))
    return h, j, media

# 3 — 1948, São Paulo
def s3(c):
    a, b = c.a, c.b; tc = c.wt("Carlo", a); ts = c.wt("São", tc)
    media, hb, jb = bg("c", "chegada", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + T("c-1", 300, 170, '<span id="c-n">1940</span>') + T("c-2", 480, 96, "CARLO BAUDUCCO") + T("c-3", 590, 150, "SÃO PAULO", G) + note("c-o", 770, "um italiano recém-chegado ao Brasil")
    j = (j1 + jb + whip("#c-w", a) + yearcount("c-n", a + .05, 1940, 1948, 1.0) + hide("c-2", "c-3", "c-o")
         + blur_in("#c-2", tc - .1) + pop("#c-3", ts - .15, 1.25) + fade("#c-o", ts + .3, .97))
    return h, j, media

# 4 — não veio fazer doce: veio cobrar
def s4(c):
    a, b = c.a, c.b; tv = c.wt("Veio", a + .5); tm = c.wt("máquinas", tv); tn = c.wt("nunca", tm)
    media, hb, jb = bg("d", "maquinas", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-1", 300, 100, "ELE NÃO VEIO FAZER DOCE") + T("d-2", 430, 140, "VEIO COBRAR", G) + T("d-3", 580, 92, "MÁQUINAS ENVIADAS AO BRASIL")
         + stampbox("d-s", 700, "NUNCA PAGAS", 104) + note("d-o", 880, "o tipo de máquina varia conforme o relato"))
    h = h.replace('font-size:100px">ELE NÃO', 'font-size:84px">ELE NÃO').replace('font-size:92px">MÁQUINAS', 'font-size:72px">MÁQUINAS')
    j = (j1 + jb + slide("#d-w", a) + blur_in("#d-1", a + .05) + hide("d-2", "d-3", "d-s", "d-o") + pop("#d-2", tv - .1, 1.2)
         + blur_in("#d-3", tm - .1) + stamp_in("#d-s", tn - .05) + fade("#d-o", tn + .4, .97))
    return h, j, media

# 5 — o filho: recuperou só parte
def s5(c):
    a, b = c.a, c.b; tl_ = c.wt("Luigi", a); tp = c.wt("parte", tl_)
    media, hb, jb = bg("e", "dinheiro", a, b)
    h1, j1 = fx("e", a, leak=False)
    h = hb + h1 + T("e-1", 300, 84, "SEGUNDO O FILHO, LUIGI") + T("e-2", 410, 110, "RECUPEROU SÓ") + T("e-3", 520, 200, "PARTE", G) + T("e-4", 730, 96, "DO DINHEIRO") + note("e-o", 860, "relato de Luigi Bauducco à Veja São Paulo, 2009")
    j = (j1 + jb + hide("e-2", "e-3", "e-4", "e-o") + blur_in("#e-1", a + .05) + fade("#e-o", tl_ + .2, .97) + blur_in("#e-2", tp - .5) + pop("#e-3", tp - .12, 1.3) + blur_in("#e-4", tp + .25))
    return h, j, media

# 6 — o Natal sem panetone
def s6(c):
    a, b = c.a, c.b; tn = c.wt("Natal", a); tq = c.wt("ninguém", tn); tp = c.wt("panetone", tq)
    media, hb, jb = bg("f", "natal", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + T("f-1", 310, 94, "NATAL EM SÃO PAULO") + T("f-2", 440, 120, "QUASE NINGUÉM") + T("f-3", 570, 150, "COME PANETONE", G) + note("f-o", 745, "o doce ainda era raro na cidade")
    j = (j1 + jb + whip("#f-w", a) + hide("f-1", "f-2", "f-3", "f-o") + blur_in("#f-1", tn - .2) + blur_in("#f-2", tq - .15) + pop("#f-3", tp - .15, 1.25) + fade("#f-o", tp + .3, .97))
    return h, j, media

# 7 — 1952, a doceria no Brás
def s7(c):
    a, b = c.a, c.b; tc = c.wt("cinquenta", a); td = c.wt("doceria", tc); tb = c.wt("Brás", td)
    media, hb, jb = bg("g", "doceria", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + T("g-0", 300, 110, "ELE SE MUDA DE VEZ") + T("g-1", 300, 170, '<span id="g-n">1948</span>') + T("g-2", 480, 96, "UMA DOCERIA NO") + T("g-3", 580, 230, "BRÁS", G) + note("g-o", 820, "a Doceria Bauducco, em São Paulo")
    j = (j1 + jb + slide("#g-w", a) + hide("g-1", "g-2", "g-3", "g-o") + blur_in("#g-0", a + .05) + out("#g-0", tc - .3)
         + fade("#g-1", tc - .1, 1, .2) + yearcount("g-n", tc - .1, 1948, 1952, .7) + blur_in("#g-2", td - .2) + pop("#g-3", tb - .12, 1.3) + fade("#g-o", tb + .3, .97))
    return h, j, media

# 8 — RE-GANCHO: o que estava na bagagem
def s8(c):
    a, b = c.a, c.b; tc = c.wt("curiosa", a); tb = c.wt("bagagem", tc)
    media, hb, jb = bg("h", "bagagem", a, b)
    h1, j1 = fx("h", a, leak=False)
    h = hb + h1 + T("h-1", 310, 130, "AGORA VEM") + T("h-2", 440, 130, "A PARTE CURIOSA", O) + card("h", 620)
    j = (j1 + jb + hide("h-2") + blur_in("#h-1", a + .02) + pop("#h-2", tc - .25)
         + f'tl.fromTo("#h-card",{{y:260,opacity:0,rotate:6}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tb-.5:.3f});')
    return h, j, media

# 9 — CLÍMAX: a massa-mãe revelada
def s9(c):
    a, b = c.a, c.b; tm = c.wt("mãe", a + 1)
    media, hb, jb = bg("i", "massa", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + card("i", 330, reveal=True) + note("i-o", 600, "fermento natural trazido da Itália") + T("i-1", 700, 92, "A MÃE DE TODOS") + T("i-2", 800, 130, "OS PANETONES", G)
    j = (j1 + jb + hide("i-o", "i-1", "i-2") + f'tl.fromTo("#i-card",{{scale:1.2,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a:.3f});'
         + f'tl.to("#i-r0",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{a+.35:.3f});'
         + f'tl.to("#i-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{a+.8:.3f});tl.to("#i-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{a+1.0:.3f});'
         + fade("#i-o", a + 1.2, .97) + blur_in("#i-1", tm - .3) + pop("#i-2", tm + .2, 1.2))
    return h, j, media

# 10 — a mesma massa até hoje (segundo a empresa)
def s10(c):
    a, b = c.a, c.b; tt = c.wt("todo", a); tmm = c.wt("mesma", tt)
    media, hb, jb = bg("j", "forno", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + T("j-1", 300, 84, "SEGUNDO A EMPRESA,") + T("j-2", 400, 104, "TODO PANETONE") + T("j-3", 505, 104, "AINDA NASCE DA") + T("j-4", 615, 150, "MESMA MASSA", G) + note("j-o", 790, "afirmação da Bauducco relatada pela imprensa")
    j = (j1 + jb + whip("#j-w", a) + hide("j-2", "j-3", "j-4", "j-o") + blur_in("#j-1", a + .05) + blur_in("#j-2", tt - .1) + blur_in("#j-3", tt + .7) + pop("#j-4", tmm - .1, 1.25) + fade("#j-o", tmm + .4, .97))
    return h, j, media

# 11 — anos 60, Guarulhos; depois, o Chocottone
def s11(c):
    a, b = c.a, c.b; tg = c.wt("Guarulhos", a); td = c.wt("Depois", tg); tc = c.wt("Chocottone", td)
    media, hb, jb = bg("k", "fabrica", a, b)
    h1, j1 = fx("k", a)
    h = hb + h1 + T("k-1", 300, 160, "ANOS 60") + T("k-2", 465, 92, "FÁBRICA EM GUARULHOS") + T("k-3", 600, 80, "DEPOIS,") + T("k-4", 680, 170, "CHOCOTTONE", G)
    j = (j1 + jb + slide("#k-w", a) + blur_in("#k-1", a + .05) + hide("k-2", "k-3", "k-4") + blur_in("#k-2", tg - .4) + blur_in("#k-3", td - .1) + pop("#k-4", tc - .1, 1.25))
    return h, j, media

# 12 — hoje: mais de 75 milhões por ano
def s12(c):
    a, b = c.a, c.b; tm = c.wt("setenta", a)
    media, hb, jb = bg("l", "milhoes", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + T("l-1", 310, 120, "HOJE, MAIS DE") + T("l-2", 450, 220, '<span id="l-n">0</span> MI', G) + T("l-3", 690, 96, "DE PANETONES POR ANO") + note("l-o", 830, "números divulgados pela empresa (2019–2022)")
    j = (j1 + jb + whip("#l-w", a) + blur_in("#l-1", a + .05) + hide("l-2", "l-3", "l-o") + pop("#l-2", tm - .15, 1.15) + count("l-n", tm - .15, 0, 75, 1.1)
         + blur_in("#l-3", tm + .9) + fade("#l-o", tm + 1.3, .97))
    return h, j, media

# 13 — moral + pergunta
def s13(c):
    a, b = c.a, c.b; te = c.wt("encontrou", a); tv = c.wt("Você", te)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-q1", 340, 84, "VEIO COBRAR UMA DÍVIDA") + T("o-q2", 455, 110, "ACHOU UM MERCADO", G) + T("o-p1", 340, 150, "VOCÊ") + T("o-p2", 490, 150, "ENXERGARIA?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .1) + pop("#o-q2", te - .1) + out("#o-q1", tv - .3) + out("#o-q2", tv - .3)
         + blur_in("#o-p1", tv - .05) + pop("#o-p2", tv + .3) + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-1.35:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
