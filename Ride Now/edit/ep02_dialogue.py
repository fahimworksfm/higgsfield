#!/usr/bin/env python3
"""Ride Now, Episode 2: the dialogue passes on an assembled cut, all pinned to shots by name.

    python3 ep02_dialogue.py --cut <cut folder from ep02_assemble.py> --fix <word takes> --udoy udoy_EN_out.mp3

1. speech.json: where every line sits in this cut (from ep02_speech.json, which is in source-clip time).
2. Word fixes: "Apurbo" (E2) and "Udoy" (E0), Rakib's clone, spliced over the mispronounced words.
3. Udoy's "That's not the law." in his clone (voice changer), via revoice_multi.py.
Writes EP02_dialogue.mov. The voice takes stay out of the repo.
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np

SR = 48000
HERE = Path(__file__).resolve().parent
S = lambda t: int(round(t * SR))
rms = lambda x: np.sqrt(np.mean(x ** 2)) + 1e-9


def dec(p, *pre, af=None):
    cmd = ["ffmpeg", "-v", "error", *map(str, pre), "-i", str(p), "-vn"] + (["-af", af] if af else [])
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def word(p, a, b, tempo):
    x = dec(p, "-ss", a, "-t", round(b - a, 3), af=f"highpass=f=120,lowpass=f=7000,atempo={tempo}")
    f = int(0.012 * SR)
    x[:f] *= np.linspace(0, 1, f)[:, None]
    x[-f:] *= np.linspace(1, 0, f)[:, None]
    return x


def join(a, b, n=int(0.015 * SR)):
    w = np.linspace(0, 1, n)[:, None]
    return np.concatenate([a[:-n], a[-n:] * (1 - w) + b[:n] * w, b[n:]])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cut", required=True, type=Path)
    ap.add_argument("--fix", required=True, type=Path)
    ap.add_argument("--udoy", required=True, type=Path)
    a = ap.parse_args()
    cut = {c["name"]: c for c in json.load(open(a.cut / "EP02_cut.json"))}
    speech = []
    for n, s, e, who in json.load(open(HERE / "ep02_speech.json")):
        c = cut.get(n)
        if not c:
            print("no shot for line:", n)
            continue
        off = c["start"] - (c["aud"][1] if c.get("aud") else c["in"])
        if s + off < c["start"] - 0.05 or e + off > c["end"] + 0.05:
            print("LINE CUT SHORT:", n, s, e)
        speech.append([round(s + off, 3), round(e + off, 3), who, n])
    speech.sort()
    json.dump(speech, open(a.cut / "speech.json", "w"), indent=1)

    src = a.cut / "EP02_rough_dialogue.mov"
    y = dec(src)
    # "Apurbo": the slot is 0.42 s; what the new word runs over comes out of the pause before "Twelve years"
    t = cut["E2_you_left_apurbo"]["start"]
    w = word(a.fix / "r_apurbo_take1.mp3", 1.16, 2.04, 1.5)
    w *= rms(y[S(t + 1.02):S(t + 1.42)]) / rms(w)
    over, end = len(w) - S(0.42), S(t + 4.2)
    seg = join(join(join(y[S(t):S(t + 1.0)], w), y[S(t + 1.42):S(t + 2.45)]), y[S(t + 2.45) + over:end])
    seg = seg[:end - S(t)]
    y[S(t):S(t) + len(seg)] = seg
    # "Udoy": clear the old word with the creek just before it, lay the new one on top
    t = cut["E0_the_way_down"]["start"]
    ref = rms(y[S(t + 4.52):S(t + 4.88)])
    i, j, n = S(t + 4.40), S(t + 5.34), S(0.04)
    amb, r = y[S(t + 3.45):S(t + 3.45) + j - i].copy(), np.linspace(0, 1, S(0.04))[:, None]
    amb[:n] = y[i:i + n] * (1 - r) + amb[:n] * r
    amb[-n:] = amb[-n:] * (1 - r) + y[j - n:j] * r
    w = word(a.fix / "r_udoy_take2.mp3", 0.20, 1.32, 1.25)
    y[i:j] = amb
    y[S(t + 4.48):S(t + 4.48) + len(w)] += w * ref / rms(w)
    mid = a.cut / "EP02_words_fixed.mov"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", mid],
                   input=np.clip(y, -1, 1).astype(np.float32).tobytes(), check=True)
    # Udoy's clone on "That's not the law."
    t = cut["F2_far_rim"]["start"]
    plan = a.cut / "udoy_plan.json"
    json.dump({"speech": [x[:2] for x in speech], "remove": [], "replace": [
        {"start": t + 2.70, "end": t + 4.30, "file": str(a.udoy.resolve()), "file_start": 0,
         "line": [t + 3.12, t + 3.86], "tone_at": t - 0.3}]}, open(plan, "w"), indent=1)
    subprocess.run([sys.executable, HERE / "revoice_multi.py", "--video", mid, "--plan", plan,
                    "--out", a.cut / "EP02_dialogue.mov", "--stem", a.cut / "udoy_only.wav"], check=True)


if __name__ == "__main__":
    main()
