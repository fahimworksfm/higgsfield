#!/usr/bin/env python3
"""Measure a voice take or a mix, for the sound and voice crew (they can't hear).

    python3 audio_report.py FILE [FILE ...] [--lines speech.json] [--score score_stem.wav] [--cut EP0x_cut.json]

Always: length, loudness, true peak, range, clipping, noise floor, hum, tone balance, top end, stereo, silences.
Voice takes (no --lines): phrases with length, level, pitch and pitch range.
--lines: each line's level, pitch and gap over the score.   --cut: background jumps at the cuts.
"""
import argparse, json, re, subprocess
import numpy as np

SR = 48000
BANDS = [("sub 30-80", 30, 80), ("low 80-250", 80, 250), ("mud 250-500", 250, 500), ("body 500-1k", 500, 1000),
         ("mid 1-2.5k", 1000, 2500), ("presence 2.5-5k", 2500, 5000), ("sibilance 5-8k", 5000, 8000), ("air 8-16k", 8000, 16000)]
db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-7) if len(x) else -140.0
clock = lambda t: f"{int(t // 60)}:{t % 60:05.2f}"


def dec(p):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", p, "-vn", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2)


def loud(p):
    e = subprocess.run(["ffmpeg", "-nostdin", "-i", p, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr.split("Summary:")[-1]
    g = lambda k: (re.search(k + r":\s+(-?[\d.]+|-?inf)", e) or [0, "?"])[1]
    return g("I"), g("LRA"), g("Peak")


def spectrum(m):
    n = 8192
    k = max(1, len(m) // n)
    s = m[:k * n].reshape(k, n) if len(m) >= n else np.pad(m, (0, n - len(m)))[None]
    return np.fft.rfftfreq(n, 1 / SR), (np.abs(np.fft.rfft(s * np.hanning(n), axis=1)) ** 2).mean(0) + 1e-14


def pitch(x):
    out, w = [], 2400
    for i in range(0, len(x) - w, 480):
        s = x[i:i + w]
        if db(s) < db(x) - 14:
            continue
        s = (s - s.mean()) * np.hanning(w)
        a = np.fft.irfft(np.abs(np.fft.rfft(s, 2 * w)) ** 2)[:w]
        lo, hi = SR // 380, SR // 65
        k = lo + int(a[lo:hi].argmax())
        if a[k] > 0.45 * a[0]:
            out.append(SR / k)
    if len(out) < 4:
        return "no clear pitch (whisper, noise or music)"
    p = np.percentile(out, [10, 50, 90])
    return f"{p[1]:.0f} Hz, range {12 * np.log2(p[2] / p[0]):.0f} semitones"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--lines")
    ap.add_argument("--score")
    ap.add_argument("--cut")
    a = ap.parse_args()
    for p in a.files:
        st = dec(p)
        m = st.mean(1)
        i, lra, pk = loud(p)
        h = SR // 20
        k = len(m) // h
        r = np.array([db(m[j * h:(j + 1) * h]) for j in range(k)])
        live = r[r > -90]
        floor = np.percentile(live, 5) if len(live) else -140
        print(f"\n=== {p.split('/')[-1]}: {len(m) / SR:.2f} s")
        print(f"loudness {i} LUFS, range {lra} LU, true peak {pk} dBFS, samples at full scale {(np.abs(st) >= .999).sum()}")
        print(f"quietest background {floor:.0f} dB, digital silence {(r <= -90).sum() / 20:.1f} s")
        f, s = spectrum(m)
        tot = s[(f > 30) & (f < 16000)].sum()
        print("tone (share of energy, dB): " + ", ".join(f"{n} {10 * np.log10(s[(f >= x) & (f < y)].sum() / tot):.0f}" for n, x, y in BANDS))
        c = np.cumsum(s) / s.sum()
        q = m[:k * h][np.repeat(r < np.percentile(live, 25), h)] if len(live) else m
        print(f"99.9 % of energy is below {f[np.searchsorted(c, .999)]:.0f} Hz")
        fq, sq = spectrum(q)
        hum = []
        for j in np.where((fq > 45) & (fq < 420))[0]:
            near = np.median(sq[max(0, j - 12):j + 13])
            if sq[j] > 12 * near and sq[j] == sq[max(0, j - 4):j + 5].max():
                hum.append(f"{fq[j]:.0f} Hz (+{10 * np.log10(sq[j] / near):.0f} dB)")
        print("steady tones in the quiet parts: " + (", ".join(hum[:6]) or "none"))
        side = db(st[:, 0] - st[:, 1]) - db(st[:, 0] + st[:, 1])
        print(f"stereo: side is {side:.0f} dB against mid" + (" (mono)" if side < -50 else ""))
        if a.lines:
            sc = dec(a.score).mean(1) if a.score else None
            print("lines:")
            for s0, e0, *rest in json.load(open(a.lines)):
                x = m[int(s0 * SR):int(e0 * SR)]
                gap = f", {db(x) - db(sc[int(s0 * SR):int(e0 * SR)]):.0f} dB over the score" if sc is not None else ""
                print(f"  {clock(s0)} {e0 - s0:4.2f} s {' '.join(map(str, rest)):26s} {db(x):5.0f} dB{gap}; pitch {pitch(x)}")
        elif len(m) / SR < 240:
            on = r > max(floor + 12, r.max() - 40)
            print("phrases:")
            j = 0
            while j < k:
                if on[j]:
                    e = j
                    while e < k and on[e:e + 7].any():
                        e += 1
                    if e - j >= 4:
                        x = m[j * h:e * h]
                        print(f"  {clock(j / 20)}-{clock(e / 20)} {(e - j) / 20:4.2f} s {db(x):5.0f} dB; pitch {pitch(x)}")
                    j = e
                j += 1
        if a.cut:
            J = []
            c = json.load(open(a.cut))
            for u, v in zip(c, c[1:]):
                t = v["start"]
                x, y = m[int((t - .6) * SR):int((t - .1) * SR)], m[int((t + .1) * SR):int((t + .6) * SR)]
                J.append((abs(db(y) - db(x)), db(y) - db(x), t, u["name"] + " > " + v["name"]))
            print("largest level changes across cuts (whole mix):")
            for _, d, t, n in sorted(J, reverse=True)[:10]:
                print(f"  {clock(t)} {d:+.0f} dB  {n}")


if __name__ == "__main__":
    main()
