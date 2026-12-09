# EP17 — Varig: arrematada por US$ 24 milhões (MODO FILME)
# Imagens geradas por IA (ElevenLabs krea-3, 9:16) + câmera virtual. Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "2006"), (3, 5, "01  A ESTRELA", "1927 — 1990"),
            (6, 8, "02  A QUEDA", "2005 — 2006"), (9, 11, "03  O LEILÃO", "2006 — 2007"),
            (12, 13, "04  O FIM", "2010")]

CHUNKS = {
 1: [("A *Varig*,", 2), ("orgulho do Brasil", 3), ("nos céus,", 2), ("foi arrematada por", 3), ("*US$ 24 milhões*.", 6)],
 2: [("Só que o mais *estranho*", 5), ("veio *8 meses* depois.", 4)],
 3: [("Porto Alegre,", 2), ("*1927*.", 6), ("O alemão *Otto Meyer*", 4), ("funda a Varig.", 3)],
 4: [("O primeiro avião", 3), ("é um hidroavião:", 3), ("o *Atlântico*.", 2)],
 5: [("A Varig engole *rivais*", 4), ("e domina os voos", 4), ("*internacionais* do país.", 3)],
 6: [("Mas as contas não *fecham*.", 5), ("Em *2005*,", 5), ("a dívida beira", 3), ("*R$ 8 bilhões*.", 4)],
 7: [("Vem a *recuperação judicial*.", 4), ("A frota cai", 3), ("de *58*", 4), ("para *13* aviões.", 3)],
 8: [("E aqui a história *vira*.", 5)],
 9: [("No leilão,", 2), ("um *único* interessado:", 3), ("a *VarigLog*,", 2), ("antiga filial de cargas", 4), ("da própria Varig.", 3)],
 10: [("Ela leva a parte *que voa*.", 6), ("As *dívidas* ficam", 3), ("com a velha Varig.", 4)],
 11: [("Oito meses depois,", 3), ("a *Gol* compra", 3), ("essa nova Varig.", 3), ("Por *mais de 10 vezes*", 5), ("aquele preço.", 2)],
 12: [("A velha Varig?", 3), ("*Falência* decretada", 2), ("em *2010*.", 5)],
 13: [("O nome valia *muito*.", 4), ("A dívida, *mais ainda*.", 4), ("A Varig tinha *salvação*?", 4)],
}
IMG_W, IMG_H = 1193, 2112  # imagens 9:16 pré-escaladas (altura 2112)

CSS = """
.shot{position:absolute;inset:0;overflow:hidden}
.shot img{position:absolute;left:0;top:0;width:1193px;height:2112px;max-width:none}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,10,.80) 0%,rgba(5,6,10,.15) 30%,rgba(5,6,10,.1) 48%,rgba(5,6,10,.86) 74%,rgba(5,6,10,.96) 100%)}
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

LBL = "O QUE VEIO 8 MESES DEPOIS:"

def wipe_count(id_, t, v0, v1, d, fmt):
    return (f'(function(){{var o={{v:{v0}}};tl.to(o,{{v:{v1},duration:{d},ease:"power2.out",'
            f'onUpdate:function(){{document.getElementById("{id_}").textContent={fmt};}}}},{t:.3f});}})();')

# 1 — GANCHO (capa): o jato parado na chuva; VARIG + ARREMATADA POR US$ 24 MILHÕES desde o quadro 0
def s1(c):
    a, b = c.a, c.b; td = c.wt("dólares", a)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = frame("a", shot("a1", "capa"), a, b) + h1 + '''
<div style="position:absolute;left:0;top:280px;width:1080px;height:780px;background:radial-gradient(ellipse at 50% 50%,rgba(5,6,10,.72) 0%,rgba(5,6,10,.45) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:318px;opacity:.85">RIO DE JANEIRO, 2006 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:360px;font-size:270px;letter-spacing:.08em">VARIG</div>
<div id="a-t2" class="ttl" style="top:640px;font-size:88px">ARREMATADA POR</div>
<div id="a-t3" class="ttl" style="top:735px;font-size:124px;color:#FBBF24">US$ 24 MILHÕES</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:300px;top:905px;rotate:-5deg"><div id="a-st" data-layout-allow-occlusion class="stamp" style="font-size:76px">LEILÃO</div></div>'''
    j = (j1 + move("#a1-i", (.5, .55, 1.3), (.5, .6, 1.1), a, b, "power1.out") +
         f'tl.fromTo("#a1-i",{{filter:"brightness(.75)"}},{{filter:"brightness(1)",duration:1.2,ease:"sine.out"}},{a:.3f});' +
         f'tl.to("#a-st",{{scale:1.08,duration:.18,ease:"power2.out"}},{td-.1:.3f});' +
         f'tl.to("#a-st",{{scale:1,duration:.3,ease:"power2.inOut"}},{td+.1:.3f});' +
         weave("#a-w", a, b))
    return h, j

# 2 — LOOP ABERTO: o martelo; ficha "o que veio 8 meses depois" tarjada
def s2(c):
    a, b = c.a, c.b; to = c.wt("oito", a)
    h1, j1 = fx("b", a)
    h = frame("b", shot("b1", "martelo"), a, b) + h1 + '''
<div id="b-t" class="ttl" style="top:350px;font-size:100px">O MAIS ESTRANHO</div>
<div id="b-t2" class="ttl" style="top:450px;font-size:150px;color:#FBBF24">8 MESES DEPOIS</div>
<div style="position:absolute;left:180px;top:680px;width:700px;rotate:-2deg"><div id="b-card" class="paper">''' + CARD.format(lbl=LBL, hh=120, inner="", rid="b-red") + '''</div></div>'''
    j = (j1 + whip("#b1", a, -700) + move("#b1-i", (.5, .5, 1.1), (.5, .55, 1.45), a, b, "power2.inOut") +
         blur_in("#b-t", a + .05) + pop("#b-t2", to - .15) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{to+.3:.3f});' +
         weave("#b-w", a, b))
    return h, j

# 3 — Porto Alegre, 1927: Otto Meyer funda a Varig
def s3(c):
    a, b = c.a, c.b; tm = c.wt("mil", a); to = c.wt("Otto", tm)
    h1, j1 = fx("c", a)
    h = frame("c", shot("c1", "portoalegre"), a, b) + h1 + '''
<div id="c-tg" class="tag" style="top:330px">PORTO ALEGRE · RIO GRANDE DO SUL</div>
<div id="c-y" class="ttl" style="top:380px;font-size:210px;color:#FBBF24"><span id="c-yn">1900</span></div>
<div id="c-t" class="ttl" style="top:620px;font-size:100px">OTTO MEYER</div>
<div id="c-n" class="note" style="top:730px">aviador alemão, funda a Viação Aérea<br>Rio-Grandense em 7 de maio de 1927</div>'''
    j = (j1 + move("#c1-i", (.5, .3, 1.5), (.5, .55, 1.15), a, b, "sine.inOut") +
         fade("#c-tg", a + .1) + fade("#c-y", tm - .2, 1, .2) +
         wipe_count("c-yn", tm - .15, 1900, 1927, 1.0, "String(Math.round(o.v))") +
         blur_in("#c-t", to - .15) + fade("#c-n", tm + .6, .95) + weave("#c-w", a, b))
    return h, j

# 4 — o primeiro avião: o hidroavião Atlântico
def s4(c):
    a, b = c.a, c.b; th = c.wt("hidroavião", a); ta = c.wt("Atlântico", th)
    h1, j1 = fx("d", a)
    h = frame("d", shot("d1", "hidroaviao"), a, b) + h1 + '''
<div id="d-t" class="ttl" style="top:340px;font-size:96px">O PRIMEIRO AVIÃO</div>
<div id="d-t2" class="ttl" style="top:440px;font-size:96px">É UM HIDROAVIÃO</div>
<div id="d-n1" class="ttl" style="top:550px;font-size:180px;color:#FBBF24">ATLÂNTICO</div>
<div id="d-s" class="note" style="top:760px">um Dornier Wal, de casco metálico</div>'''
    h = letters(h, "ATLÂNTICO")
    j = (j1 + whip("#d1", a) + move("#d1-i", (.4, .55, 1.45), (.5, .5, 1.12), a, b, "power2.out") +
         f'tl.to("#d1-i",{{filter:"brightness(.72)",duration:.6}},{a:.3f});' + blur_in("#d-t", a + .05) + blur_in("#d-t2", th - .3) +
         f'tl.fromTo("#d-n1 .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.04,ease:"expo.out"}},{ta-.2:.3f});' +
         fade("#d-s", th + .3, .95) + weave("#d-w", a, b))
    return h, j

# 5 — engole rivais e domina os voos internacionais
def s5(c):
    a, b = c.a, c.b; tr = c.wt("rivais", a); ti = c.wt("internacionais", tr)
    h1, j1 = fx("e", a)
    h = frame("e", shot("e1", "auge"), a, b) + h1 + '''
<div id="e-t" class="ttl" style="top:350px;font-size:110px">ENGOLE RIVAIS</div>
<div id="e-n" class="note" style="top:470px">como a Cruzeiro do Sul, em 1975</div>
<div id="e-t2" class="ttl" style="top:560px;font-size:96px">E DOMINA OS VOOS</div>
<div id="e-t3" class="ttl" style="top:660px;font-size:130px;color:#FBBF24">INTERNACIONAIS</div>
<div id="e-n2" class="note" style="top:810px">até 1991, foi a principal companhia<br>brasileira nas rotas internacionais</div>'''
    j = (j1 + whip("#e1", a, -700) + move("#e1-i", (.5, .55, 1.15), (.5, .45, 1.4), a, b, "sine.inOut") +
         blur_in("#e-t", tr - .3) + fade("#e-n", tr + .3, .95) + blur_in("#e-t2", c.wt("domina", tr) - .2) +
         pop("#e-t3", ti - .15) + fade("#e-n2", ti - .3, .95) + weave("#e-w", a, b))
    return h, j

# 6 — as contas não fecham: R$ 8 bilhões (contador)
def s6(c):
    a, b = c.a, c.b; tc = c.wt("cinco", a); to = c.wt("oito", tc)
    h1, j1 = fx("f", a)
    h = frame("f", shot("f1", "divida"), a, b) + h1 + '''
<div id="f-t" class="ttl" style="top:340px;font-size:86px">AS CONTAS NÃO FECHAM</div>
<div id="f-tg" class="tag" style="top:470px">DÍVIDA EM 2005</div>
<div id="f-v" class="ttl" style="top:520px;font-size:190px;color:#FBBF24">≈ R$ <span id="f-n">0</span> BI</div>
<div id="f-s" class="note" style="top:730px">cerca de R$ 7,9 bilhões, segundo o<br>balanço citado na recuperação judicial</div>'''
    j = (j1 + move("#f1-i", (.55, .35, 1.45), (.5, .55, 1.15), a, b, "power2.inOut") +
         f'tl.to("#f1-i",{{filter:"brightness(.75) saturate(.7)",duration:1}},{a:.3f});' +
         blur_in("#f-t", a + .05) + fade("#f-tg", tc - .3) + fade("#f-v", to - .3, 1, .2) +
         wipe_count("f-n", to - .25, 0, 8, 1.0, "String(Math.round(o.v))") +
         fade("#f-s", to - .1, .95) + weave("#f-w", a, b))
    return h, j

# 7 — recuperação judicial; a frota cai de 58 para 13
def s7(c):
    a, b = c.a, c.b; tf = c.wt("frota", a); tt = c.wt("treze", tf)
    h1, j1 = fx("g", a)
    h = frame("g", shot("g1", "frota"), a, b) + h1 + '''
<div id="g-tg" class="tag" style="top:330px">JUNHO DE 2005</div>
<div id="g-t" class="ttl" style="top:380px;font-size:84px">RECUPERAÇÃO JUDICIAL</div>
<div id="g-v" class="ttl" style="top:520px;font-size:230px;color:#FBBF24"><span id="g-n">58</span></div>
<div id="g-u" class="ttl" style="top:760px;font-size:90px">AVIÕES NA FROTA</div>
<div id="g-s" class="note" style="top:860px">de dezembro de 2005 a julho de 2006</div>'''
    j = (j1 + whip("#g1", a) + move("#g1-i", (.4, .5, 1.3), (.5, .5, 1.12), a, b, "power2.out") +
         f'tl.to("#g1-i",{{filter:"brightness(.7) saturate(.6)",duration:1}},{a:.3f});' +
         fade("#g-tg", a + .05) + blur_in("#g-t", a + .1) +
         f'tl.set(["#g-v","#g-u","#g-s"],{{opacity:0}},0);' + fade("#g-v", tf - .2, 1, .2) + fade("#g-u", tf, 1, .3) +
         wipe_count("g-n", tt - .6, 58, 13, .9, "String(Math.round(o.v))") + fade("#g-s", tf + .2, .95) +
         weave("#g-w", a, b, 3))
    return h, j

# 8 — RE-GANCHO: o saguão vazio escurece; a ficha tarjada volta
def s8(c):
    a, b = c.a, c.b
    h1, j1 = fx("i", a, leak=False)
    h = frame("i", shot("i1", "saguao"), a, b) + h1 + '''
<div id="i-t" class="ttl" style="top:360px;font-size:100px;color:#FBBF24">E AQUI A HISTÓRIA VIRA</div>
<div style="position:absolute;left:180px;top:600px;width:700px;rotate:-2deg"><div id="i-card" class="paper">''' + CARD.format(lbl=LBL, hh=120, inner="", rid="i-red") + '''</div></div>'''
    j = (j1 + move("#i1-i", (.5, .6, 1.5), (.5, .6, 1.65), a - .4, b, "none") +
         f'tl.fromTo("#i1-i",{{filter:"brightness(.25)"}},{{filter:"brightness(.55)",duration:{b-a+.4:.3f},ease:"sine.in"}},{a:.3f});' +
         pop("#i-t", a + .02, 1.2) +
         f'tl.fromTo("#i-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},{a+.3:.3f});' +
         weave("#i-w", a, b, 1.5))
    return h, j

# 9 — o leilão: um único interessado, a VarigLog
def s9(c):
    a, b = c.a, c.b; tu = c.wt("único", a); tv = c.wt("VarigLog", tu)
    h1, j1 = fx("j", a)
    h = frame("j", shot("j1", "leilao"), a, b) + h1 + '''
<div id="j-tg" class="tag" style="top:330px">LEILÃO · 20 DE JULHO DE 2006</div>
<div id="j-t" class="ttl" style="top:380px;font-size:86px">UM ÚNICO INTERESSADO</div>
<div id="j-t2" class="ttl" style="top:500px;font-size:170px;color:#FBBF24">VARIGLOG</div>
<div id="j-n" class="note" style="top:700px">a antiga filial de cargas da própria Varig</div>'''
    j = (j1 + whip("#j1", a) + move("#j1-i", (.5, .4, 1.1), (.55, .6, 1.5), a, b, "power2.inOut") +
         fade("#j-tg", a + .05) + blur_in("#j-t", tu - .3) + pop("#j-t2", tv - .15) +
         fade("#j-n", c.wt("antiga", tv) - .1, .95) + weave("#j-w", a, b))
    return h, j

# 10 — ela leva a parte que voa; as dívidas ficam com a velha Varig
def s10(c):
    a, b = c.a, c.b; tq = c.wt("voa", a); td = c.wt("dívidas", tq)
    h1, j1 = fx("k", a)
    h = frame("k", shot("k1", "cargas") + shot("k2", "divida", False), a, b) + h1 + '''
<div id="k-1" class="ttl" style="top:360px;font-size:96px">A PARTE QUE VOA</div>
<div id="k-2" class="ttl" style="top:460px;font-size:130px;color:#FBBF24">VAI PARA A NOVA</div>
<div id="k-3" class="ttl" style="top:360px;font-size:96px">AS DÍVIDAS</div>
<div id="k-4" class="ttl" style="top:460px;font-size:130px">FICAM NA VELHA</div>
<div id="k-n" class="note" style="top:620px">a velha Varig segue em recuperação judicial</div>'''
    j = (j1 + move("#k1-i", (.5, .45, 1.2), (.55, .5, 1.45), a, td, "sine.inOut") +
         blur_in("#k-1", a + .05) + pop("#k-2", tq - .2) +
         out("#k-1", td - .3) + out("#k-2", td - .3) +
         cut_in("#k2", td - .15) + move("#k2-i", (.5, .4, 1.4), (.5, .5, 1.15), td - .15, b, "power2.out") +
         f'tl.to("#k2-i",{{filter:"brightness(.6) saturate(.6)",duration:.5}},{td:.3f});' +
         f'tl.set(["#k-3","#k-4","#k-n"],{{opacity:0}},0);' + blur_in("#k-3", td - .1) + pop("#k-4", c.wt("velha", td) - .3) +
         fade("#k-n", td + .2, .95) + weave("#k-w", a, b))
    return h, j

# 11 — CLÍMAX: a tarja sai — a Gol compra a nova Varig por mais de 10× o preço (laranja = virada)
def s11(c):
    a, b = c.a, c.b; tg = c.wt("Gol", a); tz = c.wt("dez", tg)
    h1, j1 = fx("l", a)
    inner = ('<div style="font-family:Bebas;font-size:80px;line-height:.95;color:#C2410C;white-space:nowrap">A GOL COMPRA A VARIG</div>'
             '<div style="font-family:MontXB;font-size:30px;color:#1B1F27;white-space:nowrap;margin-top:6px">POR MAIS DE 10× O PREÇO</div>')
    h = frame("l", shot("l1", "nova"), a, b) + h1 + '''
<div id="l-tg" class="tag" style="top:330px">MARÇO DE 2007</div>
<div style="position:absolute;left:180px;top:390px;width:700px;rotate:-2deg"><div id="l-card" class="paper">''' + CARD.format(lbl=LBL, hh=130, inner=inner, rid="l-red") + '''</div></div>
<div id="l-a" class="ttl" style="top:700px;font-size:80px;color:#9CA3AF">US$ 24 MI</div>
<div id="l-b" class="ttl" style="top:790px;font-size:140px;color:#FF6B35">US$ 275 MI</div>
<div id="l-n" class="note" style="top:950px">segundo a Agência Estado; a AFP fala em US$ 320 milhões</div>'''
    j = (j1 + whip("#l1", a) + move("#l1-i", (.5, .5, 1.4), (.5, .45, 1.12), a, b, "power2.inOut") +
         f'tl.to("#l1-i",{{filter:"brightness(.72)",duration:.6}},{a:.3f});' + fade("#l-tg", a + .05) +
         f'tl.fromTo("#l-card",{{y:200,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"expo.out"}},{a+.05:.3f});' +
         f'tl.to("#l-red",{{scaleX:0,duration:.4,ease:"power3.inOut"}},{tg-.25:.3f});' +
         f'tl.to("#l-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tg-.05:.3f});' +
         f'tl.to("#l-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tg+.15:.3f});' +
         f'tl.set(["#l-a","#l-b","#l-n"],{{opacity:0}},0);' + fade("#l-a", tz - .9, 1, .3) + pop("#l-b", tz - .1) +
         fade("#l-n", tz - .4, .95) + weave("#l-w", a, b))
    return h, j

# 12 — a velha Varig: falência decretada em 2010
def s12(c):
    a, b = c.a, c.b; tf = c.wt("Falência", a); td = c.wt("dez", tf)
    h1, j1 = fx("m", a)
    h = frame("m", shot("m1", "falencia"), a, b) + h1 + '''
<div id="m-t" class="ttl" style="top:360px;font-size:110px">A VELHA VARIG?</div>
<div data-layout-allow-overlap data-layout-allow-occlusion style="position:absolute;left:250px;top:520px;rotate:-6deg"><div id="m-st" data-layout-allow-occlusion class="stamp" style="font-size:110px">FALÊNCIA</div></div>
<div id="m-y" class="ttl" style="top:720px;font-size:170px;color:#FBBF24">2010</div>
<div id="m-n" class="note" style="top:910px">decretada pela Justiça do Rio em 20 de agosto de 2010</div>'''
    j = (j1 + move("#m1-i", (.5, .5, 1.4), (.45, .5, 1.12), a, b, "sine.inOut") +
         f'tl.to("#m1-i",{{filter:"brightness(.7) saturate(.5)",duration:.8}},{a:.3f});' +
         blur_in("#m-t", a + .05) + f'tl.set("#m-st",{{opacity:0}},0);' + stamp_in("#m-st", tf - .05) +
         f'tl.set(["#m-y","#m-n"],{{opacity:0}},0);' + pop("#m-y", td - .5) + fade("#m-n", tf + .3, .95) +
         weave("#m-w", a, b, 3))
    return h, j

# 13 — moral + pergunta: a miniatura empoeirada
def s13(c):
    a, b = c.a, c.b; td = c.wt("dívida", a); tv = c.wt("tinha", td)
    h1, j1 = fx("n", a, leak=False)
    h = frame("n", shot("n1", "fim"), a, b) + h1 + '''
<div id="n-t1" class="ttl" style="top:380px;font-size:110px">O NOME VALIA MUITO</div>
<div id="n-t2" class="ttl" style="top:500px;font-size:130px;color:#FBBF24">A DÍVIDA, MAIS</div>
<div id="n-q1" class="ttl" style="top:400px;font-size:110px">A VARIG TINHA</div>
<div id="n-q2" class="ttl" style="top:510px;font-size:160px;color:#FBBF24">SALVAÇÃO?</div>
<div id="n-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + move("#n1-i", (.5, .5, 1.5), (.5, .58, 1.08), a, b, "power2.out") +
         f'tl.to("#n1-i",{{filter:"brightness(.7)",duration:1}},{a:.3f});' +
         blur_in("#n-t1", a + .05) + f'tl.set("#n-t2",{{opacity:0}},0);' + pop("#n-t2", td - .15) +
         out("#n-t1", tv - .6) + out("#n-t2", tv - .6) +
         f'tl.set(["#n-q1","#n-q2"],{{opacity:0}},0);' + blur_in("#n-q1", tv - .3) + pop("#n-q2", c.wt("salvação", tv) - .2) +
         f'tl.to("#n-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});' + weave("#n-w", a, b))
    return h, j

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
