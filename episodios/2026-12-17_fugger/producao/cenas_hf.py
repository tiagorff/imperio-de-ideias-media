# EP25 — Jakob Fugger: o banqueiro que cobrou o imperador (MODO FILME v2)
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



LBL = "A FRASE DA CARTA:"
VAL = "".join(f'<div data-layout-ignore style="position:absolute;left:0;top:{k*94}px;height:84px;line-height:88px;font-family:Bebas;font-size:{fs}px;letter-spacing:.02em;white-space:nowrap;color:{c}">{t}</div>'
              for k, (t, fs, c) in enumerate((("SEM A MINHA AJUDA,", 84, "#1B1F27"), ("VOSSA MAJESTADE NÃO", 78, "#1B1F27"), ("TERIA A COROA", 88, "#7F1D1D"))))
BOX = 'background:rgba(5,6,10,.6);padding:4px 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px'
def note(id_, top, txt):
    return f'<div id="{id_}" class="note" style="top:{top}px;line-height:1.5"><span style="{BOX}">{txt}</span></div>'

CHAPTERS = [(1, 2, "PRÓLOGO", "VATICANO"), (3, 5, "01  O BANQUEIRO", "1473"),
            (6, 8, "02  A ELEIÇÃO", "1519"), (9, 10, "03  A CARTA", "1523"),
            (11, 12, "04  O PODER", "HOJE"), (13, 13, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("O *Vaticano*", 2), ("recrutou", 1), ("a *Guarda Suíça*", 3), ("com dinheiro", 2), ("de um *banqueiro*.", 3)],
 2: [("O mesmo homem", 3), ("bancou um *imperador*.", 3), ("E cobrou a dívida", 4), ("numa *carta*.", 2)],
 3: [("*Jakob Fugger*,", 2), ("neto de tecelão,", 3), ("aprende comércio", 2), ("em *Veneza*", 2), ("aos *14 anos*.", 3)],
 4: [("Empresta a *nobres*", 3), ("e recebe em *prata*", 4), ("das minas.", 2)],
 5: [("Vira *banqueiro*", 2), ("dos *papas*.", 2), ("Aluga até", 2), ("a *casa da moeda*", 4), ("de Roma.", 2)],
 6: [("*1519*.", 4), ("O trono imperial", 3), ("está *vago*.", 2), ("*Sete príncipes*", 2), ("votam.", 1), ("E o voto", 3), ("tem *preço*.", 2)],
 7: [("Carlos,", 1), ("rei da Espanha,", 3), ("gasta mais de", 3), ("*850 mil* florins.", 5)],
 8: [("*Dois terços*", 2), ("vêm emprestados", 2), ("de *Fugger*.", 2), ("Carlos *vence*.", 2)],
 9: [("Mas o novo", 3), ("imperador *atrasa*", 2), ("o *pagamento*.", 2)],
 10: [("Então vem", 2), ("a *carta*:", 2), ("sem a minha *ajuda*,", 4), ("Vossa Majestade", 2), ("não teria", 2), ("a *coroa*.", 2)],
 11: [("Carlos", 1), ("*não o pune*.", 3), ("*Protege* suas minas", 3), ("e paga com *rendas*", 4), ("da Espanha.", 2)],
 12: [("O bairro que Fugger", 4), ("fez para *pobres*", 3), ("*ainda existe*.", 2), ("Aluguel:", 1), ("*88 centavos*", 4), ("de euro *por ano*.", 4)],
 13: [("Quem paga", 2), ("a *coroa*", 2), ("pode *cobrar o rei*.", 4), ("Você emprestaria", 2), ("dinheiro", 1), ("a um *governo*?", 3)],
}

# 1 — GANCHO / CAPA: marca + tensão desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tb = c.wt("banqueiro", a)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:230px;width:1080px;height:760px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:296px;opacity:.95">ROMA, 1506 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:345px;font-size:215px">VATICANO</div>
<div id="a-t2" class="ttl" style="top:560px;font-size:78px">A GUARDA SUÍÇA NASCEU</div>
<div id="a-t3" class="ttl" style="top:638px;font-size:78px">COM DINHEIRO DE UM</div>
<div id="a-t4" class="ttl" style="top:722px;font-size:186px;color:#FBBF24">BANQUEIRO</div>"""
    j = (j1 + jb + f'tl.to("#a-t4",{{scale:1.05,duration:.18,ease:"power2.out"}},{tb-.05:.3f});' +
         f'tl.to("#a-t4",{{scale:1,duration:.3,ease:"power2.inOut"}},{tb+.15:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: a frase da carta, tarjada
def s2(c):
    a, b = c.a, c.b; ti = c.wt("bancou", a); tc = c.wt("cobrou", ti)
    media, hb, jb = bg("b", "carta", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + """
<div id="b-t" class="ttl" style="top:310px;font-size:104px">BANCOU UM IMPERADOR</div>
""" + card("b", 440) + """
<div id="b-t2" class="ttl" style="top:850px;font-size:108px;color:#FBBF24">E COBROU POR CARTA</div>"""
    j = (j1 + jb + hide("b-t", "b-t2") + blur_in("#b-t", ti - .15) +
         f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tc-.2:.3f});' +
         pop("#b-t2", tc + .25, 1.2))
    return h, j, media

# 3 — quem é
def s3(c):
    a, b = c.a, c.b; tn = c.wt("neto", a); tv = c.wt("Veneza", tn)
    media, hb, jb = bg("c", "veneza", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + """
<div id="c-n" class="ttl" style="top:310px;font-size:150px">JAKOB FUGGER</div>
<div id="c-s" class="ttl" style="top:465px;font-size:84px">NETO DE TECELÃO</div>""" + note("c-o", 560, "de Augsburgo, atual Alemanha (1459–1525)") + """
<div id="c-v" class="ttl" style="top:640px;font-size:100px;color:#FBBF24">VENEZA, AOS 14 ANOS</div>"""
    h = letters(h, "JAKOB FUGGER")
    j = (j1 + jb + f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{a+.02:.3f});' +
         hide("c-s", "c-o", "c-v") + blur_in("#c-s", tn - .15) + fade("#c-o", tn + .35, .97) + pop("#c-v", tv - .12))
    return h, j, media

# 4 — empresta e recebe em prata
def s4(c):
    a, b = c.a, c.b; tr = c.wt("recebe", a)
    media, hb, jb = bg("d", "prata", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + """
<div id="d-1" class="ttl" style="top:330px;font-size:108px">EMPRESTA A NOBRES</div>
<div id="d-2" class="ttl" style="top:450px;font-size:124px;color:#FBBF24">RECEBE EM PRATA</div>"""
    j = (j1 + jb + slide("#d-w", a) + hide("d-2") + slide("#d-1", a + .02, -160) + fade("#d-1", a + .02, 1, .2) + stamp_in("#d-2", tr - .1))
    return h, j, media

# 5 — banqueiro dos papas
def s5(c):
    a, b = c.a, c.b; tp = c.wt("banqueiro", a); tl_ = c.wt("Aluga", tp); tm = c.wt("casa", tl_)
    media, hb, jb = bg("e", "moeda", a, b)
    h1, j1 = fx("e", a, leak=False)
    h = hb + h1 + """
<div id="e-1" class="ttl" style="top:320px;font-size:98px">BANQUEIRO DOS PAPAS</div>
<div id="e-2" class="ttl" style="top:440px;font-size:98px;color:#FBBF24">A CASA DA MOEDA É DELE</div>""" + note("e-n", 550, "arrendada em Roma, com interrupções, até 1524")
    h = h.replace("A CASA DA MOEDA É DELE", "ALUGA A CASA DA MOEDA").replace('top:440px;font-size:98px', 'top:440px;font-size:88px')
    j = (j1 + jb + whip("#e-w", a) + hide("e-1", "e-2", "e-n") + blur_in("#e-1", tp - .2) + pop("#e-2", tl_ - .05) + fade("#e-n", tm + .1, .97))
    return h, j, media

# 6 — 1519: o voto tem preço
def s6(c):
    a, b = c.a, c.b; tt = c.wt("trono", a); ts = c.wt("Sete", tt); tv = c.wt("voto", ts); tp = c.wt("preço", tv)
    media, hb, jb = bg("f", "trono", a, b, 1.05)
    h1, j1 = fx("f", a)
    h = hb + h1 + """
<div id="f-y" class="ttl" style="top:300px;font-size:170px"><span id="f-yn">1459</span></div>
<div id="f-t" class="ttl" style="top:470px;font-size:96px">TRONO IMPERIAL VAGO</div>""" + note("f-n", 570, "Sacro Império Romano-Germânico") + """
<div id="f-s" class="ttl" style="top:640px;font-size:100px">7 PRÍNCIPES VOTAM</div>
<div id="f-p" class="ttl" style="top:745px;font-size:122px;color:#FBBF24">O VOTO TEM PREÇO</div>"""
    j = (j1 + jb + count("f-yn", a + .05, 1459, 1519, 1.1).replace("toLocaleString('pt-BR')", "toString()") + hide("f-t", "f-n", "f-s", "f-p") +
         blur_in("#f-t", tt - .15) + fade("#f-n", tt + .4, .97) + f'tl.fromTo("#f-s",{{opacity:0,y:90}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{ts-.12:.3f});' + stamp_in("#f-p", tp - .12))
    return h, j, media

# 7 — a conta da eleição
def s7(c):
    a, b = c.a, c.b; tm = c.wt("mais", a); tf = c.wt("florins", tm)
    media, hb, jb = bg("g", "florins", a, b)
    h1, j1 = fx("g", a, flash=False)
    h = hb + h1 + """
<div id="g-c" class="ttl" style="top:310px;font-size:80px">CARLOS, REI DA ESPANHA</div>
<div id="g-p" class="ttl" style="top:410px;font-size:70px">MAIS DE</div>
<div id="g-t" class="ttl" style="top:478px;font-size:215px;color:#FBBF24"><span id="g-n">0</span> MIL</div>
<div id="g-f" class="ttl" style="top:690px;font-size:110px">FLORINS</div>""" + note("g-nt", 810, "o rival: Francisco I, rei da França")
    j = (j1 + jb + hide("g-p", "g-t", "g-f", "g-nt") + blur_in("#g-c", a + .05) + fade("#g-p", tm - .2) + pop("#g-t", tm - .1) +
         count("g-n", tm - .1, 0, 850, 1.3) + blur_in("#g-f", tf - .15) + fade("#g-nt", a + .7, .97))
    return h, j, media

# 8 — dois terços de Fugger
def s8(c):
    a, b = c.a, c.b; te = c.wt("emprestados", a); tc = c.wt("Carlos", te); tv = c.wt("vence", tc)
    media, hb, jb = bg("i", "coroa", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + """
<div id="i-n" class="ttl" style="top:300px;font-size:240px;color:#FBBF24">2/3</div>
<div id="i-t" class="ttl" style="top:535px;font-size:80px">EMPRESTADOS POR FUGGER</div>""" + note("i-nt", 620, "543 mil dos 851 mil florins") + """
<div id="i-v" class="ttl" style="top:700px;font-size:130px">CARLOS VENCE</div>"""
    j = (j1 + jb + hide("i-t", "i-nt", "i-v") + pop("#i-n", a + .02, 1.3) + blur_in("#i-t", te - .15) + fade("#i-nt", te + .3, .97) + stamp_in("#i-v", tv - .12))
    return h, j, media

# 9 — RE-GANCHO
def s9(c):
    a, b = c.a, c.b; ta = c.wt("atrasa", a); tp = c.wt("pagamento", ta)
    media, hb, jb = bg("k", "atraso", a, b, 1.08)
    h1, j1 = fx("k", a, leak=False, flash=False)
    h = hb + h1 + """
<div id="k-1" class="ttl" style="top:330px;font-size:104px">O IMPERADOR ATRASA</div>
<div id="k-2" class="ttl" style="top:445px;font-size:150px;color:#FF6B35">O PAGAMENTO</div>"""
    j = (j1 + jb + hide("k-1", "k-2") + blur_in("#k-1", ta - .5) + blur_in("#k-2", tp - .12))
    return h, j, media

# 10 — CLÍMAX: as tarjas saem
def s10(c):
    a, b = c.a, c.b; tc = c.wt("carta", a); t0 = c.wt("sem", tc); t1 = c.wt("Vossa", t0); t2 = c.wt("teria", t1); tk = c.wt("coroa", t2)
    media, hb, jb = bg("j", "imperador", a, b, 1.08)
    h1, j1 = fx("j", a)
    h = hb + h1 + '<div id="j-y" class="ttl" style="top:296px;font-size:130px">1523</div>' + card("j", 440, VAL) + note("j-n", 860, "Jakob Fugger a Carlos V · tradução livre")
    rv = lambda k, t: f'tl.to("#j-r{k}",{{scaleX:0,duration:.35,ease:"power3.inOut"}},{t:.3f});'
    j = (j1 + jb + hide("j-y", "j-n") + blur_in("#j-y", a + .1) + f'tl.fromTo("#j-card",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"expo.out"}},{a+.1:.3f});' +
         rv(0, t0 - .12) + rv(1, t1 - .1) + rv(2, t2 - .05) + fade("#j-n", t1, .97) +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tk:.3f});' + f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tk+.2:.3f});')
    return h, j, media

# 11 — consequência
def s11(c):
    a, b = c.a, c.b; tu = c.wt("pune", a); tm = c.wt("Protege", tu); tp = c.wt("paga", tm)
    media, hb, jb = bg("l", "minas", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + """
<div id="l-1" class="ttl" style="top:310px;font-size:150px">SEM PUNIÇÃO</div>
<div id="l-2" class="ttl" style="top:465px;font-size:100px">MINAS PROTEGIDAS</div>
<div id="l-3" class="ttl" style="top:570px;font-size:90px;color:#FBBF24">PAGO PELA ESPANHA</div>""" + note("l-n", 670, "e ele era acusado de monopólio")
    h = h.replace("PAGO PELA ESPANHA", "RENDAS DA ESPANHA").replace('top:570px;font-size:90px', 'top:570px;font-size:104px').replace('top:670px', 'top:690px')
    j = (j1 + jb + hide("l-1", "l-2", "l-3", "l-n") + stamp_in("#l-1", tu - .12) + blur_in("#l-2", tm - .1) + pop("#l-3", c.wt("rendas", tp) - .1) + fade("#l-n", tm + .5, .97))
    return h, j, media

# 12 — a Fuggerei
def s12(c):
    a, b = c.a, c.b; tf = c.wt("Fugger", a); te = c.wt("existe", tf); ta = c.wt("Aluguel", te); to = c.wt("oitenta", ta); tn = c.wt("ano", to)
    media, hb, jb = bg("m", "fuggerei", a, b)
    h1, j1 = fx("m", a, leak=False)
    h = hb + h1 + """
<div id="m-1" class="ttl" style="top:300px;font-size:150px">FUGGEREI</div>
<div id="m-2" class="ttl" style="top:455px;font-size:76px">AUGSBURGO, DESDE 1521</div>
<div id="m-3" class="ttl" style="top:560px;font-size:230px;color:#FBBF24">€ 0,88</div>
<div id="m-4" class="ttl" style="top:785px;font-size:96px">POR ANO</div>""" + note("m-n", 890, "aluguel-base, mais três orações por dia")
    j = (j1 + jb + hide("m-1", "m-2", "m-3", "m-4", "m-n") + blur_in("#m-1", tf - .15) + blur_in("#m-2", te - .3) + stamp_in("#m-3", to - .1) + blur_in("#m-4", c.wt("por", to) - .1) + fade("#m-n", to + .5, .97))
    return h, j, media

# 13 — moral + pergunta
def s13(c):
    a, b = c.a, c.b; tc = c.wt("cobrar", a); tq = c.wt("Você", tc); tg = c.wt("governo", tq)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + """
<div id="o-q1" class="ttl" style="top:340px;font-size:108px">QUEM PAGA A COROA</div>
<div id="o-q2" class="ttl" style="top:460px;font-size:110px;color:#FBBF24">PODE COBRAR O REI</div>
<div id="o-p1" class="ttl" style="top:340px;font-size:112px">VOCÊ EMPRESTARIA</div>
<div id="o-p2" class="ttl" style="top:465px;font-size:138px;color:#FBBF24">A UM GOVERNO?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>"""
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .05) + pop("#o-q2", tc - .25) +
         out("#o-q1", tq - .27) + out("#o-q2", tq - .27) + blur_in("#o-p1", tq - .02) + pop("#o-p2", tg - .15) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.0:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
