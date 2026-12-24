#!/usr/bin/env python3
"""Ride Now, Episode 2: the production sound, built from the source clips (replaces ep02_dialogue.py).

    python3 ep02_sound.py --ep2 raw --ep1 clips_raw --cut <cut folder> --fix <word takes> \
        --udoy udoy_EN_out.mp3 --mizan mizan_amma_take2.wav --work <folder for fixed source audio>

- Every cut is a crossfade: each shot's sound runs a little past its picture on both sides ("lead" / "trail" in the
  shot's options make a longer J- or L-cut, in seconds).
- A continuous background bed per scene, so the air doesn't change at every cut.
- Lines are brought to an even level; shots with no line that are much louder than their scene are eased down.
- Word fixes ("Apurbo", "Udoy") and Udoy's clone are applied to the source audio once, in source time.
Writes EP02_production.wav, EP02_production.mov (picture + sound) and speech.json.
"""
import argparse, json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ep02_assemble as A
import cinematic as C

SR = 48000
S = lambda t: int(round(t * SR))
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
amp = lambda d: 10 ** (d / 20)
# the mix, per shot: dB on shots without a line, so the score can lead the chase and the slide
LEVEL = {"recap_lasso": -6, "C1_posse_pours_in": -3, "C1b_white_horse": -4, "C3_gallop_out": -4, "D1x_udoy_looks_back": -4,
         "D1y_posse_hooves": -5, "D1x_fahim_drives": -4, "D1_riders_below": -3, "S5_wall_falls": -1.5, "U1_udoy_escapes": -5,
         "I3_hooves_skid": -5, "S6_posse_reins_in": -7, "S7_brothers_look_back": -3, "G0a_spurs": -9, "G0_the_mouth": -10,
         "G0_into_sun": -7}
# sound leads and trails that differ from the picture list (seconds)
OVER = {"C1_posse_pours_in": {"lead": 1.4, "swell": 3},      # v14: the posse is on screen 1.46 s before its place in the cut list (ep02_picture_v14.sh)
        "E0_the_way_down": {"lead": 0.9, "trail": 0.5}, "G0a_spurs": {"lead": 0.9}, "G4_ammar_chithi": {"trail": 0.4}, "B_gallop_in": {"lead": 0.9}, "H_stinger": {"lead": 0.5, "trail": 1.2},
        "D2_thank_me": {"trail": 0.6}, "S7_brothers_look_back": {"trail": 0.6}}
# shouts across the canyon come back off the far wall: (delay s, level dB)
ECHO = {"B0_wrong_way": [(0.31, -15), (0.66, -21)], "B1_says_who": [(0.24, -15), (0.55, -21)], "B2_thirty_riders": [(0.33, -19)],
        "B_rakib_name": [(0.34, -20)], "C2_ride": [(0.21, -14), (0.46, -19)], "D2_bismillah": [(0.29, -14), (0.63, -20)], "D2_thank_me": [(0.35, -22)],
        "E0_the_way_down": [(0.12, -15), (0.27, -20)]}
# the video generator put its own synth music into these clips' sound; they get real effects instead (--foley folder)
FOLEY = {"recap_rim": ("ridge", 0.3, -34), "H_stinger": ("boots", 1.0, -38)}   # file, start, level
HUSH = {"recap_lasso": 0.85}                                                   # seconds kept before its trailer hit
XF = 0.12          # default half-width of a crossfade
# lines: (target level in dB, most change allowed)
SHOUT = {"C2_ride": -15.5, "D1_come_on": -17.5, "D2_bismillah": -19.5, "B1_says_who": -19}
SOFT = {"A2_hoof": -25, "A3_gur": -22.5, "G4_ammar_chithi": -23, "A4_dust": -21, "recap_sleeve": -21, "E0_the_way_down": -20.5}
LINE = -20.5
# beds: (source, from, to: a stretch without speech), first shot, last shot, level in dB
BEDS = [  # 30 s outdoor recordings (--beds folder), made dark and calm by cinematic.treat_bed; levels in LUFS
    ("b_prairie", "recap_poster", "GAP", -40),
    ("b_rimwind", "A1_rim_whistle", "A4_dust", -40),
    ("b_creek", "B_gallop_in", "B3_fahim_looks_back", -41),
    ("b_rimwind", "C1_posse_pours_in", "D2_bismillah", -40),
    ("b_dust", "S4_boulder_falls", "S7_brothers_look_back", -36),
    ("b_rimwind", "D2_thank_me", "D2_thank_me", -40),
    ("b_creek", "E0_the_way_down", "F0b_rakib_rides", -43),
    ("b_creek2", "F1_udoy_looks_up", "F3_thats_family", -42),
    ("b_prairie", "G1_valley", "BLACK3", -36),
]
# the low breath of each place (made, not recorded): kind, first shot, last shot, dB
LOWS = [("canyon", "A1_rim_whistle", "D2_thank_me", -39), ("canyon", "E0_the_way_down", "F3_thats_family", -42), ("valley", "G1_valley", "BLACK3", -40)]
THUMPS = ["B_gallop_in", "C1_posse_pours_in", "C3_gallop_out", "D1_riders_below", "U1_udoy_escapes"]   # hooves get weight


def dec(p, *pre, af=None):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", *map(str, pre), "-i", str(p), "-vn"] + (["-af", af] if af else [])
    r = subprocess.run(cmd + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


def put(path, y, video=None):
    inp = ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-"]
    cmd = ["ffmpeg", "-v", "error", "-y"] + (["-i", str(video)] if video else []) + inp
    cmd += (["-map", "0:v", "-map", "1:a", "-c:v", "copy"] if video else []) + ["-c:a", "pcm_s16le", str(path)]
    subprocess.run(cmd, input=np.clip(y, -1, 1).astype(np.float32).tobytes(), check=True)


def ramp(n, up=True):
    t = np.linspace(0, np.pi / 2, max(1, n))[:, None]
    return np.sin(t) if up else np.cos(t)


def word(p, a, b, tempo):
    x = dec(p, "-ss", a, "-t", round(b - a, 3), af=f"highpass=f=120,lowpass=f=7000,atempo={tempo}")
    n = S(0.012)
    x[:n] *= ramp(n)
    x[-n:] *= ramp(n, False)
    return x


def join(a, b, n=720):
    w = np.linspace(0, 1, n)[:, None]
    return np.concatenate([a[:-n], a[-n:] * (1 - w) + b[:n] * w, b[n:]])


def prep(a):
    """Fixed source audio, in source time, made once."""
    a.work.mkdir(parents=True, exist_ok=True)
    if not (a.work / "RC.wav").exists():
        # Rakib's three quiet lines (E2, E4, F3) as one voice: his Seedance performance through his own clone (voice changer),
        # after "Apurbo" was put in. A single swapped word was heard as pasted in by every listener; this was not.
        # rakib_sts was made from: 0.3 s, RC 0.45-3.62, 0.9 s, RC 5.7-6.8, 0.9 s, RC 9.3-12.4.
        y, v = dec(a.ep2 / "RC.mp4"), dec(a.sts, af="highpass=f=90,equalizer=f=320:t=q:w=1:g=-2.5,equalizer=f=3000:t=q:w=1.2:g=3.5,lowpass=f=11000")
        for at, t0, t1, air, talk in ((0.30, 0.45, 3.62, (4.35, 5.6), (0.64, 2.38)), (4.37, 5.70, 6.80, (4.35, 5.6), (5.96, 6.5)),
                                      (6.37, 9.30, 12.40, (12.6, 13.9), (11.0, 11.7))):
            n, k = S(t1) - S(t0), S(0.06)
            want = db(y[S(talk[0]):S(talk[1])])
            b = bed_loop(y[S(air[0]):S(air[1])], n)
            b[:k] = y[S(t0):S(t0) + k] * ramp(k, False) + b[:k] * ramp(k)
            b[-k:] = b[-k:] * ramp(k, False) + y[S(t1) - k:S(t1)] * ramp(k)
            w = v[S(at):S(at) + n].copy()
            w *= amp(want - db(w[S(talk[0] - t0):S(talk[1] - t0)]))
            w[:k] *= ramp(k)
            w[-k:] *= ramp(k, False)
            b[:len(w)] += w
            y[S(t0):S(t1)] = b
        put(a.work / "RC.wav", y)
    if not (a.work / "E0.wav").exists():     # "Udoy", over the creek
        y = dec(a.ep2 / "E0.mp4")
        i, j, n = S(7.10), min(len(y), S(8.04)), S(0.04)
        ref = db(y[S(7.22):S(7.58)])
        amb = y[S(6.15):S(6.15) + j - i].copy()
        amb[:n] = y[i:i + n] * ramp(n, False) + amb[:n] * ramp(n)
        # Rakib's BANGLA clone saying "উদয়!" (his English clone never got the name right): heard correctly by every model
        w = word(a.name, 0.26, 1.02, 1.0)
        w *= amp(ref + 1.0 - db(w))
        y = np.concatenate([y[:i], amb, amb[-S(0.7):][::-1]])
        y[S(7.18):S(7.18) + len(w)] += w[:len(y) - S(7.18)]
        put(a.work / "E0.wav", y)
    if not (a.work / "RD2.wav").exists():    # "Bismillah" 0.4 s later: it started on the very first frame
        y = dec(a.ep2 / "RD2.mp4")
        air, n = y[S(1.5):S(1.95)], S(0.05)
        y[:S(1.6)] = join(air, y[:S(1.2)], n)[:S(1.6)]
        put(a.work / "RD2.wav", y)
    if not (a.work / "F.wav").exists():      # "That's not the law.": Udoy's clone, same performance
        plan = a.work / "F_plan.json"
        json.dump({"speech": [[8.12, 8.86]], "remove": [], "replace": [
            {"start": 7.70, "end": 9.30, "file": str(a.udoy.resolve()), "file_start": 0, "line": [8.12, 8.86],
             "tone_at": 5.2}]}, open(plan, "w"))
        subprocess.run([sys.executable, HERE / "revoice_multi.py", "--video", a.ep2 / "F.mp4", "--plan", plan,
                        "--out", a.work / "F_udoy.mov", "--stem", a.work / "F_stem.wav"], check=True)
        put(a.work / "F.wav", dec(a.work / "F_udoy.mov"))


def prep_new(a):
    """24 Dec: the clip of Rakib whistling and Toofan coming, with the season's one whistle instead of the clip's own."""
    if not (a.work / "P2.wav").exists():
        y = dec(a.ep2 / "P2.mp4", af="highpass=f=170,highpass=f=170,equalizer=f=233:t=q:w=8:g=-15,lowpass=f=11000")  # out: its hum and pad
        i, j, n = S(1.25), S(2.25), S(0.08)
        air = y[S(0.2):S(1.2)][::-1].copy()          # its own whistle becomes air
        air[:n] = y[i:i + n] * ramp(n, False) + air[:n] * ramp(n)
        air[-n:] = air[-n:] * ramp(n, False) + y[j - n:j] * ramp(n)
        y[i:j] = air
        w = dec(a.whistle)
        w *= amp(-20 - db(w[:S(0.6)]))
        y[S(0.45):S(0.45) + len(w)] += w             # early in the shot, so Toofan answers it
        put(a.work / "P2.wav", y)


# 24 Dec, v14: lines still in the generator's own voice go to the brothers' clones (voice changer on the same take, so
# the timing stays). clip: [(who, start in the clone file, from, to, clean air from, to, [speech from, to], ...)], clip time
CLONES = {
    "R2": [("rakib", 3.75, 4.95, 8.0, (6.25, 7.0), [(5.12, 6.14), (7.06, 7.84)])],      # "Says thirty riders. And a white horse."
    "RD2": [("rakib", 7.55, 12.75, 14.5, (14.3, 14.95), [(12.90, 14.22)])],             # "Don't all thank me at once, bhai."
    "E": [("fahim", 0.30, 12.02, 13.15, (11.3, 12.0), [(12.10, 12.96)])],               # "I left him alive."
    # Fahim's "Says who?" and "Ride!" stay as they were: through the clone the first turned to mush and the shout lost its shout
}


VOICE_EQ = "highpass=f=85,equalizer=f=320:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=2.5,lowpass=f=12000"
# after the five reviews: (clip, from, to, filter, dB) on the clone only, clip time
TOUCH = [("R2", 7.46, 7.86, None, 3.5),                                        # "horse" fell away
         ("RD2", 12.75, 14.5, "equalizer=f=160:t=q:w=1:g=-2.5", 0),             # a little boomy
         ("E", 12.02, 13.15, "equalizer=f=3400:t=q:w=1.2:g=-4,treble=f=5000:g=-4", 0)]   # sat too bright beside Rakib
CLICK = {"E": (12.02, 12.20)}      # a 6 ms tick as "I left him alive" starts


def declick(w, t0, lo, hi):
    """Dip everything above 2.5 kHz by 15 dB for the 20 ms round the loudest tick."""
    m = 97
    h = np.sinc(2 * 2500 / SR * (np.arange(m) - m // 2)) * np.hanning(m); h /= h.sum()
    top = w - np.stack([np.convolve(w[:, c], h, "same") for c in (0, 1)], 1)
    p, q = S(lo - t0), S(hi - t0)
    at = p + int(np.argmax(np.abs(top[p:q]).max(1)))
    g = np.zeros(len(w)); g[max(0, at - S(.010)):at + S(.010)] = 1
    k = S(.003); g = np.convolve(g, np.ones(k) / k, "same")[:, None]
    print("tick at", round(t0 + at / SR, 3), "peak", round(float(np.abs(top[at]).max()), 3))
    return w - top * g * (1 - amp(-15))


def clone_lines(a):
    for clip, items in CLONES.items():
        out = a.work / f"{clip}.wav"
        if (a.work / f"{clip}_clone.ok").exists():
            continue
        y = dec(out if out.exists() else a.ep2 / f"{clip}.mp4")
        for who, at, t0, t1, air, talk in items:
            v = dec(a.clones / f"{who}.mp3", af=VOICE_EQ)
            n, k = S(t1) - S(t0), S(0.04)
            level = lambda x, off: 10 * np.log10(np.mean([np.mean(x[S(p - off):S(q - off)] ** 2) for p, q in talk]) + 1e-12)
            want = level(y, 0)
            b = bed_loop(y[S(air[0]):S(air[1])], n)
            b[:k] = y[S(t0):S(t0) + k] * ramp(k, False) + b[:k] * ramp(k)
            b[-k:] = b[-k:] * ramp(k, False) + y[S(t1) - k:S(t1)] * ramp(k)
            w = v[S(at):S(at) + n].copy()
            for nm, p, q, af, up in TOUCH:
                if nm == clip and af:
                    w = dec(a.clones / f"{who}.mp3", af=VOICE_EQ + "," + af)[S(at):S(at) + n].copy()
            if clip in CLICK:
                w = declick(w, t0, *CLICK[clip])
            w *= amp(want - level(w, t0))
            for nm, p, q, af, up in TOUCH:
                if nm == clip and up:
                    e = np.zeros(len(w)); e[S(p - t0):S(q - t0)] = up
                    w *= amp(np.convolve(e, np.ones(S(.03)) / S(.03), "same"))[:, None]
            w[:k] *= ramp(k)
            w[-k:] *= ramp(k, False)
            b[:len(w)] += w
            y[S(t0):S(t1)] = b
        put(out, y)
        (a.work / f"{clip}_clone.ok").touch()


def family_line(a):
    """v15: "No. That's family." read afresh by Rakib's clone. The voice changer kept the generator's delivery and the creator didn't hear Rakib in it."""
    if (a.work / "RC_family.ok").exists():
        return
    import trailer_v3_rakib as T
    y, t0, t1, k = dec(a.work / "RC.wav"), 9.30, 12.40, S(0.06)
    zero = 9.287                                                  # clip time of the line file's 0.0
    w, _ = T.line(dec(a.family, af=T.TONE)); n = S(t1) - S(t0)
    w = w[S(t0 - zero):][:n].copy(); w = np.concatenate([w, np.zeros((n - len(w), 2), np.float32)])
    w *= amp(db(y[S(11.0):S(11.75)]) - db(w[S(11.0 - t0):S(11.75 - t0)]))
    w[:k] *= ramp(k); w[-S(.3):] *= ramp(S(.3), False)
    b = bed_loop(y[S(12.6):S(13.9)], n)
    b[:k] = y[S(t0):S(t0) + k] * ramp(k, False) + b[:k] * ramp(k)
    b[-k:] = b[-k:] * ramp(k, False) + y[S(t1) - k:S(t1)] * ramp(k)
    y[S(t0):S(t1)] = b + w
    put(a.work / "RC.wav", y)
    (a.work / "RC_family.ok").touch()


def bed_loop(x, n):
    """A seamless loop of a short stretch, long enough for n samples."""
    k = min(S(2.5), len(x) // 3)
    out = x.copy()
    while len(out) < n:
        out = np.concatenate([out[:-k], out[-k:] * ramp(k, False) + x[:k] * ramp(k), x[k:]])
    return out[:n]


def main():
    ap = argparse.ArgumentParser()
    for k in ("ep2", "ep1", "cut", "fix", "udoy", "mizan", "beds", "sts", "name", "foley", "whistle", "work"):
        ap.add_argument(f"--{k}", required=True, type=Path)
    ap.add_argument("--clones", type=Path, help="folder with rakib.mp3 and fahim.mp3 (see CLONES)")
    ap.add_argument("--family", type=Path, help="Rakib's clone reading \"No. That's family.\" (v15)")
    a = ap.parse_args()
    prep(a)
    prep_new(a)
    if a.family:
        family_line(a)
    if a.clones:
        clone_lines(a)
    cut = json.load(open(a.cut / "EP02_cut.json"))
    for c in cut:
        c.update(OVER.get(c["name"], {}))
        c.pop("level", None)
        if c["name"] in LEVEL:
            c["level"] = LEVEL[c["name"]]
    by = {c["name"]: c for c in cut}
    cache = {}

    def source(name):
        if name not in cache:
            f = a.work / f"{name}.wav"
            key = name[4:] if name.startswith(A.EP1) else name
            cache[name] = dec(f if f.exists() else A.src_path(a, name), af=(A.notch(key) + "anull"))
        return cache[name]

    lines = {}
    speech = []
    for n, s, e, who in json.load(open(HERE / "ep02_speech.json")):
        if n not in by:
            print("no shot for line:", n)
            continue
        c = by[n]
        off = c["start"] - (c["aud"][1] if c.get("aud") else c["in"])
        speech.append([round(s + off, 3), round(e + off, 3), who, n])
        lines.setdefault(n, []).append((s, e))
        if s + off < c["start"] - 0.05 - c.get("lead", 0) or e + off > c["end"] + 0.05 + c.get("trail", 0):
            print("LINE CUT SHORT:", n, s, e)
    json.dump(sorted(speech), open(a.cut / "speech.json", "w"), indent=1)

    total = S(cut[-1]["end"])
    y = np.zeros((total, 2), np.float32)
    silent = lambda c: c["src"] in ("card", "black")
    for i, c in enumerate(cut):
        if silent(c):
            continue
        src, t0 = c["aud"] if c.get("aud") else (c["src"], c["in"])
        x = source(src)
        if c["name"] in FOLEY:
            f, t0, lv = FOLEY[c["name"]]
            x = dec(a.foley / f"{f}.mp3")
            x = x * amp(lv - db(x))
        hard_in = i == 0 or silent(cut[i - 1])
        hard_out = i == len(cut) - 1 or silent(cut[i + 1])
        dis_in, dis_out = (cut[i - 1].get("dis", 0) if i else 0) / 24, c.get("dis", 0) / 24
        pre = c.get("lead", 0 if hard_in or dis_in else XF)
        post = c.get("trail", 0 if hard_out or dis_out else XF)
        d = c["end"] - c["start"]
        if pre > t0:  # no sound that early in the clip: hold its own air instead
            k = S(pre - t0)
            air = bed_loop(x[S(t0 + 0.05):S(t0 + 0.75)], k)
            x, t0 = np.concatenate([air, x]), pre
            shift = pre - (c["aud"][1] if c.get("aud") else c["in"])
        else:
            shift = 0
        pre, post = pre, min(post, max(0, len(x) / SR - t0 - d))
        g = np.ones((S(t0 + d + post) - S(t0 - pre), 1), np.float32)
        seg = x[S(t0 - pre):S(t0 + d + post)].copy()
        g = g[:len(seg)]
        # even out the lines
        for s, e in lines.get(c["name"], []):
            s, e = s + shift, e + shift
            if c["name"] == "recap_sleeve":
                continue
            want = SHOUT.get(c["name"], SOFT.get(c["name"], LINE))
            chg = float(np.clip(want - db(x[S(s):S(e)]), -6, 6))
            p, q, r = max(0, S(s - 0.12 - t0 + pre)), min(len(seg), S(e + 0.15 - t0 + pre)), S(0.1)
            env = np.zeros(len(seg))
            env[p:q] = chg
            env = np.convolve(np.pad(env, r, "edge"), np.ones(2 * r + 1) / (2 * r + 1), "valid")[:len(seg)]
            g *= amp(env)[:, None]
        # ease a loud silent shot towards its scene
        if c["name"] not in lines and "level" in c:
            g *= amp(c["level"])
        if "swell" in c:      # lift the lead, back to 0 by half a second into the shot
            t = np.arange(len(seg)) / SR
            g *= amp(c["swell"] * np.interp(t, [0, pre - .1, pre + .5], [1, 1, 0]))[:, None]
        seg *= g
        if c["name"] in HUSH:
            k = S(pre + HUSH[c["name"]])
            seg[k:k + S(0.15)] *= ramp(S(0.15), False)
            seg[k + S(0.15):] = 0
        for wait, lvl in ECHO.get(c["name"], []):
            for s, e in lines.get(c["name"], []):
                p, q = max(0, S(s + shift - t0 + pre)), min(len(seg), S(e + shift + 0.1 - t0 + pre))
                r = seg[p:q].copy()
                r[:] = np.stack([np.convolve(r[:, k], np.ones(9) / 9, "same") for k in (0, 1)], 1)  # the far wall dulls it
                r[-S(0.08):] *= ramp(S(0.08), False)
                at = S(c["start"] - pre) + p + S(wait)
                y[at:at + len(r)] += r[:max(0, total - at)] * amp(lvl)
        # crossfade: centred on the cut
        fi = S(min(pre, 0.8)) if "lead" in c else S(dis_in) if dis_in else S(2 * pre)
        fo = S(min(post, 0.55)) if "trail" in c else S(dis_out) if dis_out else S(2 * post)
        fi, fo = max(fi, S(0.02)), max(fo, S(0.02))
        fi, fo = min(fi, len(seg) // 2), min(fo, len(seg) // 2)
        seg[:fi] *= ramp(fi)
        seg[-fo:] *= ramp(fo, False)
        at = S(c["start"] - pre)
        seg = seg[max(0, -at):total - at]
        y[max(0, at):max(0, at) + len(seg)] += seg
    # Mizan's voice-over in the recap
    c = by["recap_sleeve"]
    v = dec(a.mizan, af="highpass=f=160,lowpass=f=6000,equalizer=f=3000:t=q:w=1.2:g=-3,aecho=0.85:0.55:38|83:0.22|0.12")
    v *= amp(SOFT["recap_sleeve"] - np.percentile([db(v[i:i + 4800]) for i in range(0, len(v) - 4800, 4800)], 75))
    p = S(c["start"] + c["vo"][1])
    room = S(c["end"]) - p + (S(1.0) if cut[c["i"] + 1]["src"] == "black" else 0)
    v = v[:room]
    y[p:p + len(v)] += v
    # everything around the voices: spikes softened, more body, dark beds, low air (cinematic.py). The lines and the whistle stay as they are.
    new = "B_rakib_name" in by      # not in the locked cut, which keeps the clip's first whistle
    w0 = by["A1_rim_whistle"]["start"] + (0.25 if new else 0.0)
    safe = [x[:2] for x in sorted(speech)] + [(w0, w0 + 1.6)]
    c = by["recap_sleeve"]; safe.append((c["start"], c["end"]))
    raw, keep = y.copy(), C.protect(total, safe)
    fall = C.protect(total, [(by["S5_wall_falls"]["start"], by["S5_wall_falls"]["end"])], 0, .2)   # the wall keeps its grit
    y = C.weight(C.deharsh(y, np.maximum(keep, fall)), keep)
    for nm in ("F0b_rakib_rides", "F1_udoy_looks_up", "F2_far_rim"):
        c = by[nm]; y = np.where(keep[:, None] >= 1, y, C.notch(y, [(c["start"], c["end"])], 3152))   # a steady whine in the clips
    y = C.calm(y, keep)
    under = np.zeros_like(y)
    for nm in THUMPS:
        if nm in by: under += C.thumps(y, by[nm]["start"], by[nm]["end"], -8)[0] * (1 - keep)[:, None]

    def lay(x, p, q, n):
        x[:n] *= ramp(n); x[-n:] *= ramp(n, False); under[p:q] += x[:total - p]
    for name, first, last, level in BEDS:
        i0, i1 = by[first], by[last]
        lead = 0 if silent(cut[max(0, i0["i"] - 1)]) else 1.2
        p, q = max(0, S(i0["start"] - lead)), min(total, S(i1["end"] + 1.2))
        x = C.treat_bed(dec(a.beds / f"{name}.mp3")[S(0.5):-S(0.5)], far=-12)
        lay(bed_loop(x, q - p) * amp(level - C.lufs(x)), p, q, min(S(2.4 if lead else .5), (q - p) // 3))
    for i, (kind, first, last, level) in enumerate(LOWS):
        p, q = S(by[first]["start"]), S(by[last]["end"]); x = C.air_low(q - p, kind, 7 + i)
        lay(x * amp(level - C.db(x)), p, q, S(2.5))
    under = C.make_room(under, y, [x[:2] for x in sorted(speech)])
    # Rakib's whistle again, far off, just before Fahim says his name
    if new:
        w = dec(a.whistle); w *= amp(-31 - db(w[:S(0.6)])); far = np.zeros_like(y); p = S(by["B_rakib_name"]["start"] - 1.7); far[p:p + len(w)] += w
        under += far * .6 + C.reverb(far, "canyon") * amp(-2)
    print("voices untouched:", all(np.array_equal(y[S(s):S(e)], raw[S(s):S(e)]) for s, e in safe))
    y = y + under
    put(a.cut / "EP02_production.wav", y)
    put(a.cut / "EP02_production.mov", y, a.cut / "EP02_picture.mov")
    print(f"production sound {len(y) / SR:.2f} s, peak {np.abs(y).max():.2f}")


if __name__ == "__main__":
    main()
