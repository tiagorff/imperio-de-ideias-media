# EP10 — Nokia: do papel ao celular (e a queda). Motor HyperFrames, estrutura do EP09 / exemplo_ep05.py.
# Conteúdo entre y 300 e 1090; legenda em 1140. Um destaque dourado por tela; laranja só na virada (cena 9) e no clímax (cena 11).

CHAPTERS = [(1, 2, "PRÓLOGO", "1865 — 2013"), (3, 5, "01  PAPEL E BORRACHA", "1865 — 1991"), (6, 8, "02  A RAINHA", "1992 — 2007"),
            (9, 11, "03  A PLATAFORMA", "2007 — 2011"), (12, 15, "04  A VENDA", "2013")]

CHUNKS = {
 1: [("A *Nokia*,", 2), ("rainha dos celulares,", 3), ("começou fazendo *papel*.", 3)],
 2: [("E a *frase*", 3), ("da sua queda", 3), ("veio do próprio chefe.", 4)],
 3: [("Finlândia,", 1), ("*1865*:", 6), ("nasce uma fábrica", 3), ("de celulose.", 2)],
 4: [("Em *1967*,", 4), ("se funde com fábricas", 4), ("de borracha e cabos.", 4)],
 5: [("Botas, pneus,", 2), ("cabos, televisores.", 2), ("Até que vêm", 3), ("os *prejuízos*.", 2)],
 6: [("Em *1992*,", 4), ("Jorma Ollila", 2), ("aposta tudo em telefones.", 4)],
 7: [("Em 1998,", 4), ("a Nokia passa", 3), ("a Motorola:", 2), ("*número 1* do mundo.", 4)],
 8: [("Em 2007,", 5), ("tem uns *40%*", 5), ("do mercado.", 2)],
 9: [("Mas aqui a história", 4), ("*vira*.", 1), ("Chega o iPhone.", 3)],
 10: [("Em 2011,", 5), ("vaza um *memorando*", 3), ("do novo chefe,", 3), ("Stephen Elop.", 2)],
 11: [("A frase:", 2), ("estamos numa", 2), ("*plataforma em chamas*.", 3)],
 12: [("Em 2013,", 5), ("vende os celulares", 3), ("à *Microsoft*.", 2)],
 13: [("Num negócio de", 3), ("*5,4 bilhões*", 4), ("de euros.", 2)],
 14: [("Ela já trocou", 3), ("de negócio uma vez.", 4), ("Não viu a hora", 4), ("da *segunda troca*.", 3)],
 15: [("Que gigante de hoje", 4), ("está numa", 2), ("*plataforma em chamas*?", 3)],
}

CSS = """
.line *{fill:none;stroke-linecap:round;stroke-linejoin:round}
.stamp{position:absolute;border:8px solid var(--ink);border-radius:10px;color:var(--ink);font-family:Bebas;font-size:100px;letter-spacing:6px;padding:0 26px;line-height:1.05;white-space:nowrap}
.lt,.wd{display:inline-block;white-space:pre}
.wd{margin:0 .12em}
.card .meta{font-size:28px;letter-spacing:2px}
.foot{position:absolute;left:120px;width:768px;text-align:center;font-family:MontMD;font-size:28px;color:#C9CED6;letter-spacing:1px}
.lbl{position:absolute;font-family:Bebas;letter-spacing:3px;color:#C9CED6;text-align:center}
.box{position:absolute;border:5px solid #F9FAFB;border-radius:10px;font-family:Bebas;font-size:50px;letter-spacing:3px;color:#F9FAFB;text-align:center;line-height:96px;height:96px;background:#0B0D12}
.bar{position:absolute;height:64px;border-radius:6px;transform-origin:left center}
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

QUOTE = "ESTAMOS NUMA PLATAFORMA EM CHAMAS"

def memo(pre, top, rot=-1.5, extra=""):
    # memorando do loop aberto: a frase fica sob a tarja até o clímax (cena 11)
    ig = "data-layout-ignore" if pre != "z" else ""
    return f'''<div style="position:absolute;left:150px;top:{top}px;width:708px;rotate:{rot}deg"><div id="{pre}-card" data-layout-allow-overlap class="card" style="position:relative;height:340px;padding:28px 40px">
  <div class="meta">MEMORANDO INTERNO · NOKIA · FEV. 2011</div><hr>
  <div style="font-family:MontXB;font-size:32px">DE: STEPHEN ELOP, PRESIDENTE</div>
  <div style="position:relative;height:140px;margin-top:22px"><div id="{pre}-val" {ig} class="bebas" style="font-size:64px;line-height:1;position:absolute;top:6px;left:0;width:628px;color:#1B1F27">{QUOTE}</div>
  <div id="{pre}-bar" class="redact" style="left:-6px;top:-4px;width:640px;height:140px"></div></div>
{extra}</div></div>'''

# traço técnico: fábrica de celulose à beira do rio
MILL = ('<path pathLength="1" d="M-200,120 L-200,0 L-120,-50 L-120,0 L-40,-50 L-40,0 L40,-50 L40,120 Z"/>'
        '<path pathLength="1" d="M60,120 L60,-20 L200,-20 L200,120"/>'
        '<path pathLength="1" d="M120,-20 L120,-150 L150,-150 L150,-20"/>'
        '<path pathLength="1" d="M-160,40 L-130,40 L-130,80 L-160,80 Z M-80,40 L-50,40 L-50,80 L-80,80 Z"/>'
        '<path pathLength="1" d="M-260,160 C-200,140 -140,180 -80,160 C-20,140 40,180 100,160 C160,140 220,180 260,160"/>'
        '<path pathLength="1" d="M-240,200 C-180,180 -120,220 -60,200 C0,180 60,220 120,200 C180,180 220,210 250,200"/>')

# celular "barra" (anos 90) e smartphone de tela inteira
BAR_PHONE = ('<path pathLength="1" d="M-60,-160 C-60,-180 60,-180 60,-160 L60,160 C60,180 -60,180 -60,160 Z"/>'
             '<path pathLength="1" d="M-40,-130 L40,-130 L40,-40 L-40,-40 Z"/>'
             + "".join(f'<path pathLength="1" d="M{x - 10},{y} L{x + 10},{y}"/>' for y in (20, 55, 90, 125) for x in (-30, 0, 30)))
TOUCH = ('<path pathLength="1" d="M-80,-170 C-80,-190 -60,-200 -40,-200 L40,-200 C60,-200 80,-190 80,-170 L80,170 C80,190 60,200 40,200 L-40,200 C-60,200 -80,190 -80,170 Z"/>'
         '<path pathLength="1" d="M-66,-160 L66,-160 L66,150 L-66,150 Z"/><circle pathLength="1" cx="0" cy="176" r="12"/>')

# 1 — capa e gancho: NOKIA + "começou fazendo papel" + memorando tarjado, já no quadro 0
def s_hook(c):
    a = c.a; tp = c.wt("papel", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.2"></div>
<div id="h-m" class="abs bebas ink shadow" style="top:310px;font-size:230px;line-height:1;letter-spacing:.08em">NOKIA</div>
<div id="h-1" class="abs bebas ink shadow" style="top:520px;font-size:74px;line-height:1;white-space:nowrap">A RAINHA DOS CELULARES</div>
<div id="h-2" class="abs bebas gold shadow" style="top:612px;font-size:90px;line-height:1;white-space:nowrap">COMEÇOU FAZENDO PAPEL</div>
<div style="position:absolute;left:170px;top:770px;width:668px;rotate:-3deg">
  <div id="h-tag" style="background:#0B0D12;border:5px solid var(--ink);border-radius:10px;padding:20px 30px 16px;text-align:center">
    <div style="font-family:MontXB;font-size:30px;letter-spacing:3px;color:var(--ink)">A FRASE DA QUEDA</div>
    <div style="position:relative;height:92px;margin-top:8px"><div class="redact" style="left:30px;top:4px;width:540px;height:84px;background:#2A303B"></div></div>
  </div>
</div>'''
    j = (f'tl.fromTo("#h-tag",{{y:14}},{{y:0,duration:.6,ease:"expo.out"}},0.05);' +
         f'tl.fromTo("#h-2",{{scale:1.06}},{{scale:1,duration:.4,ease:"expo.out"}},{tp-.2:.3f});')
    return h, j

# 2 — loop aberto: o memorando com a frase tarjada
def s_teaser(c):
    a = c.a; tc = c.wt("chefe", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="t-1" class="abs bebas ink shadow" style="top:316px;font-size:110px">A FRASE DA QUEDA</div>
{memo("t", 480)}
<div style="position:absolute;left:300px;top:930px;rotate:-4deg"><div id="t-st" class="stamp" style="font-size:66px;background:#0B0D12">VEIO DO CHEFE</div></div>'''
    j = (blur_in("#t-1", a + .05) + rise("#t-card", a + .15, 90, .7) + stamp_in("#t-st", tc - .15, 1.5))
    return h, j

# 3 — 1865, Finlândia: a fábrica de celulose se desenha
def s_1865(c):
    a = c.a; tm = c.wt("mil", a); tf = c.wt("fábrica", tm)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div><div class="grid" style="opacity:.3"></div>
<div id="n-l" class="abs bebas ink shadow" style="top:316px;font-size:90px">FINLÂNDIA</div>
<div id="n-y" class="abs bebas gold shadow" style="top:410px;font-size:200px"><span id="n-c">1850</span></div>
<svg id="n-svg" class="line" viewBox="-270 -160 540 380" width="560" style="position:absolute;left:260px;top:640px;overflow:visible" stroke="#F9FAFB" stroke-width="5">{MILL}</svg>
<div id="n-f" class="foot" style="top:1050px">Fundada por Fredrik Idestam, perto de Tampere</div>'''
    j = (blur_in("#n-l", a + .05) + blur_in("#n-y", tm - .2) + counter("n-c", 1850, 1865, tm - .2, 1.4) +
         draw("#n-svg *", tm + .4, 1.6, .08) + blur_in("#n-f", tm + .9))
    return h, j

# 4 — 1967: papel + borracha + cabos = Nokia
def s_fusao(c):
    a = c.a; tb = c.wt("borracha", a); tc = c.wt("cabos", tb)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div>
<div id="f-y" class="abs bebas ink shadow" style="top:316px;font-size:150px"><span id="f-c">1950</span></div>
<div id="f-1" class="box" style="left:120px;top:520px;width:230px">PAPEL</div>
<div id="f-2" class="box" style="left:389px;top:520px;width:230px">BORRACHA</div>
<div id="f-3" class="box" style="left:658px;top:520px;width:230px">CABOS</div>
<svg id="f-ln" class="line" viewBox="0 0 768 160" width="768" style="position:absolute;left:120px;top:630px;overflow:visible" stroke="#6B7280" stroke-width="5">
 <path pathLength="1" d="M115,0 L115,60 L384,60 M384,0 L384,140 M653,0 L653,60 L384,60"/></svg>
<div id="f-n" class="abs bebas gold shadow" style="top:790px;font-size:170px;letter-spacing:.08em">NOKIA</div>
<div id="f-f" class="foot" style="top:990px">Nokia Ab, Finnish Rubber Works e Finnish Cable Works</div>'''
    j = (blur_in("#f-y", a + .05) + counter("f-c", 1950, 1967, a + .05, 1.0) + rise("#f-1", a + .4, 40, .5) +
         rise("#f-2", tb - .3, 40, .5) + rise("#f-3", tb + .25, 40, .5) + draw("#f-ln *", tb + .5, .6) +
         f'tl.fromTo("#f-n",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tb+.8:.3f});' + blur_in("#f-f", tb + 1.1))
    return h, j

# 5 — botas, pneus, cabos, televisores… e os prejuízos
def s_produtos(c):
    a = c.a; tp = c.wt("pneus", a); tc = c.wt("cabos", tp); tt = c.wt("televisores", tc); tj = c.wt("prejuízos", tt)
    boot = '<path pathLength="1" d="M-40,-90 L20,-90 L20,40 L70,60 C90,70 90,90 70,90 L-40,90 Z"/>'
    tire = '<circle pathLength="1" cx="0" cy="0" r="85"/><circle pathLength="1" cx="0" cy="0" r="40"/>'
    cable = '<path pathLength="1" d="M-80,60 C-80,-80 80,-80 80,0 C80,60 -40,60 -40,0 C-40,-40 40,-40 40,0"/>'
    tv = '<path pathLength="1" d="M-85,-60 L85,-60 L85,70 L-85,70 Z M-65,-40 L65,-40 L65,50 L-65,50 Z M-30,-60 L-60,-100 M30,-60 L60,-100"/>'
    def ic(id_, d, left, top):
        return f'<svg id="{id_}" class="line" viewBox="-100 -110 200 210" width="200" style="position:absolute;left:{left}px;top:{top}px;overflow:visible" stroke="#F9FAFB" stroke-width="6">{d}</svg>'
    h = f'''<div class="bg"></div>
{ic("p-1", boot, 200, 320)}{ic("p-2", tire, 600, 320)}{ic("p-3", cable, 200, 600)}{ic("p-4", tv, 600, 600)}
<div id="p-l1" class="lbl" style="left:180px;top:540px;width:240px;font-size:48px">BOTAS</div>
<div id="p-l2" class="lbl" style="left:580px;top:540px;width:240px;font-size:48px">PNEUS</div>
<div id="p-l3" class="lbl" style="left:180px;top:820px;width:240px;font-size:48px">CABOS</div>
<div id="p-l4" class="lbl" style="left:580px;top:820px;width:240px;font-size:48px">TELEVISORES</div>
<div id="p-x" class="abs bebas gold shadow" style="top:920px;font-size:120px">PREJUÍZOS</div>'''
    j = (draw("#p-1 *", a + .05, .6) + blur_in("#p-l1", a + .2) + draw("#p-2 *", tp - .2, .6) + blur_in("#p-l2", tp) +
         draw("#p-3 *", tc - .2, .6) + blur_in("#p-l3", tc) + draw("#p-4 *", tt - .2, .6) + blur_in("#p-l4", tt) +
         f'tl.to("#p-1,#p-2,#p-3,#p-4",{{opacity:.3,duration:.4,ease:"power2.inOut"}},{tj-.4:.3f});' +
         f'tl.fromTo("#p-x",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:.35,ease:"power3.in"}},{tj-.1:.3f});')
    return h, j

# 6 — 1992: Jorma Ollila aposta tudo em telefones
def s_ollila(c):
    a = c.a; tj = c.wt("Jorma", a); tt = c.wt("telefones", tj)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.25"></div>
<div id="o-y" class="abs bebas gold shadow" style="top:316px;font-size:150px">1992</div>
<div id="o-n" class="abs bebas ink shadow" style="top:480px;font-size:110px">{letters("JORMA OLLILA")}</div>
<div id="o-s" class="abs" style="top:600px;font-family:MontMD;font-size:34px;color:#C9CED6">novo presidente da Nokia</div>
<svg id="o-ph" class="line" viewBox="-80 -190 160 380" width="150" style="position:absolute;left:465px;top:680px;overflow:visible" stroke="#F9FAFB" stroke-width="6">{BAR_PHONE}</svg>
<div id="o-t" class="abs bebas ink" style="top:1050px;font-size:64px">TUDO EM TELEFONES</div>'''
    j = (blur_in("#o-y", a + .05) +
         f'tl.fromTo("#o-n .lt",{{opacity:.15,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.04}},{tj-.1:.3f});' +
         blur_in("#o-s", tj + .5) + draw("#o-ph *", tj + .6, 1.0, .03) + blur_in("#o-t", tt - .2))
    return h, j

# 7 — 1998: a Nokia passa a Motorola (Gartner Dataquest)
def s_motorola(c):
    a = c.a; tm = c.wt("Motorola", a); tn = c.wt("número", tm)
    h = f'''<div class="bg"></div>
<div id="m-y" class="abs bebas ink shadow" style="top:316px;font-size:150px">1998</div>
<div id="m-l1" class="lbl" style="left:120px;top:540px;width:250px;font-size:56px;text-align:left;color:#F9FAFB">NOKIA</div>
<div id="m-b1" class="bar" style="left:330px;top:530px;width:530px;background:#FBBF24"></div>
<div id="m-l2" class="lbl" style="left:120px;top:660px;width:250px;font-size:56px;text-align:left">MOTOROLA</div>
<div id="m-b2" class="bar" style="left:330px;top:650px;width:440px;background:#4B5563"></div>
<div id="m-n" class="abs bebas gold shadow" style="top:790px;font-size:130px">Nº 1 DO MUNDO</div>
<div id="m-f" class="foot" style="top:960px">22,9% das vendas mundiais em 1998 (Gartner)</div>'''
    j = (blur_in("#m-y", a + .05) + blur_in("#m-l1,#m-l2", a + .3) +
         f'tl.fromTo("#m-b2",{{scaleX:.3}},{{scaleX:1,duration:1.6,ease:"power2.out"}},{a+.3:.3f});' +
         f'tl.fromTo("#m-b1",{{scaleX:.2}},{{scaleX:1,duration:1.9,ease:"power2.inOut"}},{a+.3:.3f});' +
         rise("#m-n", tn - .15, 50, .5) + blur_in("#m-f", a + 1.0))
    return h, j

# 8 — 2007: cerca de 40% do mercado (anel que se desenha + contador)
def s_40(c):
    a = c.a; tq = c.wt("quarenta", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="q-y" class="abs bebas ink shadow" style="top:316px;font-size:150px">2007</div>
<svg id="q-r" viewBox="-150 -150 300 300" width="420" style="position:absolute;left:330px;top:480px;overflow:visible;rotate:-90deg">
 <circle cx="0" cy="0" r="120" fill="none" stroke="#374151" stroke-width="34"/>
 <circle id="q-arc" pathLength="1" cx="0" cy="0" r="120" fill="none" stroke="#FBBF24" stroke-width="34" stroke-dasharray="0.4 1" stroke-dashoffset="0.4"/></svg>
<div id="q-n" class="abs bebas gold shadow" style="top:620px;font-size:140px">~<span id="q-c">0</span>%</div>
<div id="q-l" class="abs bebas ink" style="top:950px;font-size:64px">DO MERCADO DE CELULARES</div>'''
    j = (blur_in("#q-y", a + .05) + f'tl.to("#q-arc",{{strokeDashoffset:0,duration:1.2,ease:"power2.out"}},{tq-.3:.3f});' +
         counter("q-c", 0, 40, tq - .3, 1.2) + blur_in("#q-l", tq + .4))
    return h, j

# 9 — re-gancho: a tela escurece, VIRA em laranja; chega o iPhone
def s_vira(c):
    a = c.a; tv = c.wt("vira", a); ti = c.wt("Chega", tv)
    h = f'''<div class="bg" style="background:#030407"></div>
<div id="v-w" style="position:absolute;inset:0">
<div id="v-1" class="abs bebas ink" style="top:420px;font-size:96px">MAS AQUI A HISTÓRIA</div>
<div id="v-2" class="abs bebas orange shadow" style="top:540px;font-size:250px">VIRA</div></div>
<svg id="v-ph" class="line" viewBox="-100 -210 200 420" width="200" style="position:absolute;left:440px;top:420px;overflow:visible" stroke="#F9FAFB" stroke-width="5">{TOUCH}</svg>
<div id="v-i" class="abs bebas ink shadow" style="top:900px;font-size:80px">CHEGA O IPHONE · 2007</div>'''
    j = (blur_in("#v-1", a + .05, .25) +
         f'tl.fromTo("#v-2",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tv-.15:.3f});' +
         f'tl.to("#v-w",{{opacity:0,duration:.2,ease:"power3.in"}},{ti-.35:.3f});' +
         draw("#v-ph *", ti - .3, .7, .08) + blur_in("#v-i", ti - .1))
    return h, j

# 10 — 2011: o memorando vaza
def s_vaza(c):
    a = c.a; tm = c.wt("memorando", a); te = c.wt("Stephen", tm)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="z0-y" class="abs bebas ink shadow" style="top:316px;font-size:130px">2011</div>
{memo("w", 480, 1.5)}
<div style="position:absolute;left:520px;top:930px;rotate:5deg"><div id="w-st" class="stamp" style="font-size:80px;background:#0B0D12">VAZOU</div></div>'''
    j = (blur_in("#z0-y", a + .05) + rise("#w-card", tm - .3, 140, .7) + stamp_in("#w-st", te - .1, 1.6))
    return h, j

# 11 — clímax: a tarja sai — ESTAMOS NUMA PLATAFORMA EM CHAMAS
def s_revela(c):
    a = c.a; te = c.wt("estamos", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#2A0F06 55%,#07090F)"></div>
{memo("z", 380, -1)}
<div id="z-f" class="foot" style="top:860px">Memorando de Stephen Elop, fev. 2011 (tradução livre)</div>'''
    j = (f'tl.fromTo("#z-card",{{scale:1.04}},{{scale:1,duration:.4,ease:"expo.out"}},{a+.05:.3f});' +
         f'tl.to("#z-bar",{{scaleX:0,duration:.45,ease:"power3.in"}},{te-.35:.3f});' +
         f'tl.fromTo("#z-val",{{color:"#1B1F27"}},{{color:"#C2410C",duration:.3}},{te+.15:.3f});' + blur_in("#z-f", te - .1))
    return h, j

# 12 — 2013: os celulares vão para a Microsoft
def s_venda(c):
    a = c.a; tc = c.wt("celulares", a); tm = c.wt("Microsoft", tc)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div>
<div id="v2-y" class="abs bebas ink shadow" style="top:316px;font-size:150px">2013</div>
<div id="v2-a" class="box" style="left:120px;top:560px;width:300px">NOKIA</div>
<svg id="v2-ar" class="line" viewBox="0 0 160 60" width="160" style="position:absolute;left:424px;top:578px;overflow:visible" stroke="#FBBF24" stroke-width="7">
 <path pathLength="1" d="M5,30 L150,30 M120,5 L150,30 L120,55"/></svg>
<div id="v2-b" class="box" style="left:588px;top:560px;width:300px">MICROSOFT</div>
<div id="v2-l" class="abs bebas gold" style="top:720px;font-size:80px">A DIVISÃO DE CELULARES</div>'''
    j = (blur_in("#v2-y", a + .05) + rise("#v2-a", a + .2, 40, .5) + blur_in("#v2-l", tc - .1) +
         draw("#v2-ar *", tm - .5, .5) + rise("#v2-b", tm - .2, 40, .5))
    return h, j

# 13 — € 5,44 bilhões (Microsoft, 3/9/2013)
def s_valor(c):
    a = c.a; tc = c.wt("cinco", a); tb = c.wt("bilhões", tc)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#17110A 50%,#07090F)"></div>
<div id="e-p" class="abs bebas ink" style="top:400px;font-size:80px">UM NEGÓCIO DE</div>
<div id="e-n" class="abs bebas gold shadow" style="top:500px;font-size:190px;white-space:nowrap">€ <span id="e-c">0,00</span></div>
<div id="e-b" class="abs bebas ink" style="top:700px;font-size:90px">BILHÕES</div>
<div id="e-f" class="foot" style="top:880px">€ 3,79 bi pela divisão + € 1,65 bi em patentes</div>'''
    j = (blur_in("#e-p", a + .05) + blur_in("#e-n", tc - .2) +
         counter("e-c", 0, 5.44, tc - .2, tb - tc + .4, 'o.v.toFixed(2).replace(".",",")') + blur_in("#e-b", tb - .1) + blur_in("#e-f", tc + .2))
    return h, j

# 14 — frase-síntese: papel → telefones → ?
def s_sintese(c):
    a = c.a; tn = c.wt("Não", a + .5)
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="y-t" class="abs bebas" style="top:330px;font-size:50px;white-space:nowrap;color:#C9CED6">PAPEL → BORRACHA → CELULARES → ?</div>
<div id="y-1" class="abs bebas ink" style="top:440px;font-size:90px;line-height:1">JÁ TROCOU DE NEGÓCIO UMA VEZ</div>
<div id="y-2" class="abs bebas gold shadow" style="top:720px;font-size:130px;line-height:1">NÃO VIU A SEGUNDA TROCA</div>
<div id="y-f" class="foot" style="top:1000px">A Nokia sobreviveu: hoje faz equipamentos de rede.</div>'''
    j = (blur_in("#y-t", a + .05) + rise("#y-1", a + .2, 50, .5) +
         f'tl.fromTo("#y-2",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:.45,ease:"expo.out"}},{tn-.1:.3f});' + blur_in("#y-f", a + .8))
    return h, j

# 15 — pergunta + assinatura
def s_final(c):
    a = c.a; tp = c.wt("plataforma", a + .5)
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="q2-1" class="abs bebas ink" style="top:400px;font-size:90px;line-height:1;white-space:nowrap">QUE GIGANTE DE HOJE</div>
<div id="q2-2" class="abs bebas gold shadow" style="top:520px;font-size:120px;line-height:1">ESTÁ EM CHAMAS?</div>
<div id="q2-s" class="abs bebas" style="top:1010px;font-size:44px;letter-spacing:10px;color:#C9CED6">IMPÉRIO DE IDEIAS</div>'''
    j = (blur_in("#q2-1", a + .15) + rise("#q2-2", tp - .2, 50, .5) + blur_in("#q2-s", tp + .2, .3))
    return h, j

SCENES = [s_hook, s_teaser, s_1865, s_fusao, s_produtos, s_ollila, s_motorola, s_40, s_vira, s_vaza, s_revela, s_venda, s_valor, s_sintese, s_final]
