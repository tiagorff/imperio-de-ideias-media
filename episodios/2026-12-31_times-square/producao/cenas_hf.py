# EP39 — Times Square: a festa que nasceu de uma proibição (MODO FILME v2)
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

# cartão do loop aberto: o que foi proibido e o que entrou no lugar, tarjado até a virada
LBL = "O QUE FOI PROIBIDO:"
NAMES = [("OS FOGOS DA TORRE", "A CIDADE VETA O ESPETÁCULO"), ("1907: A BOLA", "ENTRA NO LUGAR DOS FOGOS")]

CHAPTERS = [(1, 2, "PRÓLOGO", "TIMES SQUARE"), (3, 5, "01  O JORNAL", "1896"), (6, 7, "02  A PROIBIÇÃO", "FOGOS"),
            (8, 10, "03  A BOLA", "1907"), (11, 12, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("*Times Square*:", 2), ("a festa de Ano Novo", 5), ("de Nova York", 3), ("nasceu como propaganda", 3), ("do *New York Times*.", 4)],
 2: [("E a bola", 3), ("da *meia-noite*?", 2), ("Nasceu de uma", 3), ("*proibição*.", 1)],
 3: [("Em *1896*,", 7), ("*Adolph Ochs*", 2), ("compra o jornal,", 3), ("então em *crise*.", 3)],
 4: [("Em *1904*,", 5), ("ergue uma torre.", 3), ("E a praça ganha", 4), ("o *nome do jornal*.", 4)],
 5: [("Na virada,", 2), ("*fogos* no alto", 3), ("da torre.", 2), ("*200 mil* pessoas,", 3), ("dizem os relatos.", 3)],
 6: [("Dois anos depois,", 3), ("a cidade", 2), ("*proíbe* os fogos.", 3)],
 7: [("E aqui", 2), ("a história *vira*.", 3), ("A ideia vem", 3), ("dos *navios*:", 2), ("uma bola que caía", 4), ("na hora exata.", 3)],
 8: [("*1907*.", 4), ("Uma bola", 2), ("de ferro e madeira,", 4), ("com *100 lâmpadas*,", 3), ("desce do mastro", 3), ("à *meia-noite*.", 2)],
 9: [("A proibição", 2), ("virou *ritual*.", 2)],
 10: [("Poucos anos depois,", 3), ("o jornal se muda.", 4), ("A *festa fica*.", 3)],
 11: [("Hoje,", 1), ("segundo os organizadores,", 3), ("cerca de *1 bilhão*", 4), ("de pessoas assistem.", 3)],
 12: [("Ochs queria anunciar", 3), ("um prédio.", 2), ("Criou um *ritual*.", 3), ("Você vai ver", 3), ("a bola cair *hoje*?", 4)],
}

# 1 — GANCHO / CAPA: TIMES SQUARE nasceu como propaganda do NEW YORK TIMES (tudo no quadro 0)
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:318px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t0", 362, 150, "TIMES SQUARE", G)
         + T("a-t1", 520, 84, "A FESTA DE ANO NOVO") + T("a-t2", 615, 64, "NASCEU COMO PROPAGANDA DO")
         + stampbox("a-s", 705, "NEW YORK TIMES", 96))
    j = j1 + jb
    return h, j, media

# 2 — LOOP ABERTO: a bola da meia-noite nasceu de uma proibição (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tp = c.wt("proibição", a)
    media, hb, jb = bg("b", "proibicao", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 300, 96, "E A BOLA DA") + T("b-t2", 400, 130, "MEIA-NOITE?", G) + card("b", 600)
    j = (j1 + jb + blur_in("#b-t", a + .05) + pop("#b-t2", a + .45, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tp-.5:.3f});')
    return h, j, media

# 3 — 1896: Adolph Ochs compra o jornal em crise
def s3(c):
    a, b = c.a, c.b; to = c.wt("Ochs", a); tc = c.wt("crise", to)
    media, hb, jb = bg("c", "ochs", a, b)
    h1, j1 = fx("c", a)
    h = (hb + h1 + '<div class="tag" style="top:300px">NOVA YORK</div>' + T("c-0", 345, 150, '<span id="c-n">1886</span>')
         + letters(T("c-1", 510, 130, "ADOLPH OCHS", G), "ADOLPH OCHS") + T("c-2", 660, 84, "COMPRA O JORNAL")
         + stampbox("c-s", 760, "EM CRISE", 96) + note("c-o", 940, "pagou US$ 75 mil, quase tudo emprestado"))
    j = (j1 + jb + slide("#c-w", a) + pop("#c-0", a + .05, 1.1) + yearcount("c-n", a + .1, 1886, 1896, 1.3) + hide("c-2", "c-s", "c-o")
         + lt("#c-1", to - .3, .04) + blur_in("#c-2", to + .5) + stamp_in("#c-s", tc - .1) + fade("#c-o", tc + .4, .97))
    return h, j, media

# 4 — 1904: a torre nova e a praça com o nome do jornal
def s4(c):
    a, b = c.a, c.b; tn = c.wt("nome", a)
    media, hb, jb = bg("d", "torre", a, b)
    h1, j1 = fx("d", a)
    h = (hb + h1 + T("d-0", 300, 170, "1904") + T("d-1", 470, 96, "UMA TORRE NOVA")
         + '<div id="d-t" class="tag" style="top:600px">E A PRAÇA GANHA O NOME</div>' + T("d-2", 645, 140, "TIMES SQUARE", G)
         + note("d-o", 820, "antes, o lugar se chamava Longacre Square"))
    j = (j1 + jb + whip("#d-w", a) + pop("#d-0", a + .05, 1.15) + blur_in("#d-1", a + .6) + hide("d-t", "d-2", "d-o")
         + blur_in("#d-t", tn - .9) + pop("#d-2", tn - .1, 1.2) + fade("#d-o", tn + .5, .97))
    return h, j, media

# 5 — a festa de fogos: 200 mil pessoas, segundo relatos
def s5(c):
    a, b = c.a, c.b; td = c.wt("Duzentas", a); tr = c.wt("relatos", td)
    media, hb, jb = bg("e", "fogos", a, b)
    h1, j1 = fx("e", a)
    h = (hb + h1 + T("e-0", 300, 110, "FOGOS NA VIRADA") + T("e-1", 420, 190, '<span id="e-n">0</span> MIL', G)
         + T("e-2", 630, 96, "PESSOAS") + note("e-o", 750, "público relatado na festa de 31/12/1904"))
    j = (j1 + jb + slide("#e-w", a) + blur_in("#e-0", a + .05) + hide("e-1", "e-2", "e-o") + pop("#e-1", td - .2, 1.2)
         + count("e-n", td - .1, 0, 200, .9) + blur_in("#e-2", td + .5) + fade("#e-o", tr - .3, .97))
    return h, j, media

# 6 — dois anos depois, a cidade proíbe os fogos (1ª tarja sai)
def s6(c):
    a, b = c.a, c.b; tp = c.wt("proíbe", a); tf = c.wt("fogos", tp)
    media, hb, jb = bg("f", "proibe", a, b)
    h1, j1 = fx("f", a)
    h = (hb + h1 + T("f-0", 300, 96, "DOIS ANOS DEPOIS") + stampbox("f-s", 410, "PROIBIDO", 110) + card("f", 620, reveal=(0,)))
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-0", a + .05) + hide("f-s") + stamp_in("#f-s", tp - .1)
         + f'tl.fromTo("#f-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"expo.out"}},{a+.3:.3f});'
         + unbar("f", 0, tf - .25))
    return h, j, media

# 7 — RE-GANCHO: e aqui a história vira; a ideia vem dos navios (bola do tempo)
def s7(c):
    a, b = c.a, c.b; tv = c.wt("vira", a); tn = c.wt("navios", tv); tb = c.wt("bola", tn)
    media, hb, jb = bg("g", "navios", a, b)
    h1, j1 = fx("g", a, leak=False)
    h = (hb + h1 + T("g-1", 300, 96, "E AQUI") + T("g-2", 400, 130, "A HISTÓRIA VIRA", O)
         + T("g-3", 580, 76, "A IDEIA VEM DOS NAVIOS") + stampbox("g-s", 680, "A BOLA DO TEMPO", 88)
         + note("g-o", 870, "caía num horário exato para os navios acertarem o relógio (Greenwich, 1833)"))
    j = (j1 + jb + hide("g-2", "g-3", "g-s", "g-o") + blur_in("#g-1", a + .05) + pop("#g-2", tv - .3, 1.3)
         + blur_in("#g-3", tn - .6) + stamp_in("#g-s", tb - .1) + fade("#g-o", tb + .5, .97))
    return h, j, media

# 8 — CLÍMAX: 1907, a bola entra no lugar dos fogos (2ª tarja sai)
def s8(c):
    a, b = c.a, c.b; tb = c.wt("bola", a); tl_ = c.wt("lâmpadas", tb); tm = c.wt("meia-noite", tl_)
    media, hb, jb = bg("h", "bola", a, b)
    h1, j1 = fx("h", a)
    h = (hb + h1 + T("h-0", 300, 150, "31/12/1907") + card("h", 470, reveal=(0, 1))
         + note("h-o", 860, "ferro e madeira · 100 lâmpadas · cerca de 317 kg"))
    j = (j1 + jb + whip("#h-w", a) + pop("#h-0", a + .05, 1.15) + hide("h-o")
         + f'tl.fromTo("#h-card",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{a+.2:.3f});'
         + unbar("h", 0, a + .1) + unbar("h", 1, tb - .2)
         + f'tl.to("#h-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tb+.6:.3f});tl.to("#h-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tb+.8:.3f});'
         + fade("#h-o", tl_ - .4, .97))
    return h, j, media

# 9 — a proibição virou ritual
def s9(c):
    a, b = c.a, c.b; tr = c.wt("ritual", a)
    media, hb, jb = bg("i", "ritual", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + T("i-0", 340, 110, "A PROIBIÇÃO") + T("i-1", 460, 150, "VIROU RITUAL", G)
    j = j1 + jb + blur_in("#i-0", a + .05) + hide("i-1") + pop("#i-1", tr - .45, 1.2)
    return h, j, media

# 10 — o jornal se muda; a festa fica
def s10(c):
    a, b = c.a, c.b; tj = c.wt("jornal", a); tf = c.wt("festa", tj)
    media, hb, jb = bg("k", "mudanca", a, b)
    h1, j1 = fx("k", a)
    h = (hb + h1 + T("k-0", 300, 96, "POUCOS ANOS DEPOIS") + T("k-1", 410, 96, "O JORNAL SE MUDA")
         + stampbox("k-s", 560, "A FESTA FICA", 110, gold=True) + note("k-o", 770, "a redação sai da torre nos anos 1910; a festa e o nome da praça ficam"))
    j = (j1 + jb + slide("#k-w", a) + blur_in("#k-0", a + .05) + hide("k-1", "k-s", "k-o") + blur_in("#k-1", tj - .3)
         + stamp_in("#k-s", tf - .1) + fade("#k-o", tf + .5, .97))
    return h, j, media

# 11 — hoje: cerca de 1 bilhão assistem, segundo os organizadores
def s11(c):
    a, b = c.a, c.b; tc = c.wt("cerca", a); ta = c.wt("assistem", tc)
    media, hb, jb = bg("l", "hoje", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-0", 300, 100, "HOJE, CERCA DE")
         + T("l-1", 420, 190, "1 BILHÃO", G) + T("l-2", 640, 84, "ASSISTEM À DESCIDA")
         + note("l-o", 750, "estimativa dos organizadores (Times Square Alliance)"))
    j = (j1 + jb + whip("#l-w", a) + blur_in("#l-0", a + .05) + hide("l-1", "l-2", "l-o")
         + pop("#l-1", tc + .2, 1.2) + blur_in("#l-2", ta - .5) + fade("#l-o", a + .9, .97))
    return h, j, media

# 12 — síntese + pergunta
def s12(c):
    a, b = c.a, c.b; tc = c.wt("Criou", a); tq = c.wt("Você", tc); th = c.wt("hoje", tq)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 310, 84, "OCHS QUERIA ANUNCIAR") + T("o-2", 405, 116, "UM PRÉDIO")
         + T("o-3", 545, 116, "CRIOU UM RITUAL", G) + T("o-4", 710, 84, "VOCÊ VAI VER")
         + T("o-5", 800, 110, "A BOLA CAIR HOJE?")
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + blur_in("#o-2", a + .6) + hide("o-3", "o-4", "o-5") + pop("#o-3", tc - .1, 1.15)
         + blur_in("#o-4", tq - .1) + pop("#o-5", th - .6, 1.15) + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-2.3:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
