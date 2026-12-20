# EP28 — IKEA: fósforos, um carro pequeno e a caixa plana (MODO FILME v2)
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


# cartão do loop aberto: a ideia que nasceu no carro, tarjada até o clímax
LBL = "A IDEIA QUE NASCEU NO CARRO:"
ROWS = (("TIRAR AS", 330), ("PERNAS DA MESA", 560))
def card(pre, top, reveal=False):
    inner = "".join(f'<div data-layout-ignore style="position:absolute;left:0;top:{k*104}px;height:94px;line-height:100px;white-space:nowrap">'
                    f'<span style="font-family:Bebas;font-size:92px;letter-spacing:.02em;color:{"#C2410C" if k == 1 else "#1B1F27"};vertical-align:middle">{n}</span></div>'
                    for k, (n, w) in enumerate(ROWS)) if reveal else ""
    bars = "".join(f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*104+5}px;width:{w}px;height:84px"></div>'
                   for k, (n, w) in enumerate(ROWS))
    return (f'<div style="position:absolute;left:200px;top:{top}px;width:680px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:200px;margin-top:14px">{inner}{bars}</div></div></div>')

CHAPTERS = [(1, 2, "PRÓLOGO", "IKEA"), (3, 4, "01  O MENINO", "SUÉCIA, 1930–1943"),
            (5, 6, "02  O PROBLEMA", "1948"), (7, 9, "03  A VIRADA", "ANOS 50"),
            (10, 11, "04  O IMPÉRIO", "HOJE"), (12, 12, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("A *IKEA*,", 2), ("gigante dos móveis,", 3), ("começou com", 2), ("um *menino*", 2), ("vendendo *fósforos*.", 2)],
 2: [("E a *ideia*", 3), ("que mudou tudo", 3), ("nasceu dentro", 2), ("de um *carro*.", 3)],
 3: [("*Suécia*,", 1), ("anos *30*:", 2), ("o menino", 2), ("*Ingvar Kamprad*", 2), ("vende fósforos", 2), ("aos *vizinhos*.", 2)],
 4: [("Aos *17 anos*,", 3), ("em *1943*,", 7), ("abre a própria", 3), ("empresa: *IKEA*.", 2)],
 5: [("Em *1948*,", 4), ("vende *móveis*", 2), ("pelo correio.", 2), ("E vêm os *problemas*:", 4), ("frete caro,", 2), ("espaço, quebra.", 2)],
 6: [("Mas aqui", 2), ("a história *vira*.", 3), ("O desenhista", 2), ("*Gillis Lundgren*", 2), ("precisa levar", 2), ("uma *mesa*", 2), ("a uma foto.", 3)],
 7: [("A mesa", 2), ("*não cabe*", 2), ("no carro.", 2), ("Então ele", 2), ("tira as *pernas*.", 3)],
 8: [("Nasce a", 2), ("*caixa plana*", 2), ("da IKEA:", 2), ("menos frete,", 2), ("menos quebra,", 2), ("*preço menor*.", 2)],
 9: [("*Boicotada*", 1), ("por lojistas suecos,", 3), ("ela vai comprar", 3), ("na *Polônia*,", 2), ("quase pela", 2), ("*metade* do preço.", 3)],
 10: [("Hoje, vende quase", 3), ("*45 bilhões*", 4), ("de euros", 2), ("por ano.", 2)],
 11: [("Na juventude,", 2), ("Kamprad apoiou", 2), ("um *movimento fascista*.", 3), ("Depois, chamou isso", 3), ("de seu *maior erro*.", 4)],
 12: [("Às vezes,", 2), ("a ideia genial", 3), ("é *tirar*", 2), ("o que sobra.", 3), ("Você *monta*", 2), ("seus móveis?", 2)],
}

# 1 — GANCHO / CAPA: marca + tensão desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tm = c.wt("menino", a)
    media, hb, jb = bg("a", "fosforo", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:230px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:296px;opacity:.95">A ORIGEM DA IKEA · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:345px;font-size:260px">IKEA</div>
<div id="a-t0" class="ttl" style="top:600px;font-size:90px">COMEÇOU COM</div>
<div id="a-t2" class="ttl" style="top:695px;font-size:150px;color:#FBBF24">FÓSFOROS</div>
<div id="a-t3" class="ttl" style="top:860px;font-size:70px">VENDIDOS POR UM MENINO</div>"""
    tf = c.wt("fósforos", a)
    j = (j1 + jb + hide("a-t3") + blur_in("#a-t3", tm - .2) +
         f'tl.to("#a-t2",{{scale:1.05,duration:.18,ease:"power2.out"}},{tf-.05:.3f});' +
         f'tl.to("#a-t2",{{scale:1,duration:.3,ease:"power2.inOut"}},{tf+.15:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: a ideia, tarjada
def s2(c):
    a, b = c.a, c.b; ti = c.wt("ideia", a); tc = c.wt("carro", ti)
    media, hb, jb = bg("b", "carro", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + """
<div id="b-t" class="ttl" style="top:310px;font-size:96px">A IDEIA QUE MUDOU TUDO</div>
""" + card("b", 450) + """
<div id="b-t2" class="ttl" style="top:790px;font-size:110px;color:#FBBF24">NASCEU NUM CARRO</div>"""
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05) +
         f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{ti+.2:.3f});' +
         pop("#b-t2", tc - .15, 1.2))
    return h, j, media

# 3 — Suécia, anos 30: o menino
def s3(c):
    a, b = c.a, c.b; ti = c.wt("Ingvar", a); tv = c.wt("vende", ti)
    media, hb, jb = bg("c", "vizinhos", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + """
<div id="c-y" class="ttl" style="top:300px;font-size:110px">SUÉCIA, ANOS 30</div>
<div id="c-n" class="ttl" style="top:425px;font-size:120px">INGVAR KAMPRAD</div>
<div id="c-v" class="ttl" style="top:560px;font-size:110px;color:#FBBF24">VENDE FÓSFOROS</div>""" + note("c-o", 700, "aos vizinhos, em Småland")
    h = letters(h, "INGVAR KAMPRAD")
    j = (j1 + jb + blur_in("#c-y", a + .05) +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.03,ease:"expo.out"}},{ti-.1:.3f});' +
         hide("c-v", "c-o") + pop("#c-v", tv - .1) + fade("#c-o", tv + .4, .97))
    return h, j, media

# 4 — 1943: aos 17 anos, a IKEA
def s4(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); ta = c.wt("abre", tm); tk = c.wt("IKEA", ta)
    media, hb, jb = bg("d", "1943", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + """
<div id="d-1" class="ttl" style="top:300px;font-size:110px">AOS 17 ANOS</div>
<div id="d-y" class="ttl" style="top:420px;font-size:150px"><span id="d-yn">1930</span></div>
<div id="d-2" class="ttl" style="top:580px;font-size:250px;color:#FBBF24">IKEA</div>""" + note("d-o", 860, "Ingvar Kamprad · Elmtaryd (a fazenda) · Agunnaryd (a vila)")
    j = (j1 + jb + slide("#d-w", a) + blur_in("#d-1", a + .02) + count("d-yn", tm - .1, 1930, 1943, .9).replace("toLocaleString('pt-BR')", "toString()") +
         hide("d-2", "d-o") + pop("#d-2", tk - .1, 1.3) + fade("#d-o", tk + .3, .97))
    return h, j, media

# 5 — 1948: móveis pelo correio e os problemas
def s5(c):
    a, b = c.a, c.b; tc = c.wt("correio", a); tf = c.wt("frete", tc); te = c.wt("espaço", tf); tq = c.wt("quebra", te)
    media, hb, jb = bg("e", "correio", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + """
<div id="e-y" class="ttl" style="top:300px;font-size:150px"><span id="e-yn">1943</span></div>
<div id="e-1" class="ttl" style="top:450px;font-size:96px">MÓVEIS PELO CORREIO</div>
<div style="position:absolute;left:0;top:590px;width:1080px;text-align:center"><div id="e-s1" class="stamp" data-layout-allow-occlusion style="display:inline-block;rotate:-5deg;font-size:76px">FRETE CARO</div></div>
<div style="position:absolute;left:0;top:720px;width:1080px;text-align:center"><div id="e-s2" class="stamp" data-layout-allow-occlusion style="display:inline-block;rotate:3deg;font-size:76px">ESPAÇO</div></div>
<div style="position:absolute;left:0;top:850px;width:1080px;text-align:center"><div id="e-s3" class="stamp" data-layout-allow-occlusion style="display:inline-block;rotate:-3deg;font-size:76px;color:#FBBF24;border-color:#FBBF24">QUEBRA</div></div>"""
    j = (j1 + jb + whip("#e-w", a) + count("e-yn", a + .05, 1943, 1948, .7).replace("toLocaleString('pt-BR')", "toString()") +
         hide("e-1", "e-s1", "e-s2", "e-s3") + blur_in("#e-1", tc - .6) + stamp_in("#e-s1", tf - .1) + stamp_in("#e-s2", te - .1) + stamp_in("#e-s3", tq - .1))
    return h, j, media

# 6 — RE-GANCHO + Gillis Lundgren
def s6(c):
    a, b = c.a, c.b; td = c.wt("desenhista", a); tg = c.wt("Gillis", td); tm = c.wt("mesa", tg)
    media, hb, jb = bg("f", "desenhista", a, b)
    h1, j1 = fx("f", a, leak=False)
    h = hb + h1 + """
<div id="f-q1" class="ttl" style="top:360px;font-size:130px">MAS AQUI</div>
<div id="f-q2" class="ttl" style="top:490px;font-size:120px;color:#FBBF24">A HISTÓRIA VIRA</div>
<div id="f-n" class="ttl" style="top:315px;font-size:120px">GILLIS LUNDGREN</div>
<div id="f-2" class="ttl" style="top:445px;font-size:72px">DESENHISTA DA IKEA</div>
<div id="f-3" class="ttl" style="top:560px;font-size:96px;color:#FBBF24">LEVA UMA MESA</div>""" + note("f-o", 680, "para a foto do catálogo")
    h = letters(h, "GILLIS LUNDGREN")
    j = (j1 + jb + hide("f-2", "f-3", "f-o") + blur_in("#f-q1", a + .02) + pop("#f-q2", c.wt("vira", a) - .2) +
         out("#f-q1", td - .3) + out("#f-q2", td - .3) +
         f'tl.fromTo("#f-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.03,ease:"expo.out"}},{tg-.1:.3f});' +
         blur_in("#f-2", tg + .4) + pop("#f-3", tm - .15) + fade("#f-o", tm + .3, .97))
    return h, j, media

def tl_set_n():
    return 'tl.set("#f-n",{opacity:1},0);'

# 7 — CLÍMAX: a mesa não cabe — tira as pernas (tarjas reveladas)
def s7(c):
    a, b = c.a, c.b; tt = c.wt("tira", a); tp = c.wt("pernas", tt)
    media, hb, jb = bg("g", "pernas", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + '<div id="g-y" class="ttl" style="top:300px;font-size:120px">A MESA NÃO CABE</div>' + card("g", 450, reveal=True) + note("g-n", 790, "relato da própria IKEA sobre Gillis Lundgren")
    rv = lambda k, t: f'tl.to("#g-r{k}",{{scaleX:0,duration:.35,ease:"power3.inOut"}},{t:.3f});'
    j = (j1 + jb + hide("g-n") + blur_in("#g-y", a + .05) +
         f'tl.fromTo("#g-card",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"expo.out"}},{a+.4:.3f});' +
         rv(0, c.wt("cabe", a) - .1) + rv(1, c.wt("Então", a) - .1) + fade("#g-n", tt, .97) +
         f'tl.to("#g-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tp-.1:.3f});' + f'tl.to("#g-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tp+.1:.3f});')
    return h, j, media

# 8 — a caixa plana (virada em laranja)
def s8(c):
    a, b = c.a, c.b; tc = c.wt("caixa", a); tf = c.wt("frete", tc); tq = c.wt("quebra", tf); tp = c.wt("preço", tq)
    media, hb, jb = bg("h", "caixas", a, b)
    h1, j1 = fx("h", a)
    h = hb + h1 + """
<div id="h-1" class="ttl" style="top:300px;font-size:160px;color:#FF6B35">CAIXA PLANA</div>
<div id="h-2" class="ttl" style="top:500px;font-size:100px">− FRETE</div>
<div id="h-3" class="ttl" style="top:610px;font-size:100px">− QUEBRA</div>
<div id="h-4" class="ttl" style="top:720px;font-size:100px">− PREÇO</div>""" + note("h-o", 850, "o móvel desmontado vira o jeito IKEA nos anos 50")
    j = (j1 + jb + hide("h-1", "h-2", "h-3", "h-4", "h-o") + pop("#h-1", tc - .15, 1.3) + fade("#h-o", tc + .6, .97) +
         slide("#h-2", tf - .15) + fade("#h-2", tf - .15, 1, .25) + slide("#h-3", tq - .15) + fade("#h-3", tq - .15, 1, .25) +
         slide("#h-4", tp - .15) + fade("#h-4", tp - .15, 1, .25))
    return h, j, media

# 9 — boicote e Polônia
def s9(c):
    a, b = c.a, c.b; tp = c.wt("Polônia", a); tm = c.wt("metade", tp)
    media, hb, jb = bg("i", "polonia", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:330px;width:1080px;text-align:center"><div id="i-s" class="stamp" data-layout-allow-occlusion style="display:inline-block;rotate:-4deg;font-size:100px">BOICOTE</div></div>
<div id="i-1" class="ttl" style="top:500px;font-size:130px">POLÔNIA, 1961</div>
<div id="i-2" class="ttl" style="top:640px;font-size:100px;color:#FBBF24">QUASE 50% MAIS BARATO</div>""" + note("i-o", 770, "boicote dos lojistas suecos, anos 50 · fábrica em Radomsko")
    h = h.replace('font-size:100px;color:#FBBF24">QUASE', 'font-size:86px;color:#FBBF24">QUASE')
    j = (j1 + jb + slide("#i-w", a) + hide("i-1", "i-2", "i-o") + stamp_in("#i-s", a + .1) + blur_in("#i-1", tp - .2) + fade("#i-o", tp + .3, .97) + pop("#i-2", tm - .15))
    return h, j, media

# 10 — hoje: quase € 45 bilhões
def s10(c):
    a, b = c.a, c.b; tq = c.wt("quarenta", a); tb = c.wt("bilhões", tq)
    media, hb, jb = bg("j", "hoje", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + """
<div id="j-y" class="ttl" style="top:300px;font-size:150px">HOJE</div>
<div id="j-2" class="ttl" style="top:450px;font-size:220px;color:#FBBF24">€ <span id="j-n">0</span> BI</div>
<div id="j-3" class="ttl" style="top:680px;font-size:96px">EM VENDAS POR ANO</div>""" + note("j-o", 800, "€ 44,6 bilhões no ano fiscal de 2025")
    j = (j1 + jb + whip("#j-w", a) + blur_in("#j-y", a + .05) + hide("j-2", "j-3", "j-o") +
         pop("#j-2", tq - .15) + count("j-n", tq - .15, 0, 45, 1.0) + blur_in("#j-3", tb + .1) + fade("#j-o", tb + .5, .97))
    return h, j, media

# 11 — a sombra: o passado de Kamprad
def s11(c):
    a, b = c.a, c.b; ta = c.wt("apoiou", a); td = c.wt("Depois", ta); tm = c.wt("maior", td)
    media, hb, jb = bg("k", "sombra", a, b)
    h1, j1 = fx("k", a, leak=False, flash=False)
    h = hb + h1 + """
<div id="k-1" class="ttl" style="top:300px;font-size:110px">NA JUVENTUDE</div>
<div id="k-2" class="ttl" style="top:420px;font-size:96px">KAMPRAD APOIOU UM</div>
<div id="k-3" class="ttl" style="top:520px;font-size:96px">MOVIMENTO FASCISTA</div>
<div id="k-4" class="ttl" style="top:660px;font-size:120px;color:#FBBF24">"MEU MAIOR ERRO"</div>""" + note("k-o", 800, "assim ele chamou esse passado, revelado em 1994")
    j = (j1 + jb + hide("k-2", "k-3", "k-4", "k-o") + blur_in("#k-1", a + .05) + blur_in("#k-2", ta - .3) + blur_in("#k-3", ta + .3) +
         pop("#k-4", tm - .2, 1.15) + fade("#k-o", tm + .3, .97))
    return h, j, media

# 12 — moral + pergunta
def s12(c):
    a, b = c.a, c.b; tt = c.wt("tirar", a); tv = c.wt("Você", tt); tm = c.wt("móveis", tv)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + """
<div id="o-q1" class="ttl" style="top:340px;font-size:100px">A IDEIA GENIAL</div>
<div id="o-q2" class="ttl" style="top:450px;font-size:100px;color:#FBBF24">É TIRAR O QUE SOBRA</div>
<div id="o-p1" class="ttl" style="top:340px;font-size:120px">VOCÊ MONTA</div>
<div id="o-p2" class="ttl" style="top:465px;font-size:170px;color:#FBBF24">SEUS MÓVEIS?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>"""
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .05) + pop("#o-q2", tt - .2) +
         out("#o-q1", tv - .27) + out("#o-q2", tv - .27) + blur_in("#o-p1", tv - .02) + pop("#o-p2", tm - .15) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
