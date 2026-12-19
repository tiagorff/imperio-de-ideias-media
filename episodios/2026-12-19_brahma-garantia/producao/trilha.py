# Trilha original + efeitos sintetizados (sem material de terceiros)
import numpy as np, json, wave, os
SR = 48000
BASE = os.path.dirname(os.path.abspath(__file__))
TIM = json.load(open(os.path.join(BASE, "timing.json")))
L = {l["i"]: (l["start"], l["end"]) for l in TIM["lines"]}
TOT = TIM["total"]
N = int(TOT * SR)
rng = np.random.default_rng(1)
t = np.arange(N) / SR

def env_ar(n, a, r):
    e = np.ones(n); na = min(n, max(1, int(a * SR))); nr = min(n, max(1, int(r * SR)))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    # vectorised one-pole via lfilter-like recurrence using scipy if available
    try:
        from scipy.signal import lfilter
        return lfilter([1 - a], [1, -a], x)
    except Exception:
        for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
        return y
def hp(x, fc): return x - lp(x, fc)
def add(buf, sig, at):
    i = int(at * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(sig)); buf[i:j] += sig[:j - i]
def note(f): return 440 * 2 ** ((f - 69) / 12)
def saw(f, d, det=0.0):
    tt = np.arange(int(d * SR)) / SR
    s = 0
    for dd in (-det, 0, det):
        ph = (tt * f * (1 + dd)) % 1; s = s + (2 * ph - 1)
    return s / 3
def sine(f, d):
    tt = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * f * tt)

mus = np.zeros(N)
BPM = 96; beat = 60 / BPM
# chord progression (MIDI roots) per section
prog_a = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]  # Am F C G
prog_b = [[50, 53, 57], [57, 60, 64], [52, 56, 59], [57, 60, 64]]  # Dm Am E Am (tense)
prog_c = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [52, 56, 59, 64]]

def pads(t0, t1, prog, lvl, cutoff):
    bar = beat * 4; k = 0; x = t0
    while x < t1:
        d = min(bar, t1 - x) + 0.4
        ch = prog[k % len(prog)]
        sig = sum(saw(note(m), d, 0.004) for m in ch) / len(ch)
        sig = lp(sig, cutoff) * env_ar(len(sig), 0.35, 0.45) * lvl
        add(mus, sig, x); x += bar; k += 1

def drone(t0, t1, root, lvl):
    d = t1 - t0
    s = (sine(note(root - 12), d) * .7 + sine(note(root - 24), d) * .5) * env_ar(int(d * SR), 0.8, 1.0) * lvl
    add(mus, s, t0)

def pulse(t0, t1, prog, lvl, cutoff=1800, div=2):
    step = beat / div; x = t0; k = 0
    while x < t1:
        ch = prog[int((x - t0) / (beat * 4)) % len(prog)]
        m = ch[0] + (12 if k % 4 == 2 else 0)
        s = lp(saw(note(m - 12), 0.18, 0.002), cutoff) * np.exp(-np.arange(int(0.18 * SR)) / SR * 18) * lvl
        add(mus, s, x); x += step; k += 1

def tick(t0, t1, lvl):
    x = t0
    while x < t1:
        n = int(0.03 * SR); s = hp(rng.standard_normal(n), 6000) * np.exp(-np.arange(n) / SR * 160) * lvl
        add(mus, s, x); x += beat / 2

def kick(at, lvl=1.0, f0=110, dec=6):
    n = int(0.9 * SR); tt = np.arange(n) / SR
    f = 45 + (f0 - 45) * np.exp(-tt * 18); ph = 2 * np.pi * np.cumsum(f) / SR
    add(mus, np.sin(ph) * np.exp(-tt * dec) * lvl, at)

def boom(at, lvl=1.0):
    kick(at, lvl * 1.2, 90, 2.2)
    n = int(2.0 * SR); s = lp(rng.standard_normal(n), 300) * np.exp(-np.arange(n) / SR * 2.5) * lvl * .8
    add(mus, s, at)

def riser(t0, t1, lvl):
    n = int((t1 - t0) * SR); tt = np.arange(n) / SR
    nz = rng.standard_normal(n); out = np.zeros(n); seg = 2048
    for i in range(0, n, seg):
        fc = 300 + 5000 * (i / n) ** 2; out[i:i + seg] = lp(nz[i:i + seg], fc)
    add(mus, out * (tt / tt[-1]) ** 2 * lvl, t0)

def whoosh(at, lvl=.5, d=.5):
    n = int(d * SR); tt = np.linspace(0, 1, n); nz = rng.standard_normal(n); out = np.zeros(n); seg = 1024
    for i in range(0, n, seg):
        fc = 400 + 4000 * np.sin(np.pi * i / n); out[i:i + seg] = hp(lp(nz[i:i + seg], fc), 200)
    add(mus, out * np.sin(np.pi * tt) ** 2 * lvl, at - d * .55)

def blip(at, f, lvl=.18):
    s = np.sign(sine(f, .06)) * env_ar(int(.06 * SR), .002, .03) * lvl; add(mus, lp(s, 4000), at)

def coin_sfx(at, lvl=.16):
    s = (sine(2637, .25) + .6 * sine(3951, .25)) * np.exp(-np.arange(int(.25 * SR)) / SR * 14) * lvl
    add(mus, s, at); add(mus, s * .7, at + .07)

def stamp(at): kick(at, 1.1, 160, 14); add(mus, lp(rng.standard_normal(int(.12 * SR)), 1500) * np.exp(-np.arange(int(.12 * SR)) / SR * 40) * .6, at)

def tape(t0, t1, lvl=.05):
    n = int((t1 - t0) * SR); tt = np.arange(n) / SR
    s = lp(rng.standard_normal(n), 900) * (1 + .5 * np.sin(2 * np.pi * 7 * tt)) * lvl * env_ar(n, .2, .3)
    add(mus, s, t0)

def shimmer(at, lvl=.12):
    for k, m in enumerate([81, 84, 88, 93]):
        s = sine(note(m), 2.0) * np.exp(-np.arange(int(2 * SR)) / SR * 2.2) * lvl; add(mus, s, at + k * .08)

import json as _j
W2=_j.load(open(os.path.join(BASE,"words.json")))
def wt(word, after):
    for w in W2:
        if w[0] >= after - .05 and word.lower() in w[2].lower(): return w[0]
    return after
# EP27 Brahma/Garantia — gancho (1–2), o banco (3–4), a cerveja (5–6), virada: crise + venda (7–8), Ambev (9), clímax: o sonho (10), 52 bi (11), pergunta (12)
boom(0.05, 1.0); drone(0.0, TOT, 45, .13)
stamp(wt("banqueiros", 0)); stamp(wt("rindo", L[2][0]))
pads(0.0, L[3][0], prog_b, .08, 1100)
pads(L[3][0], L[5][0], prog_a, .09, 1400); pulse(L[3][0], L[5][0], prog_a, .05, 1500)
x = L[3][0]; tick(x, x + .9, .05); stamp(wt("Garantia", L[3][0])); stamp(wt("sócios", L[4][0]))
pads(L[5][0], L[7][0], prog_a, .09, 1600); pulse(L[5][0], L[7][0], prog_a, .06, 1700)
x = L[5][0]; tick(x, x + .9, .05); boom(wt("Brahma", L[5][0]), .7); stamp(wt("perdia", L[5][0]))
stamp(wt("custos", L[6][0])); coin_sfx(wt("bônus", L[6][0]))
riser(L[6][1] - 1.0, L[7][0], .10); boom(L[7][0], 1.0)
drone(L[7][0], L[8][0], 38, .12); pads(L[7][0] + .8, L[8][0], prog_b, .07, 900)
kick(wt("cento", L[7][0] + 1), .6, 90, 5)
pads(L[8][0], L[10][0], prog_c, .08, 1800); stamp(wt("vendido", L[8][0])); boom(wt("cerveja", L[8][0] + .5), .8); shimmer(wt("fica", L[8][0]), .1)
boom(wt("Ambev", L[9][0]), .8); shimmer(wt("Ambev", L[9][0]), .1)
riser(L[9][1] - .6, L[10][0] + .2, .08); drone(L[10][0], L[11][0], 38, .10)
pads(L[10][0], L[11][0], prog_b, .07, 1500)
stamp(wt("comprar", L[10][0])); stamp(wt("Anheuser", L[10][0])); shimmer(wt("Budweiser", L[10][0]), .12)
pads(L[11][0], L[12][0], prog_c, .09, 1900); pulse(L[11][0], L[12][0], prog_c, .05, 1800, 2)
x = wt("cinquenta", L[11][0]); tick(x, x + 1.0, .05); boom(x + 1.0, .9)
pads(L[12][0], TOT, prog_a, .08, 1400); shimmer(wt("não", L[12][0]), .1)
for i in (2, 3, 4, 5, 6, 8, 9, 10, 11, 12): whoosh(L[i][0] - .1, .4)
shimmer(TOT - 1.2, .08)
mus = mus / (np.max(np.abs(mus)) + 1e-9) * .8
out = (np.clip(mus, -1, 1) * 32767).astype(np.int16)
with wave.open(os.path.join(BASE, "music.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
print("music ok", len(out) / SR)
