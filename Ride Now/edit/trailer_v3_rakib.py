#!/usr/bin/env python3
"""Trailer v3: "No. That's family." in Rakib's own clone, each word on the lips of the shot.
python3 trailer_v3_rakib.py TAKE.mp3 OUT.wav   (take: eleven_v3, Rakib EN clone, stability 0.5; recordings are not in the repo)"""
import sys
import numpy as np
import cinematic as C
from ep02_sound import SR, S, amp, dec, put
TONE = "highpass=f=85,equalizer=f=320:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=2.5,lowpass=f=12000"


def join(parts, f=.012):
    o = parts[0]; n = S(f); r = np.linspace(0, 1, n)[:, None]
    for p in parts[1:]: o = np.concatenate([o[:-n], o[-n:] * np.sqrt(1 - r) + p[:n] * np.sqrt(r), p[n:]])
    return o


def fade(x, a=.008, b=.06):
    x = x.copy(); x[:S(a)] *= np.linspace(0, 1, S(a))[:, None]; x[-S(b):] *= np.linspace(1, 0, S(b))[:, None]; return x


def line(x, cuts=((3.18, 3.24), (3.39, 3.42)), hiss=5.0, on=2.13):
    "cuts: pieces of the take left out (silence before the s, middle of the hiss); hiss: dB on the s, which the read says softly"
    y = np.zeros((S(3.6), 2), np.float32); x = x.copy(); t = np.arange(len(x)) / SR
    x *= amp(np.interp(t, [3.245, 3.265, 3.39, 3.43], [0, hiss, hiss, 0]))[:, None]
    e = [3.02] + [v for c in cuts for v in c] + [4.10]; th = fade(join([x[S(a):S(b)] for a, b in zip(e[::2], e[1::2])])); no = fade(x[S(.11):S(.66)]) * amp(-4)   # the weight belongs on "family"
    pos = on - (3.52 - 3.02 - sum(b - a + .012 for a, b in cuts))          # the first vowel of "family" on the lips
    for p, at in ((no, .305), (th, pos)): y[S(at):S(at) + len(p)] += p
    return y + C.reverb(y, "valley") * amp(-21), pos


if __name__ == "__main__":
    y, pos = line(dec(sys.argv[1], af=TONE)); put(sys.argv[2], y); print("That's at", round(pos, 3))
