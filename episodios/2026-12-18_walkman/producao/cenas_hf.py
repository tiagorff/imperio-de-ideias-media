# EP26 — Sony Walkman: o toca-fitas que não gravava (MODO FILME v2)
# Imagens GPT Image 2.6 (ElevenLabs) animadas com Kling 2.6 Pro (clipes de 5 s). Dramatização; nenhum rosto real, nenhum logotipo (marcas só em texto).
import math

IMG_W, IMG_H = 1188, 2112  # imagens 9:16 pré-escaladas (altura 2112)

CSS = """
.shot{position:absolute;inset:0;overflow:hidden}
.shot img{position:absolute;left:0;top:0;width:1188px;height:2112px;max-width:none}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,6,10,.62) 0%,rgba(5,6,10,.18) 24%,rgba(5,6,10,0) 40%,rgba(5,6,10,0) 50%,rgba(5,6,10,.34) 63%,rgba(5,6,10,.30) 80%,rgba(5,6,10,.42) 100%)}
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
#vig{background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.42) 100%) !important}
#capband{background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.42) 45%,rgba(0,0,0,0)) !important}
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



CARD = '''<div class="ptag">{lbl}</div><div style="position:relative;height:282px;margin-top:14px">{inner}{bars}</div>'''


def vclip(pre, name, a, b, track=0):
    """clipe animado na raiz: wrapper fixo (câmera via GSAP em #pre-cam) + <video> temporizado, mudo"""
    return (f'<div id="{pre}-w" class="vwrap" style="z-index:0"><div id="{pre}-cam" style="position:absolute;inset:0">'
            f'<video id="{pre}-v" class="clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="{track}" muted playsinline src="assets/vid/{name}.mp4"></video>'
            '</div></div>')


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
        # continuação: último quadro do próprio clipe, seguindo o mesmo push (sem salto)
        r = (push - 1) / (vb - a)
        h = (f'<div id="{pre}9" class="shot" style="opacity:0"><img id="{pre}9-i" src="assets/img/{name}_fim.jpg" style="width:1080px;height:1920px"></div>')
        j += cut_in(f"#{pre}9", vb) + f'tl.fromTo("#{pre}9-i",{{scale:{push}}},{{scale:{push + r * (b - vb):.4f},duration:{b-vb:.3f},ease:"none"}},{vb:.3f});'
    return media, h, j

def slide(sel, a, dx=140):
    return f'tl.fromTo("{sel}",{{x:{dx}}},{{x:0,duration:.5,ease:"expo.out"}},{a:.3f});'

def card(pre, top, inner=""):
    """carta com três linhas tarjadas (#pre-r0..2); inner = as linhas escritas por baixo"""
    bars = "".join(f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:0;top:{k*94}px;width:{w}px;height:84px"></div>' for k, w in enumerate((560, 632, 470)))
    return (f'<div style="position:absolute;left:190px;top:{top}px;width:700px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            + CARD.format(lbl=LBL, inner=inner, bars=bars) + '</div></div>')

def hide(*ids):
    return 'tl.set([' + ",".join(f'"#{i}"' for i in ids) + '],{opacity:0},0);'


BOX = 'background:rgba(5,6,10,.6);padding:4px 14px;-webkit-box-decoration-break:clone;box-decoration-break:clone;border-radius:4px'
def note(id_, top, txt):
    return f'<div id="{id_}" class="note" style="top:{top}px;line-height:1.5"><span style="{BOX}">{txt}</span></div>'

# cartão do loop aberto: os nomes do aparelho fora do Japão, tarjados até o clímax
LBL = "O NOME DELE LÁ FORA:"
ROWS = (("EUA:", "SOUNDABOUT", 600), ("INGLATERRA:", "STOWAWAY", 600))
def card(pre, top, reveal=False):
    inner = "".join(f'<div data-layout-ignore style="position:absolute;left:0;top:{k*104}px;height:94px;line-height:100px;white-space:nowrap">'
                    f'<span style="font-family:MontXB;font-size:30px;color:#1B1F27;letter-spacing:2px;vertical-align:middle">{p}</span> '
                    f'<span style="font-family:Bebas;font-size:92px;letter-spacing:.02em;color:{"#7F1D1D" if k == 0 else "#1B1F27"};vertical-align:middle">{n}</span></div>'
                    for k, (p, n, w) in enumerate(ROWS)) if reveal else ""
    bars = "".join(f'<div id="{pre}-r{k}" class="redact" data-layout-ignore style="left:{0 if not reveal else (82 if k == 0 else 232)}px;top:{k*104+5}px;width:{w - (0 if not reveal else (82 if k == 0 else 232))}px;height:84px"></div>'
                   for k, (p, n, w) in enumerate(ROWS))
    return (f'<div style="position:absolute;left:200px;top:{top}px;width:680px;rotate:-2deg"><div id="{pre}-card" class="paper">'
            f'<div class="ptag">{LBL}</div><div style="position:relative;height:200px;margin-top:14px">{inner}{bars}</div></div></div>')

CHAPTERS = [(1, 2, "PRÓLOGO", "WALKMAN"), (3, 5, "01  A IDEIA", "TÓQUIO"),
            (6, 8, "02  A APOSTA", "1979"), (9, 10, "03  O NOME", "LÁ FORA"),
            (11, 11, "04  O IMPACTO", "MUNDO"), (12, 12, "EPÍLOGO", "E VOCÊ?")]

CHUNKS = {
 1: [("O *Walkman*", 2), ("da *Sony*", 2), ("*não gravava*.", 2), ("E, dentro da Sony,", 4), ("muitos *duvidaram* dele.", 3)],
 2: [("Fora do *Japão*,", 3), ("até o *nome* dele", 4), ("foi *trocado*.", 2), ("*Guarde isso*.", 2)],
 3: [("Tudo começa com", 3), ("*Masaru Ibuka*,", 2), ("cofundador da Sony.", 3), ("Ele quer ouvir", 3), ("*música* no *avião*.", 3)],
 4: [("A base é", 3), ("o *Pressman*,", 2), ("um gravador portátil", 3), ("de *jornalistas*.", 2)],
 5: [("A equipe tira", 3), ("a *gravação*", 2), ("e põe som *estéreo*.", 4), ("Fica pronto", 2), ("em uns *4 meses*.", 4)],
 6: [("Mas vêm", 2), ("as *objeções*:", 2), ("quem *compraria*", 2), ("um toca-fitas", 2), ("que *não grava*?", 3)],
 7: [("Em *1979*,", 7), ("a Sony fabrica", 3), ("só *30 mil*.", 3), ("O primeiro mês", 3), ("é *fraco*.", 2)],
 8: [("Mas, em menos", 3), ("de *3 meses*,", 3), ("*acabam todos*.", 2)],
 9: [("Agora, o *nome*.", 3), ("Nos Estados Unidos,", 3), ("ele vira *Soundabout*.", 3), ("Na Inglaterra,", 2), ("*Stowaway*.", 1)],
 10: [("Um nome por país", 4), ("custa *caro*.", 2), ("A Sony fica", 3), ("com *Walkman*", 2), ("no *mundo todo*.", 3)],
 11: [("Os toca-fitas Walkman", 3), ("chegam a cerca de", 4), ("*200 milhões*", 2), ("de unidades.", 2)],
 12: [("Fazer *menos*", 2), ("pode vender *mais*.", 3), ("Você compraria", 2), ("um aparelho", 2), ("que faz *menos*?", 3)],
}

# 1 — GANCHO / CAPA: marca + tensão desde o quadro 0
def s1(c):
    a, b = c.a, c.b; td = c.wt("duvidaram", a)
    media, hb, jb = bg("a", "capa", a, b)
    h1, j1 = fx("a", a, leak=False, flash=False)
    h = hb + h1 + """
<div style="position:absolute;left:0;top:230px;width:1080px;height:800px;background:radial-gradient(ellipse at 50% 45%,rgba(5,6,10,.62) 0%,rgba(5,6,10,.36) 55%,rgba(5,6,10,0) 80%)"></div>
<div class="tag" style="top:296px;opacity:.95">TÓQUIO, 1979 · DRAMATIZAÇÃO</div>
<div id="a-t0" class="ttl" style="top:345px;font-size:110px">SONY</div>
<div id="a-t1" class="ttl" style="top:440px;font-size:225px">WALKMAN</div>
<div id="a-t2" class="ttl" style="top:665px;font-size:150px;color:#FBBF24">NÃO GRAVAVA</div>
<div id="a-t3" class="ttl" style="top:820px;font-size:84px">E A SONY DUVIDOU DELE</div>"""
    j = (j1 + jb + hide("a-t3") + blur_in("#a-t3", td - .2) +
         f'tl.to("#a-t2",{{scale:1.05,duration:.18,ease:"power2.out"}},{c.wt("gravava", a)-.05:.3f});' +
         f'tl.to("#a-t2",{{scale:1,duration:.3,ease:"power2.inOut"}},{c.wt("gravava", a)+.15:.3f});')
    return h, j, media

# 2 — LOOP ABERTO: o nome lá fora, tarjado
def s2(c):
    a, b = c.a, c.b; tn = c.wt("nome", a); tg = c.wt("Guarde", tn)
    media, hb, jb = bg("b", "porto", a, b)
    h1, j1 = fx("b", a)
    h = hb + h1 + """
<div id="b-t" class="ttl" style="top:310px;font-size:110px">FORA DO JAPÃO</div>
""" + card("b", 450) + """
<div id="b-t2" class="ttl" style="top:790px;font-size:120px;color:#FBBF24">GUARDE ISSO</div>"""
    j = (j1 + jb + hide("b-t2") + blur_in("#b-t", a + .05) +
         f'tl.fromTo("#b-card",{{y:300,opacity:0,rotate:7}},{{y:0,opacity:1,rotate:0,duration:.6,ease:"expo.out"}},{tn-.2:.3f});' +
         pop("#b-t2", tg - .1, 1.2))
    return h, j, media

# 3 — quem é e o que quer
def s3(c):
    a, b = c.a, c.b; tc = c.wt("cofundador", a); tm = c.wt("música", tc)
    media, hb, jb = bg("c", "aviao", a, b)
    h1, j1 = fx("c", a)
    h = hb + h1 + """
<div id="c-n" class="ttl" style="top:310px;font-size:150px">MASARU IBUKA</div>
<div id="c-s" class="ttl" style="top:465px;font-size:84px">COFUNDADOR DA SONY</div>
<div id="c-v" class="ttl" style="top:570px;font-size:120px;color:#FBBF24">MÚSICA NO AVIÃO</div>""" + note("c-o", 705, "ele viajava muito a trabalho")
    h = letters(h, "MASARU IBUKA")
    j = (j1 + jb + f'tl.fromTo("#c-n .l",{{opacity:0,y:24}},{{opacity:1,y:0,duration:.3,stagger:.035,ease:"expo.out"}},{c.wt("Masaru", a)-.1:.3f});' +
         hide("c-s", "c-o", "c-v") + blur_in("#c-s", tc - .15) + pop("#c-v", tm - .12) + fade("#c-o", tc + .3, .97))
    return h, j, media

# 4 — a base: o Pressman
def s4(c):
    a, b = c.a, c.b; tp = c.wt("Pressman", a); tj = c.wt("jornalistas", tp)
    media, hb, jb = bg("d", "pressman", a, b)
    h1, j1 = fx("d", a)
    h = hb + h1 + """
<div id="d-1" class="ttl" style="top:320px;font-size:90px">A BASE</div>
<div id="d-2" class="ttl" style="top:420px;font-size:188px;color:#FBBF24">PRESSMAN</div>
<div id="d-3" class="ttl" style="top:625px;font-size:84px">GRAVADOR DE JORNALISTAS</div>"""
    j = (j1 + jb + slide("#d-w", a) + hide("d-2", "d-3") + blur_in("#d-1", a + .05) + stamp_in("#d-2", tp - .1) + blur_in("#d-3", tj - .5))
    return h, j, media

# 5 — a equipe tira a gravação
def s5(c):
    a, b = c.a, c.b; tg = c.wt("gravação", a); te = c.wt("estéreo", tg); tq = c.wt("quatro", te)
    media, hb, jb = bg("e", "oficina", a, b)
    h1, j1 = fx("e", a, leak=False)
    h = hb + h1 + """
<div id="e-1" class="ttl" style="top:315px;font-size:110px"><span style="position:relative;display:inline-block">GRAVAÇÃO<span id="e-x" style="position:absolute;left:-4%;top:46%;width:108%;height:12px;background:#F9FAFB;transform-origin:left center"></span></span></div>
<div id="e-2" class="ttl" style="top:440px;font-size:110px">+ SOM ESTÉREO</div>
<div id="e-3" class="ttl" style="top:575px;font-size:180px;color:#FBBF24">~<span id="e-n">0</span> MESES</div>"""
    j = (j1 + jb + whip("#e-w", a) + hide("e-2", "e-3") + blur_in("#e-1", tg - .3) +
         f'tl.fromTo("#e-x",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"power3.out"}},{tg+.25:.3f});' +
         blur_in("#e-2", te - .25) + pop("#e-3", tq - .15) + count("e-n", tq - .15, 0, 4, .6))
    return h, j, media

# 6 — as objeções
def s6(c):
    a, b = c.a, c.b; to = c.wt("objeções", a); tq = c.wt("quem", to); tn = c.wt("grava", tq + .5)
    media, hb, jb = bg("f", "reuniao", a, b)
    h1, j1 = fx("f", a)
    h = hb + h1 + """
<div id="f-1" class="ttl" style="top:315px;font-size:110px">AS OBJEÇÕES</div>
<div id="f-2" class="ttl" style="top:445px;font-size:96px">QUEM COMPRARIA</div>
<div id="f-3" class="ttl" style="top:550px;font-size:96px">UM TOCA-FITAS</div>
<div id="f-4" class="ttl" style="top:655px;font-size:136px;color:#FBBF24">QUE NÃO GRAVA?</div>"""
    j = (j1 + jb + hide("f-1", "f-2", "f-3", "f-4") + blur_in("#f-1", to - .2) +
         f'tl.fromTo("#f-2",{{opacity:0,y:90}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{tq-.12:.3f});' +
         blur_in("#f-3", c.wt("toca", tq) - .15) + stamp_in("#f-4", tn - .25))
    return h, j, media

# 7 — 1979: só 30 mil
def s7(c):
    a, b = c.a, c.b; tf = c.wt("fabrica", a); tt = c.wt("trinta", tf); tp = c.wt("primeiro", tt); tw = c.wt("fraco", tp)
    media, hb, jb = bg("g", "fabrica", a, b, 1.05)
    h1, j1 = fx("g", a)
    h = hb + h1 + """
<div id="g-y" class="ttl" style="top:300px;font-size:150px"><span id="g-yn">1975</span></div>""" + note("g-nt", 450, "lançamento no Japão: 1º de julho") + """
<div id="g-p" class="ttl" style="top:530px;font-size:76px">PRIMEIRA LEVA: SÓ</div>
<div id="g-t" class="ttl" style="top:600px;font-size:210px;color:#FBBF24"><span id="g-n">0</span></div>
<div id="g-f" class="ttl" style="top:810px;font-size:96px">1º MÊS: FRACO</div>"""
    j = (j1 + jb + count("g-yn", a + .05, 1975, 1979, .9).replace("toLocaleString('pt-BR')", "toString()") + hide("g-nt", "g-p", "g-t", "g-f") +
         fade("g-nt".join(["#", ""]), a + .7, .97) + fade("#g-p", tf - .1) + pop("#g-t", tt - .15) + count("g-n", tt - .15, 0, 30000, 1.1) +
         stamp_in("#g-f", tw - .25))
    return h, j, media

# 8 — a virada: esgota
def s8(c):
    a, b = c.a, c.b; tm = c.wt("menos", a); ta = c.wt("acabam", tm)
    media, hb, jb = bg("i", "rua_toquio", a, b)
    h1, j1 = fx("i", a)
    h = hb + h1 + """
<div id="i-1" class="ttl" style="top:320px;font-size:110px">EM MENOS DE</div>
<div id="i-2" class="ttl" style="top:430px;font-size:170px">3 MESES</div>
<div style="position:absolute;left:0;top:660px;width:1080px;text-align:center"><div id="i-s" class="stamp" style="display:inline-block;border-color:#FF6B35;color:#FF6B35;rotate:-6deg;font-size:96px">ESGOTADO</div></div>"""
    j = (j1 + jb + hide("i-1", "i-2", "i-s") + blur_in("#i-1", tm - .3) + pop("#i-2", c.wt("três", tm) - .1, 1.25) + stamp_in("#i-s", ta - .05))
    return h, j, media

# 9 — RE-GANCHO + CLÍMAX: as tarjas saem
def s9(c):
    a, b = c.a, c.b; ts = c.wt("Soundabout", a); ti = c.wt("Inglaterra", ts); tw = c.wt("Stowaway", ti)
    media, hb, jb = bg("j", "nova_york", a, b)
    h1, j1 = fx("j", a, leak=False)
    h = hb + h1 + '<div id="j-y" class="ttl" style="top:300px;font-size:130px">AGORA, O NOME</div>' + card("j", 450, reveal=True) + note("j-n", 760, "nomes usados a partir de 1980")
    rv = lambda k, t: f'tl.to("#j-r{k}",{{scaleX:0,duration:.35,ease:"power3.inOut"}},{t:.3f});'
    j = (j1 + jb + hide("j-n") + blur_in("#j-y", a + .05) +
         f'tl.fromTo("#j-card",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"expo.out"}},{a+.6:.3f});' +
         rv(0, ts - .15) + rv(1, tw - .15) + fade("#j-n", ts + .2, .97) +
         f'tl.to("#j-card",{{scale:1.06,duration:.2,ease:"power2.out"}},{tw:.3f});' + f'tl.to("#j-card",{{scale:1,duration:.3,ease:"power2.inOut"}},{tw+.2:.3f});')
    return h, j, media

# 10 — um nome só
def s10(c):
    a, b = c.a, c.b; tc = c.wt("caro", a); tw = c.wt("Walkman", tc); tm = c.wt("mundo", tw)
    media, hb, jb = bg("k", "mapa", a, b)
    h1, j1 = fx("k", a)
    h = hb + h1 + """
<div id="k-1" class="ttl" style="top:315px;font-size:96px">UM NOME POR PAÍS</div>
<div id="k-2" class="ttl" style="top:420px;font-size:110px">CUSTA CARO</div>
<div id="k-3" class="ttl" style="top:560px;font-size:215px;color:#FBBF24">WALKMAN</div>
<div id="k-4" class="ttl" style="top:780px;font-size:96px">NO MUNDO TODO</div>"""
    j = (j1 + jb + hide("k-2", "k-3", "k-4") + blur_in("#k-1", a + .05) + stamp_in("#k-2", tc - .2) + pop("#k-3", tw - .1, 1.3) + blur_in("#k-4", tm - .15))
    return h, j, media

# 11 — consequência: ~200 milhões
def s11(c):
    a, b = c.a, c.b; td = c.wt("duzentos", a)
    media, hb, jb = bg("l", "multidao", a, b)
    h1, j1 = fx("l", a)
    h = hb + h1 + """
<div id="l-1" class="ttl" style="top:315px;font-size:96px">TOCA-FITAS WALKMAN</div>
<div id="l-2" class="ttl" style="top:430px;font-size:230px;color:#FBBF24">~<span id="l-n">0</span></div>
<div id="l-3" class="ttl" style="top:660px;font-size:110px">MILHÕES</div>""" + note("l-o", 780, "vendas acumuladas dos modelos a fita")
    j = (j1 + jb + hide("l-2", "l-3", "l-o") + blur_in("#l-1", a + .05) + pop("#l-2", td - .2) + count("l-n", td - .2, 0, 200, 1.2) +
         blur_in("#l-3", c.wt("milhões", td) - .1) + fade("#l-o", td + .3, .97))
    return h, j, media

# 12 — moral + pergunta
def s12(c):
    a, b = c.a, c.b; tv = c.wt("vender", a); tq = c.wt("Você", tv); tf = c.wt("faz", tq)
    media, hb, jb = bg("o", "banco", a, b)
    h1, j1 = fx("o", a, leak=False)
    h = hb + h1 + """
<div id="o-q1" class="ttl" style="top:340px;font-size:130px">FAZER MENOS</div>
<div id="o-q2" class="ttl" style="top:480px;font-size:110px;color:#FBBF24">PODE VENDER MAIS</div>
<div id="o-p1" class="ttl" style="top:340px;font-size:108px">VOCÊ COMPRARIA</div>
<div id="o-p2" class="ttl" style="top:460px;font-size:96px">UM APARELHO</div>
<div id="o-p3" class="ttl" style="top:565px;font-size:130px;color:#FBBF24">QUE FAZ MENOS?</div>
<div id="o-b" class="tag" style="top:1060px;font-size:28px;letter-spacing:8px;opacity:0">IMPÉRIO DE IDEIAS</div>"""
    j = (j1 + jb + hide("o-q2", "o-p1", "o-p2", "o-p3") + blur_in("#o-q1", a + .05) + pop("#o-q2", tv - .2) +
         out("#o-q1", tq - .27) + out("#o-q2", tq - .27) + blur_in("#o-p1", tq - .02) + blur_in("#o-p2", c.wt("aparelho", tq) - .15) + pop("#o-p3", tf - .15) +
         f'tl.to("#o-b",{{opacity:.8,duration:.6}},{b-2.4:.3f});')
    return h, j, media

SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
