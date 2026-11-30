# EP08 — Fordlândia (motor HyperFrames). Estrutura de operacao/motor-hf/exemplo_ep05.py / EP07.
# Conteúdo entre y 300 e 1090; legenda em 1140. Um destaque dourado por tela; laranja só na virada (cena 9) e no clímax (cena 11).

CHAPTERS = [(1, 2, "PRÓLOGO", "1927 — 1945"), (3, 5, "01  O PLANO", "ANOS 20"), (6, 8, "02  A CIDADE", "1928 — 1930"),
            (9, 12, "03  A FLORESTA", "ANOS 30 — 1942"), (13, 14, "04  O DESFECHO", "1945")]

CHUNKS = {
 1: [("A *Ford* ergueu", 3), ("uma cidade americana", 3), ("na *Amazônia*.", 2), ("E Henry Ford", 3), ("*nunca foi lá*.", 3)],
 2: [("O maior inimigo", 3), ("do plano", 2), ("cabia numa *folha*.", 3)],
 3: [("Anos *20*.", 2), ("Os britânicos controlam", 3), ("a *borracha*", 2), ("e inflam o preço.", 4)],
 4: [("Ford quer", 2), ("borracha *própria*", 2), ("para seus pneus.", 3)],
 5: [("Em *1927*,", 7), ("ganha uma concessão", 3), ("no Pará:", 2), ("*1 milhão de hectares*.", 4)],
 6: [("Nasce *Fordlândia*:", 2), ("casas americanas,", 2), ("hospital, piscina,", 2), ("até golfe.", 2)],
 7: [("Regras do patrão:", 3), ("sem álcool,", 2), ("aveia no café,", 3), ("*relógio de ponto*.", 3)],
 8: [("Em *1930*,", 2), ("os trabalhadores", 2), ("se revoltam", 2), ("e quebram os *relógios*.", 4)],
 9: [("Mas o pior inimigo", 4), ("era *outro*.", 2)],
 10: [("Na mata, a seringueira", 4), ("cresce *isolada*.", 2), ("Ford planta em", 3), ("fileiras *apertadas*.", 2)],
 11: [("Um fungo,", 2), ("o *mal-das-folhas*,", 2), ("pula de árvore", 3), ("em árvore.", 2)],
 12: [("Em *1942*:", 4), ("*750 toneladas*.", 4), ("Precisava de", 2), ("*38 mil*.", 4)],
 13: [("Em *1945*,", 4), ("a Ford devolve", 3), ("tudo ao Brasil.", 3), ("Prejuízo:", 1), ("mais de *US$ 20 milhões*.", 6)],
 14: [("Dinheiro comprou a cidade.", 4), ("Não comprou a *floresta*.", 4), ("Que gigante você viu", 4), ("ignorar o *lugar*?", 3)],
}

CSS = """
.line *{fill:none;stroke-linecap:round;stroke-linejoin:round}
.stamp{position:absolute;border:8px solid var(--ink);border-radius:10px;color:var(--ink);font-family:Bebas;font-size:100px;letter-spacing:6px;padding:0 26px;line-height:1.05;white-space:nowrap}
.col{position:absolute;width:360px;text-align:center}
.lt,.wd{display:inline-block;white-space:pre}
.wd{margin:0 .12em}
.card .meta{font-size:28px;letter-spacing:2px}
.foot{position:absolute;left:120px;width:768px;text-align:center;font-family:MontMD;font-size:28px;color:#C9CED6;letter-spacing:1px}
.lbl{position:absolute;font-family:Bebas;letter-spacing:3px;color:#C9CED6;text-align:center}
.rule{position:absolute;left:150px;width:708px;height:118px;border:4px solid #4B5563;border-radius:10px;display:flex;align-items:center;justify-content:center;font-family:Bebas;font-size:78px;letter-spacing:4px;color:var(--ink);background:#0B0D12}
.bar{position:absolute;bottom:0;border-radius:6px 6px 0 0;transform-origin:bottom center}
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

LEAF = 'M0,-120 C70,-80 80,40 0,120 C-80,40 -70,-80 0,-120 Z M0,-110 L0,120 M0,-50 L40,-80 M0,-10 L48,-40 M0,30 L44,4 M0,-50 L-40,-80 M0,-10 L-48,-40 M0,30 L-44,4'

def dossie(pre, top, note="RELATÓRIO INTERNO", rot=-1.5):
    # o cartão do loop aberto: o "maior inimigo" fica sob a tarja até o clímax (cena 11)
    return f'''<div style="position:absolute;left:150px;top:{top}px;width:708px;rotate:{rot}deg"><div id="{pre}-card" data-layout-allow-overlap class="card" style="position:relative;height:420px;padding:30px 40px">
  <div class="meta">PLANTAÇÃO · RIO TAPAJÓS · PARÁ</div><hr>
  <div class="bebas" style="font-size:84px;text-align:center;letter-spacing:6px">FORDLÂNDIA</div>
  <div style="font-family:MontXB;font-size:30px;margin-top:16px">O MAIOR INIMIGO DO PLANO:</div>
  <div style="position:relative;height:104px;margin-top:14px"><div id="{pre}-val" class="bebas" style="font-size:74px;position:absolute;top:14px;white-space:nowrap">UM FUNGO DA FOLHA</div>
  <div id="{pre}-bar" class="redact" style="left:-6px;top:-8px;width:636px;height:116px"></div></div>
  <div id="{pre}-note" class="meta" style="position:absolute;right:40px;bottom:18px">{note}</div>
</div></div>'''

def tree(x, y, s=1.0):
    r = 34 * s
    return (f'<circle pathLength="1" cx="{x}" cy="{y-r-40*s:.1f}" r="{r:.1f}"/>'
            f'<path pathLength="1" d="M{x},{y-40*s:.1f} L{x},{y}"/>')

def town_svg(id_, width, left, top):
    # cidade em traço técnico: casas, caixa-d'água, hospital, chão
    p = ['<path pathLength="1" d="M-300,150 L300,150"/>']
    for k, hx in enumerate([-270, -170, -70]):
        p.append(f'<path pathLength="1" d="M{hx},150 L{hx},80 L{hx+40},45 L{hx+80},80 L{hx+80},150 M{hx+28},150 L{hx+28},112 L{hx+52},112 L{hx+52},150"/>')
    # caixa-d'água
    p.append('<path pathLength="1" d="M60,150 L80,-40 M140,150 L120,-40 M70,60 L130,60 M75,10 L125,10 M55,-40 L145,-40 L145,-110 L55,-110 Z M55,-110 L100,-140 L145,-110"/>')
    # hospital
    p.append('<path pathLength="1" d="M180,150 L180,60 L290,60 L290,150 M222,90 L248,90 M235,77 L235,103"/>')
    return (f'<svg id="{id_}" class="line" viewBox="-310 -150 620 310" width="{width}" style="position:absolute;left:{left}px;top:{top}px;overflow:visible" '
            f'stroke="#F9FAFB" stroke-width="4">{"".join(p)}</svg>')

def clock_svg(id_, size, left, top, stroke="#F9FAFB", extra=""):
    return (f'<svg id="{id_}" class="line" viewBox="-110 -110 220 220" width="{size}" style="position:absolute;left:{left}px;top:{top}px;overflow:visible" stroke="{stroke}" stroke-width="5">'
            f'<rect pathLength="1" x="-90" y="-100" width="180" height="200" rx="14"/><circle pathLength="1" cx="0" cy="-20" r="62"/>'
            f'<path pathLength="1" d="M0,-20 L0,-62 M0,-20 L30,-4 M-50,70 L50,70 M-40,86 L40,86"/>{extra}</svg>')

# 1 — capa e gancho: FORD + cidade na Amazônia + dossiê tarjado, já no quadro 0
def s_hook(c):
    a = c.a; tn = c.wt("nunca", 2)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0C1610 50%,#07090F)"></div><div class="grid" style="opacity:.22"></div>
<div id="h-m" class="abs bebas gold shadow" style="top:330px;font-size:210px;line-height:1">FORD</div>
<div id="h-1" class="abs bebas ink shadow" style="top:530px;font-size:84px;line-height:1">UMA CIDADE AMERICANA</div>
<div id="h-2" class="abs bebas ink shadow" style="top:622px;font-size:84px;line-height:1">NO MEIO DA AMAZÔNIA</div>
<div style="position:absolute;left:170px;top:745px;width:668px;rotate:-3deg">
  <div id="h-tag" style="background:#0B0D12;border:5px solid var(--ink);border-radius:10px;padding:20px 30px 16px;text-align:center">
    <div style="font-family:MontXB;font-size:30px;letter-spacing:3px;color:var(--ink)">O QUE DERRUBOU O PLANO</div>
    <div style="position:relative;height:92px;margin-top:8px"><div class="redact" style="left:60px;top:4px;width:480px;height:84px;background:#2A303B"></div></div>
  </div>
</div>
<div style="position:absolute;left:215px;top:1005px;rotate:-4deg"><div id="h-st" class="stamp" style="font-size:66px;background:#0B0D12">HENRY FORD NUNCA FOI LÁ</div></div>'''
    j = (f'tl.fromTo("#h-tag",{{y:14}},{{y:0,duration:.6,ease:"expo.out"}},0.05);' + stamp_in("#h-st", tn - .1, 1.5))
    return h, j

# 2 — loop aberto: o dossiê com a tarja + folha em traço
def s_teaser(c):
    a = c.a; tf = c.wt("folha", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0F1611 50%,#07090F)"></div>
<div id="t-1" class="abs bebas ink shadow" style="top:322px;font-size:92px">O MAIOR INIMIGO</div>
<div id="t-2" class="abs bebas gold shadow" style="top:416px;font-size:92px">CABIA NUMA FOLHA</div>
{dossie("t", 560, "CONFIDENCIAL ATÉ A VIRADA")}'''
    j = (blur_in("#t-1", a + .05) + rise("#t-card", a + .3, 90, .7) + blur_in("#t-2", tf - .2))
    return h, j

# 3 — anos 20: britânicos controlam a borracha, preço sobe (Plano Stevenson, 1922)
def s_precos(c):
    a = c.a; tb = c.wt("britânicos", a); tp = c.wt("preço", tb)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div><div class="grid"></div>
<div id="r-y" class="abs bebas ink" style="top:316px;font-size:150px">ANOS 20</div>
<div id="r-b" class="abs bebas ink" style="top:470px;font-size:70px">BRITÂNICOS CONTROLAM A <span class="gold">BORRACHA</span></div>
<svg id="r-ch" class="line" viewBox="0 0 640 380" width="640" style="position:absolute;left:220px;top:570px;overflow:visible" stroke-width="5">
 <path pathLength="1" stroke="#4B5563" d="M0,0 L0,380 L640,380"/>
 <path id="r-cv" pathLength="1" stroke="#F9FAFB" d="M10,350 L120,330 L220,300 L300,240 L380,160 L470,110 L560,40 L630,20"/>
 <path pathLength="1" stroke="#F9FAFB" d="M600,14 L632,18 L612,46"/></svg>
<div id="r-l" class="lbl" style="left:250px;top:590px;width:300px;font-size:48px;text-align:left">PREÇO</div>
<div id="r-f" class="foot" style="top:1000px">Plano Stevenson (1922): produção limitada para subir o preço</div>'''
    j = (blur_in("#r-y", a + .05) + blur_in("#r-b", tb - .15) + draw("#r-ch path", tb + .1, 1.6, .2) +
         blur_in("#r-l", tp - .3) + blur_in("#r-f", tp + .1))
    return h, j

# 4 — o pneu: Ford quer borracha própria
def s_pneu(c):
    a = c.a; tp = c.wt("própria", a); tn = c.wt("pneus", tp)
    treads = "".join(f'<path pathLength="1" d="M0,-200 L0,-165" transform="rotate({k*20})"/>' for k in range(18))
    h = f'''<div class="bg"></div>
<div id="p-1" class="abs bebas ink shadow" style="top:316px;font-size:110px">BORRACHA <span class="gold">PRÓPRIA</span></div>
<svg id="p-t" class="line" viewBox="-210 -210 420 420" width="520" style="position:absolute;left:280px;top:470px;overflow:visible" stroke="#F9FAFB" stroke-width="5">
 <circle pathLength="1" r="200"/><circle pathLength="1" r="150"/><circle pathLength="1" r="85"/><circle pathLength="1" r="22"/>{treads}</svg>
<div id="p-2" class="abs bebas ink" style="top:1010px;font-size:64px;color:#C9CED6">PARA OS PNEUS DA FORD</div>'''
    j = (f'tl.fromTo("#p-1",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{a+.05:.3f});' +
         draw("#p-t *", a + .2, 1.4, .02) +
         f'tl.fromTo("#p-t",{{rotate:-40}},{{rotate:0,duration:1.6,ease:"expo.out"}},{a+.2:.3f});' + blur_in("#p-2", tn - .2))
    return h, j

# 5 — 1927: a concessão no Pará, 1 milhão de hectares
def s_concessao(c):
    a = c.a; tg = c.wt("concessão", a); tm = c.wt("milhão", tg)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#14110A 50%,#07090F)"></div>
<div id="k-y" class="abs bebas ink shadow" style="top:316px;font-size:170px"><span id="k-c">1920</span></div>
<div style="position:absolute;left:150px;top:530px;width:708px;rotate:1.5deg"><div id="k-card" class="card" style="position:relative;padding:32px 42px 30px">
 <div class="meta">CONCESSÃO · ESTADO DO PARÁ · 1927</div><hr>
 <div class="bebas" style="font-size:66px;line-height:1">ÁREA À BEIRA DO RIO TAPAJÓS</div>
 <div class="bebas" style="font-size:120px;line-height:1.05;margin-top:14px;color:#1B1F27"><span id="k-h">0</span></div>
 <div class="meta" style="margin-top:6px">HECTARES · CERCA DE 10 MIL KM²</div></div></div>'''
    j = (counter("k-c", 1920, 1927, a + .05, 1.0) + rise("#k-card", tg - .3, 120, .7) +
         counter("k-h", 0, 1000000, tm - .3, 1.0, 'Math.round(o.v).toLocaleString("pt-BR")'))
    return h, j

# 6 — nasce Fordlândia: a cidade se desenha
def s_cidade(c):
    a = c.a; tc = c.wt("casas", a); th = c.wt("hospital", tc); tpi = c.wt("piscina", th); tg = c.wt("golfe", tpi)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.3"></div>
<div id="v-n" class="abs bebas gold shadow" style="top:316px;font-size:150px">{letters("FORDLÂNDIA")}</div>
{town_svg("v-svg", 700, 190, 500)}
<div id="v-1" class="lbl" style="left:150px;top:880px;width:240px;font-size:52px">CASAS</div>
<div id="v-2" class="lbl" style="left:400px;top:880px;width:240px;font-size:52px">HOSPITAL</div>
<div id="v-3" class="lbl" style="left:640px;top:880px;width:240px;font-size:52px">PISCINA</div>
<div id="v-4" class="abs bebas ink" style="top:960px;font-size:80px">ATÉ CAMPO DE GOLFE</div>'''
    j = (f'tl.fromTo("#v-n .lt",{{opacity:.25,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.05}},{a+.05:.3f});' +
         draw("#v-svg *", a + .3, 1.6, .05) + blur_in("#v-1", tc - .1) + blur_in("#v-2", th - .1) + blur_in("#v-3", tpi - .1) +
         f'tl.fromTo("#v-4",{{scale:1.15,opacity:0}},{{scale:1,opacity:1,duration:.3,ease:"power4.out"}},{tg-.2:.3f});')
    return h, j

# 7 — as regras do patrão
def s_regras(c):
    a = c.a; ta = c.wt("álcool", a); tv = c.wt("aveia", ta); tr = c.wt("relógio", tv)
    h = f'''<div class="bg"></div>
<div id="g-t" class="abs bebas ink shadow" style="top:316px;font-size:110px">REGRAS DO PATRÃO</div>
<div id="g-1" class="rule" style="top:480px">PROIBIDO ÁLCOOL</div>
<div id="g-2" class="rule" style="top:630px">AVEIA NO CAFÉ DA MANHÃ</div>
<div id="g-3" class="rule" style="top:780px;border-color:#FBBF24;color:#FBBF24">RELÓGIO DE PONTO</div>
<div id="g-f" class="foot" style="top:960px">Proibição valia até dentro das casas dos trabalhadores</div>'''
    j = (blur_in("#g-t", a + .05) +
         f'tl.fromTo("#g-1",{{x:-80,opacity:0}},{{x:0,opacity:1,duration:.45,ease:"expo.out"}},{ta-.3:.3f});' +
         f'tl.fromTo("#g-2",{{x:80,opacity:0}},{{x:0,opacity:1,duration:.45,ease:"expo.out"}},{tv-.2:.3f});' +
         stamp_in("#g-3", tr - .1, 1.25) + blur_in("#g-f", tr + .5))
    return h, j

# 8 — dezembro de 1930: a revolta e os relógios quebrados
def s_revolta(c):
    a = c.a; tr = c.wt("revoltam", a); tq = c.wt("quebram", tr)
    crack = '<path class="ck" pathLength="1" stroke="#FBBF24" d="M-20,-100 L-5,-60 L-30,-30 L5,0 L-15,40 L10,100"/><path class="ck" pathLength="1" stroke="#FBBF24" d="M-30,-30 L-70,-10 M5,0 L60,-30"/>'
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#151018 50%,#07090F)"></div>
<div id="q-y" class="abs bebas ink" style="top:316px;font-size:150px">DEZ. 1930</div>
<div id="q-s" class="abs bebas ink" style="top:480px;font-size:62px">OS TRABALHADORES SE REVOLTAM</div>
{clock_svg("q-cl", 300, 390, 590, extra=crack)}
<div style="position:absolute;left:220px;top:880px;rotate:-5deg"><div id="q-st" class="stamp" style="font-size:72px;border-color:#FBBF24;color:#FBBF24;background:#0B0D12">RELÓGIOS QUEBRADOS</div></div>
<div id="q-f" class="foot" style="top:1020px">Um dos relógios está no acervo do museu The Henry Ford</div>'''
    j = (blur_in("#q-y", a + .05) + blur_in("#q-s", tr - .3) +
         f'tl.fromTo("#q-cl .ck",{{opacity:0}},{{opacity:1,duration:.01}},{tq-.05:.3f});' +
         draw("#q-cl > :not(.ck)", a + .3, 1.0, .05) + draw("#q-cl .ck", tq - .05, .35, .05) +
         f'tl.fromTo("#q-cl",{{x:0}},{{x:12,duration:.05,yoyo:true,repeat:5,ease:"none"}},{tq:.3f});' +
         stamp_in("#q-st", tq + .1) + blur_in("#q-f", tq + .6))
    return h, j

# 9 — re-gancho: a tela escurece, OUTRO em laranja
def s_vira(c):
    a = c.a; to = c.wt("outro", a)
    h = f'''<div id="w-bg" class="bg" style="background:#030407"></div>
<div id="w-1" class="abs bebas ink" style="top:540px;font-size:88px">MAS O PIOR INIMIGO ERA</div>
<div id="w-2" class="abs bebas orange shadow" style="top:660px;font-size:230px">OUTRO</div>'''
    j = (blur_in("#w-1", a + .05, .25) +
         f'tl.fromTo("#w-2",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{to-.15:.3f});')
    return h, j

# 10 — na mata, seringueiras isoladas × em Fordlândia, fileiras apertadas
def s_fileiras(c):
    a = c.a; tf = c.wt("Ford", a); tap = c.wt("apertadas", tf)
    wild = "".join(tree(x, y, .9) for x, y in [(40, 190), (250, 150), (150, 310), (300, 370), (60, 450), (220, 490)])
    grid = "".join(tree(30 + k * 58, 110 + r * 112, .62) for r in range(4) for k in range(6))
    grid = grid.replace('cy="', 'cy="')
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0C1610 50%,#07090F)"></div>
<svg id="f-ln" class="line" viewBox="0 0 10 620" width="10" style="position:absolute;left:499px;top:330px;overflow:visible" stroke="#374151" stroke-width="4"><path pathLength="1" d="M5,0 L5,620"/></svg>
<div id="f-a" class="col" style="left:120px;top:330px"><div class="bebas ink" style="font-size:70px">NA MATA</div>
 <svg id="f-wild" class="line" viewBox="0 0 340 500" width="340" style="margin-top:10px;overflow:visible" stroke="#86EFAC" stroke-width="4">{wild}</svg>
 <div class="bebas ink" style="font-size:56px">ISOLADAS</div></div>
<div id="f-b" class="col" style="left:530px;top:330px"><div class="bebas ink" style="font-size:70px">FORDLÂNDIA</div>
 <svg id="f-grid" class="line" viewBox="0 0 340 500" width="340" style="margin-top:10px;overflow:visible" stroke="#86EFAC" stroke-width="4">{grid}</svg>
 <div class="bebas gold" style="font-size:56px">FILEIRAS APERTADAS</div></div>'''
    j = (rise("#f-a", a + .05, 50, .6) + draw("#f-wild *", a + .3, 1.0, .03) + draw("#f-ln *", a + .3, .8) +
         rise("#f-b", tf - .15, 50, .6) + draw("#f-grid *", tf + .1, 1.0, .008))
    return h, j

# 11 — clímax: a tarja sai — um fungo da folha; as árvores apagam em cadeia
def s_fungo(c):
    a = c.a; tm = c.wt("mal-das-folhas,", a); tp = c.wt("pula", tm)
    grid = "".join(f'<g class="tr">{tree(30 + k * 56, 115, .62)}</g>' for k in range(6))
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#1A120A 50%,#07090F)"></div>
{dossie("z", 300, "REVELADO")}
<div id="z-n" class="abs bebas orange shadow" style="top:760px;font-size:120px">MAL-DAS-FOLHAS</div>
<svg id="z-g" class="line" viewBox="0 0 340 125" width="560" style="position:absolute;left:240px;top:880px;overflow:visible" stroke="#86EFAC" stroke-width="4">{grid}</svg>'''
    j = (rise("#z-card", a + .05, 50, .5) +
         f'tl.to("#z-bar",{{scaleX:0,duration:.45,ease:"power3.in"}},{a+.4:.3f});' +
         f'tl.fromTo("#z-val",{{color:"#1B1F27"}},{{color:"#C2410C",duration:.3}},{a+.8:.3f});' +
         f'tl.fromTo("#z-n",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{tm-.1:.3f});' +
         f'tl.fromTo("#z-g",{{opacity:0}},{{opacity:1,duration:.3}},{tm+.2:.3f});' +
         f'tl.to("#z-g .tr",{{stroke:"#6B7280",opacity:.35,duration:.25,stagger:{{each:.09,from:"start"}},ease:"power2.inOut"}},{tp-.1:.3f});')
    return h, j

# 12 — 1942: 750 toneladas contra 38 mil necessárias
def s_toneladas(c):
    a = c.a; ts = c.wt("setecentas", a); tpr = c.wt("Precisava", ts); to = c.wt("oito", tpr)
    h = f'''<div class="bg"></div>
<div id="n-y" class="abs bebas ink" style="top:316px;font-size:130px">1942</div>
<div style="position:absolute;left:200px;top:470px;width:680px;height:470px">
 <div style="position:absolute;left:60px;bottom:0;width:200px;height:470px"><div id="n-b1" class="bar" style="left:40px;width:120px;height:9px;background:#FBBF24"></div></div>
 <div style="position:absolute;left:400px;bottom:0;width:200px;height:470px"><div id="n-b2" class="bar" style="left:40px;width:120px;height:460px;background:#374151;border:3px dashed #9CA3AF"></div></div>
 <div id="n-v1" class="lbl gold" style="left:0;width:320px;bottom:30px;font-size:84px;color:#FBBF24"><span id="n-c1">0</span> T</div>
</div>
<div id="n-v2" class="lbl" style="left:540px;width:320px;top:540px;font-size:84px;color:#F9FAFB"><span id="n-c2">0</span> T</div>
<div id="n-l1" class="lbl" style="left:200px;width:320px;top:960px;font-size:44px">PRODUZIDAS</div>
<div id="n-l2" class="lbl" style="left:540px;width:320px;top:960px;font-size:44px">NECESSÁRIAS POR ANO</div>'''
    j = (blur_in("#n-y", a + .05) + blur_in("#n-v1", ts - .1) + blur_in("#n-l1", ts) +
         counter("n-c1", 0, 750, ts - .1, .9) +
         f'tl.fromTo("#n-b2",{{scaleY:0}},{{scaleY:1,duration:.9,ease:"expo.out"}},{tpr:.3f});' +
         blur_in("#n-v2", tpr + .1) + blur_in("#n-l2", tpr + .1) +
         counter("n-c2", 0, 38000, tpr + .1, 1.2, 'Math.round(o.v).toLocaleString("pt-BR")'))
    return h, j

# 13 — 1945: devolvida ao Brasil, prejuízo de mais de US$ 20 milhões
def s_devolve(c):
    a = c.a; tb = c.wt("Brasil.", a); tpr = c.wt("Prejuízo:", tb); tm = c.wt("milhões", tpr)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div>
<div id="d-y" class="abs bebas ink" style="top:316px;font-size:150px">1945</div>
<div style="position:absolute;left:150px;top:500px;width:708px;rotate:-1deg"><div id="d-card" class="card" style="position:relative;padding:28px 42px 26px">
 <div class="meta">FORD MOTOR COMPANY · PLANTAÇÕES NO PARÁ</div><hr>
 <div class="bebas" style="font-size:70px;line-height:1;white-space:nowrap">DEVOLVIDAS AO BRASIL</div></div></div>
<div id="d-p" class="abs bebas ink" style="top:770px;font-size:64px">PREJUÍZO: MAIS DE</div>
<div id="d-n" class="abs bebas gold shadow" style="top:840px;font-size:170px">US$ <span id="d-c">0</span> MI</div>'''
    j = (blur_in("#d-y", a + .05) + rise("#d-card", a + .5, 120, .7) +
         f'tl.fromTo("#d-card",{{filter:"grayscale(0)"}},{{filter:"grayscale(1)",duration:.6,ease:"power2.inOut"}},{tb+.2:.3f});' +
         blur_in("#d-p", tpr - .1) + blur_in("#d-n", tpr + .1) + counter("d-c", 0, 20, tpr + .1, tm - tpr + .2))
    return h, j

# 14 — frase-síntese + pergunta + assinatura
def s_final(c):
    a = c.a; tn = c.wt("Não", a); tq = c.wt("Que", tn)
    w1 = "".join(f'<span class="wd">{w}</span>' for w in "DINHEIRO COMPROU A CIDADE".split())
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="f-1" class="abs bebas ink" style="top:380px;font-size:104px;line-height:1">{w1}</div>
<div id="f-2" class="abs bebas gold shadow" style="top:620px;font-size:76px;line-height:1">NÃO COMPROU A FLORESTA</div>
<div id="f-q" class="abs" style="top:770px;font-family:MontXB;font-size:44px;color:var(--ink)">Que gigante você viu ignorar o lugar?</div>
<div id="f-s" class="abs bebas" style="top:1010px;font-size:44px;letter-spacing:10px;color:#C9CED6">IMPÉRIO DE IDEIAS</div>'''
    j = (f'tl.fromTo("#f-1 .wd",{{color:"#4B5563"}},{{color:"#F9FAFB",duration:.1,stagger:.1}},{a+.05:.3f});' +
         blur_in("#f-2", tn - .15) + blur_in("#f-q", tq - .1) + blur_in("#f-s", c.L[14][1] + .3, .3))
    return h, j

SCENES = [s_hook, s_teaser, s_precos, s_pneu, s_concessao, s_cidade, s_regras, s_revolta, s_vira, s_fileiras, s_fungo, s_toneladas, s_devolve, s_final]
