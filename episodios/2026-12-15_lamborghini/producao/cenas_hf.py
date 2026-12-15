# EP23 — Lamborghini x Ferrari: o insulto que virou carro (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo (marcas só em texto).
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



LBL = "A FRASE DE ENZO:"
VAL = '<div data-layout-ignore style="font-family:Bebas;font-size:88px;line-height:1.04;color:#7F1D1D;letter-spacing:.03em;white-space:nowrap;text-align:center;width:632px">NUNCA VAI SABER<br>DIRIGIR UMA FERRARI</div>'

CHAPTERS = [(1, 2, "PRÓLOGO", "LAMBORGHINI"), (3, 4, "01  O TRATORISTA", "1948"),
            (5, 6, "02  O DEFEITO", "FERRARI"), (7, 9, "03  A FRASE", "ENZO"),
            (10, 11, "04  A RESPOSTA", "1963"), (12, 13, "05  O VINHO", "ANOS 70")]

CHUNKS = {
 1: [("A *Lamborghini* nasceu", 3), ("de um *insulto*", 3), ("da *Ferrari*.", 2), ("É o que", 3), ("o dono contava.", 3)],
 2: [("E a *frase*", 3), ("que começou tudo", 3), ("cabe *numa linha*.", 3)],
 3: [("Itália,", 1), ("*1948*.", 6), ("*Ferruccio Lamborghini*", 2), ("vende *tratores*", 2), ("feitos com", 2), ("*sobras de guerra*.", 3)],
 4: [("Fica rico", 2), ("e compra uma *Ferrari*.", 4), ("Depois, outra.", 2), ("E *outra*.", 2)],
 5: [("Todas, segundo ele,", 3), ("com o mesmo defeito:", 4), ("a *embreagem*.", 2)],
 6: [("Cansado, vai reclamar", 3), ("com o próprio", 3), ("*Enzo Ferrari*.", 2)],
 7: [("E aqui", 2), ("a história *vira*.", 3)],
 8: [("Enzo teria dito:", 3), ("você pode até", 3), ("dirigir um *trator*,", 3), ("mas *nunca* vai saber", 4), ("dirigir uma *Ferrari*.", 3)],
 9: [("*Ninguém gravou* a conversa.", 4), ("Mas o que veio depois", 5), ("está *documentado*.", 2)],
 10: [("Em *1963*,", 4), ("ele funda", 2), ("a *própria marca*.", 3), ("No salão de Turim,", 4), ("o capô fica *fechado*:", 4), ("o motor *não cabia*.", 4)],
 11: [("Três anos depois,", 3), ("lança o *Miura*,", 3), ("chamado de primeiro", 3), ("*supercarro* do mundo.", 3)],
 12: [("Na crise dos *anos 70*,", 5), ("Ferruccio *vende* a empresa.", 4), ("E vai fazer *vinho*.", 4)],
 13: [("Tem *desaforo*", 2), ("que vira *motor*.", 3), ("Qual crítica faria você", 4), ("abrir um *negócio*?", 3)],
}

# 1 — GANCHO / CAPA: as duas marcas + a frase tarjada, desde o quadro 0
def s1(c):
    a, b = c.a, c.b; ti = c.wt("insulto", a); td = c.wt("dono", ti)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:240px;width:1080px;height:860px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.66) 0%,rgba(5,6,10,.38) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:300px;opacity:.9">ITÁLIA · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:350px;font-size:160px">LAMBORGHINI</div>
<div id="a-t2" class="ttl" style="top:515px;font-size:76px">NASCEU DE UM INSULTO DA</div>
<div id="a-t3" class="ttl" style="top:595px;font-size:200px;color:#FBBF24">FERRARI</div>
<div style="position:absolute;left:250px;top:815px;width:580px;rotate:-3deg"><div id="a-card" class="paper" style="padding:18px 28px">
<div class="ptag" style="text-align:center">A FRASE DE ENZO:</div>
<div style="position:relative;height:90px;margin-top:8px"><div id="a-red" class="redact" data-layout-ignore style="left:0;top:0;width:524px;height:90px"></div></div></div></div>
<div id="a-n" class="note" style="top:1040px">segundo o próprio fundador</div>"""
    j = (j1 + jb + hide("a-n") + f'tl.to("#a-t2",{{scale:1.06,duration:.18,ease:"power2.out"}},{ti-.05:.3f});' +
         f'tl.to("#a-t2",{{scale:1,duration:.3,ease:"power2.inOut"}},{ti+.15:.3f});' +
         f'tl.fromTo("#a-card",{{rotate:0}},{{rotate:2,duration:.25,ease:"power2.out"}},{ti+.3:.3f});' + fade("#a-n", td - .3, .95))
    return h, j, media

# 2 — LOOP ABERTO
def s2(c):
    a, b = c.a, c.b; tn = c.wt("cabe", a)
    media, hb, jb = bg("b", "frase", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + """
<div id="b-t" class="ttl" style="top:340px;font-size:100px">A FRASE QUE COMEÇOU TUDO</div>
<div id="b-t2" class="ttl" style="top:455px;font-size:126px;color:#FBBF24">CABE NUMA LINHA</div>""".replace("font-size:100px", "font-size:84px") + card("b", 130).replace("{top}", "680")
    j = (j1 + jb + blur_in("#b-t", a + .1) + hide("b-t2") + pop("#b-t2", tn - .15, 1.25) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{a+.6:.3f});')
    return h, j, media

# 3 — 1948: Ferruccio e os tratores
def s3(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); tf = c.wt("Ferruccio", tm); tt = c.wt("tratores", tf); ts = c.wt("sobras", tt)
    media, hb, jb = bg("c", "tratores", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + """
<div id="c-y" class="ttl" style="top:310px;font-size:200px;color:#FBBF24"><span id="c-yn">1930</span></div>
<div id="c-n" class="ttl" style="top:525px;font-size:90px">FERRUCCIO LAMBORGHINI</div>
<div id="c-s" class="ttl" style="top:640px;font-size:84px">VENDE TRATORES</div>
<div id="c-nt" class="note" style="top:745px"><span style="background:rgba(5,6,10,.6);padding:4px 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px">com motores e peças de veículos militares</span></div>"""
    h = letters(h, "FERRUCCIO LAMBORGHINI")
    j = (j1 + jb + count("c-yn", tm - .1, 1930, 1948, 1.3).replace("toLocaleString('pt-BR')", "toString()") +
         f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.03,ease:"expo.out"}},{tf-.2:.3f});' +
         hide("c-s", "c-nt") + blur_in("#c-s", tt - .3) + fade("#c-nt", ts - .2, .95))
    return h, j, media

# 4 — fica rico, compra Ferraris
def s4(c):
    a, b = c.a, c.b; tf = c.wt("Ferrari", a); to = c.wt("outra", tf); to2 = c.wt("outra", to + .3)
    media, hb, jb = bg("d", "garagem", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + """
<div id="d-t" class="ttl" style="top:330px;font-size:110px">FICA RICO</div>
<div id="d-f1" class="ttl" style="top:450px;font-size:130px;color:#FBBF24">1 FERRARI</div>
<div id="d-f2" class="ttl" style="top:450px;font-size:130px;color:#FBBF24">2 FERRARIS</div>
<div id="d-f3" class="ttl" style="top:450px;font-size:130px;color:#FBBF24">3 FERRARIS</div>
<div id="d-n" class="note" style="top:610px">“tive três ou quatro”, contou em entrevista</div>"""
    j = (j1 + jb + slide("#d-w", a) + blur_in("#d-t", a + .1) + hide("d-f1", "d-f2", "d-f3", "d-n") + pop("#d-f1", tf - .2) +
         f'tl.set("#d-f1",{{opacity:0}},{to-.1:.3f});' + pop("#d-f2", to - .1) + f'tl.set("#d-f2",{{opacity:0}},{to2-.1:.3f});' + pop("#d-f3", to2 - .1) + fade("#d-n", to - .1, .95))
    return h, j, media

# 5 — a embreagem
def s5(c):
    a, b = c.a, c.b; tm = c.wt("mesmo", a); te = c.wt("embreagem", tm)
    media, hb, jb = bg("e", "embreagem", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + """
<div id="e-t" class="ttl" style="top:340px;font-size:104px">O MESMO DEFEITO:</div>
<div id="e-t2" class="ttl" style="top:455px;font-size:180px;color:#FBBF24">EMBREAGEM</div>
<div id="e-n" class="note" style="top:655px">segundo Ferruccio</div>"""
    j = (j1 + jb + whip("#e-w", a) + hide("e-t", "e-t2") + blur_in("#e-t", tm - .25) + stamp_in("#e-t2", te - .1) + fade("#e-n", a + .3, .95))
    return h, j, media

# 6 — vai reclamar com Enzo Ferrari
def s6(c):
    a, b = c.a, c.b; tr = c.wt("reclamar", a); te = c.wt("Enzo", tr)
    media, hb, jb = bg("f", "portao", a, b)
    h1, j1 = fx("f", a, flash=False)
    h = hb + h1 + """
<div id="f-t" class="ttl" style="top:330px;font-size:100px">VAI RECLAMAR COM</div>
<div id="f-n" class="ttl" style="top:440px;font-size:158px;color:#FBBF24">ENZO FERRARI</div>"""
    h = letters(h, "ENZO FERRARI")
    j = (j1 + jb + blur_in("#f-t", tr - .25) + f'tl.fromTo("#f-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.04,ease:"expo.out"}},{te-.25:.3f});')
    return h, j, media

# 7 — RE-GANCHO
def s7(c):
    a, b = c.a, c.b
    media, hb, jb = bg("i", "mesa", a, b, 1.1)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + """
<div id="i-t" class="ttl" style="top:340px;font-size:110px">E AQUI</div>
<div id="i-t2" class="ttl" style="top:450px;font-size:130px;color:#FF6B35">A HISTÓRIA VIRA</div>""" + card("i", 130).replace("{top}", "660")
    j = (j1 + jb + pop("#i-t", a + .02, 1.2) + hide("i-t2") + blur_in("#i-t2", c.wt("história", a) - .2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.35:.3f});')
    return h, j, media

# 8 — CLÍMAX: a frase de Enzo, segundo Ferruccio; a tarja sai
def s8(c):
    a, b = c.a, c.b; tp = c.wt("pode", a); tt = c.wt("trator", tp); tn = c.wt("nunca", tt)
    media, hb, jb = bg("j", "confronto", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + """
<div id="j-p" class="ttl" style="top:330px;font-size:84px">PODE ATÉ DIRIGIR UM</div>
<div id="j-t" class="ttl" style="top:415px;font-size:170px">TRATOR</div>""" + card("j", 190, VAL).replace("{top}", "620") + """
<div id="j-n" class="note" style="top:935px;line-height:1.5"><span style="background:rgba(5,6,10,.6);padding:4px 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px">relato de Ferruccio Lamborghini à revista<br>Thoroughbred &amp; Classic Cars, 1991</span></div>"""
    j = (j1 + jb + hide("j-p", "j-t", "j-n") + blur_in("#j-p", tp - .1) + stamp_in("#j-t", tt - .1) +
         f'tl.fromTo("#j-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},{a+.3:.3f});' +
         f'tl.to("#j-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tn-.15:.3f});' +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tn+.35:.3f});' +
         f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tn+.55:.3f});' + fade("#j-n", a + .7, .95))
    return h, j, media

# 9 — honestidade: ninguém gravou
def s9(c):
    a, b = c.a, c.b; tm = c.wt("Mas", a); td = c.wt("documentado", tm)
    media, hb, jb = bg("k", "gravador", a, b)
    h1, j1 = fx("k", a, leak=False)
    h = hb + h1 + """
<div id="k-t" class="ttl" style="top:340px;font-size:130px">NINGUÉM GRAVOU</div>
<div id="k-n" class="note" style="top:490px">a versão é de Ferruccio; os detalhes são contestados</div>
<div id="k-t2" class="ttl" style="top:340px;font-size:100px">O QUE VEIO DEPOIS</div>
<div id="k-t3" class="ttl" style="top:450px;font-size:140px;color:#FBBF24">É DOCUMENTADO</div>"""
    j = (j1 + jb + blur_in("#k-t", a + .05) + fade("#k-n", a + .25, .95) + hide("k-t2", "k-t3") + out("#k-t", tm - .25) + out("#k-n", tm - .25) +
         blur_in("#k-t2", tm) + stamp_in("#k-t3", td - .1))
    return h, j, media

# 10 — 1963: a marca própria; Turim, capô fechado
def s10(c):
    a, b = c.a, c.b; tf = c.wt("funda", a); tn = c.wt("salão", tf); tc = c.wt("capô", tn); tm = c.wt("motor", tc)
    media, hb, jb = bg("l", "salao", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + """
<div id="l-y" class="ttl" style="top:320px;font-size:200px;color:#FBBF24">1963</div>
<div id="l-s" class="ttl" style="top:530px;font-size:96px">A PRÓPRIA MARCA</div>
<div id="l-t" class="ttl" style="top:330px;font-size:120px">CAPÔ FECHADO</div>
<div id="l-m" class="ttl" style="top:460px;font-size:110px;color:#FBBF24">O MOTOR NÃO CABIA</div>
<div id="l-n" class="note" style="top:590px">protótipo 350 GTV, Salão de Turim</div>"""
    j = (j1 + jb + stamp_in("#l-y", a + .2) + hide("l-s", "l-t", "l-m", "l-n") + blur_in("#l-s", tf - .1) +
         out("#l-y", tn - .3) + out("#l-s", tn - .3) + fade("#l-n", tn + .05, .95) + blur_in("#l-t", tc - .15) + pop("#l-m", tm - .15))
    return h, j, media

# 11 — Miura, 1966
def s11(c):
    a, b = c.a, c.b; tm = c.wt("Miura", a); tp = c.wt("primeiro", tm)
    media, hb, jb = bg("m", "supercarro", a, b)
    h1, j1 = fx("m", a)
    h = hb + h1 + """
<div id="m-y" class="ttl" style="top:310px;font-size:100px">1966</div>
<div id="m-t" class="ttl" style="top:410px;font-size:240px;letter-spacing:.06em;color:#FBBF24">MIURA</div>
<div id="m-s" class="ttl" style="top:650px;font-size:80px">“O PRIMEIRO SUPERCARRO”</div>
<div id="m-n" class="note" style="top:750px">V12 atrás do motorista · cerca de 280 km/h</div>"""
    j = (j1 + jb + whip("#m-w", a) + blur_in("#m-y", a + .1) + hide("m-t", "m-s", "m-n") + stamp_in("#m-t", tm - .1) + blur_in("#m-s", tp - .25) + fade("#m-n", tp + .3, .95))
    return h, j, media

# 12 — vende a empresa e vai fazer vinho
def s12(c):
    a, b = c.a, c.b; tv = c.wt("vende", a); tf = c.wt("vinho", tv); te = c.wt("fazer", tv)
    media, hb, jb = bg("n", "vinho", a, b)
    h1, j1 = fx("n", a, leak=False)
    h = hb + h1 + """
<div id="n-t" class="ttl" style="top:340px;font-size:110px">VENDE A EMPRESA</div>
<div id="n-d" class="note" style="top:465px">51% em 1972, o resto em 1974</div>
<div id="n-v" class="ttl" style="top:540px;font-size:150px;color:#FBBF24">E FAZ VINHO</div>
<div id="n-nt" class="note" style="top:710px">na Úmbria, à beira do lago Trasimeno</div>"""
    j = (j1 + jb + hide("n-t", "n-d", "n-v", "n-nt") + blur_in("#n-t", tv - .25) + fade("#n-d", tv + .25, .95) + pop("#n-v", te - .1) + fade("#n-nt", tf, .95))
    return h, j, media

# 13 — moral + pergunta
def s13(c):
    a, b = c.a, c.b; tp = c.wt("vira", a); tq = c.wt("Qual", tp)
    media, hb, jb = bg("o", "final", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + """
<div id="o-q1" class="ttl" style="top:360px;font-size:120px">TEM DESAFORO</div>
<div id="o-q2" class="ttl" style="top:480px;font-size:134px;color:#FBBF24">QUE VIRA MOTOR</div>
<div id="o-p1" class="ttl" style="top:360px;font-size:100px">QUAL CRÍTICA FARIA</div>
<div id="o-p2" class="ttl" style="top:470px;font-size:84px;color:#FBBF24">VOCÊ ABRIR UM NEGÓCIO?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>"""
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2") + blur_in("#o-q1", a + .05) + pop("#o-q2", tp - .2) +
         out("#o-q1", tq - .35) + out("#o-q2", tq - .35) + blur_in("#o-p1", tq - .1) + pop("#o-p2", c.wt("faria", tq) - .1) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
