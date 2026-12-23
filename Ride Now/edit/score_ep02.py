#!/usr/bin/env python3
"""Ride Now, Episode 2: lay the Seedance-style score under the assembled cut.

    python3 score_ep02.py --video EP02_udoyclone.mov --cut EP02_cut.json --speech speech.json \
        --cues <folder of e2_*.mp3> --out EP02_scored.mp4 [--stem score_only.wav]

Cues are pinned to shots by name, so a re-cut only needs a new EP02_cut.json.
Under speech the score dips gently (6 dB, 0.35 s ramps): Episode 1 taught that hard dips sound messy.
Hard silence: a cut to black after "Ammar chithi".
"""
import argparse, json, subprocess
import numpy as np

SR = 48000

# (cue, shot it starts on, offset into the shot, cue in, play until: shot name it ends with (end of that shot) or seconds,
#  fade in, fade out, gain dB)
CUES = [
    ("e2_recap", "recap_poster", 0.0, 0.0, "GAP", 0.3, 1.6, -2),
    ("e2_coldopen", "A1_rim_whistle", 0.0, 0.0, "A4_dust", 0.8, 0.6, -3),
    ("e2_title", "B_gallop_in", 0.0, 0.0, 5.0, 0.0, 1.5, -2),  # no title card now: the drum hit marks the jump back to the present
    ("e2_sayswho", "B0_wrong_way", 0.0, 0.0, "B3_fahim_looks_back", 1.0, 0.5, -4),
    ("e2_chase", "C1_posse_pours_in", 0.0, 0.0, "C3_gallop_out", 0.3, 0.5, -2),
    ("e2_pole", "D1_run_to_boulder", 0.0, 0.0, "D2_bismillah", 0.5, 0.25, -2),
    # the boulder now falls once, in RD2 (D2_riders_rein_in); the boom lands there
    ("e2_escape", "U1_udoy_escapes", 0.4, 0.0, "U1_udoy_escapes", 0.2, 0.3, -3),
    ("e2_impact", "S5_wall_falls", 1.0, 0.0, "D2_thank_me", 0.0, 1.0, 0),
    ("e2_creek", "E1_spectacles", 0.0, 0.0, "E5_udoy_looks", 1.0, 1.0, -7),
    ("e2_coldopen", "E6_horses_drink", 0.0, 0.0, "F0b_rakib_rides", 1.0, 1.8, -5),  # the harmonica from the gur scene comes back
    ("e2_farrim", "F1_udoy_looks_up", 0.0, 0.0, "F3_thats_family", 0.8, 1.0, -3),
    ("e2_valley", "G0_the_mouth", 0.0, 0.0, "G4_ammar_chithi", 0.2, 0.03, -4),
    ("e2_end", "END", 0.0, 0.0, "END", 0.0, 0.8, 0),
    ("e2_stinger", "H_stinger", 0.0, 0.0, "H_stinger", 0.5, 0.8, -2),
]
MUSIC_RMS = -24.0   # loud parts of every cue sit here before the cue's own gain
DIP_DB = 6.0       # the usual dip; deeper (up to MAX_DIP_DB) only where a line would still sit less than GAP_DB above the score
MAX_DIP_DB = 13.0
GAP_DB = 12.0
HARD_SILENCE_AFTER = "G4_ammar_chithi"  # the production sound stops dead at the end of this shot


def decode(p, ch=2):
    cmd = ["ffmpeg", "-v", "error", "-i", str(p), "-vn", "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()


def loud_rms(x):
    h = SR // 10
    r = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)])
    return 20 * np.log10(np.percentile(r, 80) + 1e-9)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--cut", required=True)
    ap.add_argument("--speech", required=True)
    ap.add_argument("--cues", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--stem")
    a = ap.parse_args()
    cut = {c["name"]: c for c in json.load(open(a.cut))}
    dia = decode(a.video)
    n = len(dia)
    mus = np.zeros_like(dia)
    for name, shot, off, cin, until, fi, fo, g in CUES:
        x = decode(f"{a.cues}/{name}.mp3")
        x *= 10 ** ((MUSIC_RMS - loud_rms(x) + g) / 20)
        t0 = cut[shot]["start"] + off
        t1 = cut[until]["end"] if isinstance(until, str) else t0 + until
        seg = x[int(cin * SR):int(cin * SR) + int((t1 - t0) * SR)].copy()
        k = len(seg)
        if fi:
            m = min(k, int(fi * SR)); seg[:m] *= np.linspace(0, 1, m)[:, None]
        if fo:
            m = min(k, int(fo * SR)); seg[-m:] *= np.linspace(1, 0, m)[:, None]
        s = int(t0 * SR)
        mus[s:s + k] += seg[:max(0, n - s)]
        print(f"{name:12s} {t0:7.2f}-{t0 + k / SR:7.2f}")
    # gentle dips under speech
    gain = np.ones(n)
    ramp = int(0.35 * SR)
    rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
    for s, e, *_ in json.load(open(a.speech)):
        i, j = max(0, int((s - 0.15) * SR)), min(n, int((e + 0.25) * SR))
        need = rms(mus[int(s * SR):int(e * SR)]) - rms(dia[int(s * SR):int(e * SR)]) + GAP_DB
        lo = 10 ** (-min(MAX_DIP_DB, max(DIP_DB, need)) / 20)
        env = np.ones(n)
        env[i:j] = lo
        up = np.linspace(1, lo, ramp)
        a0 = max(0, i - ramp); env[a0:i] = up[ramp - (i - a0):]
        b1 = min(n, j + ramp); env[j:b1] = up[::-1][:b1 - j]
        gain = np.minimum(gain, env)
    mus *= gain[:, None]
    # hard cut to black: the production sound stops dead at the end of the last shot before the end card
    e = int(cut[HARD_SILENCE_AFTER]["end"] * SR)
    dia[e:int(cut["END"]["end"] * SR)] = 0
    out = dia + mus
    pk = np.abs(out).max()
    if pk > 0.89:
        out *= 0.89 / pk
    if a.stem:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                        "-c:a", "pcm_s24le", a.stem], input=mus.astype(np.float32).tobytes(), check=True)
    mix = a.out.rsplit(".", 1)[0] + "_AUDIO.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-",
                    "-c:a", "pcm_s24le", mix], input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", a.out], check=True)
    print("peak", round(float(pk), 2), "->", a.out)


if __name__ == "__main__":
    main()
