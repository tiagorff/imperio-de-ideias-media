# EP21 — Natura: a loja que ela fechou (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo (NATURA e AVON só em texto).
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


LBL = "A DECISÃO SOBRE A LOJA:"
VAL = '<div data-layout-ignore style="font-family:Bebas;font-size:110px;line-height:1.1;color:#7F1D1D;letter-spacing:.06em;white-space:nowrap;text-align:center;width:632px">FECHOU A LOJA</div>'

CHAPTERS = [(1, 2, "PRÓLOGO", "NATURA"), (3, 4, "01  A LOJINHA", "1970"),
            (5, 7, "02  O LIMITE", "SÃO PAULO"), (8, 10, "03  A VIRADA", "1974"),
            (11, 13, "04  A COMPRA", "2020")]

CHUNKS = {
 1: [("A *Natura* comprou a *Avon*,", 5), ("uma gigante", 2), ("de *130 anos*.", 5)],
 2: [("Mas tudo começou", 3), ("com uma decisão *estranha*", 4), ("sobre a própria *loja*.", 4)],
 3: [("*1969*.", 6), ("*Luiz Seabra*,", 2), ("de 27 anos,", 5), ("vira sócio de um", 4), ("laboratório de cosméticos.", 3)],
 4: [("Em *1970*,", 2), ("abre uma lojinha", 3), ("na *Rua Oscar Freire*,", 4), ("onde antes funcionava", 3), ("uma *borracharia*.", 2)],
 5: [("Ali, cada venda", 3), ("é uma *conversa*.", 3), ("Mas uma loja", 3), ("tem *limite*.", 2)],
 6: [("Viver da lojinha,", 3), ("diz Seabra,", 2), ("não era *sustentável*.", 3), ("Faltava *escala*.", 2)],
 7: [("E aqui", 2), ("a história *vira*.", 3)],
 8: [("Em *1974*,", 4), ("a Natura *fecha a loja*.", 5), ("E vai bater", 3), ("na *porta das casas*.", 4)],
 9: [("*Venda direta*,", 2), ("como a Avon.", 3)],
 10: [("Em *2009*,", 5), ("já são *1 milhão*", 4), ("de consultoras.", 2)],
 11: [("Em *2020*,", 5), ("a Natura conclui", 3), ("a compra da *Avon*,", 4), ("por cerca de", 3), ("*US$ 2 bilhões*.", 4)],
 12: [("Nasce o *4º maior*", 4), ("grupo de beleza", 3), ("do mundo.", 2)],
 13: [("Crescer, às vezes,", 3), ("é sair da *vitrine*.", 4), ("Você fecharia", 2), ("a sua *loja*?", 3)],
}

# 1 — GANCHO / CAPA: NATURA grande + COMPROU A AVON + cartão tarjado, desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tv = c.wt("Avon", a); tg = c.wt("gigante", tv)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + '''
<div style="position:absolute;left:0;top:260px;width:1080px;height:860px;background:radial-gradient(ellipse at 50% 50%,rgba(5,6,10,.66) 0%,rgba(5,6,10,.38) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:312px;opacity:.9">SÃO PAULO, 1970 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:360px;font-size:230px;letter-spacing:.06em">NATURA</div>
<div id="a-t2" class="ttl" style="top:600px;font-size:120px;color:#FBBF24">COMPROU A AVON</div>
<div id="a-t3" class="note" style="top:740px">uma gigante de 130 anos</div>
<div style="position:absolute;left:250px;top:830px;width:580px;rotate:-3deg"><div id="a-card" class="paper" style="padding:18px 28px">
<div class="ptag" style="text-align:center">MAS TUDO COMEÇOU COM:</div>
<div style="position:relative;height:90px;margin-top:8px"><div id="a-red" class="redact" data-layout-ignore style="left:0;top:0;width:524px;height:90px"></div></div></div></div>'''
    j = (j1 + jb + f'tl.fromTo("#a-t2",{{scale:1}},{{scale:1.06,duration:.18,ease:"power2.out"}},{tv-.05:.3f});' +
         f'tl.to("#a-t2",{{scale:1,duration:.3,ease:"power2.inOut"}},{tv+.15:.3f});' +
         f'tl.fromTo("#a-card",{{rotate:0}},{{rotate:2,duration:.25,ease:"power2.out"}},{tg:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: uma decisão estranha sobre a própria loja (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; te = c.wt("estranha", a); tl_ = c.wt("loja", te)
    media, hb, jb = bg("b", "porta", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + '''
<div id="b-t" class="ttl" style="top:340px;font-size:120px">UMA DECISÃO</div>
<div id="b-t2" class="ttl" style="top:460px;font-size:150px;color:#FBBF24">ESTRANHA</div>''' + card("b", 130).replace("{top}", "680")
    j = (j1 + jb + blur_in("#b-t", a + .1) + hide("b-t2") + pop("#b-t2", te - .15, 1.25) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tl_-.5:.3f});')
    return h, j, media

# 3 — 1969: Luiz Seabra, 27 anos, sócio de um laboratório
def s3(c):
    a, b = c.a, c.b; tm = c.wt("Mil", a); tl_ = c.wt("Luiz", tm); tv = c.wt("vira", tl_)
    media, hb, jb = bg("c", "laboratorio", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + '''
<div id="c-tg" class="tag" style="top:330px">SÃO PAULO</div>
<div id="c-y" class="ttl" style="top:380px;font-size:210px;color:#FBBF24"><span id="c-yn">1960</span></div>
<div id="c-n" class="ttl" style="top:610px;font-size:130px">LUIZ SEABRA</div>
<div id="c-s" class="note" style="top:770px">27 anos · vira sócio de um<br>laboratório de cosméticos</div>'''
    h = letters(h, "LUIZ SEABRA")
    j = (j1 + jb + fade("#c-tg", a + .1) + count("c-yn", a + .05, 1960, 1969, 1.3).replace("toLocaleString('pt-BR')", "toString()") +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.04,ease:"expo.out"}},{tl_-.25:.3f});' +
         hide("c-s") + fade("#c-s", tv - .2, .95))
    return h, j, media

# 4 — 1970: a lojinha da Oscar Freire, onde antes havia uma borracharia
def s4(c):
    a, b = c.a, c.b; to = c.wt("Oscar", a); tb = c.wt("borracharia", to)
    media, hb, jb = bg("d", "borracharia", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + '''
<div id="d-y" class="tag" style="top:330px">1970 · A PRIMEIRA LOJA</div>
<div id="d-t" class="ttl" style="top:380px;font-size:140px;color:#FBBF24">RUA OSCAR FREIRE</div>
<div id="d-s" class="ttl" style="top:560px;font-size:68px">ANTES, UMA BORRACHARIA</div>
<div id="d-n" class="note" style="top:650px">segundo o próprio Seabra</div>'''
    j = (j1 + jb + slide("#d-w", a) + fade("#d-y", a + .05) + hide("d-t", "d-s", "d-n") + blur_in("#d-t", to - .3) +
         blur_in("#d-s", tb - .4) + fade("#d-n", tb - .2, .95))
    return h, j, media

# 5 — cada venda é uma conversa; mas uma loja tem limite
def s5(c):
    a, b = c.a, c.b; tc = c.wt("conversa", a); tm = c.wt("Mas", tc); tl_ = c.wt("limite", tm)
    media, hb, jb = bg("e", "conversa", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + '''
<div id="e-t" class="ttl" style="top:340px;font-size:100px">CADA VENDA,</div>
<div id="e-t2" class="ttl" style="top:440px;font-size:130px;color:#FBBF24">UMA CONVERSA</div>
<div id="e-q1" class="ttl" style="top:360px;font-size:100px">MAS UMA LOJA</div>
<div id="e-q2" class="ttl" style="top:470px;font-size:150px">TEM LIMITE</div>'''
    j = (j1 + jb + whip("#e-w", a) + blur_in("#e-t", a + .1) + hide("e-t2", "e-q1", "e-q2") + pop("#e-t2", tc - .2) +
         out("#e-t", tm - .3) + out("#e-t2", tm - .3) + blur_in("#e-q1", tm - .05) + pop("#e-q2", tl_ - .3))
    return h, j, media

# 6 — citação de Seabra: viver da lojinha não era sustentável; faltava escala
def s6(c):
    a, b = c.a, c.b; tn = c.wt("não", a); tf = c.wt("Faltava", tn)
    media, hb, jb = bg("f", "vazia", a, b)
    h1, j1 = fx("f", a, flash=False)
    h = hb + h1 + '''
<div style="position:absolute;left:150px;top:330px;width:740px;rotate:-1.5deg"><div id="f-card" class="paper">
<div style="font-family:MontXB;font-size:40px;line-height:1.25;color:#1B1F27">“Não era sustentável vivermos da lojinha e das conferências”</div>
<div style="font-family:MontSB;font-size:28px;color:#374151;margin-top:14px">— Luiz Seabra, ao NeoFeed (2025)</div></div></div>
<div id="f-t" class="ttl" style="top:700px;font-size:130px;color:#FBBF24">FALTAVA ESCALA</div>'''
    j = (j1 + jb + f'tl.fromTo("#f-card",{{y:240,opacity:0,rotate:6}},{{y:0,opacity:1,rotate:0,duration:.55,ease:"expo.out"}},{a+.1:.3f});' +
         hide("f-t") + stamp_in("#f-t", tf - .1))
    return h, j, media

# 7 — RE-GANCHO: noite, a chave na porta; o cartão tarjado volta
def s7(c):
    a, b = c.a, c.b
    media, hb, jb = bg("i", "chave", a, b, 1.1)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + '''
<div id="i-t" class="ttl" style="top:340px;font-size:110px">E AQUI</div>
<div id="i-t2" class="ttl" style="top:450px;font-size:130px;color:#FBBF24">A HISTÓRIA VIRA</div>''' + card("i", 130).replace("{top}", "660")
    j = (j1 + jb + pop("#i-t", a + .02, 1.2) + hide("i-t2") + blur_in("#i-t2", c.wt("história", a) - .2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.35:.3f});')
    return h, j, media

# 8 — CLÍMAX: 1974, a tarja sai — FECHOU A LOJA; e vai de porta em porta (laranja = virada)
def s8(c):
    a, b = c.a, c.b; ts = c.wt("setenta", a); tf = c.wt("fecha", ts); tp = c.wt("bater", tf)
    media, hb, jb = bg("j", "campainha", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + '''
<div id="j-y" class="ttl" style="top:330px;font-size:150px">1974</div>''' + card("j", 130, VAL).replace("{top}", "500") + '''
<div id="j-s" class="ttl" style="top:780px;font-size:96px;color:#FF6B35">E VAI DE PORTA EM PORTA</div>'''
    j = (j1 + jb + hide("j-y", "j-s") + pop("#j-y", ts - .1) +
         f'tl.fromTo("#j-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},{a+.15:.3f});' +
         f'tl.to("#j-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tf-.3:.3f});' +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tf+.1:.3f});' +
         f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tf+.3:.3f});' +
         pop("#j-s", tp - .1))
    return h, j, media

# 9 — venda direta, como a Avon
def s9(c):
    a, b = c.a, c.b; tc = c.wt("como", a)
    media, hb, jb = bg("k", "sala", a, b)
    h1, j1 = fx("k", a, flash=False)
    h = hb + h1 + '''
<div id="k-t" class="ttl" style="top:350px;font-size:150px;color:#FBBF24">VENDA DIRETA</div>
<div id="k-s" class="ttl" style="top:520px;font-size:100px">COMO A AVON</div>'''
    j = (j1 + jb + pop("#k-t", a + .02) + hide("k-s") + blur_in("#k-s", tc - .2))
    return h, j, media

# 10 — 2009: 1 milhão de consultoras
def s10(c):
    a, b = c.a, c.b; tm = c.wt("milhão", a)
    media, hb, jb = bg("l", "bairros", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + '''
<div id="l-tg" class="ttl" style="top:330px;font-size:110px">2009</div>
<div id="l-v" class="ttl" style="top:460px;font-size:170px;color:#FBBF24"><span id="l-n">0</span></div>
<div id="l-s" class="ttl" style="top:650px;font-size:90px">CONSULTORAS</div>
<div id="l-nt" class="note" style="top:760px">segundo a Natura</div>'''
    j = (j1 + jb + blur_in("#l-tg", a + .05) + hide("l-v", "l-s", "l-nt") + fade("#l-v", tm - 1.0, 1, .2) +
         count("l-n", tm - .95, 0, 1000000, 1.1) + blur_in("#l-s", tm + .2) + fade("#l-nt", tm + .1, .95))
    return h, j, media

# 11 — janeiro de 2020: a Natura conclui a compra da Avon, ~US$ 2 bilhões em ações
def s11(c):
    a, b = c.a, c.b; tc = c.wt("conclui", a); tv = c.wt("Avon", tc); td = c.wt("dois", tv)
    media, hb, jb = bg("m", "assinatura", a, b)
    h1, j1 = fx("m", a)
    h = hb + h1 + '''
<div id="m-tg" class="tag" style="top:320px">JANEIRO DE 2020</div>
<div id="m-t" class="ttl" style="top:370px;font-size:110px">A NATURA COMPRA</div>
<div id="m-t2" class="ttl" style="top:480px;font-size:150px;color:#FBBF24">A AVON</div>
<div id="m-v" class="ttl" style="top:660px;font-size:110px">≈ US$ <span id="m-n">0</span> BILHÕES</div>
<div id="m-s" class="note" style="top:790px">pagos em ações</div>'''
    j = (j1 + jb + fade("#m-tg", a + .1) + hide("m-t", "m-t2", "m-v", "m-s") + blur_in("#m-t", tc - .3) + pop("#m-t2", tv - .15) +
         fade("#m-v", td - .25, 1, .2) + count("m-n", td - .2, 0, 2, .6) + fade("#m-s", td + .5, .95))
    return h, j, media

# 12 — nasce o 4º maior grupo de beleza do mundo
def s12(c):
    a, b = c.a, c.b; tq = c.wt("quarto", a); tg = c.wt("grupo", tq)
    media, hb, jb = bg("n", "armazem", a, b)
    h1, j1 = fx("n", a, leak=False)
    h = hb + h1 + '''
<div id="n-t" class="ttl" style="top:340px;font-size:90px">NASCE O</div>
<div id="n-v" class="ttl" style="top:430px;font-size:190px;color:#FBBF24">4º MAIOR</div>
<div id="n-s" class="ttl" style="top:640px;font-size:72px">GRUPO DE BELEZA DO MUNDO</div>
<div id="n-nt" class="note" style="top:740px">entre os grupos só de beleza (Natura &amp;Co)</div>'''
    j = (j1 + jb + blur_in("#n-t", a + .05) + hide("n-v", "n-s", "n-nt") + stamp_in("#n-v", tq - .1) + blur_in("#n-s", tg - .3) + fade("#n-nt", tq + .3, .95))
    return h, j, media

# 13 — moral + pergunta
def s13(c):
    a, b = c.a, c.b; tv = c.wt("vitrine", a); tf = c.wt("Você", tv)
    media, hb, jb = bg("o", "saida", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + '''
<div id="o-q1" class="ttl" style="top:360px;font-size:100px">CRESCER, ÀS VEZES,</div>
<div id="o-q2" class="ttl" style="top:470px;font-size:130px;color:#FBBF24">É SAIR DA VITRINE</div>
<div id="o-p1" class="ttl" style="top:360px;font-size:100px">VOCÊ FECHARIA</div>
<div id="o-p2" class="ttl" style="top:470px;font-size:150px;color:#FBBF24">A SUA LOJA?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .05) + pop("#o-q2", tv - .3) +
         out("#o-q1", tf - .35) + out("#o-q2", tf - .35) + blur_in("#o-p1", tf - .1) + pop("#o-p2", c.wt("sua", tf) - .2) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
