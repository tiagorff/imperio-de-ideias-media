# EP18 — Airbnb: salvo por cereal (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "2008"), (3, 4, "01  O APERTO", "2007"),
            (5, 7, "02  O CEREAL", "2008"), (8, 10, "03  A FRASE", "Y COMBINATOR"),
            (11, 13, "04  DEPOIS", "2020")]

CHUNKS = {
 1: [("O *Airbnb*", 2), ("quase morreu", 2), ("em 2008.", 5), ("E foi salvo", 3), ("por *cereal*.", 2)],
 2: [("E o motivo", 3), ("coube numa *frase*", 3), ("de um investidor.", 3)],
 3: [("São Francisco,", 2), ("*2007*.", 4), ("Dois designers", 2), ("sem *dinheiro*", 2), ("pro aluguel.", 2)],
 4: [("A ideia:", 2), ("*3 colchões* de ar", 4), ("na sala,", 2), ("US$ 80", 2), ("a noite.", 2)],
 5: [("Só que os investidores", 4), ("*recusam*.", 1), ("E os cartões de crédito", 5), ("*estouram*.", 1)],
 6: [("Na eleição americana", 3), ("de 2008,", 5), ("eles criam um cereal:", 4), ("*Obama O's*.", 2)],
 7: [("A caixa custa", 3), ("*US$ 40*.", 2), ("Segundo Brian Chesky,", 3), ("rendeu uns", 2), ("*US$ 30 mil*.", 2)],
 8: [("Mas agora vem a parte", 5), ("que *ninguém esperava*.", 3)],
 9: [("*Paul Graham*,", 2), ("da Y Combinator,", 3), ("vê a caixa.", 3), ("E, segundo Chesky, diz:", 4)],
 10: [("“Se convencem alguém", 3), ("a pagar *US$ 40*", 4), ("num cereal de US$ 4,", 4), ("talvez convençam", 2), ("*estranhos*", 1), ("a dividir a casa.”", 4)],
 11: [("A aceleradora investe", 3), ("*US$ 20 mil*.", 3)],
 12: [("Há exatos *6 anos*,", 4), ("o Airbnb estreou", 3), ("na bolsa", 2), ("valendo uns", 2), ("*US$ 86 bilhões*.", 6)],
 13: [("Ninguém comprou a ideia.", 4), ("Compraram", 1), ("a *teimosia*.", 2), ("Você teria *insistido*?", 3)],
}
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


LBL = "A FRASE DO INVESTIDOR:"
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

# 1 — GANCHO / CAPA: AIRBNB grande + "quase morreu em 2008" + "salvo por cereal" desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tc = c.wt("cereal", a)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + '''
<div style="position:absolute;left:0;top:270px;width:1080px;height:760px;background:radial-gradient(ellipse at 50% 50%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.35) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:312px;opacity:.9">SÃO FRANCISCO, 2008 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:350px;font-size:260px;letter-spacing:.06em">AIRBNB</div>
<div id="a-t2" class="ttl" style="top:620px;font-size:84px">QUASE MORREU EM 2008</div>
<div id="a-t3" class="ttl" style="top:712px;font-size:112px;color:#FBBF24">SALVO POR CEREAL</div>'''
    j = (j1 + jb + f'tl.to("#a-t3",{{scale:1.06,duration:.18,ease:"power2.out"}},{tc-.05:.3f});' +
         f'tl.to("#a-t3",{{scale:1,duration:.3,ease:"power2.inOut"}},{tc+.15:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: a frase do investidor, tarjada
def s2(c):
    a, b = c.a, c.b; tf = c.wt("frase", a)
    media, hb, jb = bg("b", "frase", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + '''
<div id="b-t" class="ttl" style="top:340px;font-size:100px">O MOTIVO COUBE</div>
<div id="b-t2" class="ttl" style="top:440px;font-size:150px;color:#FBBF24">NUMA FRASE</div>''' + card("b", 120).replace("{top}", "660")
    j = (j1 + jb + blur_in("#b-t", a + .05) + pop("#b-t2", tf - .15) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tf+.3:.3f});')
    return h, j, media

# 3 — São Francisco, 2007: dois designers sem dinheiro pro aluguel
def s3(c):
    a, b = c.a, c.b; tm = c.wt("dois", a); td = c.wt("designers", tm)
    media, hb, jb = bg("c", "saofrancisco", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + '''
<div id="c-tg" class="tag" style="top:330px">SÃO FRANCISCO · OUTUBRO</div>
<div id="c-y" class="ttl" style="top:380px;font-size:210px;color:#FBBF24"><span id="c-yn">2000</span></div>
<div id="c-t" class="ttl" style="top:610px;font-size:100px">DOIS DESIGNERS</div>
<div id="c-n" class="note" style="top:720px">Brian Chesky e Joe Gebbia,<br>sem dinheiro para o aluguel</div>'''
    j = (j1 + jb + fade("#c-tg", a + .1) + fade("#c-y", tm - .2, 1, .2) +
         count("c-yn", tm - .15, 2000, 2007, .9).replace("toLocaleString('pt-BR')", "toString()") +
         blur_in("#c-t", td - .15) + fade("#c-n", td + .4, .95))
    return h, j, media

# 4 — a ideia: 3 colchões de ar, US$ 80 a noite
def s4(c):
    a, b = c.a, c.b; tt = c.wt("três", a); to = c.wt("oitenta", tt)
    media, hb, jb = bg("d", "colchoes", a, b)
    h1, j1 = fx("d", a, flash=False)
    h = hb + h1 + '''
<div id="d-t" class="ttl" style="top:340px;font-size:120px">3 COLCHÕES DE AR</div>
<div id="d-v" class="ttl" style="top:480px;font-size:200px;color:#FBBF24">US$ <span id="d-n">0</span></div>
<div id="d-u" class="ttl" style="top:690px;font-size:90px">A NOITE</div>
<div id="d-s" class="note" style="top:800px">para hóspedes de uma conferência de design</div>'''
    h = letters(h, "3 COLCHÕES DE AR")
    j = (j1 + jb + f'tl.fromTo("#d-t .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{tt-.2:.3f});' +
         f'tl.set(["#d-v","#d-u","#d-s"],{{opacity:0}},0);' + fade("#d-v", to - .25, 1, .2) +
         count("d-n", to - .2, 0, 80, .8) + fade("#d-u", to + .4, 1, .3) + fade("#d-s", tt + .6, .95))
    return h, j, media

# 5 — investidores recusam; cartões de crédito estouram
def s5(c):
    a, b = c.a, c.b; tr = c.wt("recusam", a); tc = c.wt("cartões", tr)
    media, hb, jb = bg("e", "recusa", a, b)
    h1, j1 = fx("e", a)
    h = hb + h1 + '''
<div id="e-t" class="ttl" style="top:340px;font-size:100px">OS INVESTIDORES</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:250px;top:470px;rotate:-6deg"><div id="e-st" data-layout-allow-occlusion class="stamp" style="font-size:110px">RECUSAM</div></div>
<div id="e-t2" class="ttl" style="top:690px;font-size:84px">E OS CARTÕES DE CRÉDITO</div>
<div id="e-t3" class="ttl" style="top:780px;font-size:120px;color:#FBBF24">ESTOURAM</div>'''
    j = (j1 + jb + blur_in("#e-t", a + .05) + f'tl.set("#e-st",{{opacity:0}},0);' + stamp_in("#e-st", tr - .05) +
         f'tl.set(["#e-t2","#e-t3"],{{opacity:0}},0);' + blur_in("#e-t2", tc - .2) + pop("#e-t3", c.wt("estouram", tc) - .1))
    return h, j, media

# 6 — eleição de 2008: Obama O's (e Cap'n McCain's)
def s6(c):
    a, b = c.a, c.b; te = c.wt("eleição", a); to = c.wt("Obama", te)
    media, hb, jb = bg("f", "montagem", a, b)
    h1, j1 = fx("f", a, flash=False)
    h = hb + h1 + '''
<div id="f-tg" class="tag" style="top:330px">ELEIÇÃO AMERICANA · 2008</div>
<div id="f-t" class="ttl" style="top:380px;font-size:96px">ELES CRIAM UM CEREAL</div>
<div id="f-n1" class="ttl" style="top:500px;font-size:190px;color:#FBBF24">OBAMA O'S</div>
<div id="f-s" class="note" style="top:720px">e o Cap'n McCain's, para o outro candidato</div>'''
    h = letters(h, "OBAMA O'S")
    j = (j1 + jb + slide("#f-w", a) + fade("#f-tg", a + .05) + blur_in("#f-t", c.wt("criam", te) - .3) +
         f'tl.fromTo("#f-n1 .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.045,ease:"expo.out"}},{to-.2:.3f});' +
         f'tl.set("#f-s",{{opacity:0}},0);' + fade("#f-s", a + .9, .95))
    return h, j, media

# 7 — US$ 40 a caixa; rendeu uns US$ 30 mil
def s7(c):
    a, b = c.a, c.b; tq = c.wt("quarenta", a); tt = c.wt("trinta", tq)
    media, hb, jb = bg("g", "caixas", a, b)
    h1, j1 = fx("g", a)
    h = hb + h1 + '''
<div id="g-t" class="ttl" style="top:340px;font-size:84px">CAIXA DE COLECIONADOR</div>
<div id="g-v" class="ttl" style="top:450px;font-size:190px">US$ <span id="g-n">0</span></div>
<div id="g-u" class="ttl" style="top:660px;font-size:80px">RENDEU CERCA DE</div>
<div id="g-r" class="ttl" style="top:740px;font-size:150px;color:#FBBF24">US$ 30 MIL</div>
<div id="g-s" class="note" style="top:910px">segundo Brian Chesky, cofundador</div>'''
    j = (j1 + jb + blur_in("#g-t", a + .05) + f'tl.set(["#g-v","#g-u","#g-r","#g-s"],{{opacity:0}},0);' +
         fade("#g-v", tq - .25, 1, .2) + count("g-n", tq - .2, 0, 40, .7) +
         fade("#g-s", c.wt("Segundo", tq) - .1, .95) + fade("#g-u", tt - .6, 1, .3) + pop("#g-r", tt - .1))
    return h, j, media

# 8 — RE-GANCHO: o corredor; a frase tarjada volta
def s8(c):
    a, b = c.a, c.b
    media, hb, jb = bg("i", "virada", a, b, 1.1)
    h1, j1 = fx("i", a, leak=False)
    h = hb + h1 + '''
<div id="i-t" class="ttl" style="top:340px;font-size:96px">AGORA VEM A PARTE</div>
<div id="i-t2" class="ttl" style="top:430px;font-size:110px;color:#FBBF24">QUE NINGUÉM ESPERAVA</div>''' + card("i", 120).replace("{top}", "640")
    j = (j1 + jb + pop("#i-t", a + .02, 1.2) + blur_in("#i-t2", c.wt("ninguém", a) - .2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.4:.3f});')
    return h, j, media

# 9 — Paul Graham, da Y Combinator, vê a caixa
def s9(c):
    a, b = c.a, c.b; ty = c.wt("Combinator", a); td = c.wt("diz", ty)
    media, hb, jb = bg("j", "graham", a, b)
    h1, j1 = fx("j", a)
    h = hb + h1 + '''
<div id="j-tg" class="tag" style="top:330px">Y COMBINATOR · ACELERADORA</div>
<div id="j-t" class="ttl" style="top:380px;font-size:140px;color:#FBBF24">PAUL GRAHAM</div>
<div id="j-n" class="note" style="top:580px">cofundador da Y Combinator, vê a caixa</div>
<div id="j-t2" class="ttl" style="top:680px;font-size:90px">E, SEGUNDO CHESKY, DIZ:</div>'''
    h = letters(h, "PAUL GRAHAM")
    j = (j1 + jb + slide("#j-w", a, -140) + fade("#j-tg", a + .05) +
         f'tl.fromTo("#j-t .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.04,ease:"expo.out"}},{a+.05:.3f});' +
         fade("#j-n", ty + .2, .95) + f'tl.set("#j-t2",{{opacity:0}},0);' + blur_in("#j-t2", c.wt("segundo", ty) - .2))
    return h, j, media

# 10 — CLÍMAX: a tarja sai — a frase (laranja = virada)
def s10(c):
    a, b = c.a, c.b; tq = c.wt("quarenta", a); tt = c.wt("talvez", tq)
    media, hb, jb = bg("k", "estranhos", a, b)
    h1, j1 = fx("k", a)
    inner = ('<div data-layout-ignore style="font-family:Bebas;font-size:62px;line-height:.98;color:#C2410C;white-space:nowrap">“SE CONVENCEM ALGUÉM<br>A PAGAR US$ 40 NUM<br>CEREAL DE US$ 4...</div>')
    h = hb + h1 + card("k", 190, inner).replace("{top}", "330") + '''
<div id="k-1" class="ttl" style="top:690px;font-size:84px">...TALVEZ CONVENÇAM</div>
<div id="k-2" class="ttl" style="top:775px;font-size:64px;color:#FF6B35">ESTRANHOS A DIVIDIR A CASA”</div>
<div id="k-n" class="note" style="top:880px">Paul Graham, segundo Brian Chesky</div>'''
    j = (j1 + jb + f'tl.fromTo("#k-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"expo.out"}},{a+.02:.3f});' +
         f'tl.to("#k-red",{{scaleX:0,duration:.5,ease:"power3.inOut"}},{a+.35:.3f});' +
         f'tl.to("#k-card",{{scale:1.05,duration:.2,ease:"power2.out"}},{tq-.1:.3f});' +
         f'tl.to("#k-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tq+.1:.3f});' +
         f'tl.set(["#k-1","#k-2"],{{opacity:0}},0);' + blur_in("#k-1", tt - .15) + pop("#k-2", c.wt("estranhos", tt) - .1) +
         fade("#k-n", a + .8, .95))
    return h, j, media

# 11 — a aceleradora investe US$ 20 mil
def s11(c):
    a, b = c.a, c.b; tv = c.wt("vinte", a)
    media, hb, jb = bg("l", "investimento", a, b)
    h1, j1 = fx("l", a, flash=False)
    h = hb + h1 + '''
<div id="l-t" class="ttl" style="top:340px;font-size:96px">A ACELERADORA INVESTE</div>
<div id="l-v" class="ttl" style="top:450px;font-size:200px;color:#FBBF24">US$ <span id="l-n">0</span> MIL</div>
<div id="l-s" class="note" style="top:670px">por 6% da empresa, segundo a Crunchbase</div>'''
    j = (j1 + jb + blur_in("#l-t", a + .05) + f'tl.set(["#l-v","#l-s"],{{opacity:0}},0);' + fade("#l-v", tv - .25, 1, .2) +
         count("l-n", tv - .2, 0, 20, .7) + fade("#l-s", a + .3, .95))
    return h, j, media

# 12 — há exatos 6 anos: estreia na bolsa, US$ 86 bilhões
def s12(c):
    a, b = c.a, c.b; ta = c.wt("Airbnb", a); to = c.wt("oitenta", ta)
    media, hb, jb = bg("m", "bolsa", a, b, clip=2.2)  # o fim do clipe mostra números no laptop: corta para a imagem parada
    h1, j1 = fx("m", a)
    h = hb + h1 + '''
<div id="m-tg" class="tag" style="top:330px">10 DE DEZEMBRO DE 2020 · NASDAQ</div>
<div id="m-t" class="ttl" style="top:380px;font-size:110px">HÁ EXATOS 6 ANOS</div>
<div id="m-t2" class="ttl" style="top:490px;font-size:76px">O AIRBNB ESTREIA NA BOLSA</div>
<div id="m-v" class="ttl" style="top:600px;font-size:190px;color:#FBBF24">US$ <span id="m-n">0</span> BI</div>
<div id="m-s" class="note" style="top:810px">valor de mercado no fechamento<br>do primeiro dia, segundo a CNBC</div>'''
    j = (j1 + jb + fade("#m-tg", a + .05) + blur_in("#m-t", a + .1) + f'tl.set(["#m-t2","#m-v","#m-s"],{{opacity:0}},0);' +
         blur_in("#m-t2", ta - .2) + fade("#m-v", to - .3, 1, .2) + count("m-n", to - .25, 0, 86, 1.0) + fade("#m-s", ta + .2, .95))
    return h, j, media

# 13 — moral + pergunta
def s13(c):
    a, b = c.a, c.b; tc = c.wt("Compraram", a); tv = c.wt("Você", tc)
    media, hb, jb = bg("n", "final", a, b)
    h1, j1 = fx("n", a, leak=False)
    h = hb + h1 + '''
<div id="n-t1" class="ttl" style="top:380px;font-size:82px">NINGUÉM COMPROU A IDEIA</div>
<div id="n-t2" class="ttl" style="top:470px;font-size:90px;color:#FBBF24">COMPRARAM A TEIMOSIA</div>
<div id="n-q1" class="ttl" style="top:400px;font-size:110px">VOCÊ TERIA</div>
<div id="n-q2" class="ttl" style="top:510px;font-size:170px;color:#FBBF24">INSISTIDO?</div>
<div id="n-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + jb + blur_in("#n-t1", a + .05) + f'tl.set("#n-t2",{{opacity:0}},0);' + pop("#n-t2", tc - .1) +
         out("#n-t1", tv - .4) + out("#n-t2", tv - .4) +
         f'tl.set(["#n-q1","#n-q2"],{{opacity:0}},0);' + blur_in("#n-q1", tv - .2) + pop("#n-q2", c.wt("insistido", tv) - .2) +
         f'tl.to("#n-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
