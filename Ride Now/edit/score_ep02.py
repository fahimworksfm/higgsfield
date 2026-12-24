#!/usr/bin/env python3
"""Ride Now, Episode 2: lay the Seedance-style score under the assembled cut.

    python3 score_ep02.py --video EP02_udoyclone.mov --cut EP02_cut.json --speech speech.json \
        --cues <folder of e2_*.mp3> --out EP02_scored.mp4 [--stem score_only.wav]

Cues are pinned to shots by name, so a re-cut only needs a new EP02_cut.json.
Under speech the score dips gently (6 dB, 0.35 s ramps): Episode 1 taught that hard dips sound messy.
Hard silence: a cut to black after "Ammar chithi".
"""
import argparse, json, os, subprocess
import numpy as np

SR = 48000

# (cue, shot it starts on, offset into the shot, cue in, play until: shot name it ends with (end of that shot) or seconds,
#  fade in, fade out, gain dB)
# --score acoustic: real instruments only (24 Dec). Timed so the chase's last chord lands as the brothers ride out, and the
# strings stop dead as the boulder goes. "@" = end the cue's given second exactly at the start of that shot.
ACOUSTIC = [
    ("m_recap_t1", "recap_poster", 0.0, 0.0, "GAP", 0.2, 1.0, -2),
    ("e2_coldopen", "A1_rim_whistle", 1.65, 0.0, 11.2, 0.8, 2.6, -5),
    ("m_far_t1", "B0_wrong_way", 0.3, 0.0, 14.0, 0.8, 1.5, -6),
    ("m_recap_t2", "C1_posse_pours_in", -0.6, 0.3, 8.0, 0.4, 2.0, 0),    # low cello as the posse appears; hooves alone; then "Ride!"
    ("m_strain_t1", "S4_boulder_falls", -24.6, 1.4, 24.95, 0.8, 0.28, 0),
    ("m_recap_t2", "S4_boulder_falls", -0.5, 0.3, 8.0, 0.4, 3.0, -4),     # low cello takes over as the strings stop dead
    ("m_recap_t1", "S6_posse_reins_in", 1.2, 0.3, 7.8, 0.8, 1.5, 0),
    ("n_dust_t1", "D2_thank_me", 0.3, 0.0, 5.4, 0.1, 1.5, -5),
    ("o5b_brother", "E4_you_left_him", 2.2, 0.0, 29.7, 2.5, 4.0, -7),
    ("m_strain_t1", "G0a_spurs", -0.4, 15.6, 10.6, 1.5, 2.2, -8),
    ("m_valley_t1", "G0_into_sun", 0.2, 6.9, 18.2, 1.5, 3.0, -4),        # the whistle enters as Udoy sees the riders
    ("m_end_t2", "END", 0.1, 0.0, 7.8, 0.0, 1.6, -5),
    ("m_recap_t2", "H_stinger", 0.8, 0.0, 7.2, 1.2, 1.6, -10),
]
CUES = [
    ("e2_recap", "recap_poster", 0.0, 0.0, "GAP", 0.3, 1.6, -2),
    ("e2_coldopen", "A1_rim_whistle", 0.0, 0.0, 11.2, 0.8, 2.2, -3),  # stop before its synth rumble (11.5 s on): it sounds like an engine
    ("e2_title", "B_gallop_in", 0.3, 0.0, 5.0, 0.0, 1.5, -3),  # the drum hit marks the return to the present
    ("e2_sayswho", "B0_wrong_way", 0.0, 0.0, "B3_fahim_looks_back", 1.0, 0.8, -4),
    ("e2_chase", "C1_posse_pours_in", -1.2, 0.0, 16.5, 1.2, 1.5, 1),  # swells in under Fahim, hands over to the build
    ("m_strain_t1", "S4_boulder_falls", -18.6, 7.4, 18.95, 1.5, 0.28, 0),
    # S4: only wind as the boulder drops. The wall lands about 1.1 s into S5.
    ("e2_impact", "S5_wall_falls", 1.0, 0.45, 10.5, 0.0, 1.5, 0),
    ("n_dust_t1", "D2_thank_me", 0.3, 0.0, 5.4, 0.1, 1.5, -5),  # its wry guitar phrase, on "Don't all thank me at once"
    ("e2_creek", "E1_spectacles", 0.0, 0.0, "E5_udoy_looks", 1.0, 1.5, -7),
    ("e2_coldopen", "E6_horses_drink", 0.0, 0.0, 11.3, 1.0, 2.0, -5),  # the harmonica from the gur scene comes back
    ("e2_farrim", "F1_udoy_looks_up", 0.0, 0.0, "F3_thats_family", 0.8, 1.0, -3),
    ("e2_valley", "G0a_spurs", 0.0, 0.0, "G3_letter", 0.2, 1.5, -4),  # gone before the whisper
    ("e2_end", "END", 0.0, 0.0, "END", 0.0, 0.8, 0),
    ("e2_stinger", "H_stinger", 0.0, 0.0, "H_stinger", 0.5, 0.8, -2),
]
MUSIC_RMS = -24.0   # loud parts of every cue sit here before the cue's own gain
DIP_DB = 6.0       # the usual dip; deeper (up to MAX_DIP_DB) only where a line would still sit less than GAP_DB above the score
MAX_DIP_DB = 13.0
GAP_DB = 12.0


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
    ap.add_argument("--score", default="current", choices=["current", "acoustic"])
    a = ap.parse_args()
    cut = {c["name"]: c for c in json.load(open(a.cut))}
    dia = decode(a.video)
    n = len(dia)
    mus = np.zeros_like(dia)
    for name, shot, off, cin, until, fi, fo, g in (ACOUSTIC if a.score == "acoustic" else CUES):
        x = decode(next(f"{d}/{name}.mp3" for d in a.cues.split(":") if os.path.exists(f"{d}/{name}.mp3")))
        x *= 10 ** ((MUSIC_RMS - loud_rms(x) + g) / 20)
        if name == "e2_coldopen" and "B_rakib_name" not in cut: off = 0.0   # the locked cut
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
    if a.out.endswith(".wav"):  # sound only
        print("peak", round(float(pk), 2), "->", mix)
        return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", a.out], check=True)
    print("peak", round(float(pk), 2), "->", a.out)


if __name__ == "__main__":
    main()
