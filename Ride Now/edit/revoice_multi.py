#!/usr/bin/env python3
"""Re-voice many lines across a long, multi-scene clip with locally matched ambience.

    python3 revoice_multi.py --video in.mp4 --plan plan.json --out out.mp4 [--stem voices.wav]

plan.json:
{
  "speech": [[start, end], ...],              # every spoken line in the clip (any speaker), to keep beds clean
  "replace": [                                 # lines to swap
     {"start": s, "end": e, "file": "conv.mp3", "file_start": fs, "line": [a, b]},
     ...],
  "remove": [[start, end], ...]                # spans to silence (filled with local ambience, no voice)
  (optional per replace entry: "tone_at": seconds, to take the ambience from a chosen spot)
}
Each replaced window s..e is faded out (60 ms), filled with a loop of the quietest 1.2 s of
speech-free audio within 8 s of it (level-matched to the window's quiet moments), and the
converted voice (file from file_start, length e-s) is laid in, level-matched to the original line a..b.
"""
import argparse, json, subprocess, wave
import numpy as np

SR = 48000


def decode(path, ch=2, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(t)] if t else []) + \
          ["-i", str(path), "-vn", "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()


def act_db(x):
    x = x if x.ndim == 1 else x.mean(1)
    h = SR // 20
    r = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, max(1, len(x) - h), h)]) + 1e-9
    d = 20 * np.log10(r)
    return float(np.median(d[d > d.max() - 12]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stem")
    ap.add_argument("--trim-db", type=float, default=-2.0, help="extra gain on new voices (matched lines tend to run hot)")
    a = ap.parse_args()
    P = json.load(open(a.plan))
    orig = decode(a.video)
    n = len(orig)
    busy = np.zeros(n, bool)
    for s, e in P["speech"]:
        busy[max(0, int((s - 0.3) * SR)):int((e + 0.3) * SR)] = True
    out = orig.copy()
    voice = np.zeros_like(orig)
    blen, hop, fade = int(1.2 * SR), SR // 10, int(0.06 * SR)

    def bed_for(s, e, at=None):
        if at is not None:
            st = int(at * SR); tone = orig[st:st + blen]
            L = int((e - s) * SR) + 2 * fade; reps = int(np.ceil(L / (blen - fade))) + 1
            ramp = np.linspace(0, 1, fade, dtype=np.float32)[:, None]; bed = np.zeros((reps * blen, 2), np.float32); p = 0
            for _ in range(reps):
                seg = tone.copy()
                if p:
                    seg[:fade] *= ramp; bed[p:p + fade] *= 1 - ramp
                bed[p:p + blen] += seg; p += blen - fade
            return bed[:L], at
        lo, hi = max(0, int((s - 8) * SR)), min(n, int((e + 8) * SR))
        best, be = None, np.inf
        for st in range(lo, hi - blen, hop):
            if busy[st:st + blen].any():
                continue
            en = float(np.mean(orig[st:st + blen] ** 2))
            if en < be:
                best, be = st, en
        if best is None:  # no clean stretch nearby: quietest anywhere nearby
            for st in range(lo, hi - blen, hop):
                en = float(np.mean(orig[st:st + blen] ** 2))
                if en < be:
                    best, be = st, en
        tone = orig[best:best + blen]
        L = int((e - s) * SR) + 2 * fade
        reps = int(np.ceil(L / (blen - fade))) + 1
        ramp = np.linspace(0, 1, fade, dtype=np.float32)[:, None]
        bed = np.zeros((reps * blen, 2), np.float32)
        p = 0
        for _ in range(reps):
            seg = tone.copy()
            if p:
                seg[:fade] *= ramp
                bed[p:p + fade] *= 1 - ramp
            bed[p:p + blen] += seg
            p += blen - fade
        return bed[:L], best / SR

    def swap(s, e, at=None):
        i0, i1 = int(s * SR), min(n, int(e * SR))
        bed, src = bed_for(s, e, at)
        win = orig[i0:i1]
        h = SR // 10
        q = np.percentile([np.sqrt(np.mean(win[k:k + h] ** 2)) for k in range(0, max(1, len(win) - h), h)], 20)
        br = np.sqrt(np.mean(bed ** 2)) + 1e-9
        bed *= min(1.0, q / br)
        env = np.ones(n, np.float32)
        env[i0:i1] = 0
        env[max(0, i0 - fade):i0] = np.linspace(1, 0, i0 - max(0, i0 - fade))
        env[i1:min(n, i1 + fade)] = np.linspace(0, 1, min(n, i1 + fade) - i1)
        j0 = max(0, i0 - fade)
        seg_env = env[j0:min(n, i1 + fade)][:, None]
        b = bed[:len(seg_env)]
        out[j0:j0 + len(b)] = out[j0:j0 + len(b)] * seg_env[:len(b)] + b * (1 - seg_env[:len(b)])
        return src

    for r in P.get("remove", []):
        src = swap(*r)
        print(f"removed {r[0]:.2f}-{r[1]:.2f}  (ambience from {src:.1f} s)")
    for r in P["replace"]:
        s, e = r["start"], r["end"]
        src = swap(s, e, r.get("tone_at"))
        conv = decode(r["file"], 1, r["file_start"], e - s)[:, 0]
        la, lb = r["line"]
        g = act_db(orig[int(la * SR):int(lb * SR)]) - act_db(conv[int((la - s) * SR):int((lb - s) * SR)]) + a.trim_db
        conv *= 10 ** (g / 20)
        f2 = int(0.02 * SR)
        conv[:f2] *= np.linspace(0, 1, f2); conv[-f2:] *= np.linspace(1, 0, f2)
        i0 = int(s * SR)
        m = min(len(conv), n - i0)
        voice[i0:i0 + m] += conv[:m, None]
        print(f"swapped {la:.2f}-{lb:.2f}  gain {g:+.1f} dB  (ambience from {src:.1f} s)")
    mix = out + voice

    def write(path, y):
        with wave.open(path, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    tmp = a.out + ".mix.wav"
    write(tmp, mix)
    if a.stem:
        write(a.stem, voice)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", tmp, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", a.out], check=True)
    subprocess.run(["rm", "-f", tmp])


if __name__ == "__main__":
    main()
