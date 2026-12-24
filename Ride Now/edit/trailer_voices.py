#!/usr/bin/env python3
"""The trailer's lines in the brothers' own cloned voices, each exactly on the time of the take it replaces (so lips and score stay).
python3 trailer_voices.py --work SCRATCH    needs SCRATCH/tr2/vo/{rakib,mizan,fahim,udoy}.mp3 (ElevenLabs: isolator, then voice changer) and the
files that went in ({rakib,mizan,fu}_in.wav); rewrites the lines in SCRATCH/trailer/plan.json. Recordings are not in the repo."""
import json, os, sys
import numpy as np
import cinematic as C
from ep02_sound import SR, S, amp, dec, put

P = sys.argv[sys.argv.index("--work") + 1]; D = f"{P}/trailer"; H = 240
IN = {"Rakib": "rakib", "Mizan": "mizan", "Fahim": "fu", "Udoy": "fu"}
TONE = "highpass=f=85,equalizer=f=320:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=2.5,lowpass=f=12000"


def env(x):
    e = np.convolve((x.mean(1) ** 2), np.ones(1920) / 1920, "same")[::H] ** .5; return e


def find(want, inside):
    w = env(want); w = w - w.mean(); e = env(inside); best = (-1, 0)
    for i in range(len(e) - len(w)):
        q = e[i:i + len(w)] - e[i:i + len(w)].mean(); c = float((q * w).sum() / (np.sqrt((q * q).sum() * (w * w).sum()) + 1e-9)); best = max(best, (c, i))
    return best[1] * H / SR, best[0]


p = json.load(open(f"{D}/plan.json")); os.makedirs(f"{D}/vo", exist_ok=True)
for i, l in enumerate(p["lines"]):
    o = l.setdefault("take", {k: l[k] for k in ("src", "in", "out")}); who = l["who"]; ln = o["out"] - o["in"]
    t, c = find(dec(o["src"], "-ss", o["in"], "-t", ln), dec(f"{P}/tr2/vo/{IN[who]}_in.wav"))
    y = dec(f"{P}/tr2/vo/{who.lower()}.mp3", af=TONE); a = S(max(0, t - .3)); y = np.concatenate([y[a:S(t + ln + .12)], np.zeros((S(.9), 2), np.float32)])
    k = S(.08); y[S(t + ln + .12) - a - k:S(t + ln + .12) - a] *= np.linspace(1, 0, k)[:, None]
    y += C.reverb(y, "valley") * amp(-21)          # a little of the open air the clean clone lacks
    put(f"{D}/vo/{i}.wav", y); l.update(src=f"{D}/vo/{i}.wav", **{"in": round(t - a / SR, 3), "out": round(t - a / SR + ln, 3)})
    print(who, l["text"], "at", round(t, 2), "match", round(c, 2))
json.dump(p, open(f"{D}/plan.json", "w"), indent=1)
