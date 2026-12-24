# EP32 — Milton Hershey: as falências antes do chocolate (MODO FILME v2)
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


# cartão do loop aberto: por quanto ele vendeu o negócio que dava lucro, tarjado até o clímax
LBL = "VENDEU O QUE DAVA LUCRO POR:"
def card(pre, top, reveal=False):
    inner = ('<div data-layout-ignore style="position:absolute;left:0;top:0;height:140px;line-height:150px;white-space:nowrap;'
             'font-family:Bebas;font-size:120px;letter-spacing:.02em;color:#7C2D12">US$ 1 MILHÃO</div>') if reveal else ""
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

CHAPTERS = [(1, 2, "PRÓLOGO", "HERSHEY'S"), (3, 6, "01  AS QUEDAS", "1872–1886"), (7, 7, "02  O CARAMELO", "1886"),
            (8, 11, "03  A APOSTA", "1893–1900"), (12, 13, "04  O LEGADO", "1909–HOJE"), (14, 14, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("O criador da *Hershey's*", 4), ("quebrou *duas vezes*", 3), ("antes do chocolate.", 3)],
 2: [("E a jogada", 3), ("que o fez *rei*", 4), ("foi vender", 2), ("o negócio", 2), ("que dava *lucro*.", 3)],
 3: [("*Milton Hershey*", 2), ("larga a escola cedo", 4), ("e vira aprendiz", 3), ("de *confeiteiro*.", 2)],
 4: [("Aos *18 anos*,", 3), ("abre uma doceria", 3), ("na Filadélfia.", 2), ("Seis anos depois,", 3), ("*falência*.", 1)],
 5: [("Em Denver,", 2), ("aprende um *segredo*:", 3), ("caramelo com", 2), ("*leite fresco*.", 2)],
 6: [("Em Nova York,", 3), ("quebra *de novo*.", 3)],
 7: [("Em Lancaster,", 2), ("sua fábrica de caramelos", 4), ("*decola*:", 1), ("mais de", 2), ("*US$ 1 milhão*", 4), ("por ano.", 2)],
 8: [("E aqui", 2), ("a história *vira*.", 3)],
 9: [("Numa feira", 2), ("em *Chicago*,", 2), ("vê máquinas alemãs", 3), ("de chocolate.", 2), ("E *compra*.", 2)],
 10: [("Em *1900*,", 4), ("vende os caramelos", 3), ("por *US$ 1 milhão*.", 3), ("Fica só", 2), ("com o *chocolate*.", 3)],
 11: [("No mesmo ano,", 3), ("lança a barra", 3), ("*Hershey's*,", 1), ("a *5 centavos*.", 3)],
 12: [("Sem filhos,", 2), ("o casal funda", 3), ("uma escola para *órfãos*.", 4), ("E ele doa", 3), ("a ela a sua *fortuna*.", 5)],
 13: [("*Hoje*,", 1), ("o fundo dessa escola", 4), ("ainda *controla*", 2), ("a Hershey's.", 2)],
 14: [("O maior *risco*", 3), ("foi largar", 2), ("o que dava certo.", 4), ("Você teria", 2), ("*coragem*?", 1)],
}

# 1 — GANCHO / CAPA: marca + contradição no quadro 0
def s1(c):
    a, b = c.a, c.b
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = (hb + h1 + DIM + '<div class="tag" style="top:296px;opacity:.95">HISTÓRIA REAL · DRAMATIZAÇÃO</div>' + T("a-t1", 360, 190, "HERSHEY'S", G)
         + T("a-t0", 570, 92, "O CRIADOR QUEBROU") + stampbox("a-s", 690, "DUAS VEZES", 110) + T("a-t2", 880, 70, "ANTES DO CHOCOLATE"))
    return h, j1 + jb, media

# 2 — LOOP ABERTO: vendeu o que dava lucro por... (tarjado)
def s2(c):
    a, b = c.a, c.b; tv = c.wt("vender", a); tl_ = c.wt("lucro", tv)
    media, hb, jb = bg("b", "contrato", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + T("b-t", 310, 104, "A JOGADA QUE O FEZ REI") + T("b-t2", 440, 96, "VENDER O QUE DAVA LUCRO", G) + card("b", 620)
    h = h.replace('font-size:104px">A JOGADA', 'font-size:96px">A JOGADA').replace('font-size:96px;color:#FBBF24">VENDER', 'font-size:84px;color:#FBBF24">VENDER')
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05) + pop("#b-t2", tv - .1, 1.2)
         + f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tl_-.2:.3f});')
    return h, j, media

# 3 — personagem: Milton Hershey, aprendiz de confeiteiro
def s3(c):
    a, b = c.a, c.b; tm = c.wt("Milton", a); tap = c.wt("aprendiz", tm)
    media, hb, jb = bg("c", "aprendiz", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + letters(T("c-1", 310, 128, "MILTON HERSHEY", G), "MILTON HERSHEY") + T("c-2", 480, 88, "APRENDIZ DE CONFEITEIRO") + note("c-o", 600, "aos 14 anos, em Lancaster, Pensilvânia")
    j = (j1 + jb + slide("#c-w", a) + hide("c-2", "c-o")
         + f'tl.fromTo("#c-1 .l",{{opacity:0,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.2,stagger:.045,ease:"power2.out"}},{tm-.1:.3f});'
         + blur_in("#c-2", tap - .15) + fade("#c-o", tap + .5, .97))
    return h, j, media

# 4 — 1ª queda: Filadélfia 1876 → falência 1882
def s4(c):
    a, b = c.a, c.b; tf = c.wt("Filadélfia", a); ts = c.wt("Seis", tf); tfa = c.wt("falência", ts)
    m1, hb1, jb1 = bg("d", "filadelfia", a, ts - .1)
    m2, hb2, jb2 = bg("d2", "falencia", ts - .1, b)
    h1, j1 = fx("d", a); hx, jx = fx("d2", ts - .1, leak=False); hx = hx.replace('<div class="shade"></div>', '')
    h = (hb1 + h1 + T("d-1", 300, 170, '<span id="d-n">1870</span>') + T("d-2", 480, 110, "FILADÉLFIA")
         + '<div id="d2-l" style="position:absolute;inset:0;opacity:0">' + hx + T("d-3", 300, 170, "1882") + stampbox("d-s", 520, "FALÊNCIA", 130, gold=True) + '</div>')
    j = (j1 + jb1 + jb2 + whip("#d-w", a) + yearcount("d-n", a + .05, 1870, 1876, 1.0) + hide("d-2", "d-s") + blur_in("#d-2", tf - .2)
         + out("#d-1", ts - .25) + out("#d-2", ts - .25) + cut_in("#d2-l", ts - .1) + jx + stamp_in("#d-s", tfa - .05))
    return h, j, m1 + m2

# 5 — Denver: o segredo do leite fresco
def s5(c):
    a, b = c.a, c.b; ts = c.wt("segredo", a); tl_ = c.wt("leite", ts)
    media, hb, jb = bg("e", "denver", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + T("e-1", 300, 140, "DENVER, 1882") + T("e-2", 470, 90, "O SEGREDO:") + T("e-3", 570, 170, "LEITE FRESCO", G) + note("e-o", 790, "aprendido com um confeiteiro local, no caramelo")
    j = (j1 + jb + slide("#e-w", a) + blur_in("#e-1", a + .05) + hide("e-2", "e-3", "e-o") + blur_in("#e-2", ts - .2) + pop("#e-3", tl_ - .1, 1.25) + fade("#e-o", tl_ + .5, .97))
    return h, j, media

# 6 — 2ª queda: Nova York
def s6(c):
    a, b = c.a, c.b; tq = c.wt("quebra", a)
    media, hb, jb = bg("f", "novayork", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + T("f-1", 300, 150, "NOVA YORK") + T("f-2", 450, 90, "1883 – 1886") + stampbox("f-s", 600, "QUEBRA DE NOVO", 100)
    j = (j1 + jb + whip("#f-w", a, -700) + blur_in("#f-1", a + .05) + blur_in("#f-2", a + .4) + hide("f-s") + stamp_in("#f-s", tq - .05))
    return h, j, media

# 7 — Lancaster Caramel Company: mais de US$ 1 milhão por ano
def s7(c):
    a, b = c.a, c.b; td = c.wt("decola", a); tm = c.wt("milhão", td)
    media, hb, jb = bg("g", "fabrica", a, b)
    h1, j1 = fx("g", a)
    h = (hb + h1 + T("g-1", 300, 80, "LANCASTER CARAMEL COMPANY") + T("g-0", 400, 90, "1886") + T("g-2", 520, 150, 'US$ <span id="g-n">0</span>', G)
         + T("g-3", 690, 90, "POR ANO") + note("g-o", 800, "em vendas, já em 1894"))
    j = (j1 + jb + slide("#g-w", a) + blur_in("#g-1", a + .05) + blur_in("#g-0", a + .4) + hide("g-2", "g-3", "g-o")
         + pop("#g-2", td - .1, 1.15) + count("g-n", td - .1, 0, 1000000, tm - td + .6) + blur_in("#g-3", tm + .5) + fade("#g-o", tm + .8, .97))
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

# 9 — Chicago 1893: máquinas alemãs de chocolate
def s9(c):
    a, b = c.a, c.b; tm = c.wt("máquinas", a); tc = c.wt("compra", tm)
    media, hb, jb = bg("i", "feira", a, b)
    h1, j1 = fx("i", a)
    h = (hb + h1 + T("i-1", 300, 140, "CHICAGO, 1893") + T("i-2", 460, 84, "MÁQUINAS ALEMÃS") + T("i-3", 560, 84, "DE CHOCOLATE")
         + stampbox("i-s", 700, "COMPROU", 120, gold=True) + note("i-o", 900, "na Exposição Mundial Colombiana"))
    j = (j1 + jb + whip("#i-w", a) + blur_in("#i-1", a + .05) + fade("#i-o", a + .5, .97) + hide("i-2", "i-3", "i-s") + blur_in("#i-2", tm - .15) + blur_in("#i-3", tm + .35) + stamp_in("#i-s", tc - .05))
    return h, j, media

# 10 — CLÍMAX: vende os caramelos por US$ 1 milhão, fica com o chocolate
def s10(c):
    a, b = c.a, c.b; tv = c.wt("vende", a); tf = c.wt("Fica", tv); tch = c.wt("chocolate", tf)
    media, hb, jb = bg("j", "venda", a, b)
    h1, j1 = fx("j", a)
    h = (hb + h1 + T("j-0", 300, 120, "1900") + card("j", 440, reveal=True) + note("j-o", 700, "à American Caramel Company, rival")
         + T("j-1", 790, 84, "FICA SÓ COM O") + T("j-2", 880, 140, "CHOCOLATE", G))
    j = (j1 + jb + blur_in("#j-0", a + .05) + hide("j-o", "j-1", "j-2")
         + f'tl.fromTo("#j-card",{{scale:1.2,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"expo.out"}},{tv-.2:.3f});'
         + f'tl.to("#j-r0",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tv+.5:.3f});'
         + f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tv+.95:.3f});tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tv+1.15:.3f});'
         + fade("#j-o", tv + 1.3, .97) + blur_in("#j-1", tf - .15) + pop("#j-2", tch - .1, 1.2))
    return h, j, media

# 11 — a barra Hershey's a 5 centavos
def s11(c):
    a, b = c.a, c.b; th = c.wt("Hershey's", a); tc = c.wt("cinco", th)
    media, hb, jb = bg("k", "barra", a, b)
    h1, j1 = fx("k", a)
    h = (hb + h1 + T("k-1", 300, 90, "NOVEMBRO DE 1900") + T("k-2", 420, 96, "A BARRA HERSHEY'S") + T("k-3", 540, 230, '<span id="k-n">0</span>¢', G)
         + T("k-4", 790, 84, "CINCO CENTAVOS"))
    j = (j1 + jb + slide("#k-w", a) + blur_in("#k-1", a + .05) + hide("k-2", "k-3", "k-4") + blur_in("#k-2", th - .3)
         + pop("#k-3", tc - .1, 1.15) + yearcount("k-n", tc - .1, 0, 5, .6) + blur_in("#k-4", tc + .5))
    return h, j, media

# 12 — o legado: escola para órfãos (1909) e a fortuna doada (1918)
def s12(c):
    a, b = c.a, c.b; to = c.wt("órfãos", a); tf = c.wt("fortuna", to); te = c.wt("ele", to)
    media, hb, jb = bg("l", "escola", a, b)
    h1, j1 = fx("l", a)
    h = (hb + h1 + T("l-1", 300, 130, "1909") + T("l-2", 440, 90, "ESCOLA PARA ÓRFÃOS")
         + '<div id="l-x" style="position:absolute;inset:0">' + T("l-3", 580, 130, "1918") + T("l-4", 720, 104, "DOA A FORTUNA", G)
         + note("l-o", 870, "ações da empresa, num fundo para a escola") + '</div>')
    j = (j1 + jb + whip("#l-w", a) + blur_in("#l-1", a + .05) + hide("l-2", "l-3", "l-4", "l-o") + blur_in("#l-2", to - .3)
         + blur_in("#l-3", te - .1) + pop("#l-4", tf - .1, 1.2) + fade("#l-o", tf + .5, .97))
    return h, j, media

# 13 — hoje: o fundo da escola ainda controla a Hershey's
def s13(c):
    a, b = c.a, c.b; tc = c.wt("controla", a)
    media, hb, jb = bg("m", "hoje", a, b)
    h1, j1 = fx("m", a)
    h = (hb + h1 + T("m-1", 300, 150, "HOJE") + T("m-2", 470, 84, "O FUNDO DA ESCOLA") + T("m-3", 570, 120, "CONTROLA A", G) + T("m-4", 700, 150, "HERSHEY'S")
         + note("m-o", 880, "acionista controlador, segundo a própria Hershey (2026)"))
    j = (j1 + jb + slide("#m-w", a) + blur_in("#m-1", a + .05) + hide("m-2", "m-3", "m-4", "m-o") + blur_in("#m-2", a + .6)
         + pop("#m-3", tc - .1, 1.2) + blur_in("#m-4", tc + .4) + fade("#m-o", tc + .9, .97))
    return h, j, media

# 14 — síntese + pergunta
def s14(c):
    a, b = c.a, c.b; tl_ = c.wt("largar", a); tv = c.wt("Você", tl_)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = (hb + h1 + T("o-1", 300, 110, "O MAIOR RISCO") + T("o-2", 420, 84, "LARGAR O QUE DAVA CERTO") + T("o-3", 600, 120, "VOCÊ TERIA", G) + T("o-4", 720, 120, "CORAGEM?", G)
         + '<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>')
    j = (j1 + jb + blur_in("#o-1", a + .05) + hide("o-2", "o-3", "o-4") + blur_in("#o-2", tl_ - .2) + pop("#o-3", tv - .1, 1.15) + pop("#o-4", tv + .25, 1.15)
         + f'tl.to("#o-b",{{opacity:.8,duration:.5}},{b-1.35:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
