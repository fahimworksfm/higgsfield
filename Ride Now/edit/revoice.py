#!/usr/bin/env python3
"""Swap Higgsfield's voice for the cloned voice in a clip, keeping the clip's own ambience.

    python3 revoice.py --video clip.mp4 --out clip_revoiced.mp4 --stem voice.wav \
        --line 19.708:26.041:new_line.mp3 [--line a:b:file ...] [--tone-from other.mp4] [--gain 0]

Inside each window a..b the original audio fades out (80 ms) and is replaced by a room-tone bed
looped from the quietest speech-free stretch of the clip (or of --tone-from), plus the new line.
Outside the windows the original audio is untouched. The video stream is copied.
--stem writes the new voice alone, full clip length, for mixing in DaVinci.
"""
import argparse, subprocess, wave
from pathlib import Path
import numpy as np

SR = 48000


def decode(path, ch=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def quietest(x, windows, length):
    """Start of the quietest `length`-sample stretch outside the windows."""
    n = len(x)
    mask = np.ones(n, bool)
    for a, b in windows:
        mask[max(0, int((a - 0.3) * SR)):int((b + 0.3) * SR)] = False
    hop = SR // 10
    best, best_e = None, np.inf
    for s in range(0, n - length, hop):
        if mask[s:s + length].all():
            e = float(np.mean(x[s:s + length] ** 2))
            if e < best_e:
                best, best_e = s, e
    return best


def loop_bed(tone, length, xf=int(0.25 * SR)):
    out = np.zeros((length, tone.shape[1]), np.float32)
    ramp = np.linspace(0, 1, xf, dtype=np.float32)[:, None]
    pos, step = 0, len(tone) - xf
    while pos < length:
        seg = tone.copy()
        if pos:
            seg[:xf] *= ramp
            out[pos:pos + xf] *= 1 - ramp[:max(0, min(xf, length - pos))]
        end = min(length, pos + len(seg))
        out[pos:end] += seg[:end - pos]
        pos += step
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stem")
    ap.add_argument("--line", action="append", required=True, help="start:end:file")
    ap.add_argument("--tone-from")
    ap.add_argument("--tone-at", type=float, help="take the room tone from this second of the clip (e.g. a gallop with no line)")
    ap.add_argument("--gain", type=float, default=0.0, help="dB on the new voice")
    a = ap.parse_args()

    orig = decode(a.video)
    n = len(orig)
    lines = []
    for spec in a.line:
        s, e, f = spec.split(":", 2)
        lines.append((float(s), float(e), f))
    windows = [(s, e) for s, e, _ in lines]

    tone_len = int(1.6 * SR)
    src = orig
    st = int(a.tone_at * SR) if a.tone_at is not None else quietest(orig, windows, tone_len)
    if st is None and a.tone_from:
        src = decode(a.tone_from)
        st = quietest(src, [], tone_len)
    if st is None:  # last resort: quietest stretch anywhere, inside windows too
        st = quietest(orig, [], tone_len)
    tone = src[st:st + tone_len]

    env = np.ones(n, np.float32)  # 1 = original audio, 0 = replaced
    fade = int(0.08 * SR)
    for s, e in windows:
        i0, i1 = int(s * SR), min(n, int(e * SR))
        env[i0:i1] = 0
        env[max(0, i0 - fade):i0] = np.minimum(env[max(0, i0 - fade):i0], np.linspace(1, 0, i0 - max(0, i0 - fade)))
        env[i1:min(n, i1 + fade)] = np.minimum(env[i1:min(n, i1 + fade)], np.linspace(0, 1, min(n, i1 + fade) - i1))
    bed = loop_bed(tone, n)
    # match the bed to the original's quiet moments inside the windows (20th percentile of 100 ms RMS)
    h = SR // 10
    rms = lambda y: [float(np.sqrt(np.mean(y[i:i + h] ** 2))) for i in range(0, len(y) - h + 1, h)]
    inside = [r for s, e in windows for r in rms(orig[int(s * SR):int(e * SR)])]
    bed_rms = np.median(rms(tone)) or 1e-9
    if inside and a.tone_at is None:
        bed *= min(1.0, float(np.percentile(inside, 20)) / bed_rms)
    voice = np.zeros_like(orig)
    g = 10 ** (a.gain / 20)
    for s, e, f in lines:
        v = decode(f, 1)[:, 0] * g
        i0 = int(s * SR)
        v = v[:max(0, n - i0)]
        voice[i0:i0 + len(v)] += v[:, None]
    mix = orig * env[:, None] + bed * (1 - env[:, None]) + voice

    tmp = Path(a.out).with_suffix(".mix.wav")
    write_wav(tmp, mix)
    if a.stem:
        write_wav(a.stem, voice)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", str(tmp), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", a.out], check=True)
    tmp.unlink()
    print(f"{a.out}: tone from {st / SR:.2f} s, {len(lines)} line(s)")


if __name__ == "__main__":
    main()
