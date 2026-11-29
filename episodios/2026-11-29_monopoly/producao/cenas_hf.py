# EP07 — Monopoly e Lizzie Magie (motor HyperFrames). Estrutura de operacao/motor-hf/exemplo_ep05.py / EP06.
# Conteúdo entre y 300 e 1090; legenda em 1140. Um destaque dourado por tela; laranja só na virada (cena 9) e no clímax (cena 11).

CHAPTERS = [(1, 2, "PRÓLOGO", "1904 — 1935"), (3, 4, "01  A INVENTORA", "WASHINGTON · c. 1900"), (5, 8, "02  O JOGO", "1904"),
            (9, 11, "03  A VENDA", "1935"), (12, 14, "04  O DESFECHO", "1935 — ANOS 70")]

CHUNKS = {
 1: [("O *Monopoly*,", 2), ("jogo de esmagar rivais,", 4), ("nasceu para criticar", 3), ("*monopólios*.", 1)],
 2: [("E a mulher que o inventou", 6), ("ficou *sem crédito*,", 3), ("e com *quase nada*.", 4)],
 3: [("Virada do século.", 3), ("*Lizzie Magie*,", 2), ("datilógrafa em Washington.", 3)],
 4: [("Ela segue *Henry George*:", 4), ("terra concentrada", 2), ("empobrece *todo mundo*.", 3)],
 5: [("Em *1904*,", 5), ("patenteia um tabuleiro:", 3), ("o *Jogo do Proprietário*.", 4)],
 6: [("Aluguéis, ferrovias", 2), ("e uma casa:", 3), ("*vá para a cadeia*.", 4)],
 7: [("O truque: *duas regras*.", 4), ("Numa, todos *prosperam*.", 3), ("Na outra, um *esmaga*", 4), ("os demais.", 2)],
 8: [("O jogo se espalha", 4), ("em cópias *feitas à mão*.", 5)],
 9: [("E aqui a história *vira*.", 5)],
 10: [("Em *1935*,", 4), ("*Charles Darrow* vende", 3), ("sua versão à Parker Brothers,", 5), ("como *inventor*.", 2)],
 11: [("E Lizzie?", 2), ("A Parker compra", 3), ("a patente dela", 3), ("por *US$ 500*.", 3), ("*Sem royalties*.", 2)],
 12: [("Darrow vira *milionário*.", 3), ("Ela fica fora", 3), ("da história oficial.", 3)],
 13: [("Só nos *anos 70*,", 4), ("num processo,", 2), ("um professor desenterra", 3), ("as *patentes* dela.", 3)],
 14: [("Ela criou um jogo", 4), ("contra o monopólio,", 3), ("e perdeu o *próprio jogo*.", 5), ("Qual *regra* você escolheria?", 4)],
}

CSS = """
.line *{fill:none;stroke-linecap:round;stroke-linejoin:round}
.stamp{position:absolute;border:8px solid var(--ink);border-radius:10px;color:var(--ink);font-family:Bebas;font-size:100px;letter-spacing:6px;padding:0 26px;line-height:1.05;white-space:nowrap}
.stamp.o{border-color:var(--orange);color:var(--orange)}
.col{position:absolute;width:360px;text-align:center}
.lt,.wd{display:inline-block;white-space:pre}
.wd{margin:0 .12em}
.card .meta{font-size:28px;letter-spacing:2px}
.foot{position:absolute;left:120px;width:768px;text-align:center;font-family:MontMD;font-size:28px;color:#C9CED6;letter-spacing:1px}
.lbl{position:absolute;font-family:Bebas;letter-spacing:3px;color:#C9CED6;text-align:center}
.bar{position:absolute;bottom:0;width:56px;border-radius:6px 6px 0 0;transform-origin:bottom center}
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

def deed(pre, top, note="FICHA DO JOGO", rot=-1.5):
    # o cartão do loop aberto: o que a inventora recebeu fica sob a tarja até o clímax (cena 11)
    return f'''<div style="position:absolute;left:150px;top:{top}px;width:708px;rotate:{rot}deg"><div id="{pre}-card" data-layout-allow-overlap class="card" style="position:relative;height:430px;padding:30px 40px">
  <div class="meta">TÍTULO DE PROPRIEDADE</div><hr>
  <div class="bebas" style="font-size:84px;text-align:center;letter-spacing:6px">MONOPOLY</div>
  <div style="font-family:MontXB;font-size:30px;margin-top:16px">QUANTO A INVENTORA RECEBEU:</div>
  <div style="position:relative;height:104px;margin-top:14px"><div id="{pre}-val" class="bebas" style="font-size:74px;position:absolute;top:14px;white-space:nowrap">US$ 500 · SEM ROYALTIES</div>
  <div id="{pre}-bar" class="redact" style="left:-6px;top:-8px;width:636px;height:116px"></div></div>
  <div id="{pre}-note" class="meta" style="position:absolute;right:40px;bottom:18px">{note}</div>
</div></div>'''

def board_svg(id_, size, left, top, stroke="#3B82F6", extra=""):
    # tabuleiro em traço técnico: borda, casas, cantos
    s = 600; c = 90; n = 9; step = (s - 2 * c) / n
    p = [f'<rect pathLength="1" x="0" y="0" width="{s}" height="{s}" rx="6"/>', f'<rect pathLength="1" x="{c}" y="{c}" width="{s-2*c}" height="{s-2*c}"/>']
    for k in range(1, n):
        x = c + k * step
        p.append(f'<path pathLength="1" d="M{x:.1f},0 L{x:.1f},{c} M{x:.1f},{s-c} L{x:.1f},{s} M0,{x:.1f} L{c},{x:.1f} M{s-c},{x:.1f} L{s},{x:.1f}"/>')
    return (f'<svg id="{id_}" class="line" viewBox="-4 -4 608 608" width="{size}" style="position:absolute;left:{left}px;top:{top}px;overflow:visible" '
            f'stroke="{stroke}" stroke-width="3">{"".join(p)}{extra}</svg>')

# 1 — capa e gancho: MONOPOLY + contradição + o cartão tarjado, já no quadro 0
def s_hook(c):
    a = c.a; tm = c.wt("monopólios", 3)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0F1420 50%,#07090F)"></div><div class="grid" style="opacity:.25"></div>
<div id="h-m" class="abs bebas gold shadow" style="top:318px;font-size:196px">MONOPOLY</div>
<div id="h-1" class="abs bebas ink shadow" style="top:524px;font-size:84px;line-height:1">O JOGO DE FICAR RICO</div>
<div id="h-2" class="abs bebas ink shadow" style="top:616px;font-size:64px;line-height:1">NASCEU CONTRA OS MONOPÓLIOS</div>
<div style="position:absolute;left:170px;top:740px;width:668px;rotate:-3deg">
  <div id="h-tag" style="background:#0B0D12;border:5px solid var(--ink);border-radius:10px;padding:20px 30px 16px;text-align:center">
    <div style="font-family:MontXB;font-size:30px;letter-spacing:3px;color:var(--ink)">A INVENTORA RECEBEU</div>
    <div style="position:relative;height:92px;margin-top:8px"><div class="redact" style="left:60px;top:4px;width:480px;height:84px;background:#2A303B"></div></div>
  </div>
</div>'''
    j = (f'tl.fromTo("#h-tag",{{y:14}},{{y:0,duration:.6,ease:"expo.out"}},0.05);' +
         f'tl.fromTo("#h-2",{{scale:1.04}},{{scale:1,duration:.4,ease:"expo.out"}},{tm-.6:.3f});')
    return h, j

# 2 — loop aberto: a ficha com a tarja
def s_teaser(c):
    a = c.a; tc = c.wt("crédito", a); tq = c.wt("quase", tc)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#12141C 50%,#07090F)"></div>
<div id="t-1" class="abs bebas ink shadow" style="top:330px;font-size:92px">A INVENTORA FICOU</div>
<div id="t-2" class="abs bebas gold shadow" style="top:420px;font-size:92px">SEM CRÉDITO</div>
{deed("t", 560, "CONFIDENCIAL ATÉ A VIRADA")}'''
    j = (blur_in("#t-1", a + .05) + rise("#t-card", a + .3, 90, .7) + blur_in("#t-2", tc - .15))
    return h, j

# 3 — a inventora: nome letra a letra + máquina de escrever em traço técnico
def s_lizzie(c):
    a = c.a; tl_ = c.wt("Lizzie", a); td = c.wt("datilógrafa", tl_)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid"></div>
<div id="l-y" class="abs bebas ink" style="top:322px;font-size:84px;color:#C9CED6">VIRADA DO SÉCULO XX</div>
<div id="l-n" class="abs bebas gold shadow" style="top:410px;font-size:170px">{letters("LIZZIE MAGIE")}</div>
<svg id="l-tw" class="line" viewBox="-300 -170 600 340" width="560" style="position:absolute;left:224px;top:610px;overflow:visible" stroke="#F9FAFB" stroke-width="4">
 <path pathLength="1" d="M-170,-150 L170,-150 L170,-60 L-170,-60 Z"/><path pathLength="1" d="M-120,-120 L120,-120 M-120,-95 L60,-95"/>
 <path pathLength="1" d="M-260,-40 L260,-40 L290,150 L-290,150 Z"/>
 <circle pathLength="1" cx="-180" cy="20" r="18"/><circle pathLength="1" cx="-120" cy="20" r="18"/><circle pathLength="1" cx="-60" cy="20" r="18"/><circle pathLength="1" cx="0" cy="20" r="18"/><circle pathLength="1" cx="60" cy="20" r="18"/><circle pathLength="1" cx="120" cy="20" r="18"/><circle pathLength="1" cx="180" cy="20" r="18"/>
 <circle pathLength="1" cx="-150" cy="75" r="18"/><circle pathLength="1" cx="-90" cy="75" r="18"/><circle pathLength="1" cx="-30" cy="75" r="18"/><circle pathLength="1" cx="30" cy="75" r="18"/><circle pathLength="1" cx="90" cy="75" r="18"/><circle pathLength="1" cx="150" cy="75" r="18"/>
 <path pathLength="1" d="M-120,120 L120,120"/></svg>
<div id="l-j" class="abs bebas ink" style="top:985px;font-size:72px">DATILÓGRAFA · WASHINGTON</div>'''
    j = (blur_in("#l-y", a + .05) +
         f'tl.fromTo("#l-n .lt",{{opacity:.25,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.045}},{tl_-.15:.3f});' +
         draw("#l-tw *", tl_ + .2, 1.5, .03) + blur_in("#l-j", td - .15))
    return h, j

# 4 — Henry George: lotes de terra que passam para um só dono
def s_george(c):
    a = c.a; tt = c.wt("terra", a); te = c.wt("empobrece", tt)
    cells = []
    for r in range(4):
        for k in range(6):
            cells.append(f'<div class="lot" style="position:absolute;left:{k*124}px;top:{r*92}px;width:112px;height:80px;border:3px solid #3B82F6;border-radius:6px"></div>')
    h = f'''<div class="bg"></div>
<div id="g-n" class="abs bebas ink shadow" style="top:322px;font-size:120px">{letters("HENRY GEORGE")}</div>
<div id="g-s" class="abs" style="top:460px;font-family:MontMD;font-size:32px;color:#C9CED6">economista americano, 1839–1897</div>
<div id="g-grid" style="position:absolute;left:170px;top:540px;width:740px;height:360px">{"".join(cells)}</div>
<div id="g-t" class="abs bebas ink" style="top:930px;font-size:84px">TERRA CONCENTRADA EMPOBRECE <span class="gold">TODO MUNDO</span></div>'''
    j = (f'tl.fromTo("#g-n .lt",{{opacity:.25,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.04}},{a+.05:.3f});' +
         blur_in("#g-s", a + .6) +
         f'tl.fromTo("#g-grid .lot",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.35,stagger:.025,ease:"expo.out"}},{a+.4:.3f});' +
         f'tl.to("#g-grid .lot",{{backgroundColor:"#374151",borderColor:"#6B7280",duration:.2,stagger:{{each:.035,from:"start"}},ease:"power2.inOut"}},{tt-.1:.3f});' +
         f'tl.fromTo("#g-t",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.2}},{te-.4:.3f});')
    return h, j

# 5 — a patente de 1904
def s_patente(c):
    a = c.a; tq = c.wt("quatro", a); tj = c.wt("Jogo", tq)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#14110A 50%,#07090F)"></div>
<div id="p-y" class="abs bebas gold shadow" style="top:316px;font-size:190px"><span id="p-c">1890</span></div>
<div style="position:absolute;left:150px;top:540px;width:708px;rotate:1.5deg"><div id="p-card" class="card" style="position:relative;padding:32px 42px 30px">
 <div class="meta">PATENTE DOS EUA Nº 748.626 · 5 JAN. 1904</div><hr>
 <div class="bebas" style="font-size:96px;line-height:1">THE LANDLORD’S GAME</div>
 <div style="font-family:MontXB;font-size:34px;margin-top:14px;color:#1B1F27">“O Jogo do Proprietário”</div>
 <div class="meta" style="margin-top:22px">INVENTORA: LIZZIE J. MAGIE</div></div></div>'''
    j = (counter("p-c", 1890, 1904, a + .05, tq - a + .3) + rise("#p-card", tq - .3, 120, .7))
    return h, j

# 6 — o tabuleiro se desenha: aluguéis, ferrovias, "vá para a cadeia"
def s_tabuleiro(c):
    a = c.a; tf = c.wt("ferrovias", a); tc = c.wt("casa", tf); tv = c.wt("vá", tc)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0B1A2E 50%,#07090F)"></div><div class="grid" style="opacity:.3"></div>
{board_svg("b-svg", 640, 220, 320)}
<div id="b-r" class="lbl" style="left:330px;top:460px;width:420px;font-size:64px">ALUGUÉIS</div>
<div id="b-f" class="lbl" style="left:330px;top:560px;width:420px;font-size:64px">FERROVIAS</div>
<div style="position:absolute;left:250px;top:790px;rotate:-6deg"><div id="b-j" class="stamp" style="font-size:72px;border-color:#FBBF24;color:#FBBF24;background:#0B0D12">VÁ PARA A CADEIA</div></div>
<div id="b-k" class="foot" style="top:1000px">Casas do tabuleiro descritas na patente de 1904</div>'''
    j = (draw("#b-svg *", a + .02, 1.3, .03) + blur_in("#b-r", a + .3) + blur_in("#b-f", tf - .15) +
         stamp_in("#b-j", tv - .1, 1.5) + blur_in("#b-k", tv + .4))
    return h, j

# 7 — as duas regras: todos prosperam × um esmaga
def s_regras(c):
    a = c.a; tn = c.wt("Numa", a); to = c.wt("outra", tn); te = c.wt("esmaga", to)
    lb = "".join(f'<div class="bar lb" style="left:{20+k*76}px;height:200px;background:#3B82F6"></div>' for k in range(4))
    rb = "".join(f'<div class="bar rb{k}" style="left:{20+k*76}px;height:200px;background:#6B7280"></div>' for k in range(4))
    h = f'''<div class="bg"></div>
<div id="r-t" class="abs bebas ink shadow" style="top:322px;font-size:120px">DUAS <span class="gold">REGRAS</span></div>
<svg id="r-ln" class="line" viewBox="0 0 10 600" width="10" style="position:absolute;left:499px;top:470px;overflow:visible" stroke="#374151" stroke-width="4"><path pathLength="1" d="M5,0 L5,600"/></svg>
<div id="r-a" class="col" style="left:120px;top:480px"><div class="bebas ink" style="font-size:58px">PROSPERIDADE</div><div style="position:relative;height:330px;width:340px;margin:14px auto 0">{lb}</div><div class="bebas ink" style="font-size:52px;margin-top:16px">TODOS PROSPERAM</div></div>
<div id="r-b" class="col" style="left:530px;top:480px"><div class="bebas ink" style="font-size:58px">MONOPÓLIO</div><div style="position:relative;height:330px;width:340px;margin:14px auto 0">{rb}</div><div class="bebas ink" style="font-size:52px;margin-top:16px">UM ESMAGA OS DEMAIS</div></div>'''
    j = (blur_in("#r-t", a + .05) + draw("#r-ln *", a + .3, .8) +
         f'tl.fromTo("#r-a",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"expo.out"}},{tn-.2:.3f});' +
         f'tl.fromTo("#r-a .lb",{{scaleY:.3}},{{scaleY:1.4,duration:.8,stagger:.05,ease:"expo.out"}},{tn+.4:.3f});' +
         f'tl.fromTo("#r-b",{{x:60,opacity:0}},{{x:0,opacity:1,duration:.55,ease:"expo.out"}},{to-.2:.3f});' +
         f'tl.fromTo("#r-b .rb0",{{scaleY:1}},{{scaleY:1.6,backgroundColor:"#F9FAFB",duration:.7,ease:"expo.out"}},{te-.1:.3f});' +
         f'tl.fromTo("#r-b .rb1,#r-b .rb2,#r-b .rb3",{{scaleY:1}},{{scaleY:.15,duration:.6,stagger:.05,ease:"power3.in"}},{te-.05:.3f});')
    return h, j

# 8 — cópias feitas à mão se espalham
def s_copias(c):
    a = c.a; tc = c.wt("cópias", a)
    pos = [(150, 360, -6), (560, 340, 5), (330, 540, 2), (130, 720, 7), (590, 700, -4)]
    hs = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;rotate:{r}deg">{board_svg(f"cp{k}", 300, 0, 0, "#D6B98C")}</div>' for k, (x, y, r) in enumerate(pos))
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#14110A 50%,#07090F)"></div>
{hs}
<div id="c-t" class="abs bebas ink shadow" style="top:1010px;font-size:96px">CÓPIAS <span class="gold">FEITAS À MÃO</span></div>'''
    j = "".join(draw(f"#cp{k} *", a + .05 + k * .35, .9, .01) for k in range(len(pos))) + blur_in("#c-t", tc - .15)
    return h, j

# 9 — re-gancho: a tela escurece, VIRA em laranja
def s_vira(c):
    a = c.a; tv = c.wt("vira", a)
    h = f'''<div id="w-bg" class="bg" style="background:#030407"></div>
<div id="w-1" class="abs bebas ink" style="top:560px;font-size:110px">E AQUI A HISTÓRIA</div>
<div id="w-2" class="abs bebas orange shadow" style="top:680px;font-size:230px">VIRA</div>'''
    j = (blur_in("#w-1", a + .05, .25) +
         f'tl.fromTo("#w-2",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tv-.15:.3f});')
    return h, j

# 10 — 1935: Charles Darrow vende à Parker Brothers como inventor
def s_darrow(c):
    a = c.a; tc = c.wt("Charles", a); tp = c.wt("Parker", tc); ti = c.wt("inventor", tp)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#151018 50%,#07090F)"></div>
<div id="d-y" class="abs bebas ink" style="top:320px;font-size:150px">1935</div>
<div id="d-n" class="abs bebas gold shadow" style="top:490px;font-size:110px">{letters("CHARLES DARROW")}</div>
<svg id="d-ar" class="line" viewBox="0 0 40 120" width="40" style="position:absolute;left:484px;top:620px;overflow:visible" stroke="#C9CED6" stroke-width="4"><path pathLength="1" d="M20,0 L20,110 M4,92 L20,112 L36,92"/></svg>
<div id="d-p" class="abs bebas ink" style="top:750px;font-size:110px">PARKER BROTHERS</div>
<div style="position:absolute;left:300px;top:885px;rotate:-5deg"><div id="d-st" class="stamp" style="font-size:84px">“O INVENTOR”</div></div>'''
    j = (blur_in("#d-y", a + .05) +
         f'tl.fromTo("#d-n .lt",{{opacity:.25,filter:"blur(5px)"}},{{opacity:1,filter:"blur(0px)",duration:.12,stagger:.04}},{tc-.15:.3f});' +
         draw("#d-ar *", tc + .6, .6) + blur_in("#d-p", tp - .15) + stamp_in("#d-st", ti - .1))
    return h, j

# 11 — clímax: a tarja sai — US$ 500, sem royalties
def s_quinhentos(c):
    a = c.a; tq = c.wt("quinhentos", a); tr = c.wt("royalties", tq)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#1A120A 50%,#07090F)"></div>
<div id="z-1" class="abs bebas ink shadow" style="top:322px;font-size:96px">E LIZZIE?</div>
{deed("z", 440, "REVELADO")}
<div id="z-n" class="abs bebas gold shadow" style="top:900px;font-size:170px">US$ <span id="z-c">0</span></div>'''
    j = (blur_in("#z-1", a + .05) + rise("#z-card", a + .1, 50, .5) +
         f'tl.to("#z-bar",{{scaleX:0,duration:.45,ease:"power3.in"}},{tq-.2:.3f});' +
         f'tl.fromTo("#z-val",{{color:"#1B1F27"}},{{color:"#C2410C",duration:.3}},{tr-.1:.3f});' +
         f'tl.fromTo("#z-n",{{opacity:0}},{{opacity:1,duration:.2}},{tq-.1:.3f});' + counter("z-c", 0, 500, tq - .1, 1.0))
    return h, j

# 12 — contraste: Darrow milionário × Lizzie fora da história oficial
def s_contraste(c):
    a = c.a; tm = c.wt("milionário", a); te = c.wt("Ela", tm); to = c.wt("oficial", te)
    h = f'''<div class="bg"></div>
<svg id="x-ln" class="line" viewBox="0 0 10 600" width="10" style="position:absolute;left:499px;top:340px;overflow:visible" stroke="#374151" stroke-width="4"><path pathLength="1" d="M5,0 L5,600"/></svg>
<div id="x-a" class="col" style="left:120px;top:380px"><div class="bebas ink" style="font-size:84px">DARROW</div><div class="bebas gold shadow" style="font-size:118px;margin-top:20px;line-height:1">MILIO-<br>NÁRIO</div><div class="foot" style="position:relative;left:0;width:360px;margin-top:20px">royalties da Parker</div></div>
<div id="x-b" class="col" style="left:530px;top:380px"><div id="x-bn" class="bebas ink" style="font-size:84px">LIZZIE MAGIE</div><div class="bebas ink" style="font-size:72px;margin-top:20px;line-height:1.05">FORA DA HISTÓRIA OFICIAL</div><div class="foot" style="position:relative;left:0;width:360px;margin-top:20px">US$ 500, uma única vez</div></div>
<div id="x-f" class="foot" style="top:1010px">Fontes: British Library; Lemelson-MIT</div>'''
    j = (rise("#x-a", a + .05, 50, .6) + draw("#x-ln *", a + .3, .8) + rise("#x-b", te - .15, 50, .6) +
         f'tl.to("#x-bn",{{color:"#6B7280",duration:.6,ease:"power2.inOut"}},{to-.4:.3f});' + blur_in("#x-f", to + .1))
    return h, j

# 13 — anos 70: o processo desenterra as patentes
def s_processo(c):
    a = c.a; tp = c.wt("processo", a); td = c.wt("desenterra", tp)
    h = f'''<div class="bg" style="background:linear-gradient(180deg,#07090F,#0E1320 50%,#07090F)"></div>
<div id="o-y" class="abs bebas ink" style="top:320px;font-size:150px">ANOS 70</div>
<div id="o-s" class="abs bebas ink" style="top:480px;font-size:60px">BRIGA NA JUSTIÇA COM A PARKER</div>
<div style="position:absolute;left:150px;top:580px;width:708px;rotate:-1deg"><div id="o-card" class="card" style="position:relative;padding:28px 42px 26px">
 <div class="meta">PATENTE DOS EUA Nº 748.626 · 1904</div><hr>
 <div class="bebas" style="font-size:80px;line-height:1">THE LANDLORD’S GAME</div>
 <div class="meta" style="margin-top:16px">INVENTORA: LIZZIE J. MAGIE</div></div></div>
<div id="o-g" class="abs bebas gold shadow" style="top:890px;font-size:76px">PATENTES REENCONTRADAS</div>
<div id="o-f" class="foot" style="top:1010px">Ralph Anspach, criador do “Anti-Monopoly”, 1973</div>'''
    j = (blur_in("#o-y", a + .05) + blur_in("#o-s", tp - .2) +
         f'tl.fromTo("#o-card",{{y:260,opacity:0,filter:"blur(10px)"}},{{y:0,opacity:1,filter:"blur(0px)",duration:.9,ease:"expo.out"}},{td-.25:.3f});' +
         blur_in("#o-g", td + .5) + blur_in("#o-f", td + .7))
    return h, j

# 14 — frase-síntese + pergunta + assinatura
def s_final(c):
    a = c.a; tp = c.wt("perdeu", a); tq = c.wt("Qual", tp)
    w1 = "".join(f'<span class="wd">{w}</span>' for w in "ELA CRIOU UM JOGO CONTRA O MONOPÓLIO".split())
    h = f'''<div class="bg" style="background:#05060A"></div>
<div id="f-1" class="abs bebas ink" style="top:330px;font-size:96px;line-height:1">{w1}</div>
<div id="f-2" class="abs bebas gold shadow" style="top:660px;font-size:90px">E PERDEU O PRÓPRIO JOGO</div>
<div id="f-q" class="abs" style="top:900px;font-family:MontXB;font-size:46px;color:var(--ink)">Qual regra você escolheria?</div>
<div id="f-s" class="abs bebas" style="top:1010px;font-size:44px;letter-spacing:10px;color:#C9CED6">IMPÉRIO DE IDEIAS</div>'''
    j = (f'tl.fromTo("#f-1 .wd",{{color:"#4B5563"}},{{color:"#F9FAFB",duration:.1,stagger:.1}},{a+.05:.3f});' +
         blur_in("#f-2", tp - .15) + blur_in("#f-q", tq - .1) + blur_in("#f-s", c.L[14][1] + .3, .3))
    return h, j

SCENES = [s_hook, s_teaser, s_lizzie, s_george, s_patente, s_tabuleiro, s_regras, s_copias, s_vira, s_darrow, s_quinhentos, s_contraste, s_processo, s_final]
