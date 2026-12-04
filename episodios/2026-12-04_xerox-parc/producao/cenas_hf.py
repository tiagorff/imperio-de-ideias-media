# EP12 — Xerox PARC: a empresa que abriu a porta (MODO FILME)
# Imagens de época geradas por IA (ElevenLabs krea-3, 9:16) + câmera virtual. Dramatização; nenhum rosto real, nenhum logotipo.
import math

CHAPTERS = [(1, 2, "PRÓLOGO", "1970 — 1990"), (3, 5, "01  O LABORATÓRIO", "1970 — 1973"),
            (6, 9, "02  A VISITA", "DEZ. 1979"), (10, 10, "03  O ACORDO", "1979"),
            (11, 14, "04  QUEM LUCROU", "1981 — 1990")]

CHUNKS = {
 1: [("A *Xerox* criou", 3), ("o computador do futuro.", 4), ("Quem lucrou", 2), ("foram *Apple e Microsoft*.", 4)],
 2: [("E a própria Xerox", 4), ("abriu a porta.", 3), ("Por um *preço*.", 3)],
 3: [("Anos *70*.", 2), ("A Xerox cria o *PARC*,", 5), ("um laboratório na Califórnia.", 4)],
 4: [("Lá nasce o *Alto*:", 4), ("mouse, janelas, rede.", 3)],
 5: [("Mas ele *nunca*", 3), ("chega às lojas.", 3)],
 6: [("Dezembro de *1979*:", 5), ("*Steve Jobs*", 2), ("entra no PARC.", 3)],
 7: [("Uma pesquisadora protesta.", 3), ("A diretoria manda", 3), ("mostrar *tudo*.", 2)],
 8: [("Jobs diria depois:", 3), ("era óbvio que", 3), ("todo computador", 2), ("funcionaria *assim*.", 2)],
 9: [("Mas por que", 3), ("a Xerox *deixou*?", 3)],
 10: [("A visita era parte", 4), ("de um *acordo*:", 3), ("a Xerox pôde comprar", 4), ("*100 mil ações* da Apple.", 5), ("Cerca de *US$ 1 milhão*.", 6)],
 11: [("A Xerox lança o seu,", 5), ("o *Star*, em 1981.", 6), ("Caro demais.", 2), ("*Fracassa*.", 1)],
 12: [("A *Apple* lança o Lisa,", 5), ("depois o Macintosh.", 3), ("A *Microsoft*, o Windows.", 4)],
 13: [("Em 1989,", 4), ("a Xerox processa a Apple", 5), ("em *US$ 150 milhões*.", 5), ("A Justiça barra", 3), ("*quase tudo*.", 2)],
 14: [("Quem inventa", 2), ("nem sempre é", 3), ("quem *vende*.", 2), ("Você teria mostrado tudo?", 4)],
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

# 1 — GANCHO: o Alto na penumbra; XEROX grande desde o quadro 0
def s1(c):
    a, b = c.a, c.b; tq = c.wt("Quem", 2.5); tap = c.wt("Apple", tq)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = frame("a", shot("a1", "alto"), a, b) + h1 + '''
<div class="tag" style="top:318px;opacity:.85">PALO ALTO · ANOS 70 · DRAMATIZAÇÃO</div>
<div id="a-t1" class="ttl" style="top:362px;font-size:250px;letter-spacing:.08em">XEROX</div>
<div id="a-t2" class="ttl" style="top:622px;font-size:92px">CRIOU O COMPUTADOR</div>
<div id="a-t3" class="ttl" style="top:712px;font-size:92px;color:#FBBF24">DO FUTURO</div>
<div id="a-q" class="tag" style="top:858px;font-size:30px">QUEM LUCROU</div>
<div id="a-t4" class="ttl" style="top:903px;font-size:104px">APPLE  ·  MICROSOFT</div>'''
    j = (j1 + move("#a1-i", (.42, .56, 1.12), (.40, .60, 1.03), a, b, "power1.out") +
         f'tl.fromTo("#a1-i",{{filter:"brightness(.75)"}},{{filter:"brightness(1)",duration:1.2,ease:"sine.out"}},{a:.3f});' +
         f'tl.set("#a-q,#a-t4",{{opacity:0}},0);' + blur_in("#a-q", tq - .15) + pop("#a-t4", tap - .1) +
         weave("#a-w", a, b))
    return h, j

# 2 — LOOP ABERTO: a porta entreaberta; cartão "O PREÇO DA PORTA" tarjado
def s2(c):
    a, b = c.a, c.b; tp = c.wt("porta", a); tpr = c.wt("preço", tp)
    h1, j1 = fx("b", a)
    h = frame("b", shot("b1", "porta"), a, b) + h1 + f'''
<div id="b-t" class="ttl" style="top:360px;font-size:120px">ABRIU A PORTA</div>
<div style="position:absolute;left:170px;top:760px;width:740px;rotate:-2deg"><div id="b-card" class="paper">
<div class="ptag">O PREÇO DA VISITA:</div>
<div style="position:relative;height:100px;margin-top:12px"><div class="redact" data-layout-ignore style="left:0;top:0;width:660px;height:100px"></div></div></div></div>'''
    j = (j1 + f'tl.fromTo("#b1",{{x:-700,filter:"blur(24px)"}},{{x:0,filter:"blur(0px)",duration:.35,ease:"expo.out"}},{a:.3f});' +
         move("#b1-i", (.5, .55, 1.0), (.62, .52, 1.35), a, b, "power2.inOut") +
         blur_in("#b-t", tp - .4) +
         f'tl.fromTo("#b-card",{{y:280,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tpr-.5:.3f});' +
         weave("#b-w", a, b))
    return h, j

# 3 — o prédio do PARC nas colinas
def s3(c):
    a, b = c.a, c.b; tp = c.wt("PARC", a)
    h1, j1 = fx("c", a)
    h = frame("c", shot("c1", "predio"), a, b) + h1 + '''
<div id="c-t" class="ttl" style="top:340px;font-size:150px">XEROX PARC</div>
<div id="c-tg" class="tag" style="top:500px">PALO ALTO, CALIFÓRNIA · 1970</div>'''
    j = (j1 + move("#c1-i", (.55, .45, 1.25), (.45, .55, 1.0), a, b, "power2.out") +
         blur_in("#c-t", tp - .35) + f'tl.fromTo("#c-tg",{{opacity:0}},{{opacity:1,duration:.4}},{tp+.2:.3f});' +
         weave("#c-w", a, b))
    return h, j

# 4 — o Alto: corte para o mouse; MOUSE / JANELAS / REDE
def s4(c):
    a, b = c.a, c.b; ta = c.wt("Alto", a); tm = c.wt("mouse", ta); tj = c.wt("janelas", tm); tr = c.wt("rede", tj)
    h1, j1 = fx("d", a)
    h = frame("d", shot("d1", "alto") + shot("d2", "alto", False), a, b) + h1 + '''
<div id="d-t" class="ttl" style="top:330px;font-size:150px">ALTO</div>
<div id="d-tg" class="tag" style="top:480px">1973 · XEROX PARC</div>
<div id="d-m" class="ttl" style="top:620px;font-size:96px">MOUSE</div>
<div id="d-j" class="ttl" style="top:720px;font-size:96px;color:#FBBF24">JANELAS</div>
<div id="d-r" class="ttl" style="top:820px;font-size:96px">REDE</div>'''
    j = (j1 + move("#d1-i", (.45, .40, 1.15), (.45, .42, 1.25), a, tm - .1, "sine.inOut") +
         cut_in("#d2", tm - .1) + move("#d2-i", (.38, .70, 1.9), (.40, .66, 1.75), tm - .1, b, "none") +
         blur_in("#d-t", ta - .3) + f'tl.fromTo("#d-tg",{{opacity:0}},{{opacity:1,duration:.4}},{ta+.1:.3f});' +
         pop("#d-m", tm - .05) + pop("#d-j", tj - .05) + pop("#d-r", tr - .05) + weave("#d-w", a, b))
    return h, j

# 5 — "nunca chega às lojas": o Alto se afasta e escurece; carimbo
def s5(c):
    a, b = c.a, c.b; tn = c.wt("nunca", a)
    h1, j1 = fx("e", a, leak=False)
    h = frame("e", shot("e1", "alto"), a, b) + h1 + '''
<div style="position:absolute;left:190px;top:520px;rotate:-6deg"><div id="e-st" class="stamp">FORA DAS LOJAS</div></div>
<div id="e-n" class="note" style="top:760px">O Alto ficou com a Xerox, universidades e laboratórios</div>'''
    j = (j1 + move("#e1-i", (.45, .5, 1.3), (.5, .5, 1.0), a, b, "power2.out") +
         f'tl.to("#e1-i",{{filter:"brightness(.45) saturate(.6)",duration:1,ease:"power2.inOut"}},{a+.2:.3f});' +
         f'tl.fromTo("#e-st",{{scale:1.7,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},{tn:.3f});' +
         blur_in("#e-n", tn + .5) + weave("#e-w", a, b))
    return h, j

# 6 — dez. 1979: o grupo de Jobs atravessa o corredor (de costas)
def s6(c):
    a, b = c.a, c.b; tj = c.wt("Steve", a)
    h1, j1 = fx("f", a)
    h = frame("f", shot("f1", "visita"), a, b) + h1 + '''
<div id="f-y" class="ttl" style="top:330px;font-size:200px;color:#FBBF24">1979</div>
<div id="f-tg" class="tag" style="top:530px">DEZEMBRO · XEROX PARC</div>
<div id="f-t" class="ttl" style="top:600px;font-size:120px">STEVE JOBS</div>'''
    j = (j1 + f'tl.fromTo("#f1",{{x:700,filter:"blur(26px)"}},{{x:0,filter:"blur(0px)",duration:.35,ease:"expo.out"}},{a:.3f});' +
         move("#f1-i", (.5, .62, 1.0), (.52, .5, 1.4), a, b, "sine.inOut") +
         f'(function(){{var o={{v:1970}};tl.to(o,{{v:1979,duration:.9,ease:"power2.out",onUpdate:function(){{document.getElementById("f-y").textContent=Math.round(o.v);}}}},{a+.1:.3f});}})();' +
         f'tl.fromTo("#f-tg",{{opacity:0}},{{opacity:1,duration:.4}},{a+.5:.3f});' +
         f'tl.fromTo("#f-t .l",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,stagger:.05,ease:"expo.out"}},{tj-.1:.3f});' +
         weave("#f-w", a, b))
    h = h.replace('>STEVE JOBS<', '>' + "".join(f'<span class="l" style="display:inline-block">{ch if ch != " " else "&nbsp;"}</span>' for ch in "STEVE JOBS") + '<')
    return h, j

# 7 — a demonstração: a pesquisadora protesta; a diretoria manda mostrar tudo
def s7(c):
    a, b = c.a, c.b; tp = c.wt("protesta", a); tt = c.wt("tudo", tp)
    h1, j1 = fx("g", a)
    h = frame("g", shot("g1", "demo"), a, b) + h1 + '''
<div id="g-n" class="note" style="top:340px">Segundo o Computer History Museum, Adele Goldberg se recusou a mostrar o Smalltalk</div>
<div id="g-t1" class="ttl" style="top:520px;font-size:110px">A DIRETORIA MANDA</div>
<div id="g-t2" class="ttl" style="top:615px;font-size:130px;color:#FBBF24">MOSTRAR TUDO</div>'''
    j = (j1 + move("#g1-i", (.3, .45, 1.2), (.55, .42, 1.3), a, b, "power1.inOut") +
         blur_in("#g-n", tp - .4) + out("#g-n", tt - 1.3) + blur_in("#g-t1", tt - 1.1) + pop("#g-t2", tt - .15) +
         weave("#g-w", a, b))
    return h, j

# 8 — close na tela; a frase de Jobs (paráfrase atribuída)
def s8(c):
    a, b = c.a, c.b; to = c.wt("óbvio", a)
    h1, j1 = fx("h", a, leak=False)
    h = frame("h", shot("h1", "demo"), a, b) + h1 + '''
<div id="h-t1" class="ttl" style="top:360px;font-size:100px">TODO COMPUTADOR</div>
<div id="h-t2" class="ttl" style="top:455px;font-size:100px;color:#FBBF24">FUNCIONARIA ASSIM</div>
<div id="h-n" class="note" style="top:580px">Steve Jobs, em entrevistas anos depois (paráfrase)</div>'''
    j = (j1 + move("#h1-i", (.52, .35, 2.1), (.52, .36, 2.3), a, b, "none") +
         f'tl.fromTo("#h1-i",{{filter:"blur(8px) brightness(1.2)"}},{{filter:"blur(0px) brightness(1)",duration:.9,ease:"power2.inOut"}},{a:.3f});' +
         blur_in("#h-t1", to - .2) + blur_in("#h-t2", to + .4) + f'tl.fromTo("#h-n",{{opacity:0}},{{opacity:1,duration:.4}},{to+.9:.3f});' +
         weave("#h-w", a, b, 3))
    return h, j

# 9 — RE-GANCHO: escurece; a porta de novo
def s9(c):
    a, b = c.a, c.b
    h1, j1 = fx("i", a, leak=False)
    h = frame("i", shot("i1", "porta"), a, b) + h1 + '''
<div id="i-t" class="ttl" style="top:520px;font-size:120px">POR QUE A XEROX</div>
<div id="i-t2" class="ttl" style="top:630px;font-size:150px;color:#FBBF24">DEIXOU?</div>'''
    j = (j1 + move("#i1-i", (.65, .52, 1.6), (.62, .52, 1.75), a, b, "none") +
         f'tl.fromTo("#i1-i",{{filter:"brightness(.35)"}},{{filter:"brightness(.8)",duration:{b-a:.3f},ease:"sine.in"}},{a:.3f});' +
         blur_in("#i-t", a + .1) + pop("#i-t2", c.wt("deixou", a) - .05, 1.25) + weave("#i-w", a, b, 1.5))
    return h, j

# 10 — CLÍMAX: o acordo; a tarja sai e revela 100 mil ações (~US$ 1 milhão)
def s10(c):
    a, b = c.a, c.b; tac = c.wt("acordo", a); tc = c.wt("cem", tac); tm = c.wt("milhão", tc)
    h1, j1 = fx("j", a)
    h = frame("j", shot("j1", "acordo"), a, b) + h1 + f'''
<div id="j-t" class="ttl" style="top:330px;font-size:130px;color:#FF6B35">O ACORDO</div>
<div style="position:absolute;left:150px;top:500px;width:780px;rotate:-1.5deg"><div id="j-card" class="paper">
<div class="ptag">O PREÇO DA VISITA:</div>
<div style="position:relative;margin-top:10px;height:200px">
<div style="font-family:Bebas;font-size:120px;line-height:1;color:#111827;white-space:nowrap"><span id="j-n">0</span> AÇÕES</div>
<div style="font-family:MontXB;font-size:36px;color:#111827;margin-top:8px;white-space:nowrap">DA APPLE, ANTES DA BOLSA</div>
<div id="j-red" class="redact" data-layout-ignore style="left:0;top:0;width:712px;height:200px"></div></div></div></div>
<div id="j-m" class="ttl" style="top:900px;font-size:96px;color:#FBBF24">≈ US$ 1 MILHÃO</div>
<div id="j-n2" class="note" style="top:1010px;font-size:28px">Raskin Center; Living Computers Museum</div>'''
    j = (j1 + move("#j1-i", (.5, .45, 1.35), (.5, .52, 1.1), a, b, "power2.inOut") +
         blur_in("#j-t", a + .1) +
         f'tl.fromTo("#j-card",{{y:300,opacity:0,rotate:6}},{{y:0,opacity:1,rotate:0,duration:.55,ease:"expo.out"}},{tac-.6:.3f});' +
         f'tl.to("#j-red",{{scaleX:0,duration:.45,ease:"power3.inOut"}},{tc-.35:.3f});' +
         count("j-n", tc - .2, 0, 100000, 1.1) +
         pop("#j-m", tm - .35, 1.25) + f'tl.fromTo("#j-n2",{{opacity:0}},{{opacity:.9,duration:.4}},{tm+.3:.3f});' +
         weave("#j-w", a, b))
    return h, j

# 11 — o Star (1981): escritório vazio, carimbo FRACASSO
def s11(c):
    a, b = c.a, c.b; ts = c.wt("Star", a); tc = c.wt("Caro", ts); tf = c.wt("Fracassa", tc)
    h1, j1 = fx("k", a)
    h = frame("k", shot("k1", "star"), a, b) + h1 + '''
<div id="k-t" class="ttl" style="top:340px;font-size:140px">XEROX STAR</div>
<div id="k-tg" class="tag" style="top:480px">1981 · ESTAÇÃO DE TRABALHO PARA ESCRITÓRIOS</div>
<div id="k-c" class="ttl" style="top:600px;font-size:110px">CARO DEMAIS</div>
<div style="position:absolute;left:250px;top:760px;rotate:-7deg"><div id="k-st" class="stamp">FRACASSO</div></div>'''
    j = (j1 + f'tl.fromTo("#k1",{{x:-700,filter:"blur(26px)"}},{{x:0,filter:"blur(0px)",duration:.35,ease:"expo.out"}},{a:.3f});' +
         move("#k1-i", (.45, .48, 1.0), (.42, .5, 1.25), a, b, "sine.inOut") +
         blur_in("#k-t", ts - .3) + f'tl.fromTo("#k-tg",{{opacity:0}},{{opacity:1,duration:.4}},{ts+.2:.3f});' +
         pop("#k-c", tc - .05) +
         f'tl.fromTo("#k-st",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.out"}},{tf:.3f});' +
         weave("#k-w", a, b))
    return h, j

# 12 — a loja dos anos 80: linha do tempo Lisa / Macintosh / Windows
def s12(c):
    a, b = c.a, c.b; tl_ = c.wt("Lisa", a); tm = c.wt("Macintosh", tl_); tw = c.wt("Windows", tm)
    h1, j1 = fx("l", a)
    rows = [("l1", "1983", "APPLE LISA", tl_), ("l2", "1984", "APPLE MACINTOSH", tm), ("l3", "1985", "MICROSOFT WINDOWS", tw)]
    h = frame("l", shot("l1s", "loja"), a, b) + h1 + '<div id="l-line" style="position:absolute;left:200px;top:400px;width:4px;height:560px;background:#FBBF24;transform-origin:top"></div>'
    for k, (id_, yr, nm, t) in enumerate(rows):
        y = 380 + k * 190
        h += (f'<div id="{id_}" style="position:absolute;left:180px;top:{y}px;width:700px">'
              f'<div style="position:absolute;left:8px;top:34px;width:28px;height:28px;border-radius:50%;background:#FBBF24"></div>'
              f'<div style="position:absolute;left:70px;top:0;font-family:Bebas;font-size:70px;color:#FBBF24;line-height:1">{yr}</div>'
              f'<div style="position:absolute;left:70px;top:70px;font-family:Bebas;font-size:84px;color:#F9FAFB;line-height:1;white-space:nowrap;text-shadow:0 4px 20px rgba(0,0,0,.9)">{nm}</div></div>')
    j = (j1 + move("#l1s-i", (.3, .5, 1.3), (.7, .5, 1.3), a, b, "sine.inOut") +
         f'tl.fromTo("#l-line",{{scaleY:0}},{{scaleY:1,duration:{tw-a:.3f},ease:"power1.inOut"}},{a+.1:.3f});' +
         "".join(f'tl.fromTo("#{id_}",{{opacity:0,x:-40,filter:"blur(8px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:.4,ease:"expo.out"}},{t-.25:.3f});' for id_, _, _, t in rows) +
         weave("#l-w", a, b))
    return h, j

# 13 — o tribunal: US$ 150 milhões; a Justiça barra quase tudo
def s13(c):
    a, b = c.a, c.b; tc = c.wt("cento", a); tj = c.wt("Justiça", tc); tq = c.wt("quase", tj)
    h1, j1 = fx("m", a)
    h = frame("m", shot("m1", "tribunal"), a, b) + h1 + '''
<div id="m-tg" class="tag" style="top:330px">DEZ. 1989 · XEROX PROCESSA A APPLE</div>
<div id="m-v" class="ttl" style="top:390px;font-size:170px;color:#FBBF24">US$ <span id="m-n">0</span> MI</div>
<div style="position:absolute;left:230px;top:640px;rotate:-6deg"><div id="m-st" class="stamp">BARRADO</div></div>
<div id="m-n2" class="note" style="top:850px">Março de 1990: o juiz rejeita quase todas as acusações; a Xerox teria esperado demais para processar</div>'''
    j = (j1 + move("#m1-i", (.5, .3, 1.35), (.5, .55, 1.05), a, b, "power2.inOut") +
         f'tl.fromTo("#m-tg",{{opacity:0}},{{opacity:1,duration:.4}},{a+.2:.3f});' +
         blur_in("#m-v", tc - .5) + count("m-n", tc - .3, 0, 150, 1.0) +
         f'tl.fromTo("#m-st",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.out"}},{tq-.1:.3f});' +
         blur_in("#m-n2", tq + .4) + weave("#m-w", a, b))
    return h, j

# 14 — moral + pergunta: volta ao Alto, a câmera se afasta
def s14(c):
    a, b = c.a, c.b; tv = c.wt("vende", a); tq = c.wt("Você", tv)
    h1, j1 = fx("n", a, leak=False)
    h = frame("n", shot("n1", "predio"), a, b) + h1 + '''
<div id="n-t1" class="ttl" style="top:380px;font-size:110px">QUEM INVENTA</div>
<div id="n-t2" class="ttl" style="top:480px;font-size:110px">NEM SEMPRE É</div>
<div id="n-t3" class="ttl" style="top:580px;font-size:130px;color:#FBBF24">QUEM VENDE</div>
<div id="n-q" class="note" style="top:780px;font-size:34px;font-family:MontSB">Você teria mostrado tudo para Jobs?</div>
<div id="n-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>'''
    j = (j1 + move("#n1-i", (.4, .55, 1.3), (.5, .5, 1.0), a, b, "power2.out") +
         f'tl.to("#n1-i",{{filter:"brightness(.6)",duration:1.5}},{a:.3f});' +
         blur_in("#n-t1", a + .05) + blur_in("#n-t2", a + .6) + pop("#n-t3", tv - .2) +
         blur_in("#n-q", tq - .1) + f'tl.to("#n-b",{{opacity:.8,duration:.6}},{b-1.4:.3f});' +
         weave("#n-w", a, b))
    return h, j

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
