#!/usr/bin/env python3
"""Ride Now, Episode 1 V6: the V4 picture and V5 sound re-cut around the new clips 1A, 1B, 1C and the Muse clip M12.

    python3 ep01_recut_v6.py --work DIR [--sound-only]

DIR is the scratchpad: new23/E1-V4_new_poster.mp4 (V4), new24/{1A,1B,1C,M12}.mp4, twelve/out/v7.wav (approved voices),
new24/vo (Udoy's new lines through his clone), new_beds, new_score, score2, foley. Recordings are not in the repo.
"""
import argparse, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep01_sound_v5 as V5
from ep02_sound import S, amp, bed_loop, db, dec, put, ramp

FPS = 24
LIFT = "eq=gamma=1.22:contrast=1.03:saturation=1.05"  # the new clips came out darker than V4
CANYON = "eq=gamma=1.24:contrast=1.02:saturation=.72,colorbalance=rs=.03:rm=.045:gm=.005:bm=-.03"  # 1C is teal; V4's creek is grey
SKY = CANYON + ",selectivecolor=yellows=.35 0 -.6 0:reds=.3 0 -.5 0:whites=.12 0 -.35 0"  # its gold sky, to early afternoon
UP = "scale=1920:1080:flags=lanczos,unsharp=5:5:0.5"
# name, source, in, out, options. vf; sub: (from, to, text) from the shot's start; own: gain of the clip's own sound in dB (None = not used:
# it has synth in it, or a voice we replace); amb: loop this quiet stretch of the clip instead
SEG = [
    ("open", "V4", 0, 36.792, {}),
    ("home_river", "HOME", 0.50, 3.10, {"vf": "hflip", "own": None}),          # what he sees when he looks up from the letter
    ("trout", "1A", 4.60, 7.20, {"vf": LIFT, "own": None}),                    # 1A 0-8 s has a synth tone (196/393 Hz)
    ("two_cups", "1A", 9.30, 12.60, {"vf": LIFT, "own": 2}),
    ("rider", "V4", 36.792, 40.50, {}),
    ("trout_gone", "1A", 12.92, 15.10, {"vf": LIFT, "own": -7}),
    ("fahim_bhai", "1A", 17.50, 20.17, {"vf": LIFT, "own": None, "amb": (16.2, 18.9), "sub": (1.75, 2.62, "Brother Fahim.")}),
    ("dismount", "V4", 45.375, 48.875, {}),
    ("poster", "V4", 48.875, 55.542, {}),
    ("likeness", "1A", 22.30, 25.33, {"vf": LIFT, "own": None, "amb": (20.6, 23.9)}),
    ("good_enough", "1B", 0.40, 2.60, {"vf": LIFT, "own": -9}),
    ("ship", "1B", 4.50, 6.70, {"vf": LIFT, "own": None, "amb": (3.8, 5.1)}),
    ("portrait", "V4", 64.50, 66.60, {"own": None}),
    ("riders", "1B", 8.90, 13.00, {"vf": LIFT, "own": -9}),
    ("ridge", "V4", 71.875, 74.20, {}),
    ("twelve_years", "1B", 13.30, 18.21, {"vf": LIFT, "own": None, "amb": (14.85, 15.95),
                                          "sub2": [(0.55, 1.95, "Twelve years, brother."), (2.75, 4.60, "Twelve years nobody came.")]}),
    ("portrait_burns", "V4", 78.583, 80.417, {}),
    ("lucky", "1B", 18.90, 21.62, {"vf": LIFT, "own": -9}),
    ("sweet", "1B", 24.30, 25.625, {"vf": "crop=480:270:905:42,scale=1920:1080:flags=lanczos,unsharp=7:7:0.7," + LIFT, "own": -9}),  # cropped above the pot
    ("cup_away", "1A", 25.60, 28.50, {"vf": LIFT, "own": 0}),
    ("ride_now", "1B", 26.30, 29.60, {"vf": "hflip," + LIFT, "own": -10}),     # mirrored, so he looks at Udoy
    ("stone", "V4", 85.917, 88.75, {"own": None, "amb": (86.4, 88.7)}),        # its first 0.1 s is the end of V4's "sweet"
    ("chase", "V4", 90.458, 117.583, {}),                                      # the kicked dirt (88.75-90.46) is out
    ("riderless", "M12", 25.35, 27.95, {"vf": UP + ",eq=saturation=.8", "own": None}),
    ("hat", "V4", 117.583, 120.958, {}),
    ("canyon_ride", "V4", 120.958, 126.70, {}),                                # the long empty creek is out
    ("canyon_light", "M12", 0.20, 2.80, {"vf": "push", "own": None}),
    ("arrive", "1C", 0.30, 3.60, {"vf": SKY, "own": 0}),
    ("river_joke", "1C", 5.50, 8.46, {"vf": CANYON, "own": None, "amb": (4.2, 6.2)}),
    ("i_said_ride", "1C", 8.75, 12.40, {"vf": CANYON, "own": 0}),
    ("laugh", "1C", 13.40, 17.00, {"vf": CANYON, "own": 2}),
    ("whistle", "1C", 17.30, 20.70, {"vf": CANYON, "own": None, "amb": (14.95, 16.9)}),
    ("rakib_name", "1C", 21.90, 24.42, {"vf": CANYON, "own": 3}),
    ("empty_rim", "1C", 24.75, 27.75, {"vf": SKY, "own": None}),
    ("toofan_tail", "M12", 5.40, 7.90, {"vf": UP, "own": None}),
    ("wrong_way", "V4", 149.60, 156.208, {}),
    ("black", None, 0, 0.60, {"own": None}),
    ("lone_cup", "M12", 9.30, 12.40, {"vf": UP, "own": None}),
    ("letter", "V4", 156.208, 167.2917, {}),
]


def layout():
    t, out = 0, {}
    for n, src, a, b, o in SEG:
        f0, nf = round(a * FPS), round(b * FPS) - round(a * FPS)
        out[n] = {"src": src, "f0": f0, "nf": nf, "at": t / FPS, "end": (t + nf) / FPS, "in": f0 / FPS, "o": o}
        t += nf
    return out, t


def picture(W, L, total):
    src = {"V4": f"{W}/new23/E1-V4_new_poster.mp4", **{k: f"{W}/new24/{k}.mp4" for k in ("1A", "1B", "1C", "M12", "HOME")}}
    os.makedirs(f"{W}/new24/seg", exist_ok=True)
    font = f"{os.path.dirname(os.path.abspath(__file__))}/fonts/SourceSerif4.ttf"

    def one(i_n):
        i, n = i_n
        s, p = L[n], f"{W}/new24/seg/{n}.mkv"
        if s["src"] is None:
            inp, vf = ["-f", "lavfi", "-i", "color=black:s=1920x1080:r=24"], "null"
        else:
            inp, vf = ["-ss", f"{max(0, s['in'] - 0.004):.4f}", "-i", src[s["src"]]], s["o"].get("vf", "null")
        if vf == "push":  # nearly a still: a slow push in
            vf = f"scale=3840:2160:flags=lanczos,zoompan=z='1+0.0009*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=24,unsharp=5:5:0.4,eq=saturation=.6:gamma=1.08,colorbalance=rm=-.03:bm=.04"
        subs = s["o"].get("sub2") or ([s["o"]["sub"]] if "sub" in s["o"] else [])
        for a, b, t in subs:
            open(f"{p}.{a}.txt", "w").write(t)
            al = f"if(lt(t,{a}),0,if(lt(t,{a}+.2),(t-{a})/.2,if(lt(t,{b}-.2),1,if(lt(t,{b}),({b}-t)/.2,0))))"
            vf += f",drawtext=fontfile='{font}':textfile='{p}.{a}.txt':fontsize=54:fontcolor=white:borderw=1:bordercolor=black@.45:shadowx=2:shadowy=2:shadowcolor=black@.6:x=(w-tw)/2:y=952:alpha='{al}'"
        key = repr((inp, vf, s["nf"]))
        if os.path.exists(p) and os.path.exists(p + ".key") and open(p + ".key").read() == key: return n, ""
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-an", "-vf", f"format=yuv420p10le,{vf},setsar=1,format=yuv420p", "-frames:v", str(s["nf"]),
                            "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "9", "-g", "24", p], capture_output=True, text=True)
        if r.returncode == 0: open(p + ".key", "w").write(key)
        return n, r.stderr[-300:]
    with ThreadPoolExecutor(4) as ex:
        for n, e in ex.map(one, enumerate(L)):
            if e: print(n, e)
    open(f"{W}/new24/seg/list.txt", "w").write("".join(f"file '{n}.mkv'\n" for n in L))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/new24/seg/list.txt", "-c", "copy", f"{W}/new24/V6_picture.mkv"], check=True)


def lvl(x):
    d = np.array([db(x[i:i + 2400]) for i in range(0, len(x) - 2400, 2400)])
    return float(np.median(d[d > d.max() - 12]))


def effects(W, L, total):
    """Voices and effects on the new timeline: V4's approved track, the new clips, and the replaced lines."""
    fx = f"{W}/new24/v4_fx.wav"
    if not os.path.exists(fx):  # V5's repairs and effects, without beds and music
        keep = V5.BEDS, V5.CUES
        V5.BEDS, V5.CUES = [], []
        sys.argv = ["x", "--voices", f"{W}/twelve/out/v7.wav", "--beds", "-", "--cues", "-", "--speech", f"{W}/v3r/speech_v3_mizan.json",
                    "--sweet", f"{W}/clips_raw/C2_t2.mp4", "--foley", f"{W}/foley", "--out", fx, "--gain", "0"]
        V5.main()
        V5.BEDS, V5.CUES = keep
    A = {"V4": dec(fx), **{k: dec(f"{W}/new24/{k}.mp4") for k in ("1A", "1B", "1C", "M12", "HOME")}}
    y = np.zeros((S(total / FPS) + S(1), 2), np.float32)
    k = S(0.04)
    for n, s in L.items():
        o = s["o"]
        own = o.get("own", 0)
        ln = S(s["nf"] / FPS)
        if "amb" in o:
            a, b = o["amb"]
            x = bed_loop(A[s["src"]][S(a):S(b)], ln + 2 * k) * amp(-46 - db(A[s["src"]][S(a):S(b)]))
        elif own is None or s["src"] is None:
            continue
        else:
            p = S(s["in"]) - k
            x = A[s["src"]][max(p, 0):p + ln + 2 * k].copy()
            if p < 0: x = np.concatenate([np.zeros((-p, 2), np.float32), x])
            x *= amp(own)
        x = np.concatenate([x, np.zeros((max(0, ln + 2 * k - len(x)), 2), np.float32)])
        x[:2 * k] *= ramp(2 * k); x[-2 * k:] *= ramp(2 * k, False)
        q = S(s["at"]) - k
        if q < 0: x, q = x[-q:], 0
        y[q:q + len(x)] += x

    def lay(x, at, level=None):
        x = x.copy(); r = S(0.03)
        if level is not None: x *= amp(level - lvl(x))
        x[:r] *= ramp(r); x[-S(.06):] *= ramp(S(.06), False)
        y[S(at):S(at) + len(x)] += x
    at = lambda n, t: L[n]["at"] + t - L[n]["in"]  # a clip time on the new timeline
    U = dec(f"{W}/new24/vo/udoy_sts.mp3", af="highpass=f=80")
    F = dec(f"{W}/new24/vo/fb1.mp3", af="highpass=f=80")
    v7 = A["V4"]
    say = [(at("likeness", 24.05), U[S(3.65):S(4.85)], -22), (at("ship", 5.15), U[S(7.25):S(10.10)], -21.7),
           (at("river_joke", 6.60), U[S(14.10):S(15.80)], -21), (at("fahim_bhai", 19.27), F, -23),
           (at("twelve_years", 13.88), v7[S(74.70):S(76.05)], None), (at("twelve_years", 16.08), v7[S(76.27):S(77.95)], None)]
    for t, x, g in say: lay(x, t, g)
    fo = lambda f, a, b, lv: dec(f"{W}/foley/{f}.mp3")[S(a):S(b)] * amp(lv - db(dec(f"{W}/foley/{f}.mp3")))
    # the season's whistle: two notes, the second lower (about 2050 then 1480 Hz), with its canyon echo; 1C's own, without the slide before it
    w = dec(f"{W}/new24/1C.mp4", af="highpass=f=1000,highpass=f=1000,lowpass=f=5000")[S(18.12):S(20.0)]
    w[-S(.8):] *= ramp(S(.8), False)
    put(f"{W}/new24/rakib_whistle_season.wav", w * (0.5 / np.abs(w).max()))
    lay(w * amp(3), at("whistle", 18.02))
    lay(fo("walkoff", 1.0, 3.6, -34), L["riderless"]["at"])
    sp = [(t, t + len(x) / 48000) for t, x, g in say]
    for n, a, b in (("good_enough", .95, 1.75), ("riders", 9.6, 12.95), ("lucky", 19.45, 21.15), ("sweet", 24.95, 25.65), ("ride_now", 26.85, 28.7), ("i_said_ride", 9.95, 11.95), ("rakib_name", 22.95, 23.65)):
        sp.append((at(n, a), at(n, b)))
    for a, b in json.load(open(f"{W}/v3r/speech_v3_mizan.json")):
        for n, s in L.items():
            if s["src"] == "V4" and s["o"].get("own", 0) is not None and s["in"] <= a < s["in"] + s["nf"] / FPS: sp.append((at(n, a), at(n, b)))
    put(f"{W}/new24/v6_fx.wav", y)
    json.dump(sorted((round(a, 3), round(b, 3)) for a, b in sp), open(f"{W}/new24/v6_speech.json", "w"))


def tables(L):
    a = lambda n, d=0: L[n]["at"] + d
    e = lambda n, d=0: L[n]["end"] + d
    ch = a("chase") - 90.458  # V4 time to new time inside the chase
    V5.BEDS = [("b_camp", 14.6, a("home_river", .5), -40, 2.5, 1.0), ("b_creek", 35.0, e("two_cups", .8), -41, 1.5, 1.2), ("b_camp", a("two_cups"), a("chase", 1.5), -38, 1.0, 2.0),
               ("b_creek", a("trout_gone", -.2), e("trout_gone", .6), -41, .3, .8), ("b_prairie", a("chase", -.8), a("chase", 4.5), -38, .8, 1.0),
               ("b_creek2", ch + 106.6, a("arrive", 1), -43, .5, 2.5), ("b_creek", a("canyon_light", -1), e("rakib_name", .8), -43, 1.5, 1.2),
               ("b_prairie", a("empty_rim", -.4), e("wrong_way", .25), -38, .8, .3), ("b_camp", a("lone_cup", -.2), e("letter", -2.7), -40, .5, 1.5)]
    V5.FOLEY = []
    V5.CUES = [("m_far_t1", 8.6, 0, 9, .6, 3, -5), ("s1_dawn", 16.0, 0, 19.9, 1.5, 3, -5), ("m_far_t1", a("poster", 2.0), 0, 14, .6, 2.5, -8),
               ("m_strain_t1", ch + 91.75, 1.4, 25.05, 1, .45, 0), ("m_recap_t2", a("riderless", -.4), .3, 9.4, .6, 3, -5),
               ("m_valley_t1", a("empty_rim", -.2), 11.6, 13.0, .8, 2.0, -4),
               ("m_recap_t2", a("lone_cup"), 0, 8.2, .5, 2, -7), ("n_sting_t1", a("letter") + 160.3 - 156.208, 0, 7, .3, 1, -2)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True); ap.add_argument("--sound-only", action="store_true")
    a = ap.parse_args(); W = a.work
    L, total = layout()
    if not a.sound_only: picture(W, L, total)
    effects(W, L, total)
    tables(L)
    sys.argv = ["x", "--voices", f"{W}/new24/v6_fx.wav", "--beds", f"{W}/new_beds", "--cues", f"{W}/new_score:{W}/score2", "--speech", f"{W}/new24/v6_speech.json",
                "--foley", "-", "--out", f"{W}/new24/V6_mix.wav", "--stems", f"{W}/new24/V6"]
    V5.main()
    for n, s in L.items(): print(f"{s['at']:7.2f} {s['nf'] / FPS:5.2f} {n}")
    print("total", round(total / FPS, 2))


if __name__ == "__main__":
    main()
