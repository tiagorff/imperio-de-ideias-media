# Protótipo "modo filme" (híbrido): imagens de época geradas por IA + câmera virtual, cortes, foco, luz e grão.
# Narração: amostra da voz Adam Borges (16 s). Texto só nos momentos-chave; legendas na base da área segura.
import math

CHAPTERS = []

CHUNKS = {
 1: [("Antes do *SBT*,", 3), ("Silvio Santos", 2), ("vendia na *rua*!", 3)],
 2: [("E o programa", 3), ("que o fez famoso...", 4), ("nasceu como *propaganda*.", 3), ("De quê?", 2)],
 3: [("Já, já você descobre.", 4)],
 4: [("Um fiscal que caçava camelôs", 5), ("leva o rapaz", 3), ("até uma *rádio*.", 3)],
 5: [("Ele *vence*!", 2), ("E larga tudo:", 3), ("na rua,", 2), ("ganhava *mais*.", 2)],
}

IMG_W, IMG_H = 3740, 2112  # imagens pré-escaladas (altura 2112)

CSS = """
.shot{position:absolute;inset:0;overflow:hidden}
.shot img{position:absolute;left:0;top:0;width:3740px;height:2112px;max-width:none}
.grade{position:absolute;inset:0;pointer-events:none}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,10,.78) 0%,rgba(5,6,10,0) 26%,rgba(5,6,10,0) 50%,rgba(5,6,10,.85) 78%,rgba(5,6,10,.95) 100%)}
.leak{position:absolute;inset:-20%;background:radial-gradient(ellipse at 85% 30%,rgba(255,140,60,.55),rgba(255,107,53,0) 55%);mix-blend-mode:screen;opacity:0}
.flash{position:absolute;inset:0;background:#FFF6E6;opacity:0}
.ttl{position:absolute;left:120px;width:768px;text-align:center;font-family:Bebas;letter-spacing:.04em;line-height:.95;color:#F9FAFB;text-shadow:0 6px 30px rgba(0,0,0,.85)}
.tag{position:absolute;left:120px;font-family:MontSB;font-size:30px;letter-spacing:6px;color:#F9FAFB;text-shadow:0 2px 12px rgba(0,0,0,.9)}
.stamp{position:absolute;border:8px solid #F9FAFB;border-radius:10px;color:#F9FAFB;font-family:Bebas;font-size:120px;letter-spacing:6px;padding:0 26px;line-height:1.05;white-space:nowrap;background:rgba(5,6,10,.35)}
.redact{position:absolute;background:#0B0D12;border-radius:4px;transform-origin:right center}
"""

def cam(f, fy, s):
    """posição da imagem para centralizar o ponto (f, fy) da imagem com zoom s"""
    return dict(x=round(540 - f * IMG_W * s), y=round(960 - fy * IMG_H * s), scale=s)

def move(sel, a, b, t0, t1, ease="sine.inOut"):
    A, B = cam(*a), cam(*b)
    return (f'tl.set("{sel}",{{transformOrigin:"0 0",x:{A["x"]},y:{A["y"]},scale:{A["scale"]}}},{t0:.3f});'
            f'tl.to("{sel}",{{x:{B["x"]},y:{B["y"]},scale:{B["scale"]},duration:{t1 - t0:.3f},ease:"{ease}"}},{t0:.3f});')

def cut_in(sel, t):  # corte seco: plano aparece
    return f'tl.set("{sel}",{{opacity:1}},{t:.3f});'

def shot(id_, img, visible=True):
    return f'<div class="shot" id="{id_}" style="opacity:{1 if visible else 0}"><img id="{id_}-i" src="assets/img/{img}.jpg"></div>'

def fx(pre, a, leak=True):
    """grade de cor + sombra + flash de entrada + vazamento de luz + gate weave"""
    h = f'<div class="shade"></div><div id="{pre}-lk" class="leak"></div><div id="{pre}-fl" class="flash"></div>'
    j = f'tl.fromTo("#{pre}-fl",{{opacity:.55}},{{opacity:0,duration:.18,ease:"power2.out"}},{a:.3f});'
    if leak:
        j += f'tl.fromTo("#{pre}-lk",{{opacity:.9,x:-60}},{{opacity:0,x:60,duration:.9,ease:"power2.out"}},{a:.3f});'
    return h, j

def weave(sel, a, b, amp=2.2):
    out, t, k = [], a, 0
    while t < b - .1:
        dx = round(amp * math.sin(k * 2.7), 2); dy = round(amp * .7 * math.cos(k * 1.9), 2)
        out.append(f'tl.to("{sel}",{{x:{dx},y:{dy},duration:.09,ease:"none"}},{t:.3f});'); t += .09; k += 1
    return "".join(out)

def words_in(sel, t, st=.07):
    return f'tl.fromTo("{sel} .wd",{{opacity:0,y:30,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.4,stagger:{st},ease:"expo.out"}},{t:.3f});'

def wd(s):
    return " ".join(f'<span class="wd" style="display:inline-block">{w}</span>' for w in s.split())

# 1 — rua do Rio, 1946: a câmera atravessa a multidão até a bandeja do camelô
def s1(c):
    a, b = c.a, c.b; tsbt = c.wt("SBT", a); trua = c.wt("rua", tsbt)
    h1, j1 = fx("a", a, leak=False)
    h = f'''<div id="a-w" style="position:absolute;inset:-10px">{shot("a1", "rua")}{shot("a2", "rua", False)}</div>{h1}
<div id="a-t1" class="ttl" style="top:350px;font-size:96px">ANTES DO</div>
<div id="a-t2" class="ttl" style="top:430px;font-size:270px;letter-spacing:.1em">SBT</div>
<div id="a-t3" class="ttl" style="top:900px;font-size:92px;white-space:nowrap">SILVIO SANTOS</div>
<div id="a-t4" class="ttl" style="top:990px;font-size:110px;color:#FBBF24;white-space:nowrap">VENDIA NA RUA</div>
<div class="tag" style="top:300px;width:768px;text-align:center;font-size:22px;letter-spacing:4px;white-space:nowrap;opacity:.85" id="a-tg">RIO DE JANEIRO · ANOS 40 · DRAMATIZAÇÃO</div>'''
    j = (move("#a1-i", (.60, .45, 1.02), (.34, .55, 1.10), a, trua - .1, "sine.inOut") +
         cut_in("#a2", trua - .1) + move("#a2-i", (.17, .72, 1.75), (.16, .74, 1.85), trua - .1, b, "none") +
         f'tl.fromTo("#a-t2",{{scale:1.08}},{{scale:1,duration:.6,ease:"expo.out"}},{tsbt-.1:.3f});' +
         f'tl.to("#a-t1,#a-t2",{{opacity:.0,y:-40,duration:.25,ease:"power3.in"}},{trua-.15:.3f});' +
         f'tl.fromTo("#a-t4",{{scale:1.15}},{{scale:1,duration:.35,ease:"expo.out"}},{trua-.1:.3f});' +
         weave("#a-w", a, b))
    return h, j

# 2 — estúdio de TV vazio: a câmera avança até o palco; o anunciante está tarjado
def s2(c):
    a, b = c.a, c.b; tp = c.wt("propaganda", a); tq = c.wt("quê", tp)
    h1, j1 = fx("b", a)
    h = f'''<div id="b-w" style="position:absolute;inset:-10px">{shot("b1", "estudio")}</div>{h1}
<div id="b-t" class="ttl" style="top:330px;font-size:86px;white-space:nowrap">NASCEU COMO PROPAGANDA</div>
<div style="position:absolute;left:190px;top:820px;width:700px;rotate:-2deg"><div id="b-card" style="background:linear-gradient(180deg,#F3EBDD,#E6DCC8);border-radius:6px;padding:22px 34px;box-shadow:0 30px 60px rgba(0,0,0,.6)">
<div style="font-family:MontXB;font-size:30px;color:#1B1F27;letter-spacing:2px">PROPAGANDA DE:</div>
<div style="position:relative;height:96px;margin-top:10px"><div class="redact" style="left:0;top:0;width:620px;height:96px"></div></div></div></div>'''
    j = (j1 + move("#b1-i", (.30, .50, 1.0), (.55, .45, 1.22), a, b, "power1.inOut") +
         f'tl.fromTo("#b1-i",{{filter:"brightness(.75)"}},{{filter:"brightness(1.05)",duration:.12,yoyo:true,repeat:5,ease:"none"}},{tp-.5:.3f});' +
         words_in("#b-t", tp - .25).replace('"#b-t .wd"', '"#b-t"') +
         f'tl.fromTo("#b-card",{{y:260,opacity:0,rotate:6}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tq-.45:.3f});' +
         weave("#b-w", a, b))
    return h, j

# 3 — "já, já você descobre": corte para close da cortina, luz pulsando
def s3(c):
    a, b = c.a, c.b
    h1, j1 = fx("c", a, leak=False)
    h = f'''<div id="c-w" style="position:absolute;inset:-10px">{shot("c1", "estudio")}</div>{h1}'''
    j = (j1 + move("#c1-i", (.635, .40, 2.3), (.635, .43, 2.45), a, b, "none") +
         f'tl.fromTo("#c1-i",{{filter:"brightness(.6) saturate(1.2)"}},{{filter:"brightness(1) saturate(1.2)",duration:.5,ease:"sine.inOut"}},{a:.3f});' +
         weave("#c-w", a, b, 3))
    return h, j

# 4 — o estúdio de rádio: whip pan, foco que se ajusta no microfone, depois a janela vermelha
def s4(c):
    a, b = c.a, c.b; tr = c.wt("rádio", a)
    h1, j1 = fx("d", a)
    h = f'''<div id="d-w" style="position:absolute;inset:-10px">{shot("d1", "radio")}{shot("d2", "radio", False)}</div>{h1}
<div id="d-t" class="ttl" style="top:330px;font-size:120px;white-space:nowrap">RÁDIO GUANABARA</div>
<div id="d-tg" class="tag" style="top:460px;width:768px;text-align:center">RIO DE JANEIRO · 1948</div>'''
    j = (j1 + f'tl.fromTo("#d1",{{x:700,filter:"blur(28px)"}},{{x:0,filter:"blur(0px)",duration:.35,ease:"expo.out"}},{a:.3f});' +
         move("#d1-i", (.27, .52, 1.25), (.27, .50, 1.32), a, tr - .3, "sine.out") +
         f'tl.fromTo("#d1-i",{{filter:"blur(10px)"}},{{filter:"blur(0px)",duration:.8,ease:"power2.inOut"}},{a+.35:.3f});' +
         cut_in("#d2", tr - .3) + move("#d2-i", (.56, .50, 1.12), (.55, .49, 1.18), tr - .3, b, "none") +
         words_in("#d-t", tr - .35).replace('"#d-t .wd"', '"#d-t"') +
         f'tl.fromTo("#d-tg",{{opacity:0}},{{opacity:1,duration:.4}},{tr:.3f});' +
         weave("#d-w", a, b))
    return h, j

# 5 — bandeja vista de cima: carimbo VENCEU, depois NA RUA, GANHAVA MAIS
def s5(c):
    a, b = c.a, c.b; tv = c.wt("vence", a); tm = c.wt("ganhava", tv)
    h1, j1 = fx("e", a)
    h = f'''<div id="e-w" style="position:absolute;inset:-10px">{shot("e1", "bandeja")}</div>{h1}
<div style="position:absolute;left:270px;top:360px;rotate:-5deg"><div id="e-st" class="stamp">VENCEU</div></div>
<div id="e-t" class="ttl" style="top:860px;font-size:120px;white-space:nowrap">NA RUA,</div>
<div id="e-t2" class="ttl" style="top:970px;font-size:120px;white-space:nowrap;color:#FBBF24">GANHAVA MAIS</div>'''
    j = (j1 + f'tl.fromTo("#e1",{{rotate:-4}},{{rotate:0,duration:{b-a:.3f},ease:"sine.out"}},{a:.3f});' +
         move("#e1-i", (.50, .50, 1.55), (.50, .52, 1.08), a, b, "power2.out") +
         f'tl.fromTo("#e-st",{{scale:1.7,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},{tv-.05:.3f});' +
         f'tl.to("#e-st",{{opacity:0,duration:.2,ease:"power3.in"}},{tm-.9:.3f});' +
         words_in("#e-t", c.wt("rua", tv) - .2).replace('"#e-t .wd"', '"#e-t"') +
         f'tl.fromTo("#e-t2",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"expo.out"}},{tm-.1:.3f});' +
         weave("#e-w", a, b))
    return h, j

SCENES = [s1, s2, s3, s4, s5]
