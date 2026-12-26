# EP34 — Banco Medici: os dois empréstimos (MODO FILME v2)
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


# cartão do loop aberto: os dois devedores, tarjados até o clímax
LBL = "QUEM PEGOU O DINHEIRO:"
NAMES = [("EDUARDO IV", "REI DA INGLATERRA"), ("CARLOS, O TEMERÁRIO", "DUQUE DA BORGONHA")]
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


CHAPTERS = [(1, 2, "PRÓLOGO", "BANCO MEDICI"), (3, 7, "01  A ASCENSÃO", "1397–1492"), (8, 11, "02  OS DEVEDORES", "1460–1477"),
            (12, 13, "03  A QUEDA", "1478–1494"), (14, 14, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("O *Banco Medici*", 3), ("ajudou a bancar", 3), ("o *Renascimento*.", 2), ("E dois empréstimos", 3), ("ajudaram a afundá-lo.", 3)],
 2: [("Quem pegou", 2), ("esse *dinheiro*?", 2), ("Já já eu conto.", 4)],
 3: [("Florença, *1397*.", 7), ("Giovanni de Médici", 3), ("funda o *banco*.", 3)],
 4: [("O maior cliente", 3), ("é o *papa*.", 3), ("Roma chega a render", 4), ("*mais da metade*", 3), ("do lucro.", 2)],
 5: [("*Cosimo*, o filho,", 3), ("abre filiais", 2), ("de Veneza a Londres.", 4)],
 6: [("E o dinheiro", 3), ("vira *arte*:", 2), ("Lourenço, o neto,", 3), ("acolhe o jovem", 3), ("*Michelangelo*.", 1)],
 7: [("Só que Lourenço", 3), ("*não ligava*", 2), ("para o banco.", 3)],
 8: [("E aqui", 2), ("a história *vira*.", 3)],
 9: [("Em Londres,", 2), ("o banco empresta", 3), ("ao rei *Eduardo IV*,", 4), ("em plena guerra.", 3)],
 10: [("Em Bruges,", 2), ("empresta ao duque", 3), ("da Borgonha,", 2), ("*Carlos, o Temerário*.", 3)],
 11: [("Em *1477*,", 7), ("o duque morre", 3), ("em batalha.", 2), ("A dívida *fica*.", 3)],
 12: [("Um ano depois,", 3), ("as duas filiais", 3), ("fecham no *prejuízo*.", 3)],
 13: [("Em *1494*,", 4), ("os Médici", 2), ("são expulsos.", 2), ("O banco *acaba*.", 3)],
 14: [("Emprestar a quem manda", 4), ("pode custar *caro*.", 3), ("Você emprestaria", 2), ("a um *rei*?", 3)],
}

def lt(sel, t, st=.045):
    return f'tl.fromTo("{sel} .l",{{opacity:0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:{st},ease:"power2.out"}},{t:.3f});'

def unbar(pre, k, t):
    return f'tl.to("#{pre}-r{k}",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{t:.3f});'

# 1 — GANCHO / CAPA: marca + Renascimento + dois empréstimos no quadro 0
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:308px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 362, 150, "BANCO MEDICI", G)
         + T("a-t0", 550, 80, "BANCOU O RENASCIMENTO") + T("a-t2", 650, 80, "E AFUNDOU COM") + stampbox("a-s", 770, "2 EMPRÉSTIMOS", 92))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: quem pegou o dinheiro (dois nomes tarjados)
def s2(c):
    a, b = c.a, c.b; tq = c.wt("Quem", a); tc = c.wt("conto", tq)
    media, hb, jb = bg("b", "devedores", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 300, 96, "QUEM PEGOU") + T("b-t2", 400, 110, "O DINHEIRO?", G) + card("b", 600)
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", tq - .1) + pop("#b-t2", tq + .55, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tq+1.0:.3f});')
    return h, j, media

# 3 — Florença, 1397: Giovanni de' Medici funda o banco
def s3(c):
    a, b = c.a, c.b; tg = c.wt("Giovanni", a); tf = c.wt("funda", tg)
    media, hb, jb = bg("c", "florenca", a, b)
    h1, j1 = fx("c", a)
    h = (hb + h1 + T("c-0", 300, 130, 'FLORENÇA, <span id="c-n">1300</span>') + letters(T("c-1", 460, 116, "GIOVANNI DE' MEDICI", G), "GIOVANNI DE' MEDICI")
         + T("c-2", 600, 90, "FUNDA O BANCO") + note("c-o", 720, "um banco de família, na Itália do século XIV"))
    j = (j1 + jb + slide("#c-w", a) + blur_in("#c-0", a + .05) + yearcount("c-n", a + .1, 1300, 1397, 1.4) + hide("c-2", "c-o")
         + lt("#c-1", tg - .1) + blur_in("#c-2", tf - .15) + fade("#c-o", tf + .6, .97))
    return h, j, media

# 4 — o maior cliente é o papa; Roma chega a render mais da metade do lucro
def s4(c):
    a, b = c.a, c.b; tp = c.wt("papa", a); tm = c.wt("metade", tp)
    media, hb, jb = bg("d", "papa", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-1", 300, 100, "O MAIOR CLIENTE") + T("d-2", 420, 190, "O PAPA", G)
         + T("d-3", 640, 96, 'ATÉ <span id="d-n">0</span>% DO LUCRO') + note("d-o", 760, "vinha da filial de Roma, entre 1420 e 1435"))
    j = (j1 + jb + whip("#d-w", a) + blur_in("#d-1", a + .05) + hide("d-2", "d-3", "d-o") + pop("#d-2", tp - .1, 1.15)
         + blur_in("#d-3", tm - .5) + yearcount("d-n", tm - .5, 0, 62, .8) + fade("#d-o", tm + .3, .97))
    return h, j, media

# 5 — Cosimo abre filiais de Veneza a Londres
def s5(c):
    a, b = c.a, c.b; tf = c.wt("filiais", a); tv = c.wt("Veneza", tf); tl2 = c.wt("Londres", tv)
    media, hb, jb = bg("e", "filiais", a, b)
    h1, j1 = fx("e", a)
    cities = ["ROMA", "VENEZA", "GENEBRA", "BRUGES", "LONDRES"]
    ch = "".join(f'<div id="e-c{k}" class="ttl" style="top:{470 + k*92}px;font-size:84px">{n}</div>' for k, n in enumerate(cities))
    h = hb + h1 + letters(T("e-1", 300, 130, "COSIMO", G), "COSIMO") + ch + note("e-o", 950, "um dos maiores bancos da Europa")
    j = (j1 + jb + slide("#e-w", a) + lt("#e-1", a + .05, .06) + hide(*[f"e-c{k}" for k in range(5)], "e-o")
         + "".join(blur_in(f"#e-c{k}", tf - .1 + k * .3, .35) for k in range(5)) + fade("#e-o", tl2, .97))
    return h, j, media

# 6 — o dinheiro vira arte: Lourenço acolhe o jovem Michelangelo
def s6(c):
    a, b = c.a, c.b; ta = c.wt("arte", a); tl_ = c.wt("Lourenço", ta); tm = c.wt("Michelangelo", tl_)
    media, hb, jb = bg("f", "arte", a, b)
    h1, j1 = fx("f", a)
    h = (hb + h1 + T("f-1", 300, 100, "O DINHEIRO VIRA ARTE") + T("f-2", 420, 80, "LOURENÇO ACOLHE O JOVEM")
         + letters(T("f-3", 520, 150, "MICHELANGELO", G), "MICHELANGELO") + note("f-o", 700, "ainda adolescente, no palácio de Lourenço, o Magnífico"))
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-1", ta - .5) + hide("f-2", "f-o") + blur_in("#f-2", tl_ - .1)
         + lt("#f-3", tm - .1, .05) + fade("#f-o", tm + .6, .97))
    return h, j, media

# 7 — só que Lourenço não ligava para o banco
def s7(c):
    a, b = c.a, c.b; tn = c.wt("não", a)
    media, hb, jb = bg("g", "lourenco", a, b)
    h1, j1 = fx("g", a)
    h = (hb + h1 + T("g-1", 300, 120, "SÓ QUE LOURENÇO") + stampbox("g-s", 460, "NÃO LIGAVA PARA O BANCO", 64)
         + note("g-o", 640, "a política vinha antes dos negócios, dizem os historiadores"))
    j = j1 + jb + slide("#g-w", a) + blur_in("#g-1", a + .05) + hide("g-s", "g-o") + stamp_in("#g-s", tn - .05) + fade("#g-o", tn + .7, .97)
    return h, j, media

# 8 — RE-GANCHO: e aqui a história vira
def s8(c):
    a, b = c.a, c.b; tv = c.wt("vira", a)
    media, hb, jb = bg("h", "vira", a, b)
    h1, j1 = fx("h", a, leak=False)
    h = hb + h1 + T("h-1", 310, 120, "E AQUI A HISTÓRIA") + T("h-2", 440, 200, "VIRA", O) + card("h", 700)
    j = (j1 + jb + hide("h-2") + blur_in("#h-1", a + .1) + pop("#h-2", tv - .1, 1.3)
         + f'tl.fromTo("#h-card",{{y:260,opacity:0,rotate:6}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tv+.2:.3f});')
    return h, j, media

# 9 — CLÍMAX 1: Londres, o rei Eduardo IV, Guerra das Rosas
def s9(c):
    a, b = c.a, c.b; tr = c.wt("rei", a); tg = c.wt("guerra", tr)
    media, hb, jb = bg("i", "londres", a, b)
    h1, j1 = fx("i", a)
    h = (hb + h1 + T("i-0", 300, 110, "LONDRES") + card("i", 440, reveal=(0,)) + note("i-o", 840, "em plena Guerra das Rosas"))
    j = (j1 + jb + whip("#i-w", a) + blur_in("#i-0", a + .05) + hide("i-o")
         + f'tl.fromTo("#i-card",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a+.3:.3f});'
         + unbar("i", 0, tr - .1) + fade("#i-o", tg - .2, .97))
    return h, j, media

# 10 — CLÍMAX 2: Bruges, o duque da Borgonha, Carlos, o Temerário
def s10(c):
    a, b = c.a, c.b; td = c.wt("duque", a); tc = c.wt("Carlos", td)
    media, hb, jb = bg("j", "bruges", a, b)
    h1, j1 = fx("j", a)
    h = (hb + h1 + T("j-0", 300, 110, "BRUGES") + card("j", 440, reveal=(0, 1)) + note("j-o", 840, "o gerente Tommaso Portinari empresta ao duque"))
    j = (j1 + jb + slide("#j-w", a) + blur_in("#j-0", a + .05) + hide("j-o") + 'tl.set("#j-r0",{scaleX:0},0);'
         + unbar("j", 1, tc - .15)
         + f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tc+.4:.3f});tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tc+.6:.3f});'
         + fade("#j-o", td + .1, .97))
    return h, j, media

# 11 — 1477: o duque morre em batalha; a dívida fica
def s11(c):
    a, b = c.a, c.b; tm = c.wt("morre", a); tf = c.wt("fica", tm)
    media, hb, jb = bg("k", "batalha", a, b)
    h1, j1 = fx("k", a)
    h = (hb + h1 + T("k-0", 300, 170, '<span id="k-n">1470</span>') + T("k-1", 490, 90, "O DUQUE MORRE EM BATALHA")
         + note("k-o", 600, "Batalha de Nancy, janeiro de 1477") + stampbox("k-s", 720, "A DÍVIDA FICA", 110, gold=True))
    j = (j1 + jb + whip("#k-w", a, -700) + pop("#k-0", a + .05, 1.1) + yearcount("k-n", a + .1, 1470, 1477, 1.0) + hide("k-1", "k-o", "k-s")
         + blur_in("#k-1", tm - .2) + fade("#k-o", tm + .5, .97) + stamp_in("#k-s", tf - .05))
    return h, j, media

# 12 — 1478: as duas filiais fecham no prejuízo
def s12(c):
    a, b = c.a, c.b; tf = c.wt("filiais", a); tp = c.wt("prejuízo", tf)
    media, hb, jb = bg("l", "prejuizo", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-0", 300, 150, "1478") + T("l-1", 470, 100, "LONDRES E BRUGES") + stampbox("l-s", 600, "FECHAM NO PREJUÍZO", 86)
         + note("l-o", 790, "só Londres deixou 51.533 florins de perdas"))
    j = (j1 + jb + slide("#l-w", a) + blur_in("#l-0", a + .05) + hide("l-1", "l-s", "l-o") + blur_in("#l-1", tf - .3)
         + stamp_in("#l-s", tp - .05) + fade("#l-o", tp + .5, .97))
    return h, j, media

# 13 — 1494: os Médici são expulsos; o banco acaba
def s13(c):
    a, b = c.a, c.b; te = c.wt("expulsos", a); ta = c.wt("acaba", te)
    media, hb, jb = bg("m", "expulsos", a, b, clip=1.75)
    h1, j1 = fx("m", a)
    h = (hb + h1 + T("m-0", 300, 150, "1494") + T("m-1", 470, 100, "MEDICI EXPULSOS") + note("m-o", 590, "com a invasão francesa, Florença se revolta")
         + stampbox("m-s", 720, "O BANCO ACABA", 110))
    j = (j1 + jb + whip("#m-w", a) + pop("#m-0", a + .05, 1.1) + hide("m-1", "m-o", "m-s") + blur_in("#m-1", te - .3)
         + fade("#m-o", te + .4, .97) + stamp_in("#m-s", ta - .05))
    return h, j, media

# 14 — síntese + pergunta
def s14(c):
    a, b = c.a, c.b; tp = c.wt("pode", a); tv = c.wt("Você", tp); tr = c.wt("rei", tv)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 310, 82, "EMPRESTAR A QUEM MANDA") + T("o-2", 410, 110, "PODE CUSTAR CARO") + T("o-3", 590, 96, "VOCÊ EMPRESTARIA") + T("o-4", 700, 150, "A UM REI?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3", "o-4") + blur_in("#o-2", tp - .15) + blur_in("#o-3", tv - .1) + pop("#o-4", tr - .2, 1.15)
         + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
