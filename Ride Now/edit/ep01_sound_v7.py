"""Ride Now, Episode 1: sound and score. Called by ep01_recut_v7.py. All times are V4 film times unless noted; m() moves them to the new cut.

The voices are never processed. Everything around them goes through cinematic.py: dark calm beds, softened spikes, low end, canyon air.
"""
import json, os
import numpy as np
import cinematic as C
from ep02_sound import SR, S, amp, bed_loop, db, dec, put, ramp
from score_ep02 import loud_rms

ALLAH = (104.9, 106.1)
HARM = [(2000, -5, 1.2), (4300, -5, 1.6), ("hi", 2800, -7)]
WHIS = [(1600, -2.5, .8), ("hi", 3000, -4)]
STR = [(1770, -3, .8), (3500, -4, 1.4), ("hi", 6000, -5)]
DARK = [("hi", 4000, -4)]


def eq(x, bands):
    n = len(x) + SR; X = np.fft.rfft(x, n, axis=0); f = np.fft.rfftfreq(n, 1 / SR); f[0] = 1e-3; g = np.zeros(len(f))
    for b in bands:
        if b[0] == "hi": g += b[2] / (1 + (b[1] / f) ** 2)
        else: g += b[1] * np.exp(-.5 * (np.log2(f / b[0]) / (b[2] / 2)) ** 2)
    g += -60 / (1 + (f / 28) ** 6)
    return np.fft.irfft(X * amp(g)[:, None], n, axis=0)[:len(x)]


def hall(rt=2.2):
    r = np.random.default_rng(1887); n = S(rt * 1.4); h = r.standard_normal((n, 2)); t = np.arange(n) / SR
    H = np.fft.rfft(h, axis=0); f = np.fft.rfftfreq(n, 1 / SR); f[0] = 1e-3
    H *= (1 / np.sqrt(1 + (170 / f) ** 4) / np.sqrt(1 + (f / 2600) ** 4))[:, None]
    h = np.fft.irfft(H, n, axis=0) * (10 ** (-3 * t / rt))[:, None]; h[:S(.012)] *= ramp(S(.012))
    h = np.concatenate([np.zeros((S(.022), 2)), h]); return h / np.sqrt((h ** 2).sum(0))


def lvl(x):
    d = np.array([db(x[i:i + 2400]) for i in range(0, len(x) - 2400, 2400)])
    return float(np.median(d[d > d.max() - 12]))


def score(W, m, E, total, y, lines, E0):
    CUES = [  # cue, at (new time), cue-in, length, fade in, fade out, dB, EQ, hall
        ("m_far_t1", 8.60, 0.0, 8.40, .6, 2.4, -5, DARK, -14), ("s1_dawn", 16.0, 0.0, 24.40, 1.5, 1.8, -5, HARM, -18),
        ("m_far_t1", m(50.90), 0.0, 14.6, .6, 2.5, -8, DARK, -14), ("m_recap_t1", m(78.30), .3, 7.0, .8, 3.0, -14.5, DARK, -14),
        ("m_strain_t1", m(91.75), 1.4, 25.05, 1.0, .45, 0, STR, -22), ("m_recap_t2", m(116.0), .3, 7.4, .6, 3.0, -8, DARK, -14),
        ("m_valley_t1", m(144.015), 10.9, 6.88, .12, .5, -4, WHIS, -14), ("m_recap_t1", E0 - .2, 0.0, 7.0 if E0 == E else 8.9, .5, 3.2, -6, DARK, -14),
        ("n_sting_t1", E + 3.23, 0.0, 3.5, .15, .7, -6, DARK, -14),
        *([("m_recap_t2", m(36.85), .3, 8.0, .8, 3.5, -9, DARK, -14)] if E0 != E else []),   # under the rider, after the fish bolt
        ("m_valley_t1", E + 9.75, 17.85, 8.19, .04, 1.2, -3, WHIS + [(1250, -2.5, .7)], -11)]  # the title: second half of the theme, home on the held card
    mus = np.zeros((S(total), 2)); IR = hall()
    for cue, at, cin, ln, fi, fo, g, bands, send in CUES:
        x = dec(next(f"{W}/{d}/{cue}.mp3" for d in ("new_score", "score2") if os.path.exists(f"{W}/{d}/{cue}.mp3")))
        x = eq(x * amp(-24 - loud_rms(x) + g + 2), bands)[S(cin):S(cin + ln)].copy()
        x[:S(fi)] *= ramp(S(fi)); x[-S(fo):] *= ramp(S(fo), False)
        if cue == "s1_dawn": x *= amp(np.interp(np.arange(len(x)) / SR, [20.15, 20.4], [0, -4]))[:, None]  # its chord opens on the valley
        if cue == "m_strain_t1":
            a, b = m(ALLAH[0]) - at, m(ALLAH[1]) - at
            x *= amp(np.interp(np.arange(len(x)) / SR, [a - .5, a, b, b + .8], [0, -4, -4, 0]))[:, None]
        n = len(x) + len(IR) - 1
        w = np.fft.irfft(np.fft.rfft(x, n, axis=0) * np.fft.rfft(IR, n, axis=0), n, axis=0) * amp(send); w[:len(x)] += x
        w = w[:len(mus) - S(at)]; mus[S(at):S(at) + len(w)] += w
    mus[-S(.4):] *= ramp(S(.4), False)
    g = np.zeros(len(mus))
    for s, e in lines:  # 13 dB under each line, never dipped more than 8
        need = np.clip(db(mus[S(s):S(e)]) - db(y[S(s):S(e)]) + 13, 0, 8); a, b = S(s - .15), S(e + .25); g[a:b] = np.minimum(g[a:b], -need)
    c = np.convolve(np.pad(g[::480], 30, "edge"), np.ones(61) / 61, "valid")[:len(g[::480])]
    return mus * amp(np.interp(np.arange(len(g)), np.arange(0, len(g), 480), c))[:, None]


def sound(W, L, total, name="V7"):
    O = f"{W}/new27"; n = S(total); FX = dec(f"{W}/new24/v4_fx.wav"); A1 = dec(f"{W}/new24/1A.mp4")
    E = L["ending"]["at"]; new = "fish" in L; E0 = L["pot"]["at"] if new else E
    v4 = [(s["in"], s["in"] + s["nf"] / 24, s["at"]) for s in L.values() if s["src"] == "V4"] + [(156.208, 170, E)]

    def m(t):  # inside a kept piece: exact. In a gap: the join.
        for a, b, at in v4:
            if t < a: return at
            if t <= b: return at + t - a
    has = lambda t: any(a <= t < b for a, b, _ in v4)
    y = np.zeros((n, 2), np.float32); k = S(.04)

    def seg(X, src, at, ln, gain=0, fo=None):
        p, q = S(src) - k, S(at) - k; x = X[max(p, 0):p + S(ln) + 2 * k].copy() * amp(gain)
        if p < 0: x = np.concatenate([np.zeros((-p, 2), np.float32), x])
        x[:2 * k] *= ramp(2 * k); r = S(fo) if fo else 2 * k; x[-r:] *= ramp(r, False)
        if q < 0: x, q = x[-q:], 0
        x = x[:n - q]; y[q:q + len(x)] += x
    if new:
        B1, C1 = dec(f"{W}/new24/1B.mp4"), dec(f"{W}/new24/1C.mp4")
        OWN = {"fish": (A1, -4, 14.6), "pour": (A1, 5, 8.458), "scatter": (A1, -8, 12.875), "fahim_bhai": (A1, -2, 15.0),   # fish: a quiet stretch, the clip's own has a synth tone
               "riders": (B1, -10, 8.708), "leave_the_pot": (B1, -9.5, 26.292), "laugh": (C1, 4, 13.875), "look_up": (FX, 0, 141.542)}   # look_up keeps the sound it had: only the picture is the other clip
    else: OWN = {}
    for nm, s in L.items():
        if s["src"] == "V4": seg(FX, s["in"], s["at"], s["nf"] / 24)
        elif nm in OWN: src, g, at0 = OWN[nm]; seg(src, at0, s["at"], s["nf"] / 24, g)
        elif nm == "ending": seg(FX, 156.208, s["at"], 6.6, 0, .8)

    lines = [(m(a), m(b)) for a, b in json.load(open(f"{W}/v3r/speech_v3_mizan.json")) if has(a)]

    def say(x, at, level):
        x = x * amp(level - lvl(x)); x[:S(.03)] *= ramp(S(.03)); x[-S(.06):] *= ramp(S(.06), False)
        y[S(at):S(at) + len(x)] += x; lines.append((at, at + len(x) / SR))
    if new:
        say(dec(f"{W}/new24/vo/fb1.mp3", af="highpass=f=80"), L["fahim_bhai"]["at"] + 1.353, -23)
        for nm, p, q in (("riders", 9.45, 12.85), ("leave_the_pot", 26.7, 28.7)): d = L[nm]["at"] - L[nm]["in"]; lines.append((p + d, q + d))
    lines.sort(); hold = (m(ALLAH[0]), m(ALLAH[1])); safe = lines + [hold]
    raw = y.copy(); keep = C.protect(n, safe)
    y = C.calm(C.weight(C.deharsh(y, keep), keep), keep)
    low = np.zeros_like(y)
    for a, b, l, f in [(94.2, 103.0, -6, 62), (106.9, 113.8, -7, 62), (121.0, 126.4, -7, 60)]: low += C.thumps(y, m(a), m(b), l, f)[0]
    low *= (1 - keep)[:, None]
    bg = low + sum(C.space(y, keep, kd, l, [(m(p), m(q))]) for kd, p, q, l in [("valley", 17, 90.4, -20), ("open", 92, 104, -15), ("canyon", 106.3, 155.4, -15)])

    def lay(x, s, e, fi, fo):
        x = x[:min(n, S(e)) - S(s)].copy(); x[:S(fi)] *= ramp(S(fi)); x[-S(fo):] *= ramp(S(fo), False); bg[S(s):S(s) + len(x)] += x
    T = L["scatter"]["at"] if new else 36.79; C0 = m(45.375); cache = {}
    for nm, s, e, lv, fi, fo, far in [
            ("b_camp", 13.6, T + 2, -39, 4, 4, -14), ("b_creek", 33.79, C0 + 6, -41, 4, 5, -12), ("b_camp", T + 3, m(92.5), -38, 4, 3.5, -14),
            ("b_prairie", m(88), m(97), -37, 2.5, 3.5, -14), ("b_creek2", m(104), m(132), -41, 3, 5, -10), ("b_creek", m(123), m(150), -41, 5, 4.5, -8),
            ("b_rimwind", m(144.5), E0 + 1.5, -39, 4, 3.5, -12), ("b_camp", E0 - 2.0, E + 10.2, -39, 2.5, 5, -14), ("b_rimwind", E + 3, total - .3, -41, 4, 5, -12)]:
        if (nm, far) not in cache: cache[nm, far] = C.treat_bed(dec(f"{W}/new_beds/{nm}.mp3")[S(.5):-S(.5)], far=far)
        x = cache[nm, far]; lay(bed_loop(x, S(e) - S(s)) * amp(lv - C.lufs(x)), s, e, fi, fo)
    for i, (kd, s, e, lv, fi, fo) in enumerate([("valley", 13.6, T + 2, -42, 4, 4), ("fire", T + 8, m(90.5), -43, 4, 3), ("canyon", m(100), E + 1, -38, 6, 4), ("canyon", E, total - .2, -41, 3, 5)]):
        x = C.air_low(S(e) - S(s), kd, 7 + i); lay(x * amp(lv - C.db(x)), s, e, fi, fo)
    bg = C.make_room(bg, y, safe)
    print("voices untouched:", all(np.array_equal(y[S(p):S(q)], raw[S(p):S(q)]) for p, q in safe))
    mus = score(W, m, E, total, y, lines, E0)[:n]
    json.dump([(round(a, 3), round(b, 3)) for a, b in lines], open(f"{O}/{name}_speech.json", "w"))
    for tag, x in (("score", y + bg + mus), ("nomusic", y + bg)):
        out, rep = C.final_bus(x, -16, -1.5, 5.0, hold=[hold]); put(f"{O}/{name}_{tag}.wav", out); print(tag, rep)
    put(f"{O}/{name}_music_stem.wav", mus); put(f"{O}/{name}_fx_stem.wav", y + bg)
