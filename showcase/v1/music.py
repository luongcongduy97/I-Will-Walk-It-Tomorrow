#!/usr/bin/env python3
"""Owed Steps: the trailer's own music, written and synthesised here. Only numpy. python3 music.py out.wav

A waltz at 120 bpm: one bar is 1.5 s, so picture and music share one ruler (see shots.mjs).
Three ideas carry it, all taken from what the game is about:
  the missing note   every phrase opens with a hole where its D should be. The hole is filled once, under the title.
  borrowed music     the glass plays the phrase first, out of tomorrow; harp and music box play the same notes later, when the steps are walked.
  the snowball       the low strings gain one note a bar, and never give one back until the ball bursts.
"""
import sys, wave
import numpy as np
SR = 48000; Q = .5; BARS = 46; T = BARS * 3 * Q; N = int((T + 6) * SR); rnd = np.random.default_rng(24)
at = lambda bar, beat=0.: (bar * 3 + beat) * Q
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
dry = np.zeros((2, N)); wet = np.zeros((2, N))
def put(t, s, pan=0., g=1., send=.3, human=.0):
    i = int(max(0, t + (rnd.uniform(-human, human) if human else 0)) * SR); s = s[:max(0, N - i)]; a = (pan + 1) * np.pi / 4; L, R = np.cos(a) * g * 1.2, np.sin(a) * g * 1.2; d = int(abs(pan) * .0005 * SR)
    for c, k in ((0, L), (1, R)):
        j = i + (d if (pan > 0) == (c == 0) else 0); q = s[:max(0, N - j)]; dry[c, j:j + len(q)] += q * k; wet[c, j:j + len(q)] += q * k * send
tt = lambda d: np.arange(int(d * SR)) / SR
def filt(x, f):                                    # f(hz) -> gain, zero phase
    n = 1 << int(np.ceil(np.log2(len(x) + 4096))); return np.fft.irfft(np.fft.rfft(x, n) * f(np.fft.rfftfreq(n, 1 / SR)), n)[:len(x)]
lp = lambda fc, k=2: (lambda f: 1 / (1 + (f / fc) ** (2 * k)))
bp = lambda a, b, k=2: (lambda f: (1 / (1 + (f / b) ** (2 * k))) * (1 - 1 / (1 + (f / a) ** (2 * k))))
memo = {}
def cached(f):
    def g(*a, **k):
        key = (f.__name__, a, tuple(sorted(k.items())))
        if key not in memo: memo[key] = f(*a, **k)
        return memo[key]
    return g
fade = lambda n, s: np.minimum(1, np.arange(n)[::-1] / (s * SR))
# ---- instruments ----
def modal(f, parts, dur, atk=.002):
    t = tt(dur); s = np.zeros_like(t)
    for r, a, d in parts:
        if f * r < 15000: s += a * np.sin(2 * np.pi * f * r * t + r) * np.exp(-t / d)
    return s * np.minimum(1, t / atk) * fade(len(t), .05)
@cached
def box(m):                                        # a steel comb on a wooden lid
    f = hz(m); k = min(1, (hz(84) / f) ** .6); s = modal(f, [(1, 1, 1.15 * k + .2), (1.0016, .5, .9), (2.005, .22, .5), (3.01, .1, .25), (5.42, .24, .16), (6.27, .16, .26), (10.9, .05, .04)], 3)
    t = tt(.03); s[:len(t)] += filt(rnd.normal(0, 1, len(t)), bp(1500, 6000)) * np.exp(-t / .004) * .25; return s * .52 * k ** .4
@cached
def harp(m, dur=2.6, beta=.17):
    f = hz(m); return modal(f * 1, [(k * np.sqrt(1 + .00012 * k * k), np.sin(np.pi * k * beta) / k ** .95, 1.5 / (1 + .10 * k * k * (f / 300) ** .5)) for k in range(1, 26)], dur, .0015) * .42
@cached
def pizz(m): return harp(m, .5, .23) * np.exp(-tt(.5) / .16) * 1.5
@cached
def glass(m, dur=3.2):                             # the walker from tomorrow: hollow, slow to speak, two rims that beat
    f = hz(m); s = modal(f, [(1, 1, 1.6), (1.0045, .7, 1.5), (2.0, .08, .8), (2.32, .22, .9), (4.25, .11, .5), (6.63, .05, .3)], dur, .03); t = tt(dur); return s * (1 + .12 * np.sin(2 * np.pi * 5.1 * t)) * .26
def bowed(m, dur, voices=5, bright=1., atk=.35, rel=.5, seed=0):
    f = hz(m); t = tt(dur + rel); r = np.random.default_rng(m * 7 + seed); s = np.zeros_like(t); H = int(min(26, 7500 / f))
    for v in range(voices):
        ph = 2 * np.pi * np.cumsum(f * 2 ** ((r.uniform(-7, 7) + 9 * np.minimum(1, t / .6) * np.sin(2 * np.pi * r.uniform(4.6, 5.7) * t + r.uniform(0, 6))) / 1200)) / SR + r.uniform(0, 6)
        for k in range(1, H + 1): s += np.sin(k * ph) * k ** -1.15 / (1 + (k * f / (2300 * bright)) ** 2)
    e = np.minimum(1, t / atk) ** 1.3 * np.where(t > dur, np.exp(-(t - dur) / (rel / 4)), 1); return filt(s * e / voices, lambda q: 1 + .7 * np.exp(-((q - 480) / 200) ** 2) + .5 * np.exp(-((q - 1150) / 350) ** 2)) * .3
@cached
def spic(m, hard=1.):                              # a short bow stroke with rosin in it
    t = tt(.34); s = bowed(m, .16, 4, 1.1 * hard, .012, .16)[:len(t)]; s = np.pad(s, (0, len(t) - len(s))); return (s * np.exp(-t / .11) + filt(rnd.normal(0, 1, len(t)), bp(500, 2600)) * np.exp(-t / .018) * .05 * hard) * 1.7
def voices(m, dur, atk=.6, rel=.9, ah=1., seed=3):
    f = hz(m); t = tt(dur + rel); r = np.random.default_rng(m * 3 + seed); s = np.zeros_like(t); H = int(min(30, 6000 / f))
    for v in range(6):
        ph = 2 * np.pi * np.cumsum(f * 2 ** ((r.uniform(-11, 11) + 16 * np.minimum(1, t / .9) * np.sin(2 * np.pi * r.uniform(4.9, 5.9) * t + r.uniform(0, 6))) / 1200)) / SR + r.uniform(0, 6)
        for k in range(1, H + 1): s += np.sin(k * ph) / k
    e = np.minimum(1, t / atk) ** 1.5 * np.where(t > dur, np.exp(-(t - dur) / (rel / 4)), 1); F = [(520 + 220 * ah, 90, 1), (880 + 320 * ah, 110, .6), (2600, 180, .16), (3300, 250, .07)]
    return filt(s * e / 6, lambda q: sum(a * np.exp(-((q - c) / (w * 1.6)) ** 2) for c, w, a in F) + .06 * lp(900)(q)) * .75
@cached
def church(m=59, dur=7.):  # tuned to B, as in the game: the minor third inside a bell is then the D of the song
    return modal(hz(m), [(.5, .55, 5), (1, .8, 3), (1.189, .7, 2.4), (1.5, .3, 1.7), (2, .75, 2), (2.51, .2, .9), (3.0, .22, .8), (4.17, .13, .5), (5.4, .08, .3)], dur, .003) * .3
@cached
def felt(p=1.):
    t = tt(.7); return (np.sin(2 * np.pi * np.cumsum(46 * p + 60 * p * np.exp(-t / .028)) / SR) * np.exp(-t / .17) + filt(rnd.normal(0, 1, len(t)), lp(420)) * np.exp(-t / .03) * .7) * .75
@cached
def boom():
    t = tt(3.2); s = np.sin(2 * np.pi * np.cumsum(41 + 70 * np.exp(-t / .06)) / SR) * np.exp(-t / .75) + filt(rnd.normal(0, 1, len(t)), lp(170, 1)) * np.exp(-t / .22) * 1.5; return np.tanh(s * 2.4) * .62
@cached
def bells():                                       # a strap of sleigh bells
    t = tt(.4); s = sum(np.sin(2 * np.pi * f * t + p) * np.exp(-t / d) for f, p, d in zip(rnd.uniform(3800, 7800, 26), rnd.uniform(0, 6, 26), rnd.uniform(.03, .13, 26))); return s * np.minimum(1, t / .004) * .085
@cached
def tick(hi=1): f = 1240 if hi else 930; return modal(f, [(1, 1, .022), (1.72, .5, .012), (2.9, .25, .006)], .15, .0006) * .6
@cached
def snow(seed=0):                                  # one boot on snow, used as the shaker
    r = np.random.default_rng(seed); t = tt(.2); g = np.zeros_like(t)
    for i in range(34): j = int(r.beta(1.6, 3) * .16 * SR); n = r.integers(20, 90); g[j:j + n] += r.uniform(.3, 1) * np.hanning(n)[:len(g[j:j + n])]
    return filt(r.normal(0, 1, len(t)) * g, bp(1100, 7000)) * .5
def breath(m, dur, seed=1):                        # flute
    f = hz(m); t = tt(dur + .15); v = 5 * np.minimum(1, t / .5) * np.sin(2 * np.pi * 5.2 * t); ph = 2 * np.pi * np.cumsum(f * 2 ** (v / 1200)) / SR; s = np.sin(ph) + .28 * np.sin(2 * ph) + .1 * np.sin(3 * ph); n = filt(np.random.default_rng(seed).normal(0, 1, len(t)), bp(f * .8, f * 2.4)) * .1
    return (s + n) * np.minimum(1, t / .07) * np.where(t > dur, np.exp(-(t - dur) / .04), 1) * .16
def swell(notes, dur, g=1.):                       # a chord played backwards: something is being taken from later
    s = sum(np.pad(harp(m, 2.6), (0, max(0, int(dur * SR) - int(2.6 * SR))))[:int(dur * SR)] for m in notes); n = filt(rnd.normal(0, 1, len(s)), bp(600, 5000)) * np.exp(-tt(dur) / (dur / 4)) * .05; return ((s * .8 + n) * np.exp(-tt(dur) / (dur / 2.2)))[::-1] * g
def rumble(dur, a=0., b=1.):                       # the ball as a drum roll, heavier once a turn
    t = tt(dur); s = filt(rnd.normal(0, 1, len(t)), bp(32, 150)) * (a + (b - a) * (t / dur) ** 1.6); return s * (.65 + .35 * np.sin(2 * np.pi * t / 1. - 1.2) ** 2) * fade(len(t), .06) * 1.3
def pad(bar, beats, notes, g, f=bowed, beat=0., **k):
    g *= .62
    for i, m in enumerate(notes): put(at(bar, beat), f(m, beats * Q, **k), (i / max(1, len(notes) - 1) - .5) * 1.1, g, .45)
def line(ins, seq, g, pan=0., send=.4, up=0):      # seq: (bar, beat, note, loudness)
    for b, q, m, v in seq: put(at(b, q), ins(m + up), pan + rnd.uniform(-.08, .08), g * v, send, .005)

# ---- the tune. The first beat of each half is empty on purpose ----
A = [(0, 1, 78, .8), (0, 2, 81, .9), (1, 0, 83, 1), (1, 1.5, 81, .7), (1, 2, 78, .8), (2, 0, 79, .95), (2, 2, 74, .7), (3, 0, 76, .9), (3, 2, 73, .65), (4, 1, 78, .8), (4, 2, 81, .9), (5, 0, 86, 1), (5, 1.5, 85, .7), (5, 2, 83, .8), (6, 0, 79, .9), (6, 1, 78, .8), (6, 2, 76, .8), (7, 0, 76, .85)]
CH = [[50, 57, 62, 66], [47, 54, 62, 66], [43, 50, 59, 62], [45, 52, 57, 61], [42, 50, 57, 62], [43, 50, 59, 62], [40, 52, 55, 62], [45, 52, 55, 61]]
tune = lambda b0, bars=range(8), **k: [(b0 + b - bars[0], q, m, v) for b, q, m, v in A if b in bars]
CHASE = [38, 45, 38, 41, 38, 45, 46, 45, 50, 45, 41, 40]                     # twelve sixteenths wide; the snowball uses the first n of them
def ostinato(bar, n, root=0, g=.5, hard=1., maj=0):       # n notes, spread as evenly as the bar allows
    row = [c + (maj > 0 and c == 41) + (maj > 1 and c == 46) for c in CHASE]                # maj 1: a major third, 2: and a major sixth
    for i in range(n): p = i * 3 / n; put(at(bar, p), spic(row[i % 12] + root, hard), -.35 + .1 * (i % 3), g * (1 if i == 0 else .74), .22); put(at(bar, p), spic(row[i % 12] + root + 12, hard), .4, g * .42, .25)

# T00 · 0-1 · tomorrow is right behind you
put(0, boom(), 0, 1, .5); put(0, church(50), .1, .5, .6); put(0, rumble(2.6, .5, 1.3), 0, .8, .2)
for b, n in ((0, 6), (1, 12)): ostinato(b, n, 0 if b == 0 else -4, .62, 1.3, 0 if b == 0 else 2)
pad(0, 3, [50, 57, 62, 65], .5, atk=.05); pad(1, 2.4, [46, 58, 62, 65], .62, atk=.05); pad(0, 5.4, [74, 77], .28, voices, atk=.5)
for q in (0, 1, 1.5, 2, 3, 3.5, 4, 4.5, 5, 5.25): put(at(0, q), felt(), 0, .7 + .05 * q, .3)
put(at(1, 0), boom(), 0, .7, .5); put(at(1, .6), swell([74, 78, 81, 86], 1.2), 0, .5, .5)
# S01-S03 · 2-9 · the waltz, with holes in it
line(box, tune(2), .95, .12, .5); line(box, [t for t in tune(2) if t[0] < 6], .13, -.3, .7, 12)
for b in range(8):
    c = CH[b]; warm = b >= 4; put(at(2 + b), harp(c[0]), -.25, .42 if warm else .26, .4, .006)
    for i, q in enumerate((1, 2)): put(at(2 + b, q), harp(c[2 + i % 2]), .3, .3 if warm else .17, .45, .006); put(at(2 + b, q), harp(c[1]), .1, .2 if warm else .12, .45, .006)
    if warm: pad(2 + b, 3, c, .3 if b < 6 else .38, atk=.25); put(at(2 + b), pizz(c[0] - 12 if c[0] > 47 else c[0]), 0, .5, .2)
pad(2, 11, [50, 57], .1, voices, atk=2, ah=0.)
for i, m in enumerate((62, 66, 69, 74, 78, 81, 86, 90)): put(at(6) + i * .045 - .02, harp(m), -.5 + i * .13, .3, .6)   # the lantern catches
put(at(6), felt(), 0, .35, .4)
for b in (8, 9): [put(at(b, q), bells(), .3, .35 if q else .6, .3) for q in (0, 1, 2)]
for b, q, m, d in ((8, 0, 71, .9), (8, 2, 74, .45), (9, 0, 73, 1.2)): put(at(b, q), breath(m + 12, d), -.3, .5, .55)
# S04 · 10-11 · the clock
qs = [*np.arange(0, 3, .5), *np.arange(3, 4.5, 1 / 3), *np.arange(4.5, 5.99, .25)]
for i, q in enumerate(qs): put(at(10, q), tick(i % 2 == 0), .25 - .5 * (i % 2), .45 + .09 * q, .35); put(at(10, q), pizz((52, 59, 55, 59)[i % 4] if q < 3 else (45, 57, 52, 58)[i % 4]), -.2, .42 + .06 * q, .3)
pad(10, 3, [40, 52, 59, 67], .3, atk=.8); pad(11, 2.8, [45, 52, 59, 67], .42, atk=.5); put(at(11, 0), church(), .2, .3, .7); put(at(10), felt(), 0, .5, .3); put(at(11), felt(), 0, .6, .3)
# S05 · 12-14 · each step of the path is a note, the price is the low string underneath it
PENTA = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 86, 88, 90, 93]; k = 0
for i in range(23):
    u = i / 22; p = .45 + 2.95 * (np.arccos(1 - 2 * u) / np.pi * .5 + u * .5); n = PENTA[min(13, int(u * 9) + (i % 3))]; put(at(12) + p, glass(n, 2.2), np.sin(i) * .5, .3 + .2 * u, .6); put(at(12) + p, pizz(n - 12), -.3, .3, .3)
pad(12, 3, [50, 57, 62, 66], .2, atk=.4); pad(13, 3, [48, 57, 62, 66], .25, atk=.3); pad(14, 1.5, [47, 54, 62, 66], .34, atk=.2)
for b, m, g in ((12, 38, .3), (13, 36, .5), (14, 35, .75)): put(at(b), bowed(m, 1.5, 5, .6, .15, .4), 0, g, .2)
put(at(14, 1.5), boom(), 0, .55, .5); put(at(14, 1.5), swell([62, 69, 74, 76, 81], .75), 0, .9, .4); put(at(14, 1.5), church(), 0, .22, .6)
# S06 · 15-17 · out of tomorrow: the phrase in glass, three notes to a beat, as fast as it runs
GL = [74, 78, 81, 83, 81, 78, 79, 83, 86, 88, 86, 83]
for i, m in enumerate(GL): put(at(15, i / 3) - .03, glass(m, 2.4), .7 - i * .08, .5, .65); put(at(15, i / 3) - .03, snow(i % 5), .7 - i * .08, .5, .2)
pad(15, 3, [50, 62, 69], .2, voices, atk=.2, ah=0.); pad(16, 3, [43, 59, 67], .24, voices, atk=.2, ah=.3)
put(at(17), glass(74, 4), -.2, .7, .7); put(at(17), glass(81, 4), .3, .6, .7); put(at(17), glass(76, 4), 0, .35, .7); put(at(17), boom(), 0, .3, .5); pad(17, 2.6, [38, 50, 57, 64], .34, atk=.1)
# S07 · 18-21 · midnight, and what stands at the start of the path
put(at(18), church(), 0, .95, .75); put(at(19), church(), .1, .6, .8); put(at(18), boom(), 0, .4, .4)
pad(18, 6, [35, 47, 54], .34, atk=1.2, bright=.6); pad(19, 3, [50, 57], .2, atk=1.2, bright=.8); pad(20, 3, [34, 46, 53, 62], .3, atk=.6, bright=.8); pad(20, 3, [74, 77], .12, voices, atk=1.2, ah=0.)
for i in range(9): put(at(18, 1 + i), tick(i % 2), .3 if i % 2 else -.3, .5 + .04 * i, .4)
line(glass, [(19, 1, 78, .5), (19, 2, 81, .5), (20, 0, 82, .6)], .7, -.2, .7)
for q, g in ((0, .55), (1, .75), (2, .95)): put(at(20, q), felt(.8), 0, g, .35)                     # three knocks, then it rolls
put(at(20, 1), rumble(2.5, 0, .8), 0, .8, .2); put(at(21), boom(), 0, .9, .5); ostinato(21, 3, 0, .5); pad(21, 3, [38, 50, 57], .4, atk=.05)
for q in (0, 1, 2, 2.5): put(at(21, q), felt(), 0, .8, .25)
# S08-S10 · 22-27 · the chase. 4, 5, 6 ... 12 notes to the bar. The glass phrase comes back in harp and music box, one note to a step
for b, n, r, c in ((22, 4, 0, [50, 57, 62, 65]), (23, 6, -4, [46, 53, 62, 65]), (24, 8, 5, [43, 55, 62, 70]), (25, 9, 0, [50, 57, 65, 69]), (26, 12, 1, [51, 58, 63, 66]), (27, 12, -5, [45, 52, 61, 67])):
    ostinato(b, n, r, .5 + .03 * (b - 22), 1 + .12 * (b - 22), {23: 2, 27: 1}.get(b, 0)); pad(b, 3, c, .34 + .05 * (b - 22), atk=.06); put(at(b), boom(), 0, .45 if b < 25 else .62, .35)
    for q in ((0, 1, 1.5, 2) if b < 25 else (0, .5, 1, 1.5, 2, 2.5)): put(at(b, q), felt(), 0, .72 if q in (0, 1.5) else .5, .25)
    for q in np.arange(0, 3, .5): put(at(b, q), snow(int(q * 2) + b), .4 * (-1) ** int(q * 2), .8, .15)
for i, m in enumerate((74, 78 - 1, 81, 83 - 1, 81, 77, 79, 82, 86)): put(at(22, i), box(m), .15, .8, .45); put(at(22, i), harp(m - 12), -.2, .55, .4)
for i, m in enumerate((86, 87, 88, 90, 92, 94)): put(at(25, i), box(m), .15, .5, .4); put(at(25, i), bowed(m - 24, .5, 4, 1.3, .03, .1), .2, .34 + .05 * i, .4)
put(at(22), rumble(8.6, .3, 1.5), 0, .7, .15); pad(25, 6, [74, 77], .2, voices, atk=2); pad(27, 2.9, [73, 79], .34, voices, atk=.5)
# 28-29 · bowled over: the band falls into the snow, three little bells go round
put(at(28), boom(), 0, 1.25, .6); put(at(28), felt(.7), 0, 1.2, .5); put(at(28), church(50), 0, .35, .8)
for i in range(11): put(at(28, .75 + i * .5), box((93, 97, 90)[i % 3]), np.sin(i * 2.1) * .9, .34 - .015 * i, .8)
pad(28, 6, [38, 45, 53], .24, atk=.6, bright=.5); line(harp, [(29, 0, 62, .5), (29, 1, 65, .5), (29, 2, 64, .5)], .6, -.2, .7)
# S11 · 30-31 · it reaches the door
put(at(29, 2), rumble(1.25, .2, 1.5), 0, .8, .2); put(at(30), felt(), 0, .8, .3); [put(at(30, q), spic(38 + int(q * 2), 1.4), 0, .7, .2) for q in (0, .5, 1)]
put(at(30, 1.5), boom(), 0, 1.35, .7); pad(30, 2.4, [37, 49, 55, 58], .6, beat=1.5, atk=.03); put(at(30, 1.5), church(58), .2, .4, .8); put(at(31, 1), glass(82, 3), .3, .4, .8); put(at(31, 2), glass(79, 3), -.3, .35, .8)
put(at(31), swell([57, 61, 64, 70], 1.45), 0, .55, .4)
# S13 · 32-34 · everything owed at once
for b, r, c in ((32, 0, [50, 57, 62, 65]), (33, -4, [46, 58, 62, 65]), (34, -5, [45, 57, 61, 67])):
    ostinato(b, 12, r, .66, 1.7, {33: 2, 34: 1}.get(b, 0)); pad(b, 3, c, .56, atk=.04, bright=1.2); pad(b, 3, [c[2] + 12, c[3] + 12], .42, voices, atk=.15); put(at(b), boom(), 0, .8, .4); put(at(b), church(), .2, .3, .5)
    for q in np.arange(0, 3, .5): put(at(b, q), felt(1 + .25 * (q % 1)), 0, .85, .25); put(at(b, q), bells(), .4, .9 if q % 1 == 0 else .5, .25); put(at(b, q + .25), snow(int(q * 4)), -.4, .9, .15)
for i, m in enumerate((86, 89, 93, 94, 93, 89, 91, 88, 85)): put(at(32, i), bowed(m - 12, .5, 5, 1.5, .03, .15), .1, .5, .4); put(at(32, i), box(m), -.2, .7, .4); put(at(32, i), breath(m, .45), .3, .4, .4)
put(at(32), rumble(4.5, .6, 1.8), 0, .8, .15)
# S12 · 35-37 · the last step, and the light
pad(35, 2.9, [45, 57, 62, 64], .34, atk=.1); [put(at(35, q), box(m), .1, .6, .6) for q, m in ((1, 78), (2, 81))]; [put(at(35, q), felt(), 0, .4 + .2 * q, .3) for q in (0, 1, 2, 2.5)]; put(at(35, .6), swell([62, 66, 69, 74, 81], 1.2), 0, 1.1, .5)
put(at(36), boom(), 0, 1.1, .7); put(at(36), church(), 0, .5, .8)
for i, m in enumerate((50, 57, 62, 66, 69, 74, 78, 81, 86, 90, 93, 98)): put(at(36) + i * .04, harp(m), -.7 + i * .12, .5, .6); put(at(36) + .1 + i * .06, box(min(98, m + 12)), .7 - i * .12, .22, .7)
for b, c in ((36, [43, 55, 62, 66, 71]), (37, [45, 57, 62, 64, 69])): pad(b, 3, c, .5, atk=.05); pad(b, 3, [c[2] + 12, c[4] + 12], .42, voices, atk=.1); [put(at(b, q), bells(), .3, .7 if q == 0 else .4, .3) for q in (0, 1, 2)]; put(at(b), pizz(c[0]), 0, .9, .2)
for i, (q, m) in enumerate(((0, 86), (1.5, 85), (2, 83), (3, 81), (4, 78), (5, 76))): put(at(36, q), box(m), .1, 1, .5); put(at(36, q), bowed(m - 12, .8, 5, 1.2, .06, .3), -.1, .5, .5)
# S14 · 38-41 · somebody walks up to your door. Their steps are their only music
for s, m in ((-.05, 78), (.783, 81), (1.617, 83), (2.45, 81)): put(at(38) + s, glass(m, 4), -.5 + .25 * s, .75, .85); put(at(38) + s, glass(m - 12, 4), -.5 + .25 * s, .3, .85)
for s in (.783, 2.45): put(at(38) + s, box(98), .2, .12, .9)                                    # the small bell on a scarf that nobody has yet
pad(38, 8.6, [47, 54, 62], .16, atk=1.5, bright=.6); pad(40, 5.6, [43, 55, 59], .13, atk=1.5, bright=.7); pad(38, 9, [66], .07, voices, atk=2, ah=0.)
put(at(41), glass(78, 4), 0, .6, .8); put(at(41), box(66), 0, .6, .7); put(at(41, 1), box(76), 0, .75, .8); put(at(41, 1), glass(76, 3), .1, .4, .8); pad(41, 2.8, [45, 52, 57, 62], .2, atk=.4); put(at(41, 1.2), swell([62, 69, 74, 78, 86], .9), 0, .8, .5)
# S15 · 42-45 · the note that was missing
put(at(42), church(), 0, .75, .8); put(at(42), boom(), 0, .75, .6); put(at(42), box(74), .1, 1.3, .6); put(at(42), box(86), .1, .7, .7); put(at(42), harp(50), 0, .8, .5); put(at(42), bowed(74, .5, 5, 1.2, .04, .2), 0, .6, .5)
END = [(42, 1, 78, .9), (42, 2, 81, 1), (43, 0, 83, 1), (43, 1.5, 81, .8), (43, 2, 78, .9), (44, 0, 79, 1), (44, 1, 78, .9), (44, 2, 76, 1), (45, 0, 74, 1.1)]
line(box, END, 1.05, .1, .5); line(box, END, .3, -.3, .6, 12)
for b, q, m, v in END: put(at(b, q), bowed(m - 12, .7 if b < 45 else 1.6, 5, 1.1, .06, .4), -.1, .42 * v, .5)
for b, c in ((42, [50, 57, 62, 66]), (43, [47, 54, 62, 66]), (44, [45, 55, 62, 64]), (45, [38, 50, 57, 66])):
    pad(b, 3, c, .44, atk=.08); pad(b, 3, [c[2] + 12, c[3] + 12], .34, voices, atk=.2); put(at(b), pizz(c[0]), 0, 1, .2); put(at(b), felt(), 0, .6, .3)
    if b < 45: [put(at(b, q), harp(c[i]), .3, .42, .4) for i, q in ((1, 1), (2, 1.5), (3, 2))]; [put(at(b, q), bells(), .3, .8 if q == 0 else .45, .3) for q in (0, 1, 2)]
for q, m, d in ((0, 81, 1.4), (3, 78, 1.4), (6, 83, .9), (8, 85, .45), (9, 86, 1.3)): put(at(42, q), breath(m, d), -.4, .5, .5)
put(at(45), church(), 0, .5, .8); put(at(45), boom(), 0, .5, .6); [put(at(45) + i * .05, harp(m), -.5 + .1 * i, .4, .6) for i, m in enumerate((50, 57, 62, 66, 69, 74, 78, 81, 86, 90))]

# ---- the room: a snowed-in square swallows the highs first ----
n = int(3.4 * SR); t = np.arange(n) / SR; IR = np.stack([filt(rnd.normal(0, 1, n), bp(120, 700)) * np.exp(-t / .62) + filt(rnd.normal(0, 1, n), bp(700, 2600)) * np.exp(-t / .5) + filt(rnd.normal(0, 1, n), bp(2600, 8000)) * np.exp(-t / .24) for _ in 'LR']); IR *= np.minimum(1, t / .012); IR /= np.sqrt((IR ** 2).sum(1, keepdims=True)); M = 1 << int(np.ceil(np.log2(N + n)))
rev = np.stack([np.fft.irfft(np.fft.rfft(wet[c], M) * np.fft.rfft(np.pad(IR[c], (int(.02 * SR), 0)), M), M)[:N] for c in (0, 1)]); mix = dry + rev * .9
def under(a, b, fc, i=.05, o=.4):                   # for a while the music is heard from under the snow
    global mix
    x = np.arange(N) / SR; w = np.clip((x - a) / i, 0, 1) * np.clip((b - x) / o, 0, 1); mix = mix * (1 - w) + np.stack([filt(c, lp(fc)) for c in mix]) * w
under(at(28) + .12, at(29, 2.4), 900); under(at(30, 1.5) + .2, at(31, 2.6), 1300, .1, .3); under(at(12, .3), at(14, 1.4), 3200, .4, .1)
# ---- a breath of silence before the big arrivals ----
x = np.arange(N) / SR; g = np.ones(N)
for a, d in ((at(2), .10), (at(18), .16), (at(36), .07), (at(42), .10)): g *= 1 - np.clip(1 - np.abs(x - (a - d / 2 - .015)) / (d / 2), 0, 1) ** .5 * .92
mix *= g
# ---- ride the levels, then out ----
mix = np.stack([filt(c, lambda f: (1 - np.exp(-(f / 32) ** 4)) * (1 - .4 / (1 + (f / 85) ** 4)) * (1 + .75 / (1 + (2400 / np.maximum(f, 1)) ** 4)) * (1 - .3 / (1 + (8500 / np.maximum(f, 1)) ** 4))) for c in mix])
LEVEL = [(0, -13), (2, -21), (5, -20), (6, -17.5), (8, -16.5), (10, -17.5), (11, -15.5), (12, -18), (14, -15), (15, -17), (18, -18), (20, -16.5), (21, -14.5), (22, -14), (25, -12.8), (27, -12), (28, -17.5), (30, -14), (31, -19), (32, -11.5), (35, -16), (36, -12), (38, -21), (41, -19), (42, -12.6)]   # (bar, rms in dB): how loud each part of the story is allowed to be
g = np.zeros(N)
for k, (b, db) in enumerate(LEVEL):
    i, j = int(at(b) * SR), int((at(LEVEL[k + 1][0]) if k + 1 < len(LEVEL) else T) * SR); g[i:j] = db - 2.4 - 10 * np.log10((mix[:, i:j] ** 2).mean() * 1.0 + 1e-12)
w = int(.16 * SR); c = np.cumsum(np.pad(g, (w // 2 + 1, w - w // 2 - 1), mode='edge')); g = (c[w - 1:] - np.concatenate([[0], c[:-w]]))[:N] / w; mix *= 10 ** (g / 20)
# a limiter that looks 6 ms ahead
B = 288; pk = np.abs(mix).max(0)[:N // B * B].reshape(-1, B).max(1); need = np.minimum(1, .8 / np.maximum(pk, 1e-6)); need = np.minimum.reduce([np.roll(need, k) for k in (-1, 0, 1)]); r = need.copy()
for i in range(1, len(r)): r[i] = min(need[i], r[i - 1] + (1 - r[i - 1]) * .05)
mix *= np.interp(np.arange(N), np.arange(len(r)) * B + B / 2, r); mix = np.tanh(mix * 1.08) / np.tanh(1.08) * .97
mix *= np.clip((T - x) / 1.1, 0, 1) ** 1.3; mix = mix[:, :int(T * SR)]
out = sys.argv[1] if len(sys.argv) > 1 else 'music.wav'
with wave.open(out, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1).T * 32767 + rnd.uniform(-.5, .5, mix.T.shape)).astype('<i2').tobytes())
print(out, round(T, 1), 's')
