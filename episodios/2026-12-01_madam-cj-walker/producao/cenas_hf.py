# EP09 — Madam C. J. Walker (motor HyperFrames). Estrutura do EP08 / exemplo_ep05.py.
# Conteúdo entre y 300 e 1090; legenda em 1140. Um destaque dourado por tela; laranja só na virada (cena 9) e no clímax (cena 10).

CHAPTERS = [(1, 3, "PRÓLOGO", "1867 — 1919"), (4, 6, "01  SARAH", "1867 — 1904"), (7, 8, "02  A FÓRMULA", "1904 — 1906"),
            (9, 11, "03  O SEGREDO", "1906 — 1919"), (12, 15, "04  O IMPÉRIO", "1908 — 1919")]

CHUNKS = {
 1: [("O *Guinness* aponta", 3), ("esta mulher como", 3), ("a primeira *milionária*", 3), ("que se fez *sozinha*.", 4)],
 2: [("Ela lavava *roupa*.", 3), ("Filha de *ex-escravizados*.", 3)],
 3: [("Mas o *segredo*", 3), ("do império dela", 3), ("não estava no pote.", 4)],
 4: [("Sarah Breedlove", 2), ("nasce em *1867*,", 8), ("na Louisiana.", 2)],
 5: [("Órfã aos *7*.", 3), ("Viúva aos *20*,", 3), ("com uma filha.", 3)],
 6: [("Lavando roupa", 2), ("em Saint Louis,", 3), ("vê o próprio", 3), ("*cabelo* cair.", 2)],
 7: [("Vira vendedora", 2), ("de *Annie Malone*,", 3), ("e aprende o negócio.", 4)],
 8: [("Em *1905*,", 5), ("cria a própria fórmula.", 4), ("Nasce", 1), ("*Madam C. J. Walker*.", 4)],
 9: [("Mas aqui a história", 4), ("*vira*.", 1)],
 10: [("O segredo", 2), ("não era o creme.", 4), ("Eram as *vendedoras*.", 3)],
 11: [("Ela treina *milhares*", 3), ("de mulheres negras", 3), ("como agentes Walker.", 3), ("O Guinness fala em", 4), ("*25 mil*.", 4)],
 12: [("Vêm a *fábrica*,", 3), ("as escolas,", 2), ("a mansão", 2), ("em Nova York.", 3)],
 13: [("Ela morre em *1919*,", 4), ("com a fortuna", 3), ("estimada em mais de", 4), ("*US$ 1 milhão*.", 4)],
 14: [("Ela não vendeu", 3), ("só um creme.", 3), ("Vendeu uma *saída*.", 3)],
 15: [("Você venderia", 2), ("um produto,", 2), ("ou formaria", 2), ("um *exército*", 2), ("de vendedoras?", 2)],
}

CSS = """
.line *{fill:none;stroke-linecap:round;stroke-linejoin:round}
.stamp{position:absolute;border:8px solid var(--ink);border-radius:10px;color:var(--ink);font-family:Bebas;font-size:100px;letter-spacing:6px;padding:0 26px;line-height:1.05;white-space:nowrap}
.lt,.wd{display:inline-block;white-space:pre}
.wd{margin:0 .12em}
.card .meta{font-size:28px;letter-spacing:2px}
.foot{position:absolute;left:120px;width:768px;text-align:center;font-family:MontMD;font-size:28px;color:#C9CED6;letter-spacing:1px}
.lbl{position:absolute;font-family:Bebas;letter-spacing:3px;color:#C9CED6;text-align:center}
.dot{position:absolute;width:26px;height:26px;border-radius:50%;background:#F9FAFB}
"""

def blur_in(sel, t, d=.2):
    return f'tl.fromTo("{sel}",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:{d}}},{t:.3f});'

def rise(sel, t, y=70, d=.6):
    return f'tl.fromTo("{sel}",{{y:{y},opacity:0}},{{y:0,opacity:1,duration:{d},ease:"expo.out"}},{t:.3f});'

def draw(sel, t, d=1.4, st=.06):
    return f'tl.fromTo("{sel}",{{strokeDasharray:1,strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d},stagger:{st},ease:"power2.inOut"}},{t:.3f});'

def stamp_in(sel, t, s=1.6):
    return f'tl.fromTo("{sel}",{{scale:{s},opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},{t:.3f});'

def counter(id_, v0, v1, t, d=1.2, fmt="Math.round(o.v)"):
    return (f'(function(){{const o={{v:{v0}}};const el=document.getElementById("{id_}");'
            f'tl.to(o,{{v:{v1},duration:{d},ease:"power2.out",onUpdate:()=>{{el.textContent={fmt}}}}},{t:.3f});}})();')

def letters(s):
    return "".join(f'<span class="lt">{ch}</span>' for ch in s)

JAR = ('<path pathLength="1" d="M-70,-90 L70,-90 L70,-60 L-70,-60 Z"/>'
       '<path pathLength="1" d="M-80,-60 C-95,-40 -95,90 -80,110 L80,110 C95,90 95,-40 80,-60"/>'
       '<path pathLength="1" d="M-55,0 L55,0 M-55,50 L55,50"/>')

def jar_svg(id_, w, left, top, stroke="#F9FAFB", extra=""):
    return (f'<svg id="{id_}" class="line" viewBox="-110 -110 220 240" width="{w}" style="position:absolute;left:{left}px;top:{top}px;overflow:visible" '
            f'stroke="{stroke}" stroke-width="5">{JAR}{extra}</svg>')

def dossie(pre, top, reveal=False, rot=-1.5):
    # cartão do loop aberto: o segredo fica sob a tarja até o clímax (cena 10)
    return f'''<div style="position:absolute;left:150px;top:{top}px;width:708px;rotate:{rot}deg"><div id="{pre}-card" data-layout-allow-overlap class="card" style="position:relative;height:330px;padding:28px 40px">
  <div class="meta">MADAM C. J. WALKER MFG. CO. · INDIANÁPOLIS</div><hr>
  <div style="font-family:MontXB;font-size:34px">O SEGREDO DO IMPÉRIO:</div>
  <div style="position:relative;height:110px;margin-top:18px"><div id="{pre}-val" {"data-layout-ignore" if pre=="t" else ""} class="bebas" style="font-size:92px;position:absolute;top:8px;white-space:nowrap;color:#1B1F27">AS VENDEDORAS</div>
  <div id="{pre}-bar" class="redact" style="left:-6px;top:-6px;width:640px;height:116px"></div></div>
</div></div>'''

# 1 — capa e gancho: GUINNESS + "1ª milionária que se fez sozinha" + cartão tarjado, já no quadro 0
def s_hook(c):
    a = c.a; ts = c.wt("sozinha", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div><div class="grid" style="opacity:.2"></div>
<div id="h-m" class="abs bebas gold shadow" style="top:320px;font-size:200px;line-height:1">GUINNESS</div>
<div id="h-1" class="abs bebas ink shadow" style="top:520px;font-size:86px;line-height:1">A 1ª MILIONÁRIA</div>
<div id="h-2" class="abs bebas ink shadow" style="top:612px;font-size:86px;line-height:1">QUE SE FEZ SOZINHA</div>
<div style="position:absolute;left:170px;top:740px;width:668px;rotate:-3deg">
  <div id="h-tag" style="background:#0B0D12;border:5px solid var(--ink);border-radius:10px;padding:20px 30px 16px;text-align:center">
    <div style="font-family:MontXB;font-size:30px;letter-spacing:3px;color:var(--ink)">O SEGREDO DO IMPÉRIO</div>
    <div style="position:relative;height:92px;margin-top:8px"><div class="redact" style="left:60px;top:4px;width:480px;height:84px;background:#2A303B"></div></div>
  </div>
</div>
<div style="position:absolute;left:250px;top:1000px;rotate:-4deg"><div id="h-st" class="stamp" style="font-size:66px;background:#0B0D12">ERA LAVADEIRA</div></div>'''
    j = (f'tl.fromTo("#h-tag",{{y:14}},{{y:0,duration:.6,ease:"expo.out"}},0.05);' + stamp_in("#h-st", ts - .1, 1.5))
    return h, j

# 2 — lavadeira, filha de ex-escravizados: a tina se desenha
def s_tina(c):
    a = c.a; tf = c.wt("Filha", a)
    tub = ('<path pathLength="1" d="M-220,0 L220,0 L180,170 L-180,170 Z"/>'
           '<path pathLength="1" d="M-60,-230 L60,-230 L60,40 L-60,40 Z"/>'
           + "".join(f'<path pathLength="1" d="M-50,{y} L50,{y}"/>' for y in range(-200, 30, 26)) +
           '<path pathLength="1" d="M-160,-20 C-120,-60 -80,-20 -40,-50 M60,-40 C100,-80 140,-30 180,-60"/>')
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div>
<div id="l-1" class="abs bebas ink shadow" style="top:316px;font-size:130px">LAVADEIRA</div>
<svg id="l-svg" class="line" viewBox="-240 -250 480 440" width="520" style="position:absolute;left:280px;top:470px;overflow:visible" stroke="#F9FAFB" stroke-width="5">{tub}</svg>
<div id="l-2" class="abs bebas gold shadow" style="top:950px;font-size:78px">FILHA DE EX-ESCRAVIZADOS</div>'''
    j = (blur_in("#l-1", a + .05) + draw("#l-svg *", a + .15, 1.6, .03) + blur_in("#l-2", tf - .15))
    return h, j

# 3 — loop aberto: o cartão tarjado + o pote riscado
def s_teaser(c):
    a = c.a; tp = c.wt("pote", a)
    x = '<path class="xx" pathLength="1" stroke="#FBBF24" stroke-width="9" d="M-110,-110 L110,130 M110,-110 L-110,130"/>'
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
{dossie("t", 330)}
{jar_svg("t-jar", 230, 280, 730, extra=x)}
<div id="t-1" class="lbl" style="left:540px;top:790px;width:300px;font-size:72px;color:#F9FAFB;line-height:1">NÃO ESTAVA<br><span class="gold">NO POTE</span></div>'''
    j = (rise("#t-card", a + .05, 90, .7) + draw("#t-jar > :not(.xx)", a + .5, 1.0, .1) +
         blur_in("#t-1", tp - .5) + draw("#t-jar .xx", tp - .1, .35, .1))
    return h, j

# 4 — 1867, Delta, Louisiana
def s_nasce(c):
    a = c.a; tm = c.wt("mil", a); tl_ = c.wt("Louisiana", tm)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div><div class="grid"></div>
<div id="n-n" class="abs bebas ink shadow" style="top:316px;font-size:120px">{letters("SARAH BREEDLOVE")}</div>
<div id="n-y" class="abs bebas gold shadow" style="top:470px;font-size:220px"><span id="n-c">1850</span></div>
<svg id="n-pin" class="line" viewBox="-60 -80 120 140" width="110" style="position:absolute;left:485px;top:730px;overflow:visible" stroke="#F9FAFB" stroke-width="6">
 <path pathLength="1" d="M0,50 C-40,0 -45,-20 -45,-35 A45,45 0 1,1 45,-35 C45,-20 40,0 0,50 Z"/><circle pathLength="1" cx="0" cy="-35" r="15"/></svg>
<div id="n-l" class="abs bebas ink" style="top:900px;font-size:72px">DELTA, LOUISIANA · EUA</div>'''
    j = (f'tl.fromTo("#n-n .lt",{{opacity:.2,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.04}},{a+.05:.3f});' +
         blur_in("#n-y", tm - .2) + counter("n-c", 1850, 1867, tm - .2, 1.4) +
         draw("#n-pin *", tl_ - .5, .6, .1) + blur_in("#n-l", tl_ - .1))
    return h, j

# 5 — linha do tempo: órfã aos 7, viúva aos 20
def s_idades(c):
    a = c.a; tv = c.wt("Viúva", a); tf = c.wt("filha", tv)
    h = f'''<div class="bg"></div>
<div id="i-t" class="abs bebas ink shadow" style="top:316px;font-size:100px">UMA VIDA DURA</div>
<svg id="i-ln" class="line" viewBox="0 0 700 10" width="700" style="position:absolute;left:190px;top:640px;overflow:visible" stroke="#4B5563" stroke-width="5"><path pathLength="1" d="M0,5 L700,5"/></svg>
<div id="i-d1" class="dot" style="left:287px;top:632px"></div>
<div id="i-d2" class="dot" style="left:687px;top:632px;background:#FBBF24"></div>
<div id="i-a1" class="lbl" style="left:180px;top:470px;width:240px;font-size:130px;color:#F9FAFB">7</div>
<div id="i-b1" class="lbl" style="left:180px;top:690px;width:240px;font-size:60px">ÓRFÃ</div>
<div id="i-a2" class="lbl" style="left:580px;top:470px;width:240px;font-size:130px;color:#FBBF24">20</div>
<div id="i-b2" class="lbl" style="left:540px;top:690px;width:320px;font-size:60px">VIÚVA</div>
<div id="i-f" class="abs bebas ink" style="top:860px;font-size:70px">COM UMA FILHA PARA CRIAR</div>'''
    j = (blur_in("#i-t", a + .05) + draw("#i-ln *", a + .1, .9) +
         stamp_in("#i-d1", a + .2, 2) + rise("#i-a1", a + .2, 40, .5) + blur_in("#i-b1", a + .4) +
         stamp_in("#i-d2", tv - .15, 2) + rise("#i-a2", tv - .15, 40, .5) + blur_in("#i-b2", tv) + blur_in("#i-f", tf - .5))
    return h, j

# 6 — St. Louis: o cabelo começa a cair (pente em traço + fios que caem)
def s_cabelo(c):
    a = c.a; tc = c.wt("cabelo", a)
    teeth = "".join(f'<path pathLength="1" d="M{x},0 L{x},90"/>' for x in range(-150, 160, 22))
    hairs = "".join(f'<path class="hr" pathLength="1" d="M{x},120 C{x+15},170 {x-15},210 {x+5},260"/>' for x in (-120, -60, 0, 60, 120))
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#151018 50%,#07090F)"></div>
<div id="c-1" class="abs bebas ink shadow" style="top:316px;font-size:110px">SAINT LOUIS</div>
<div id="c-s" class="abs" style="top:440px;font-family:MontMD;font-size:34px;color:#C9CED6">lavando roupa para fora</div>
<svg id="c-svg" class="line" viewBox="-180 -40 360 320" width="460" style="position:absolute;left:310px;top:530px;overflow:visible" stroke="#F9FAFB" stroke-width="5">
 <path pathLength="1" d="M-170,-30 L170,-30 L170,0 L-170,0 Z"/>{teeth}{hairs}</svg>
<div id="c-2" class="abs bebas gold shadow" style="top:960px;font-size:96px">O CABELO COMEÇA A CAIR</div>'''
    j = (blur_in("#c-1", a + .05) + blur_in("#c-s", a + .3) + draw("#c-svg > :not(.hr)", a + .3, 1.0, .03) +
         f'tl.fromTo("#c-svg .hr",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.6,stagger:.08,ease:"power2.in"}},{tc-.3:.3f});' +
         blur_in("#c-2", tc - .1))
    return h, j

# 7 — vendedora de Annie Malone (Poro), c. 1904
def s_malone(c):
    a = c.a; tn = c.wt("Annie", a); tg = c.wt("negócio", tn)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#14110A 50%,#07090F)"></div>
<div id="m-t" class="abs bebas ink shadow" style="top:316px;font-size:110px">VIRA VENDEDORA</div>
<div style="position:absolute;left:150px;top:480px;width:708px;rotate:1.5deg"><div id="m-card" class="card" style="position:relative;padding:32px 42px 30px">
 <div class="meta">SAINT LOUIS · c. 1904</div><hr>
 <div style="font-family:MontXB;font-size:32px">PRODUTOS PARA CABELO DE</div>
 <div class="bebas" style="font-size:118px;line-height:1.05;margin-top:10px;color:#1B1F27">ANNIE MALONE</div>
 <div class="meta" style="margin-top:6px">EMPRESA PORO · VENDA DE PORTA EM PORTA</div></div></div>
<div id="m-2" class="abs bebas gold" style="top:930px;font-size:80px">E APRENDE O NEGÓCIO</div>'''
    j = (blur_in("#m-t", a + .05) + rise("#m-card", tn - .4, 120, .7) + blur_in("#m-2", tg - .5))
    return h, j

# 8 — 1905, Denver: a própria fórmula; nasce o nome, letra a letra
def s_nome(c):
    a = c.a; tf = c.wt("fórmula", a); tn = c.wt("Nasce", tf)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.3"></div>
<div id="w-y" class="abs bebas ink shadow" style="top:316px;font-size:150px"><span id="w-c">1900</span> · DENVER</div>
{jar_svg("w-jar", 200, 440, 500)}
<div id="w-f" class="lbl" style="left:120px;top:740px;width:768px;font-size:54px">SUA PRÓPRIA FÓRMULA</div>
<div id="w-n" class="abs bebas gold shadow" style="top:830px;font-size:112px;white-space:nowrap">{letters("MADAM C. J. WALKER")}</div>
<div id="w-ft" class="foot" style="top:1010px">Nome adotado ao se casar com Charles Joseph Walker (1906)</div>'''
    j = (counter("w-c", 1900, 1905, a + .05, .9) + draw("#w-jar *", a + .4, 1.0, .1) + blur_in("#w-f", tf - .4) +
         f'tl.fromTo("#w-n .lt",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.25,stagger:.05,ease:"expo.out"}},{tn+.2:.3f});' +
         blur_in("#w-ft", tn + 1.2))
    return h, j

# 9 — re-gancho: a tela escurece, VIRA em laranja
def s_vira(c):
    a = c.a; tv = c.wt("vira", a)
    h = f'''<div class="bg" style="background:#030407"></div>
<div id="v-1" class="abs bebas ink" style="top:540px;font-size:96px">MAS AQUI A HISTÓRIA</div>
<div id="v-2" class="abs bebas orange shadow" style="top:660px;font-size:250px">VIRA</div>'''
    j = (blur_in("#v-1", a + .05, .25) +
         f'tl.fromTo("#v-2",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tv-.15:.3f});')
    return h, j

# 10 — clímax: a tarja sai — AS VENDEDORAS
def s_revela(c):
    a = c.a; tcr = c.wt("creme", a); tv = c.wt("vendedoras", tcr)
    x = '<path class="xx" pathLength="1" stroke="#9CA3AF" stroke-width="8" d="M-110,-110 L110,130 M110,-110 L-110,130"/>'
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#1A120A 50%,#07090F)"></div>
{dossie("z", 330)}
{jar_svg("z-jar", 170, 455, 720, stroke="#6B7280", extra=x)}
<div id="z-c" class="abs bebas" style="top:930px;font-size:64px;color:#C9CED6">NÃO ERA O CREME</div>'''
    j = (rise("#z-card", a + .05, 50, .5) + draw("#z-jar > :not(.xx)", a + .2, .8, .1) + blur_in("#z-c", tcr - .5) +
         draw("#z-jar .xx", tcr - .1, .3, .1) +
         f'tl.to("#z-bar",{{scaleX:0,duration:.45,ease:"power3.in"}},{tv-.5:.3f});' +
         f'tl.fromTo("#z-val",{{color:"#1B1F27"}},{{color:"#C2410C",duration:.3}},{tv-.05:.3f});')
    return h, j

# 11 — o exército: milhares de agentes Walker; contador até 25 mil
def s_agentes(c):
    a = c.a; tg = c.wt("Guinness", a); tc = c.wt("cinco", tg)
    dots = "".join(f'<div class="ag" style="position:absolute;left:{170 + (k % 14) * 50}px;top:{560 + (k // 14) * 50}px;width:26px;height:26px;border-radius:50%;background:#F9FAFB"></div>' for k in range(14 * 6))
    h = f'''<div class="bg"></div>
<div id="a-t" class="abs bebas ink shadow" style="top:316px;font-size:110px">AGENTES WALKER</div>
<div id="a-s" class="abs" style="top:445px;font-family:MontMD;font-size:34px;color:#C9CED6">vendendo de porta em porta</div>
{dots}
<div id="a-n" class="abs bebas gold shadow" style="top:860px;font-size:150px">~<span id="a-c">0</span></div>
<div id="a-f" class="foot" style="top:1020px">Número do Guinness. Outras fontes vão de 2 mil a 40 mil.</div>'''
    j = (blur_in("#a-t", a + .05) + blur_in("#a-s", a + .3) +
         f'tl.fromTo(".ag",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.25,stagger:{{each:.025,from:"center"}},ease:"back.out(2)"}},{a+.4:.3f});' +
         blur_in("#a-n", tg) + counter("a-c", 0, 25000, tg, tc - tg + .8, 'Math.round(o.v).toLocaleString("pt-BR")') +
         blur_in("#a-f", tc + .4))
    return h, j

# 12 — o império: fábrica (Indianápolis, 1910), escolas (Pittsburgh, 1908), mansão (Villa Lewaro, NY)
def s_imperio(c):
    a = c.a; te = c.wt("escolas", a); tm = c.wt("mansão", te)
    fab = '<path pathLength="1" d="M0,200 L0,80 L60,40 L60,80 L120,40 L120,80 L180,40 L180,200 Z M140,40 L140,-20 L165,-20 L165,40"/>'
    esc = '<path pathLength="1" d="M0,200 L0,80 L90,20 L180,80 L180,200 Z M70,200 L70,130 L110,130 L110,200 M60,85 L120,85"/>'
    man = '<path pathLength="1" d="M0,200 L0,90 L180,90 L180,200 Z M-10,90 L90,30 L190,90 M30,200 L30,120 M70,200 L70,120 M110,200 L110,120 M150,200 L150,120"/>'
    def icon(id_, d, left):
        return f'<svg id="{id_}" class="line" viewBox="-20 -30 220 240" width="210" style="position:absolute;left:{left}px;top:480px;overflow:visible" stroke="#F9FAFB" stroke-width="5">{d}</svg>'
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div><div class="grid" style="opacity:.25"></div>
<div id="e-t" class="abs bebas ink shadow" style="top:316px;font-size:110px">O <span class="gold">IMPÉRIO</span></div>
{icon("e-1", fab, 135)}{icon("e-2", esc, 435)}{icon("e-3", man, 735)}
<div id="e-l1" class="lbl" style="left:120px;top:740px;width:250px;font-size:50px;color:#F9FAFB;line-height:1.1">FÁBRICA<br><span style="font-size:36px;color:#C9CED6">1910</span></div>
<div id="e-l2" class="lbl" style="left:415px;top:740px;width:250px;font-size:50px;color:#F9FAFB;line-height:1.1">ESCOLAS<br><span style="font-size:36px;color:#C9CED6">1908</span></div>
<div id="e-l3" class="lbl" style="left:690px;top:740px;width:250px;font-size:50px;color:#F9FAFB;line-height:1.1">MANSÃO<br><span style="font-size:36px;color:#C9CED6">NOVA YORK</span></div>
<div id="e-f" class="foot" style="top:960px">Villa Lewaro, em Irvington, no estado de Nova York</div>'''
    j = (blur_in("#e-t", a + .05) + draw("#e-1 *", a + .1, .9) + blur_in("#e-l1", a + .3) +
         draw("#e-2 *", te - .3, .9) + blur_in("#e-l2", te - .1) + draw("#e-3 *", tm - .3, .9) + blur_in("#e-l3", tm - .1) +
         blur_in("#e-f", tm + .5))
    return h, j

# 13 — 1919: a fortuna estimada em mais de US$ 1 milhão
def s_fortuna(c):
    a = c.a; tf = c.wt("fortuna", a); tm = c.wt("milhão", tf)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="o-y" class="abs bebas ink" style="top:316px;font-size:150px">1919</div>
<div id="o-s" class="abs" style="top:480px;font-family:MontMD;font-size:36px;color:#C9CED6">ela morre aos 51 anos</div>
<div id="o-p" class="abs bebas ink" style="top:600px;font-size:70px">FORTUNA ESTIMADA EM MAIS DE</div>
<div id="o-n" class="abs bebas gold shadow" style="top:690px;font-size:150px;white-space:nowrap">US$ <span id="o-c">0</span></div>
<div id="o-f" class="foot" style="top:960px">Estimativa do Guinness. Em vida, ela negava ser milionária.</div>'''
    j = (blur_in("#o-y", a + .05) + blur_in("#o-s", a + .4) + blur_in("#o-p", tf - .1) + blur_in("#o-n", tf + .1) +
         counter("o-c", 0, 1000000, tf + .1, tm - tf + .2, 'Math.round(o.v).toLocaleString("pt-BR")') + blur_in("#o-f", tm + .5))
    return h, j

# 14 — frase-síntese
def s_sintese(c):
    a = c.a; tv = c.wt("Vendeu", a)
    w1 = "".join(f'<span class="wd">{w}</span>' for w in "ELA NÃO VENDEU SÓ UM CREME".split())
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="y-1" class="abs bebas ink" style="top:430px;font-size:100px;line-height:1">{w1}</div>
<div id="y-2" class="abs bebas gold shadow" style="top:640px;font-size:150px;line-height:1">VENDEU UMA SAÍDA</div>'''
    j = (f'tl.fromTo("#y-1 .wd",{{color:"#4B5563"}},{{color:"#F9FAFB",duration:.1,stagger:.12}},{a+.05:.3f});' +
         f'tl.fromTo("#y-2",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:.45,ease:"expo.out"}},{tv-.1:.3f});')
    return h, j

# 15 — pergunta + assinatura
def s_final(c):
    a = c.a; to = c.wt("ou", a + .5)
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="q-1" class="abs bebas ink" style="top:400px;font-size:110px;line-height:1">UM PRODUTO</div>
<div id="q-2" class="abs bebas" style="top:520px;font-size:70px;color:#C9CED6">OU</div>
<div id="q-3" class="abs bebas gold shadow" style="top:600px;font-size:100px;line-height:1">UM EXÉRCITO DE VENDEDORAS?</div>
<div id="q-s" class="abs bebas" style="top:1010px;font-size:44px;letter-spacing:10px;color:#C9CED6">IMPÉRIO DE IDEIAS</div>'''
    j = (blur_in("#q-1", a + .3) + blur_in("#q-2", to - .1) + rise("#q-3", to + .3, 50, .5) + blur_in("#q-s", c.L[15][1] + .3, .3))
    return h, j

SCENES = [s_hook, s_tina, s_teaser, s_nasce, s_idades, s_cabelo, s_malone, s_nome, s_vira, s_revela, s_agentes, s_imperio, s_fortuna, s_sintese, s_final]
