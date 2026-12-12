# EP20 — Coca-Cola: Asa Candler compra a fórmula (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo (COCA-COLA só em texto).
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

LBL = "CUSTO TOTAL, SEGUNDO A EMPRESA:"
PRECO = '<div data-layout-ignore style="font-family:Bebas;font-size:120px;line-height:1;color:#7F1D1D;letter-spacing:.06em;white-space:nowrap;text-align:center;width:632px">US$ 2.300</div>'

CHAPTERS = [(1, 2, "PRÓLOGO", "COCA-COLA"), (3, 4, "01  A FÓRMULA", "1886"),
            (5, 7, "02  O COMPRADOR", "1888"), (8, 10, "03  A VIRADA", "1891"),
            (11, 13, "04  O PREÇO", "1919")]

CHUNKS = {
 1: [("A *Coca-Cola* inteira", 3), ("já foi comprada", 3), ("por uma *pechincha*.", 3)],
 2: [("O *valor*?", 2), ("A própria empresa", 3), ("registra.", 1)],
 3: [("Atlanta,", 1), ("*1886*.", 6), ("O farmacêutico", 2), ("*John Pemberton*", 2), ("cria um xarope.", 3)],
 4: [("No 1º ano,", 3), ("vende só", 2), ("*9 copos* por dia.", 4)],
 5: [("Até que surge", 3), ("*Asa Candler*,", 2), ("um atacadista", 2), ("de remédios de Atlanta.", 4)],
 6: [("Em *1888*,", 4), ("ele começa a comprar", 4), ("os direitos,", 2), ("*parte por parte*.", 3), ("Meses depois,", 2), ("Pemberton *morre*.", 2)],
 7: [("Candler segue comprando", 3), ("a parte dos", 3), ("*outros sócios*.", 2)],
 8: [("E aqui", 2), ("a história *vira*.", 3)],
 9: [("Em *1891*,", 4), ("a Coca-Cola", 2), ("é *toda dele*.", 3), ("Custo total:", 2), ("*US$ 2.300*.", 5)],
 10: [("Candler distribui", 2), ("cupons de *copo grátis*.", 4), ("Em *1895*,", 4), ("ela está em", 3), ("todos os estados", 3), ("americanos.", 1)],
 11: [("Em *1919*,", 5), ("a empresa é vendida", 4), ("por *US$ 25 milhões*.", 7)],
 12: [("Mais de *10 mil vezes*", 5), ("o preço.", 2), ("Pemberton criou a fórmula;", 4), ("Candler, o *negócio*.", 3)],
 13: [("E você:", 2), ("venderia a sua *ideia*", 4), ("ou apostaria nela", 3), ("até o *fim*?", 3)],
}

def hide(*ids):
    return 'tl.set([' + ",".join(f'"#{i}"' for i in ids) + '],{opacity:0},0);'

# 1 — GANCHO / CAPA: COCA-COLA grande + "comprada inteira por uma pechincha" + etiqueta de preço tarjada, desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tp = c.wt("pechincha", a)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + '''
<div style="position:absolute;left:0;top:260px;width:1080px;height:820px;background:radial-gradient(ellipse at 50% 50%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.35) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:312px;opacity:.9">ATLANTA, 1886–1891 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:360px;font-size:180px;letter-spacing:.05em">COCA-COLA</div>
<div id="a-t2" class="ttl" style="top:560px;font-size:70px">JÁ FOI COMPRADA INTEIRA</div>
<div id="a-t3" class="ttl" style="top:640px;font-size:110px;color:#FBBF24">POR UMA PECHINCHA</div>
<div style="position:absolute;left:290px;top:800px;width:500px;rotate:-3deg"><div id="a-card" class="paper" style="padding:18px 28px">
<div class="ptag" style="text-align:center">PREÇO PAGO:</div>
<div style="position:relative;height:96px;margin-top:8px"><div id="a-red" class="redact" data-layout-ignore style="left:0;top:0;width:444px;height:96px"></div></div></div></div>'''
    j = (j1 + jb + f'tl.fromTo("#a-t3",{{scale:1}},{{scale:1.06,duration:.18,ease:"power2.out"}},{tp-.05:.3f});' +
         f'tl.to("#a-t3",{{scale:1,duration:.3,ease:"power2.inOut"}},{tp+.15:.3f});' +
         f'tl.fromTo("#a-card",{{rotate:0}},{{rotate:2,duration:.25,ease:"power2.out"}},{tp:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: o valor? a própria empresa registra (cartão tarjado)
def s2(c):
    a, b = c.a, c.b; tr = c.wt("registra", a)
    media, hb, jb = bg("b", "livro", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + '''
<div id="b-t" class="ttl" style="top:340px;font-size:170px;color:#FBBF24">O VALOR?</div>
<div id="b-t2" class="ttl" style="top:530px;font-size:62px">A PRÓPRIA EMPRESA REGISTRA</div>''' + card("b", 130).replace("{top}", "680")
    j = (j1 + jb + pop("#b-t", a + .05, 1.25) + hide("b-t2") + blur_in("#b-t2", c.wt("própria", a) - .2) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tr-.2:.3f});')
    return h, j, media

# 3 — Atlanta, 1886: o farmacêutico John Pemberton cria um xarope
def s3(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); tj = c.wt("John", tm); tx = c.wt("xarope", tj)
    media, hb, jb = bg("c", "xarope", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + '''
<div id="c-tg" class="tag" style="top:330px">ATLANTA · GEÓRGIA, EUA</div>
<div id="c-y" class="ttl" style="top:380px;font-size:210px;color:#FBBF24"><span id="c-yn">1880</span></div>
<div id="c-n" class="ttl" style="top:610px;font-size:120px">JOHN PEMBERTON</div>
<div id="c-s" class="note" style="top:760px">farmacêutico · cria o xarope<br>em 8 de maio de 1886</div>'''
    h = letters(h, "JOHN PEMBERTON")
    j = (j1 + jb + fade("#c-tg", a + .1) + hide("c-y", "c-s") + fade("#c-y", tm - .2, 1, .2) +
         count("c-yn", tm - .15, 1880, 1886, .9).replace("toLocaleString('pt-BR')", "toString()") +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{tj-.25:.3f});' +
         fade("#c-s", tj + .4, .95))
    return h, j, media

# 4 — 1º ano: só 9 copos por dia
def s4(c):
    a, b = c.a, c.b; tn = c.wt("nove", a)
    media, hb, jb = bg("d", "vazio", a, b)
    h1, j1 = fx("d", a, flash=False)
    h = hb + h1 + '''
<div id="d-t" class="ttl" style="top:340px;font-size:100px">NO 1º ANO, SÓ</div>
<div id="d-v" class="ttl" style="top:460px;font-size:220px;color:#FBBF24"><span id="d-n">0</span> COPOS</div>
<div id="d-p" class="ttl" style="top:700px;font-size:100px">POR DIA</div>
<div id="d-s" class="note" style="top:830px">segundo a The Coca-Cola Company</div>'''
    j = (j1 + jb + slide("#d-w", a) + blur_in("#d-t", a + .05) + hide("d-v", "d-p", "d-s") + fade("#d-v", tn - .25, 1, .2) +
         count("d-n", tn - .2, 0, 9, .6) + blur_in("#d-p", c.wt("dia", tn) - .3) + fade("#d-s", tn + .3, .95))
    return h, j, media

# 5 — surge Asa Candler, atacadista de remédios
def s5(c):
    a, b = c.a, c.b; ta = c.wt("Asa", a); tr = c.wt("remédios", ta)
    media, hb, jb = bg("e", "atacado", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + '''
<div id="e-tg" class="tag" style="top:330px">ATÉ QUE SURGE</div>
<div id="e-n" class="ttl" style="top:380px;font-size:170px;color:#FBBF24">ASA CANDLER</div>
<div id="e-s" class="ttl" style="top:580px;font-size:76px">ATACADISTA DE REMÉDIOS</div>
<div id="e-s2" class="note" style="top:680px">Atlanta, Geórgia</div>'''
    h = letters(h, "ASA CANDLER")
    j = (j1 + jb + whip("#e-w", a) + fade("#e-tg", a + .05) +
         f'tl.fromTo("#e-n .l",{{opacity:0,x:50}},{{opacity:1,x:0,duration:.3,stagger:.04,ease:"expo.out"}},{ta-.25:.3f});' +
         hide("e-s", "e-s2") + blur_in("#e-s", c.wt("atacadista", ta) - .25) + fade("#e-s2", tr, .95))
    return h, j, media

# 6 — 1888: compra os direitos parte por parte; meses depois Pemberton morre
def s6(c):
    a, b = c.a, c.b; to = c.wt("oitenta", a); tp = c.wt("parte", to); tm = c.wt("morre", tp)
    media, hb, jb = bg("f", "assinatura", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + '''
<div id="f-y" class="ttl" style="top:330px;font-size:200px;color:#FBBF24">1888</div>
<div id="f-t" class="ttl" style="top:550px;font-size:86px">COMPRA OS DIREITOS</div>
<div id="f-t2" class="ttl" style="top:640px;font-size:86px">PARTE POR PARTE</div>
<div id="f-s" class="note" style="top:780px">16 de agosto de 1888:<br>Pemberton morre em Atlanta</div>'''
    j = (j1 + jb + hide("f-y", "f-t", "f-t2", "f-s") + pop("#f-y", to - .1) + blur_in("#f-t", c.wt("comprar", to) - .3) +
         f'tl.fromTo("#f-t2",{{opacity:0,x:-120}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{tp-.15:.3f});' +
         fade("#f-s", c.wt("Meses", tp) - .2, .95))
    return h, j, media

# 7 — segue comprando a parte dos outros sócios
def s7(c):
    a, b = c.a, c.b; ts = c.wt("outros", a)
    media, hb, jb = bg("g", "pilha", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + '''
<div id="g-t" class="ttl" style="top:340px;font-size:76px">CANDLER SEGUE COMPRANDO</div>
<div id="g-t2" class="ttl" style="top:440px;font-size:120px;color:#FBBF24">A PARTE DOS SÓCIOS</div>
<div id="g-s" class="note" style="top:600px">de 1888 a 1891</div>'''
    j = (j1 + jb + blur_in("#g-t", a + .05) + hide("g-t2", "g-s") + pop("#g-t2", ts - .3) + fade("#g-s", ts, .95))
    return h, j, media

# 8 — RE-GANCHO: sala escura, o cartão tarjado volta
def s8(c):
    a, b = c.a, c.b
    media, hb, jb = bg("i", "virada", a, b, 1.1)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + '''
<div id="i-t" class="ttl" style="top:340px;font-size:110px">E AQUI</div>
<div id="i-t2" class="ttl" style="top:450px;font-size:130px;color:#FBBF24">A HISTÓRIA VIRA</div>''' + card("i", 130).replace("{top}", "660")
    j = (j1 + jb + pop("#i-t", a + .02, 1.2) + hide("i-t2") + blur_in("#i-t2", c.wt("história", a) - .2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.4:.3f});')
    return h, j, media

# 9 — CLÍMAX: 1891, toda dele; a tarja sai — US$ 2.300 (laranja = virada)
def s9(c):
    a, b = c.a, c.b; tn = c.wt("noventa", a); tt = c.wt("toda", tn); td = c.wt("dois", tt)
    media, hb, jb = bg("j", "dinheiro", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + '''
<div id="j-tg" class="tag" style="top:298px">1891</div>
<div id="j-t" class="ttl" style="top:350px;font-size:86px">A COCA-COLA É TODA DELE</div>''' + card("j", 130, PRECO).replace("{top}", "480") + '''
<div id="j-s" class="ttl" style="top:760px;font-size:92px;color:#FF6B35">PELA COCA-COLA INTEIRA</div>'''
    j = (j1 + jb + hide("j-tg", "j-t", "j-s") + fade("#j-tg", tn - .1) + blur_in("#j-t", tt - .5) +
         f'tl.fromTo("#j-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"expo.out"}},{tt+.3:.3f});' +
         f'tl.to("#j-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{td-.3:.3f});' +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{td+.1:.3f});' +
         f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{td+.3:.3f});' +
         pop("#j-s", td + .6))
    return h, j, media

# 10 — cupons de copo grátis; 1895: em todos os estados
def s10(c):
    a, b = c.a, c.b; tc = c.wt("cupons", a); tn = c.wt("noventa", tc); tt = c.wt("todos", tn)
    media, hb, jb = bg("k", "multidao", a, b)
    h1, j1 = fx("k", a, flash=False)
    h = hb + h1 + '''
<div id="k-t" class="ttl" style="top:340px;font-size:90px">CUPONS DE COPO GRÁTIS</div>
<div id="k-y" class="ttl" style="top:460px;font-size:190px;color:#FBBF24">1895</div>
<div id="k-s" class="ttl" style="top:670px;font-size:64px">EM TODOS OS ESTADOS DOS EUA</div>'''
    j = (j1 + jb + hide("k-t", "k-y", "k-s") + blur_in("#k-t", tc - .25) + pop("#k-y", tn - .1) + blur_in("#k-s", tt - .3))
    return h, j, media

# 11 — 1919: vendida por US$ 25 milhões
def s11(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); tv = c.wt("vendida", tm); tw = c.wt("vinte", tv)
    media, hb, jb = bg("l", "n1919", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + '''
<div id="l-tg" class="tag" style="top:330px">1919</div>
<div id="l-t" class="ttl" style="top:380px;font-size:110px">VENDIDA POR</div>
<div id="l-v" class="ttl" style="top:510px;font-size:136px;color:#FBBF24">US$ <span id="l-n">0</span> MILHÕES</div>
<div id="l-s" class="note" style="top:700px">grupo liderado por Ernest Woodruff</div>'''
    j = (j1 + jb + hide("l-tg", "l-t", "l-v", "l-s") + fade("#l-tg", tm - .1) + blur_in("#l-t", tv - .3) +
         fade("#l-v", tw - .25, 1, .2) + count("l-n", tw - .2, 0, 25, .9) + fade("#l-s", tw + .3, .95))
    return h, j, media

# 12 — mais de 10 mil vezes o preço; Pemberton criou a fórmula, Candler o negócio
def s12(c):
    a, b = c.a, c.b; tp = c.wt("Pemberton", a); tc = c.wt("Candler", tp)
    media, hb, jb = bg("m", "copo", a, b)
    h1, j1 = fx("m", a, leak=False)
    h = hb + h1 + '''
<div id="m-u" class="ttl" style="top:340px;font-size:90px">MAIS DE</div>
<div id="m-v" class="ttl" style="top:430px;font-size:180px;color:#FBBF24"><span id="m-n">0</span>×</div>
<div id="m-s" class="ttl" style="top:630px;font-size:80px">O PREÇO DE 1891</div>
<div id="m-q1" class="ttl" style="top:380px;font-size:66px">PEMBERTON CRIOU A FÓRMULA</div>
<div id="m-q2" class="ttl" style="top:470px;font-size:130px;color:#FBBF24">CANDLER, O NEGÓCIO</div>'''
    j = (j1 + jb + fade("#m-u", a + .05, 1, .3) + hide("m-v", "m-s", "m-q1", "m-q2") + fade("#m-v", a + .3, 1, .2) +
         count("m-n", a + .35, 0, 10000, 1.0) + blur_in("#m-s", a + .7) +
         out("#m-u", tp - .35) + out("#m-v", tp - .35) + out("#m-s", tp - .35) +
         blur_in("#m-q1", tp - .1) + pop("#m-q2", tc - .1))
    return h, j, media

# 13 — pergunta final
def s13(c):
    a, b = c.a, c.b; tv = c.wt("venderia", a); to = c.wt("apostaria", tv)
    media, hb, jb = bg("o", "rua", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + '''
<div id="o-q1" class="ttl" style="top:360px;font-size:100px">VOCÊ VENDERIA</div>
<div id="o-q2" class="ttl" style="top:470px;font-size:150px;color:#FBBF24">SUA IDEIA?</div>
<div id="o-q3" class="ttl" style="top:650px;font-size:76px">OU APOSTARIA ATÉ O FIM?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + jb + hide("o-q1", "o-q2", "o-q3") + blur_in("#o-q1", tv - .25) + pop("#o-q2", c.wt("ideia", tv) - .2) +
         blur_in("#o-q3", to - .25) + f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
