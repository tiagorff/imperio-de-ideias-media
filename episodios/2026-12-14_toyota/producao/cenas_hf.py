# EP22 — Toyota: o tear que pagou o carro (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo (TOYOTA só em texto).
import math

IMG_W, IMG_H = 1188, 2112  # imagens 9:16 pré-escaladas (altura 2112)

CSS = """
.shot{position:absolute;inset:0;overflow:hidden}
.shot img{position:absolute;left:0;top:0;width:1188px;height:2112px;max-width:none}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,10,.62) 0%,rgba(5,6,10,.18) 24%,rgba(5,6,10,0) 40%,rgba(5,6,10,0) 52%,rgba(5,6,10,.55) 70%,rgba(5,6,10,.82) 100%)}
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



CARD = '''<div class="ptag">{lbl}</div>
<div style="position:relative;height:{hh}px;margin-top:12px">{inner}<div id="{rid}" class="redact" data-layout-ignore style="left:0;top:0;width:640px;height:{hh}px"></div></div>'''


def vclip(pre, name, a, b, track=0):
    """clipe animado na raiz: wrapper fixo (câmera via GSAP em #pre-cam) + <video> temporizado, mudo"""
    return (f'<div id="{pre}-w" class="vwrap" style="z-index:0"><div id="{pre}-cam" style="position:absolute;inset:0">'
            f'<video id="{pre}-v" class="clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="{track}" muted playsinline src="assets/vid/{name}.mp4"></video>'
            '</div></div>')


LBL = "A EMPRESA QUE ELE DEIXOU VIROU:"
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
        h = shot(f"{pre}9", name, False)
        j += cut_in(f"#{pre}9", vb) + move(f"#{pre}9-i", (.5, .5, 1.0), (.5, .45, 1.08), vb, b, "power2.out")
    return media, h, j

def slide(sel, a, dx=140):
    return f'tl.fromTo("{sel}",{{x:{dx}}},{{x:0,duration:.5,ease:"expo.out"}},{a:.3f});'

def card(pre, hh, inner=""):
    return (f'<div style="position:absolute;left:190px;top:{{top}}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            + CARD.format(lbl=LBL, hh=hh, inner=inner, rid=f"{pre}-red") + '</div></div>')

def hide(*ids):
    return 'tl.set([' + ",".join(f'"#{i}"' for i in ids) + '],{opacity:0},0);'



LBL = "O DINHEIRO DOS CARROS:"
VAL = '<div data-layout-ignore style="font-family:Bebas;font-size:120px;line-height:1.05;color:#7F1D1D;letter-spacing:.06em;white-space:nowrap;text-align:center;width:632px">£ 100 MIL</div>'

CHAPTERS = [(1, 2, "PRÓLOGO", "TOYOTA"), (3, 4, "01  O CARPINTEIRO", "1867"),
            (5, 6, "02  O TEAR", "1924"), (7, 9, "03  A VIRADA", "1929"),
            (10, 11, "04  OS CARROS", "1937"), (12, 13, "05  HOJE", "2026")]

CHUNKS = {
 1: [("A *Toyota* começou", 3), ("com um *tear*.", 3), ("Literalmente.", 1)],
 2: [("E o dinheiro", 3), ("para os *carros*", 3), ("veio de onde", 3), ("ninguém imagina.", 2)],
 3: [("Japão,", 1), ("*1867*.", 6), ("Nasce *Sakichi Toyoda*,", 3), ("filho de carpinteiro.", 3)],
 4: [("Em *1891*,", 4), ("ganha a primeira *patente*:", 4), ("um tear de madeira.", 4)],
 5: [("Mas ele quer um tear", 5), ("que trabalhe *quase sozinho*.", 4)],
 6: [("Em *1924*,", 7), ("nasce o *Tipo G*:", 4), ("troca a lançadeira", 3), ("*sem parar* a máquina.", 4)],
 7: [("E aqui", 2), ("a história *vira*.", 3)],
 8: [("Em *1929*,", 4), ("a inglesa *Platt Brothers*", 4), ("compra os direitos da patente.", 5), ("*£ 100 mil*.", 3)],
 9: [("O filho, *Kiichiro*,", 3), ("usa esse dinheiro", 3), ("para apostar em *carros*.", 4)],
 10: [("Sakichi morre em *1930*.", 4), ("Três anos depois,", 3), ("a fábrica de teares", 4), ("ganha um setor de *automóveis*.", 5)],
 11: [("Em *1937*,", 4), ("nasce a *Toyota*,", 3), ("com T:", 2), ("*oito traços*,", 2), ("número de sorte.", 3)],
 12: [("E a fábrica de teares?", 5), ("Ainda *existe*.", 2), ("E ainda faz *teares*.", 4)],
 13: [("O tear *pagou* o carro.", 5), ("Que negócio *pequeno*", 3), ("bancaria o seu *grande sonho*?", 5)],
}

# 1 — GANCHO / CAPA: TOYOTA grande + COMEÇOU COM UM TEAR + cartão tarjado, desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tt = c.wt("tear", a); tl_ = c.wt("Literalmente", tt)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:260px;width:1080px;height:860px;background:radial-gradient(ellipse at 50% 50%,rgba(5,6,10,.66) 0%,rgba(5,6,10,.38) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:312px;opacity:.9">JAPÃO · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:360px;font-size:230px;letter-spacing:.06em">TOYOTA</div>
<div id="a-t2" class="ttl" style="top:600px;font-size:92px;color:#FBBF24">COMEÇOU COM UM TEAR</div>
<div id="a-t3" class="note" style="top:730px">literalmente</div>
<div style="position:absolute;left:250px;top:830px;width:580px;rotate:-3deg"><div id="a-card" class="paper" style="padding:18px 28px">
<div class="ptag" style="text-align:center">O DINHEIRO DOS CARROS:</div>
<div style="position:relative;height:90px;margin-top:8px"><div id="a-red" class="redact" data-layout-ignore style="left:0;top:0;width:524px;height:90px"></div></div></div></div>"""
    j = (j1 + jb + f'tl.fromTo("#a-t2",{{scale:1}},{{scale:1.06,duration:.18,ease:"power2.out"}},{tt-.05:.3f});' +
         f'tl.to("#a-t2",{{scale:1,duration:.3,ease:"power2.inOut"}},{tt+.15:.3f});' +
         f'tl.fromTo("#a-card",{{rotate:0}},{{rotate:2,duration:.25,ease:"power2.out"}},{tl_:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: o dinheiro dos carros veio de onde ninguém imagina (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tn = c.wt("ninguém", a)
    media, hb, jb = bg("b", "dinheiro", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + """
<div id="b-t" class="ttl" style="top:340px;font-size:110px">VEIO DE ONDE</div>
<div id="b-t2" class="ttl" style="top:450px;font-size:140px;color:#FBBF24">NINGUÉM IMAGINA</div>""" + card("b", 130).replace("{top}", "680")
    j = (j1 + jb + blur_in("#b-t", a + .1) + hide("b-t2") + pop("#b-t2", tn - .15, 1.25) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.6:.3f});')
    return h, j, media

# 3 — 1867: nasce Sakichi Toyoda, filho de carpinteiro
def s3(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); ts = c.wt("Sakichi", tm); tf = c.wt("filho", ts)
    media, hb, jb = bg("c", "vila", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + """
<div id="c-tg" class="tag" style="top:330px">JAPÃO</div>
<div id="c-y" class="ttl" style="top:380px;font-size:210px;color:#FBBF24"><span id="c-yn">1850</span></div>
<div id="c-n" class="ttl" style="top:610px;font-size:120px">SAKICHI TOYODA</div>
<div id="c-s" class="note" style="top:760px">filho de carpinteiro</div>"""
    h = letters(h, "SAKICHI TOYODA")
    j = (j1 + jb + fade("#c-tg", a + .1) + count("c-yn", tm - .1, 1850, 1867, 1.3).replace("toLocaleString('pt-BR')", "toString()") +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.04,ease:"expo.out"}},{ts-.25:.3f});' +
         hide("c-s") + fade("#c-s", tf - .2, .95))
    return h, j, media

# 4 — 1891: primeira patente, um tear de madeira
def s4(c):
    a, b = c.a, c.b; tp = c.wt("patente", a); tt = c.wt("tear", tp)
    media, hb, jb = bg("d", "tearmadeira", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + """
<div id="d-y" class="tag" style="top:330px">1891 · A PRIMEIRA PATENTE</div>
<div id="d-t" class="ttl" style="top:380px;font-size:120px;color:#FBBF24">TEAR DE MADEIRA</div>
<div id="d-n" class="note" style="top:540px">tecer ainda era trabalho manual</div>"""
    j = (j1 + jb + slide("#d-w", a) + fade("#d-y", a + .05) + hide("d-t", "d-n") + blur_in("#d-t", tt - .3) + fade("#d-n", tt + .3, .95))
    return h, j, media

# 5 — a obsessão: um tear que trabalhe quase sozinho
def s5(c):
    a, b = c.a, c.b; tq = c.wt("quase", a)
    media, hb, jb = bg("e", "obsessao", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + """
<div id="e-t" class="ttl" style="top:340px;font-size:100px">UM TEAR QUE TRABALHE</div>
<div id="e-t2" class="ttl" style="top:450px;font-size:150px;color:#FBBF24">QUASE SOZINHO</div>"""
    j = (j1 + jb + whip("#e-w", a) + blur_in("#e-t", a + .1) + hide("e-t2") + pop("#e-t2", tq - .2))
    return h, j, media

# 6 — 1924: o Tipo G troca a lançadeira sem parar
def s6(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); tg = c.wt("Tipo", tm); tt = c.wt("troca", tg)
    media, hb, jb = bg("f", "tipog", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + """
<div id="f-y" class="ttl" style="top:330px;font-size:120px">1924</div>
<div id="f-t" class="ttl" style="top:450px;font-size:220px;color:#FBBF24">TIPO G</div>
<div id="f-s" class="ttl" style="top:680px;font-size:72px">TROCA A LANÇADEIRA SEM PARAR</div>
<div id="f-n" class="note" style="top:770px">o 1º do tipo no mundo, segundo<br>o escritório de patentes do Japão</div>"""
    j = (j1 + jb + blur_in("#f-y", tm - .1) + hide("f-t", "f-s", "f-n") + stamp_in("#f-t", tg - .1) + blur_in("#f-s", tt - .2) + fade("#f-n", tt + .6, .95))
    return h, j, media

# 7 — RE-GANCHO: a lançadeira no escuro; o cartão tarjado volta
def s7(c):
    a, b = c.a, c.b
    media, hb, jb = bg("i", "lancadeira", a, b, 1.1)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + """
<div id="i-t" class="ttl" style="top:340px;font-size:110px">E AQUI</div>
<div id="i-t2" class="ttl" style="top:450px;font-size:130px;color:#FBBF24">A HISTÓRIA VIRA</div>""" + card("i", 130).replace("{top}", "660")
    j = (j1 + jb + pop("#i-t", a + .02, 1.2) + hide("i-t2") + blur_in("#i-t2", c.wt("história", a) - .2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.35:.3f});')
    return h, j, media

# 8 — CLÍMAX: 1929, Platt Brothers compra a patente; a tarja sai — £ 100 MIL (laranja = virada)
def s8(c):
    a, b = c.a, c.b; tv = c.wt("vinte", a); tp = c.wt("Platt", tv); tc = c.wt("Cem", tp)
    media, hb, jb = bg("j", "contrato", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + """
<div id="j-y" class="ttl" style="top:330px;font-size:130px">1929</div>
<div id="j-p" class="tag" style="top:460px">PLATT BROTHERS · INGLATERRA</div>""" + card("j", 130, VAL).replace("{top}", "520") + """
<div id="j-s" class="ttl" style="top:800px;font-size:96px;color:#FF6B35">PELA PATENTE DO TEAR</div>
<div id="j-n" class="note" style="top:900px">valor acordado em 1929, a pagar em parcelas</div>"""
    j = (j1 + jb + hide("j-y", "j-p", "j-s", "j-n") + pop("#j-y", tv - .1) + fade("#j-p", tp - .1) +
         f'tl.fromTo("#j-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},{tp+.2:.3f});' +
         f'tl.to("#j-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tc-.3:.3f});' +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tc+.1:.3f});' +
         f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tc+.3:.3f});' +
         pop("#j-s", tc + .5) + fade("#j-n", tc + .8, .95))
    return h, j, media

# 9 — Kiichiro aposta o dinheiro em carros
def s9(c):
    a, b = c.a, c.b; tk = c.wt("Kiichiro", a); tc = c.wt("carros", tk)
    media, hb, jb = bg("k", "motor", a, b)
    h1, j1 = fx("k", a, flash=False)
    h = hb + h1 + """
<div id="k-tg" class="tag" style="top:330px">O FILHO</div>
<div id="k-n" class="ttl" style="top:380px;font-size:130px">KIICHIRO TOYODA</div>
<div id="k-t" class="ttl" style="top:520px;font-size:120px;color:#FBBF24">APOSTA EM CARROS</div>"""
    h = letters(h, "KIICHIRO TOYODA")
    j = (j1 + jb + fade("#k-tg", a + .05) + f'tl.fromTo("#k-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.04,ease:"expo.out"}},{tk-.25:.3f});' +
         hide("k-t") + pop("#k-t", tc - .3))
    return h, j, media

# 10 — 1930 morre Sakichi; 1933 a fábrica de teares ganha um setor de automóveis
def s10(c):
    a, b = c.a, c.b; tt = c.wt("Três", a); ts = c.wt("setor", tt)
    media, hb, jb = bg("l", "setor", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + """
<div id="l-m" class="tag" style="top:330px">1930 · MORRE SAKICHI</div>
<div id="l-y" class="ttl" style="top:380px;font-size:190px;color:#FBBF24">1933</div>
<div id="l-s" class="ttl" style="top:580px;font-size:84px">SETOR DE AUTOMÓVEIS</div>
<div id="l-n" class="note" style="top:680px">dentro da fábrica de teares</div>"""
    j = (j1 + jb + fade("#l-m", a + .1) + hide("l-y", "l-s", "l-n") + stamp_in("#l-y", tt - .05) + blur_in("#l-s", ts - .3) + fade("#l-n", ts + .2, .95))
    return h, j, media

# 11 — 1937: nasce a Toyota — TOYODA vira TOYOTA (o D vira T), 8 traços
def s11(c):
    a, b = c.a, c.b; tn = c.wt("Toyota", a); tt = c.wt("T:", tn); to = c.wt("oito", tt)
    media, hb, jb = bg("m", "sedan", a, b)
    h1, j1 = fx("m", a)
    h = hb + h1 + """
<div id="m-y" class="tag" style="top:330px">1937</div>
<div class="ttl" style="top:380px;font-size:200px;letter-spacing:.06em">TOYO<span style="position:relative;display:inline-block"><span id="m-d">D</span><span id="m-t" style="position:absolute;left:0;top:0;color:#FBBF24">T</span></span>A</div>
<div id="m-s" class="ttl" style="top:600px;font-size:90px">COM T: 8 TRAÇOS</div>
<div id="m-n" class="note" style="top:700px">na escrita japonesa, número de sorte</div>"""
    j = (j1 + jb + fade("#m-y", a + .05) + hide("m-t", "m-s", "m-n") +
         f'tl.to("#m-d",{{opacity:0,y:40,duration:.25,ease:"power3.in"}},{tt-.35:.3f});' +
         f'tl.fromTo("#m-t",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.35,ease:"expo.out"}},{tt-.15:.3f});' +
         blur_in("#m-s", to - .25) + fade("#m-n", to + .4, .95))
    return h, j, media

# 12 — a fábrica de teares ainda existe e ainda faz teares
def s12(c):
    a, b = c.a, c.b; te = c.wt("existe", a); tf = c.wt("faz", te)
    media, hb, jb = bg("n", "hoje", a, b)
    h1, j1 = fx("n", a, leak=False)
    h = hb + h1 + """
<div id="n-t" class="ttl" style="top:340px;font-size:100px">A FÁBRICA DE TEARES</div>
<div id="n-v" class="ttl" style="top:450px;font-size:160px;color:#FBBF24">AINDA EXISTE</div>
<div id="n-s" class="ttl" style="top:630px;font-size:80px">E AINDA FAZ TEARES</div>
<div id="n-nt" class="note" style="top:720px">hoje se chama Toyota Industries</div>"""
    j = (j1 + jb + blur_in("#n-t", a + .05) + hide("n-v", "n-s", "n-nt") + stamp_in("#n-v", te - .2) + blur_in("#n-s", tf - .3) + fade("#n-nt", tf + .3, .95))
    return h, j, media

# 13 — moral + pergunta
def s13(c):
    a, b = c.a, c.b; tp = c.wt("pagou", a); tq = c.wt("Que", tp)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + """
<div id="o-q1" class="ttl" style="top:360px;font-size:110px">O TEAR</div>
<div id="o-q2" class="ttl" style="top:470px;font-size:140px;color:#FBBF24">PAGOU O CARRO</div>
<div id="o-p1" class="ttl" style="top:360px;font-size:96px">QUE NEGÓCIO PEQUENO</div>
<div id="o-p2" class="ttl" style="top:470px;font-size:110px;color:#FBBF24">BANCARIA SEU SONHO?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>"""
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .05) + pop("#o-q2", tp - .2) +
         out("#o-q1", tq - .35) + out("#o-q2", tq - .35) + blur_in("#o-p1", tq - .1) + pop("#o-p2", c.wt("bancaria", tq) - .2) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
