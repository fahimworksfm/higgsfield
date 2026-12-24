#!/usr/bin/env python3
"""Ride Now, Episode 1 V5 sound: the approved voices and effects, with real outdoor backgrounds under them and an acoustic score.

    python3 ep01_sound_v5.py --voices voices_v3_udoy_mizan.wav --beds new_beds --cues new_score:score2 --speech speech.json --out E1-V5.wav

The voice and effects track is not edited (so "Allah re" stays exactly as approved); only beds and music are laid with it.
"""
import argparse, json, os
import numpy as np
from ep02_sound import SR, S, amp, bed_loop, db, dec, put, ramp
from score_ep02 import loud_rms

BEDS = [("b_camp", 14.6, 38.0, -40, 2.5, 2.5), ("b_creek", 35.0, 51.5, -41, 2.0, 3.5), ("b_camp", 47.5, 92.0, -38, 1.5, 2.0),
        ("b_prairie", 89.6, 95.0, -38, 0.8, 1.0), ("b_creek2", 106.6, 128.0, -43, 0.5, 3.0), ("b_creek", 123.0, 148.5, -44, 3.0, 4.0),
        ("b_prairie", 143.0, 160.0, -38, 1.5, 3.0), ("b_camp", 154.5, 164.6, -41, 2.0, 1.5)]
# The video generator put its own synth music into these stretches (heard on the voices track alone), so the whole sound of the
# stretch is replaced by real effects. None has a word in it; "Allah re" (1:44.9-1:46.1) is left alone.
# start, end, file, file start, level, fade out
FOLEY = [(7.95, 16.9, "rain", 0.5, -33, 4.0), (36.75, 42.4, "walkoff", 0.3, -31, 1.2), (90.42, 94.25, "ridge", 0.5, -32, 0.2),
         (106.85, 113.85, "ridersplash", 1.0, -28, 0.25), (117.75, 121.0, "hatfloat", 0.2, -31, 0.4), (144.15, 150.7, None, 0, 0, 0)]
# cue, at, cue in, length, fade in, fade out, dB. The strings stop dead as the bandit hits the water (1:56.6).
CUES = [("m_far_t1", 8.6, 0.0, 9.0, 0.6, 3.0, -5), ("s1_dawn", 16.0, 0.0, 19.9, 1.5, 3.0, -5), ("m_far_t1", 50.9, 0.0, 14.0, 0.6, 2.5, -8),
        ("m_strain_t1", 91.75, 1.4, 25.05, 1.0, 0.45, 0), ("m_recap_t2", 116.0, 0.3, 7.0, 0.6, 3.0, -5),
        ("m_valley_t1", 143.9, 11.6, 13.3, 1.0, 2.5, -4),
        ("m_recap_t2", 156.0, 0.0, 6.0, 0.5, 2.0, -7), ("n_sting_t1", 160.3, 0.0, 7.0, 0.3, 1.0, -2)]


def main():
    ap = argparse.ArgumentParser()
    for k in ("voices", "beds", "cues", "speech", "sweet", "foley", "out"):
        ap.add_argument(f"--{k}", required=k != "sweet")  # no --sweet: the two V4 repairs below are already in the track
    ap.add_argument("--stems")
    ap.add_argument("--gain", type=float, default=2.0)
    a = ap.parse_args()
    y = dec(a.voices)
    if a.sweet:
        # "Still too sweet" was chopped at the picture cut (1:25.9): the end of the word comes back from its own clip (C2_t2, 10.94 s = 84.9)
        w = dec(a.sweet)[S(11.90 + 0.0416):S(12.36)].copy()
        k = S(0.02)
        w[:k] *= ramp(k); w[-S(0.12):] *= ramp(S(0.12), False)
        y[S(85.90) + k:S(86.02)] *= amp(-12)
        y[S(85.90):S(85.90) + k] *= ramp(k, False)
        y[S(85.90):S(85.90) + len(w)] += w
        # a wail in one clip's own sound, heard as a siren (1:11.6-1:14.3): only its low, soft part stays, the camp bed covers it
        p, q = S(71.65), S(74.40)
        lo = dec(a.voices, af="lowpass=f=170,lowpass=f=170")[p:q] * 0.6
        k = S(0.15)
        mid = lo.copy()
        mid[:k] = y[p:p + k] * ramp(k, False) + lo[:k] * ramp(k)
        mid[-k:] = lo[-k:] * ramp(k, False) + y[q - k:q] * ramp(k)
        y[p:q] = mid
    for s, e, f, at, lv, fo in FOLEY:
        k, p, q = S(0.12), S(s), S(e)
        new = np.zeros((q - p, 2), np.float32)
        if f:
            x = dec(f"{a.foley}/{f}.mp3")
            x = (x * amp(lv - db(x)))[S(at):S(at) + q - p].copy()
            x[:k] *= ramp(k)
            x[-S(fo):] *= ramp(S(fo), False)
            new[:len(x)] = x
        new[:k] += y[p:p + k] * ramp(k, False)
        new[-k:] += y[q - k:q] * ramp(k)
        y[p:q] = new
    mus = np.zeros_like(y)
    for n, s, e, lv, fi, fo in BEDS:
        x = dec(f"{a.beds}/{n}.mp3")[S(0.5):-S(0.5)]
        b = bed_loop(x, S(e) - S(s)) * amp(lv - db(x))
        b[:S(fi)] *= ramp(S(fi)); b[-S(fo):] *= ramp(S(fo), False)
        y[S(s):S(s) + len(b)] += b
    for n, at, cin, ln, fi, fo, g in CUES:
        x = dec(next(f"{d}/{n}.mp3" for d in a.cues.split(":") if os.path.exists(f"{d}/{n}.mp3")))
        x = x * amp(-24 - loud_rms(x) + g)
        x = x[S(cin):S(cin + ln)].copy()
        if fi: x[:S(fi)] *= ramp(S(fi))
        x[-S(fo):] *= ramp(S(fo), False)
        x = x[:len(y) - S(at)]
        mus[S(at):S(at) + len(x)] += x
    g = np.zeros(len(y))
    for s, e, *_ in json.load(open(a.speech)):  # never more than a gentle dip
        need = np.clip(db(mus[S(s):S(e)]) - db(y[S(s):S(e)]) + 13, 0, 8)
        g[S(s - .15):S(e + .25)] = np.minimum(g[S(s - .15):S(e + .25)], -need)
    g = np.interp(np.arange(len(g)), np.arange(0, len(g), 480), np.convolve(np.pad(g[::480], 30, "edge"), np.ones(61) / 61, "valid")[:len(g[::480])])
    out = y + mus * amp(g)[:, None]
    # as loud as Episode 2 (-20.8 LUFS); a look-ahead limiter catches the few peaks (the fall, the splash) instead of
    # turning the whole episode down for them
    out *= amp(a.gain)
    n = S(0.005)
    pk = np.abs(out).max(1)
    pk = np.array([pk[i:i + n].max() for i in range(0, len(pk), n)])
    need = np.minimum(1, 0.79 / np.maximum(pk, 1e-6))
    need = np.minimum.reduce([np.concatenate([need[k:], np.ones(k)]) if k >= 0 else np.concatenate([np.ones(-k), need[:k]]) for k in range(-2, 3)])
    for i in range(1, len(need)):  # quick down, slow up (150 ms)
        need[i] = min(need[i], need[i - 1] + (1 - need[i - 1]) * 0.033)
    g = np.interp(np.arange(len(out)), (np.arange(len(need)) + 0.5) * n, need)
    put(a.out, out * g[:, None])
    if a.stems:  # the two add up to the mix exactly
        put(f"{a.stems}_voices_effects.wav", y * amp(a.gain) * g[:, None])
        put(f"{a.stems}_music.wav", (out - y * amp(a.gain)) * g[:, None])
    print(f"limited {20 * np.log10(g.min()):.1f} dB at most, {np.mean(g < 0.98) * 100:.1f}% of the time, {len(out) / SR:.2f} s")


if __name__ == "__main__":
    main()
