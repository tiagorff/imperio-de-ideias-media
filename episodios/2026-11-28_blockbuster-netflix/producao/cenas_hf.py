# EP06 — Blockbuster x Netflix (motor HyperFrames). Estrutura de operacao/motor-hf/exemplo_ep05.py.
# Conteúdo entre y 300 e 1090; legenda em 1140. Um destaque dourado por tela; laranja só na virada (cena 8 e revelação).

CHAPTERS = [(1, 2, "PRÓLOGO", "2000"), (3, 5, "01  A VIAGEM", "DALLAS · 2000"), (6, 8, "02  A PROPOSTA", "SET. 2000"),
            (9, 11, "03  O PREÇO", "SET. 2000"), (12, 14, "04  O DESFECHO", "2004 — HOJE")]

CHUNKS = {
 1: [("A *Blockbuster* teve a chance", 5), ("de comprar a *Netflix*.", 4), ("E *recusou*.", 2)],
 2: [("O *preço* pedido", 3), ("parece *piada*.", 2), ("E quase foi tratado", 4), ("como uma.", 2)],
 3: [("Setembro de *2000*.", 4), ("*Reed Hastings* e *Marc Randolph*", 5), ("voam para *Dallas*.", 3)],
 4: [("A startup deles", 3), ("aluga *DVDs* pelo correio.", 4), ("E dá *prejuízo*.", 3)],
 5: [("Do outro lado da mesa,", 5), ("a *rainha das locadoras*.", 4)],
 6: [("A proposta:", 2), ("a Netflix cuida da *internet*.", 5), ("A Blockbuster, das *lojas*.", 4)],
 7: [("Até que o *advogado*", 4), ("da Blockbuster", 2), ("pergunta o *preço*.", 3)],
 8: [("E aqui a história *vira*.", 5)],
 9: [("Hastings responde:", 2), ("*US$ 50 milhões*.", 4)],
 10: [("Segundo *Randolph*,", 2), ("o presidente *John Antioco*", 4), ("se segurava", 2), ("para não *rir*.", 3)],
 11: [("A Blockbuster *recusa*.", 3), ("Para ela, a Netflix", 4), ("era um *nicho*.", 3)],
 12: [("Em *2004*,", 5), ("ela passa de", 3), ("*9 mil lojas*.", 3), ("Em *2010*,", 5), ("entra em *recuperação judicial*.", 4)],
 13: [("Hoje resta *uma loja*,", 4), ("no Oregon.", 2), ("A Netflix passou", 3), ("dos *200 milhões* de assinantes.", 5)],
 14: [("Quem ri da *ideia pequena*", 5), ("pode rir do *próprio fim*.", 5), ("Você *apostaria* na Netflix?", 4)],
}

CSS = """
.line *{fill:none;stroke-linecap:round;stroke-linejoin:round}
.stamp{position:absolute;border:8px solid var(--ink);border-radius:10px;color:var(--ink);font-family:Bebas;font-size:110px;letter-spacing:6px;padding:0 26px;line-height:1.05}
.stamp.o{border-color:var(--orange);color:var(--orange)}
.vs{font-family:Bebas;color:var(--mut);font-size:64px;letter-spacing:8px}
.col{position:absolute;width:360px;text-align:center}
.lt,.wd{display:inline-block;white-space:pre}
.wd{margin:0 .12em}
.card .meta{font-size:28px;letter-spacing:2px}
.foot{position:absolute;left:120px;width:768px;text-align:center;font-family:MontMD;font-size:28px;color:#C9CED6;letter-spacing:1px}
"""

def blur_in(sel, t, d=.2):
    return f'tl.fromTo("{sel}",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:{d}}},{t:.3f});'

def rise(sel, t, y=70, d=.6):
    return f'tl.fromTo("{sel}",{{y:{y},opacity:0}},{{y:0,opacity:1,duration:{d},ease:"expo.out"}},{t:.3f});'

def draw(sel, t, d=1.4, st=.06):
    return f'tl.fromTo("{sel}",{{strokeDasharray:1,strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d},stagger:{st},ease:"power2.inOut"}},{t:.3f});'

def counter(id_, v0, v1, t, d=1.2, fmt="Math.round(o.v)"):
    return (f'(function(){{const o={{v:{v0}}};const el=document.getElementById("{id_}");'
            f'tl.to(o,{{v:{v1},duration:{d},ease:"power2.out",onUpdate:()=>{{el.textContent={fmt}}}}},{t:.3f});}})();')

def price_card(pre, top, note="CONFIDENCIAL ATÉ A VIRADA"):
    # o cartão do loop aberto: o preço fica sob a tarja até o clímax (cena 9)
    return f'''<div style="position:absolute;left:130px;top:{top}px;width:748px;rotate:-1.5deg"><div id="{pre}-card" data-layout-allow-overlap class="card" style="position:relative;height:450px;padding:30px 40px">
  <div class="meta">PROPOSTA · DALLAS, 2000</div><hr>
  <div style="font-family:MontXB;font-size:30px">EMPRESA À VENDA:</div>
  <div class="bebas" style="font-size:76px">NETFLIX</div>
  <div style="font-family:MontXB;font-size:30px;margin-top:10px">PREÇO PEDIDO:</div>
  <div style="position:relative;height:100px;margin-top:14px"><div id="{pre}-val" class="bebas" style="font-size:96px;position:absolute;top:2px;white-space:nowrap">US$ 50 MILHÕES</div>
  <div id="{pre}-bar" class="redact" style="left:-6px;top:-10px;width:600px;height:116px"></div></div>
  <div id="{pre}-note" class="meta" style="position:absolute;right:40px;bottom:16px">{note}</div>
</div></div>'''

# 1 — capa e gancho: as duas marcas + o preço tarjado já no quadro 0
def s_hook(c):
    a = c.a; tr = c.wt("recusou", 2)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#151018 50%,#07090F)"></div>
<div class="abs kicker" style="top:312px;font-size:28px;letter-spacing:5px">A COMPRA QUE NÃO ACONTECEU</div>
<div id="h-b" class="abs bebas ink shadow" style="top:366px;font-size:150px">BLOCKBUSTER</div>
<div id="h-vs" class="abs vs" style="top:530px">PODIA TER COMPRADO A</div>
<div id="h-n" class="abs bebas gold shadow" style="top:600px;font-size:172px">NETFLIX</div>
<div style="position:absolute;left:150px;top:800px;width:708px;rotate:-3deg">
  <div id="h-tag" style="background:#0B0D12;border:5px solid var(--ink);border-radius:10px;padding:22px 30px 16px;text-align:center">
    <div style="font-family:MontXB;font-size:30px;letter-spacing:3px;color:var(--ink)">PREÇO PEDIDO</div>
    <div style="position:relative;height:96px;margin-top:8px"><div class="redact" style="left:70px;top:4px;width:500px;height:88px;background:#2A303B"></div>
    <div class="bebas" style="position:absolute;left:0;width:100%;top:6px;font-size:84px;color:#F9FAFB;opacity:.0">?</div></div>
  </div>
</div>
<div style="position:absolute;left:470px;top:975px;rotate:8deg"><div id="h-st" class="stamp" style="font-size:96px">RECUSOU</div></div>'''
    j = (f'tl.fromTo("#h-tag",{{y:16}},{{y:0,duration:.6,ease:"expo.out"}},0.05);' +
         f'tl.fromTo("#h-st",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},{tr:.3f});' +
         f'tl.to("#h-b",{{color:"#6B7280",duration:.4,ease:"power2.inOut"}},{tr+.1:.3f});')
    return h, j

# 2 — o loop aberto: o cartão com o preço tarjado
def s_teaser(c):
    a = c.a; tp = c.wt("piada", a); tq = c.wt("quase", tp)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#12141C 50%,#07090F)"></div>
<div id="t-1" class="abs bebas ink shadow" style="top:330px;font-size:88px">O PREÇO PARECE <span class="gold">PIADA</span></div>
{price_card("t", 470)}
<div id="t-3" class="abs kicker" style="top:980px;font-size:28px;letter-spacing:3px">E QUASE FOI TRATADO COMO UMA</div>'''
    j = (blur_in("#t-1", a + .05) + rise("#t-card", a + .3, 90, .7) + blur_in("#t-3", tq - .1))
    return h, j

# 3 — Dallas: rota desenhada + nomes letra a letra
def s_dallas(c):
    a = c.a; tr = c.wt("Reed", a); td = c.wt("Dallas", tr)
    nm = lambda s: "".join(f'<span class="lt">{ch}</span>' for ch in s)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid"></div>
<div id="d-y" class="abs bebas ink" style="top:330px;font-size:120px">SETEMBRO 2000</div>
<svg id="d-map" class="line" viewBox="0 0 760 320" width="760" style="position:absolute;left:124px;top:500px;overflow:visible" stroke="#3B82F6" stroke-width="4">
 <path pathLength="1" d="M40,90 C200,-10 470,40 640,230" stroke-dasharray="1"/>
 <circle pathLength="1" cx="40" cy="90" r="12"/><circle pathLength="1" cx="640" cy="230" r="18" stroke="#FBBF24"/>
 <circle pathLength="1" cx="640" cy="230" r="34" stroke="#FBBF24"/></svg>
<div id="d-ca" class="bebas" style="position:absolute;left:130px;top:640px;font-size:48px;color:#C9CED6">CALIFÓRNIA</div>
<div id="d-dl" class="bebas gold" style="position:absolute;left:610px;top:775px;font-size:72px">DALLAS</div>
<div id="d-n1" class="abs bebas ink" style="top:880px;font-size:76px">{nm("REED HASTINGS")}</div>
<div id="d-n2" class="abs bebas ink" style="top:960px;font-size:76px">{nm("& MARC RANDOLPH")}</div>'''
    j = (blur_in("#d-y", a + .05) + draw("#d-map *", a + .4, 2.2, .1) + blur_in("#d-ca", a + .5) +
         f'tl.fromTo("#d-n1 .lt,#d-n2 .lt",{{opacity:.3,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.035}},{tr-.15:.3f});' +
         f'tl.fromTo("#d-dl",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.4,ease:"expo.out"}},{td-.1:.3f});')
    return h, j

# 4 — DVD pelo correio, e prejuízo
def s_dvd(c):
    a = c.a; tv = c.wt("DVDs", a); tp = c.wt("prejuízo", tv)
    h = f'''<div class="bg"></div>
<div class="abs kicker" style="top:330px;font-size:28px">A STARTUP DELES</div>
<svg id="v-env" class="line" viewBox="-300 -190 600 380" width="600" style="position:absolute;left:204px;top:400px;overflow:visible" stroke="#F9FAFB" stroke-width="4">
 <rect pathLength="1" x="-280" y="-170" width="560" height="340" rx="14"/><polyline pathLength="1" points="-280,-170 0,30 280,-170"/>
 <circle pathLength="1" cx="150" cy="80" r="72" stroke="#FBBF24"/><circle pathLength="1" cx="150" cy="80" r="16" stroke="#FBBF24"/></svg>
<div id="v-t" class="abs bebas ink" style="top:800px;font-size:92px">DVD <span class="gold">PELO CORREIO</span></div>
<div style="position:absolute;left:300px;top:920px;rotate:-4deg"><div id="v-st" class="stamp" style="font-size:84px">DÁ PREJUÍZO</div></div>'''
    j = (draw("#v-env *", a + .1, 1.5, .1) + blur_in("#v-t", tv - .2) +
         f'tl.fromTo("#v-st",{{scale:1.5,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},{tp-.05:.3f});')
    return h, j

# 5 — a rainha das locadoras: fachada em traço técnico (sem logotipo)
def s_rainha(c):
    a = c.a; tr = c.wt("rainha", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#14110A 50%,#07090F)"></div>
<div id="r-k" class="abs kicker" style="top:330px;font-size:28px">DO OUTRO LADO DA MESA</div>
<svg id="r-st" class="line" viewBox="-380 -240 760 480" width="700" style="position:absolute;left:154px;top:400px;overflow:visible;filter:drop-shadow(0 0 10px rgba(251,191,36,.3))" stroke="#D6B98C" stroke-width="4">
 <rect pathLength="1" x="-340" y="-130" width="680" height="350"/><rect pathLength="1" x="-360" y="-220" width="720" height="90" rx="6"/>
 <rect pathLength="1" x="-300" y="-80" width="250" height="300"/><rect pathLength="1" x="-20" y="-80" width="320" height="200"/>
 <path pathLength="1" d="M-20,-30 L300,-30 M-20,20 L300,20 M-20,70 L300,70 M60,-80 L60,120 M140,-80 L140,120 M220,-80 L220,120"/></svg>
<div id="r-sign" class="bebas ink" style="position:absolute;left:154px;width:700px;text-align:center;top:422px;font-size:64px;letter-spacing:8px">BLOCKBUSTER VIDEO</div>
<div id="r-t" class="abs bebas gold shadow" style="top:900px;font-size:120px">A RAINHA DAS LOCADORAS</div>'''
    j = (blur_in("#r-k", a + .05) + draw("#r-st *", a + .1, 1.6, .05) + blur_in("#r-sign", a + .9) +
         f'tl.fromTo("#r-t .x,#r-t",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{tr-.15:.3f});')
    return h, j

# 6 — a proposta: duas colunas
def s_proposta(c):
    a = c.a; ti = c.wt("internet", a); tl_ = c.wt("lojas", ti)
    h = f'''<div class="bg"></div>
<div id="p-k" class="abs bebas ink" style="top:330px;font-size:110px">A PROPOSTA</div>
<svg id="p-ln" class="line" viewBox="0 0 10 560" width="10" style="position:absolute;left:499px;top:490px;overflow:visible" stroke="#374151" stroke-width="4"><path pathLength="1" d="M5,0 L5,560"/></svg>
<div id="p-a" class="col" style="left:130px;top:520px"><div class="bebas ink" style="font-size:84px">NETFLIX</div><div class="kicker" style="color:#C9CED6;font-size:28px;letter-spacing:3px;margin:18px 0">CUIDA DA</div><div class="bebas gold" style="font-size:110px">INTERNET</div></div>
<div id="p-b" class="col" style="left:520px;top:520px"><div class="bebas ink" style="font-size:84px">BLOCKBUSTER</div><div class="kicker" style="color:#C9CED6;font-size:28px;letter-spacing:3px;margin:18px 0">CUIDA DAS</div><div class="bebas ink" style="font-size:110px">LOJAS</div></div>'''
    j = (blur_in("#p-k", a + .05) + draw("#p-ln *", a + .3, .8) +
         f'tl.fromTo("#p-a",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"expo.out"}},{c.wt("Netflix", a)-.2:.3f});' +
         f'tl.fromTo("#p-b",{{x:60,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"expo.out"}},{tl_-.9:.3f});')
    return h, j

# 7 — o advogado pergunta o preço: o cartão volta
def s_pergunta(c):
    a = c.a; tp = c.wt("pergunta", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#12141C 50%,#07090F)"></div>
<div id="q-1" class="abs kicker" style="top:330px;font-size:28px">O ADVOGADO DA BLOCKBUSTER QUER</div>
<div id="q-2" class="abs bebas ink shadow" style="top:380px;font-size:120px">UM <span class="gold">NÚMERO</span></div>
{price_card("q", 560, "PERGUNTA DO ADVOGADO")}'''
    j = (blur_in("#q-1", a + .05) + blur_in("#q-2", tp - .2) + rise("#q-card", a + .2, 120, .7))
    return h, j

# 8 — re-gancho: a tela escurece, VIRA em laranja
def s_vira(c):
    a = c.a; tv = c.wt("vira", a)
    h = f'''<div id="w-bg" class="bg" style="background:#030407"></div>
<div id="w-1" class="abs bebas ink" style="top:560px;font-size:110px">E AQUI A HISTÓRIA</div>
<div id="w-2" class="abs bebas orange shadow" style="top:680px;font-size:230px">VIRA</div>'''
    j = (blur_in("#w-1", a + .05, .25) +
         f'tl.fromTo("#w-2",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tv-.15:.3f});')
    return h, j

# 9 — clímax: a tarja sai e o preço aparece
def s_preco(c):
    a = c.a; tc = c.wt("cinquenta", a)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#1A120A 50%,#07090F)"></div>
<div id="z-1" class="abs kicker" style="top:330px;font-size:28px">A RESPOSTA DE HASTINGS</div>
{price_card("z", 400, "REVELADO")}
<div id="z-n" class="abs bebas gold shadow" style="top:885px;font-size:180px">US$ <span id="z-c">0</span> MI</div>'''
    j = (blur_in("#z-1", a + .05) + rise("#z-card", a, 40, .4) +
         f'tl.to("#z-bar",{{scaleX:0,duration:.45,ease:"power3.in"}},{tc-.15:.3f});' +
         f'tl.fromTo("#z-val",{{color:"#1B1F27"}},{{color:"#C2410C",duration:.3}},{tc+.2:.3f});' +
         f'tl.fromTo("#z-n",{{opacity:0}},{{opacity:1,duration:.2}},{tc:.3f});' + counter("z-c", 0, 50, tc, 1.0))
    return h, j

# 10 — o relato de Randolph (citação atribuída)
def s_riso(c):
    a = c.a; tj = c.wt("John", a); tr = c.wt("rir", tj)
    h = f'''<div class="bg"></div>
<div style="position:absolute;left:140px;top:360px;width:728px;rotate:1deg"><div id="k-card" class="card" style="position:relative;padding:40px 46px 34px">
 <div class="meta">RELATO DE MARC RANDOLPH</div><hr>
 <div id="k-q" style="font-family:MontXB;font-size:50px;line-height:1.2;color:#1B1F27">“John Antioco se segurava para <span id="k-r" style="color:#B45309">não rir</span>.”</div>
 <div class="meta" style="margin-top:26px">LIVRO “THAT WILL NEVER WORK”, 2019</div></div></div>
<div id="k-who" class="abs bebas ink" style="top:840px;font-size:72px">JOHN ANTIOCO · <span class="gold">CEO</span> DA BLOCKBUSTER</div>
<div id="k-f" class="foot" style="top:1020px">Antioco diz que não houve negociação séria.</div>'''
    j = (rise("#k-card", a + .05, 80, .6) + blur_in("#k-who", tj - .2) + blur_in("#k-f", tr + .1))
    return h, j

# 11 — recusa: carimbo + NICHO
def s_recusa(c):
    a = c.a; tr = c.wt("recusa", a); tn = c.wt("nicho", tr)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#151018 50%,#07090F)"></div>
{price_card("x", 320, "RESPOSTA: NÃO")}
<div style="position:absolute;left:400px;top:440px;rotate:-10deg"><div id="x-st" class="stamp o">RECUSADO</div></div>
<div id="x-1" class="abs kicker" style="top:800px;font-size:28px">PARA ELA, A NETFLIX ERA UM</div>
<div id="x-2" class="abs bebas gold shadow" style="top:850px;font-size:190px">NICHO</div>'''
    j = (f'tl.set("#x-bar",{{scaleX:0}},{a:.3f});' +
         f'tl.fromTo("#x-st",{{scale:1.7,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"power4.out"}},{tr-.05:.3f});' +
         blur_in("#x-1", tr + .6) +
         f'tl.fromTo("#x-2",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tn-.2:.3f});')
    return h, j

# 12 — linha do tempo: 2004 (pico) -> 2010 (recuperação judicial)
def s_queda(c):
    a = c.a; tn = c.wt("nove", a); t10 = c.wt("dez", tn); tj = c.wt("recuperação", t10)
    h = f'''<div class="bg"></div>
<svg id="g-tl" class="line" viewBox="0 0 760 20" width="760" style="position:absolute;left:124px;top:420px;overflow:visible" stroke="#374151" stroke-width="4"><path pathLength="1" d="M0,10 L760,10"/></svg>
<div id="g-y1" class="bebas ink" style="position:absolute;left:124px;top:340px;font-size:72px">2004</div>
<div id="g-y2" class="bebas ink" style="position:absolute;left:740px;top:340px;font-size:72px">2010</div>
<div id="g-n" class="abs bebas gold shadow" style="top:480px;font-size:220px"><span id="g-c">0</span>+</div>
<div id="g-l" class="abs kicker" style="top:710px;font-size:30px;letter-spacing:4px">LOJAS BLOCKBUSTER NO AUGE</div>
<div id="g-rj" class="abs bebas ink" style="top:800px;font-size:110px">RECUPERAÇÃO JUDICIAL</div>
<div id="g-f" class="foot" style="top:930px">Set. 2010 · dívida de quase US$ 1 bilhão (CNN)</div>'''
    j = (draw("#g-tl *", a, 1.0) + blur_in("#g-y1", a + .05) +
         f'tl.fromTo("#g-n",{{opacity:0}},{{opacity:1,duration:.2}},{tn-.2:.3f});' +
         counter("g-c", 0, 9000, tn - .2, 1.3, 'Math.round(o.v).toLocaleString("pt-BR")') +
         blur_in("#g-l", tn + .3) + blur_in("#g-y2", t10 - .2) +
         f'tl.to("#g-n",{{color:"#4B5563",duration:.4,ease:"power2.inOut"}},{tj-.2:.3f});' +
         f'tl.fromTo("#g-rj",{{opacity:0,y:-30}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{tj-.15:.3f});' + blur_in("#g-f", tj + .6))
    return h, j

# 13 — hoje: 1 loja x 200 milhões de assinantes
def s_hoje(c):
    a = c.a; tn = c.wt("Netflix", a); td = c.wt("duzentos", tn)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div>
<div class="abs kicker" style="top:320px;font-size:28px">HOJE</div>
<div id="o-a" class="col" style="left:130px;top:380px"><div class="bebas ink" style="font-size:230px;line-height:1">1</div><div class="bebas ink" style="font-size:56px">LOJA BLOCKBUSTER</div><div class="foot" style="position:relative;left:0;width:360px;margin-top:8px">Bend, Oregon (EUA)</div></div>
<svg id="o-ln" class="line" viewBox="0 0 10 560" width="10" style="position:absolute;left:499px;top:400px;overflow:visible" stroke="#374151" stroke-width="4"><path pathLength="1" d="M5,0 L5,560"/></svg>
<div id="o-b" class="col" style="left:520px;top:380px"><div class="bebas gold shadow" style="font-size:230px;line-height:1"><span id="o-c">0</span>+</div><div class="bebas ink" style="font-size:56px">MILHÕES DE ASSINANTES</div><div class="foot" style="position:relative;left:0;width:360px;margin-top:8px">Netflix</div></div>'''
    j = (rise("#o-a", a + .05, 50, .6) + draw("#o-ln *", a + .3, .8) +
         rise("#o-b", tn - .1, 50, .6) + counter("o-c", 0, 200, td - .1, 1.0))
    return h, j

# 14 — frase-síntese + pergunta + assinatura
def s_final(c):
    a = c.a; tp = c.wt("pode", a); tv = c.wt("Você", tp)
    words1 = "QUEM RI DA IDEIA PEQUENA".split()
    w1 = "".join(f'<span class="wd">{w}</span>' for w in words1)
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="f-1" class="abs bebas ink" style="top:330px;font-size:100px;line-height:1">{w1}</div>
<div id="f-2" class="abs bebas gold shadow" style="top:560px;font-size:124px">PODE RIR DO PRÓPRIO FIM</div>
<div id="f-q" class="abs" style="top:860px;font-family:MontXB;font-size:46px;color:var(--ink)">E você, apostaria na Netflix?</div>
<div id="f-s" class="abs bebas" style="top:990px;font-size:44px;letter-spacing:10px;color:#C9CED6">IMPÉRIO DE IDEIAS</div>'''
    j = (f'tl.fromTo("#f-1 .wd",{{color:"#4B5563"}},{{color:"#F9FAFB",duration:.1,stagger:.09}},{a+.05:.3f});' +
         blur_in("#f-2", tp - .15) + blur_in("#f-q", tv - .1) + blur_in("#f-s", c.L[14][1] + .3, .3))
    return h, j

SCENES = [s_hook, s_teaser, s_dallas, s_dvd, s_rainha, s_proposta, s_pergunta, s_vira, s_preco, s_riso, s_recusa, s_queda, s_hoje, s_final]
