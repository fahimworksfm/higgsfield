#!/usr/bin/env python3
"""Ride Now, Episode 2 "The Pass": rough assembly from the Seedance takes, following EP02_EDL.md
(with the director's final notes) and the lessons from Episode 1.

    python3 ep02_assemble.py --ep2 <folder of Ep 2 takes> --ep1 <folder of Ep 1 takes> --out <folder>

Writes:
  - EP02_rough_dialogue.mp4: the whole cut with the clips' own sound (hum notched), no score.
  - EP02_cut.json: where every shot sits in the cut (for the score and the voice passes).
  - shots/NN_name.mp4: every shot as its own 1080p file, for re-cutting in DaVinci.
No grade, no name cards, no time stamps. Subtitles only on foreign-language lines.
"""
import argparse, hashlib, json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clips import sub_png, centre_card, font  # same look as Episode 1

W, H, FPS = 1920, 1080, 24

# hum found per take (Hz): notched before anything else
HUM = {"F": [110.7, 221.4], "R1": [90.0, 180.0], "E": [90.0], "RC": [90.0, 160.0], "W2": [116.9],
       "H": [117.0], "B": [117.0], "RA": [109.0]}

# (name, source, in, out, options)
#   flip: mirror; aud: (source, in) for the sound; subs: [(t_from_shot_start, t_end, text)]; crop: zoom on the left
EP1 = "ep1:"
# grades for the Setup 8 pick-ups, to sit with their neighbours
SHADE = "curves=all='0/0.02 0.2/0.27 0.5/0.6 1/1',colorbalance=rs=.07:bs=-.06:rm=.06:bm=-.05"
WARM = "colorbalance=rm=.05:bm=-.05:rh=.03:bh=-.04"
HANDS = "selectivecolor=reds=0 .06 .10 .28:yellows=0 .04 .08 .22,eq=gamma=0.94"

SHOTS = [
    # Recap: four images, Ep 1's sound
    ("recap_poster", "POSTER", 4.2, 5.8, {"memory": True}),  # the new wanted poster (23 Dec)
    ("recap_lasso", EP1 + "D2_t2", 14.4, 16.4, {"memory": True}),
    ("recap_rim", "R1", 0.3, 2.5, {"memory": True}),
    ("recap_sleeve", EP1 + "F", 11.6, 14.0, {"vo": ("mizan", 0.05), "memory": True}),  # Mizan: "Amma... Still sweet." (Ep 1, take 2)
    ("GAP", "black", 0, 1.2, {}),  # a beat of black and silence: the recap ends, the episode begins
    # A: cold open, Rakib and Toofan
    ("A1_rim_whistle", "RA", 0.0, 2.85, {}),
    ("A2_hoof", "RA", 3.4, 6.7, {"subs": [(1.1, 3.1, "Easy, Toofan. Easy.")]}),
    ("A3_gur", "RA", 6.8, 11.70, {"subs": [(2.35, 3.55, "Eat your gur."), (3.75, 4.88, "The brothers are coming today.")]}),  # RA cuts at 11.71
    ("A3b_toofan_ears", "I", 12.0, 14.5, {}),
    ("A4_dust", "RA", 11.95, 15.0, {}),
    ("B_gallop_in", "S", 0.6, 3.6, {}),  # the narrows, hooves coming in (Ep 1's take had a bald Udoy)
    # B
    ("B0_wrong_way", "R1", 6.8, 9.4, {}),  # raw already looks down-RIGHT: no flip
    ("B1_says_who", "S", 4.0, 7.2, {}),  # Clip S shot 2: high angle past the boulder, "Says who?"
    ("B2_thirty_riders", "R2", 4.4, 8.3, {}),
    ("B3_fahim_looks_back", "S8", 0.6, 3.6, {"grade": SHADE}),  # Setup 8: he hears the posse
    # C
    ("C1_posse_pours_in", "W1", 1.5, 5.3, {}),
    ("C1b_white_horse", "Y", 4.2, 7.3, {}),  # Clip Y shot 2: the white horse rides with the posse
    ("C2_ride", "S8", 4.6, 7.6, {"grade": SHADE}),  # Setup 8: "RIDE!" (the old take said "Run!")
    ("C3_gallop_out", "C", 8.5, 10.8, {}),
    # D
    ("D1_run_to_boulder", "RD1", 0.5, 5.5, {}),  # run and pole in one piece (Y's Udoy had a different face)
    ("D1x_udoy_looks_back", "S", 8.4, 11.4, {}),  # Clip S shot 3: Udoy glances back
    ("D1x_fahim_drives", "Y", 11.3, 13.8, {}),  # Clip Y shot 4
    ("D1_come_on", "RD1", 7.1, 10.6, {}),
    ("D1_crack", "I", 4.25, 6.8, {}),  # I cuts at 4.21
    ("D1_riders_below", "Y", 18.2, 20.6, {}),  # Clip Y shot 6: the high angle, riders clearly visible
    ("D2_bismillah", "RD2", 0.0, 3.1, {"subs": [(0.1, 1.3, "In God's name!")]}),
    ("S4_boulder_falls", "S", 13.2, 15.5, {}),  # over Rakib's shoulder: the boulder goes, the posse below
    ("U1_udoy_escapes", "U1", 0.0, 4.0, {}),
    ("S5_wall_falls", "S", 15.7, 20.7, {}),  # the wall comes down BETWEEN the brothers and the posse
    ("I3_hooves_skid", "I", 8.6, 10.5, {}),
    ("S6_posse_reins_in", "S", 20.9, 24.4, {}),  # the posse reins in in the dust
    ("S7_brothers_look_back", "S", 26.2, 29.4, {}),  # beyond the rubble, the two look back
    ("D2_thank_me", "RD2", 9.8, 14.6, {}),
    # E
    ("E0_the_way_down", "E0", 2.7, 8.04, {}),  # Rakib comes down; the three together ("OO-doy" at the very end)
    ("E1_spectacles", "E", 0.0, 3.9, {}),
    ("E2_you_left_apurbo", "RC", 0.0, 4.2, {}),
    ("E3_left_him_alive", "E", 10.0, 13.25, {}),
    ("E4_you_left_him", "RC", 4.3, 7.6, {}),
    ("E4b_fahim_alone", "S8", 12.2, 15.8, {"zoom": 1.5, "anchor": "tl", "grade": WARM}),  # Setup 8: he takes it in
    ("E5_udoy_looks", "E", 16.8, 19.5, {}),
    ("E6_horses_drink", "S8", 8.6, 11.0, {"zoom": 1.4, "anchor": "l"}),  # breather
    ("E7_sugar_shared", "S8", 21.5, 24.5, {"grade": HANDS}),  # Rakib shares the gur with Udoy (pays off A3)
    # F
    ("F0_ride_on", "T", 1.2, 4.6, {}),  # Clip T shot 1: the three in single file, late light (no hats but Fahim)
    ("F0b_rakib_rides", "T", 4.8, 7.8, {}),  # Clip T shot 2: Rakib alone, after "You left him"
    ("F1_udoy_looks_up", "F", 0.0, 3.7, {}),  # raw already looks up-RIGHT: no flip
    ("F2_far_rim", "W2", 1.0, 5.5, {"aud": ("F", 5.0), "zoom": 1.15}),
    ("F3_thats_family", "RC", 8.1, 12.8, {}),
    # G
    ("G0_the_mouth", "T", 9.0, 12.7, {}),  # Clip T shot 3: the race to the gold opening
    ("G0_into_sun", "T", 12.9, 16.0, {}),  # Clip T shot 4: through the mouth
    ("G1_valley", "G", 0.0, 4.8, {}),
    ("G2_white_horse", "G", 5.0, 9.0, {}),
    ("G3_letter", "Gremake", 10.4, 15.4, {"crush": True}),  # the white-horse rider, a silhouette, tucks the letter into his coat
    ("G4_ammar_chithi", "S3", 26.05, 27.95, {"subs": [(0.6, 1.75, "Amma's letter.")]}),  # Ep 3 Setup 3: whisper confirmed by Fahim; its own sound
    ("END", "card", 0, 4.0, {}),
    ("H_stinger", "H", 1.5, 8.0, {"crop": True, "aud": ("F", 0.0)}),
]


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-1500:]}")


def src_path(a, name):
    return (a.ep1 / f"{name[4:]}.mp4") if name.startswith(EP1) else (a.ep2 / f"{name}.mp4")


def notch(name):
    return "".join(f"equalizer=f={f}:t=q:w=8:g=-24," for f in HUM.get(name, []))


def render(a, tmp, i, shot, out):
    name, src, t0, t1, o = shot
    d = round(t1 - t0, 3)
    if src == "black":
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-t", d, "-i", f"color=black:s={W}x{H}:r={FPS}",
             "-f", "lavfi", "-t", d, "-i", "anullsrc=r=48000:cl=stereo", "-vf", "format=yuv420p",
             "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "pcm_s16le", "-shortest", out])
        return
    if src == "card":
        png = tmp / f"{name}.png"
        centre_card(png, [("RIDE NOW", font("Rye-Regular.ttf", 190), 200)])
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", FPS, "-t", d, "-i", png,
             "-f", "lavfi", "-t", d, "-i", "anullsrc=r=48000:cl=stereo",
             "-vf", f"fade=t=in:d=0.4,fade=t=out:st={d - 0.5}:d=0.5,format=yuv420p",
             "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "pcm_s16le", "-shortest", out])
        return
    vf = [f"scale={W}:{H}"]
    if o.get("crop"):
        vf.append(f"crop={int(W / 1.5)}:{int(H / 1.5)}:0:{int(H * 0.2)},scale={W}:{H}")
    if o.get("memory"):  # the recap looks like a memory: faded, warm, grainy, vignetted
        vf.append("eq=saturation=0.3:contrast=1.06:brightness=-0.02,"
                  "colorchannelmixer=.9:.1:0:0:.05:.85:.05:0:0:.1:.75:0,vignette=PI/4.5,noise=alls=9:allf=t")
    if o.get("crush"):
        vf.append("curves=all='0/0 0.3/0.12 0.6/0.5 1/1'")
    if o.get("zoom"):
        z = o["zoom"]
        an = o.get("anchor", "")
        x = "0" if "l" in an else "iw-ow" if "r" in an else "(iw-ow)/2"
        y = "0" if "t" in an else "ih-oh" if "b" in an else "(ih-oh)/2"
        vf.append(f"crop=iw/{z}:ih/{z}:{x}:{y},scale={W}:{H}")
    if o.get("flip"):
        vf.append("hflip")
    if o.get("grade"):
        vf.append(o["grade"])
    vf.append(f"fps={FPS},format=yuv420p")
    asrc, ain = o.get("aud", (src, t0))
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", t0, "-t", d, "-i", src_path(a, src),
           "-ss", ain, "-t", d, "-i", src_path(a, asrc)]
    fc = f"[0:v]{','.join(vf)}[v0];"
    last = "v0"
    for k, (s, e, text) in enumerate(o.get("subs", []), 1):
        png = tmp / f"{name}_{k}.png"
        sub_png(text, png)
        cmd += ["-loop", "1", "-framerate", FPS, "-t", d, "-i", png]
        fc += (f"[{k + 1}:v]format=rgba,fade=t=in:st={s}:d=0.12:alpha=1,fade=t=out:st={e - 0.12}:d=0.12:alpha=1[s{k}];"
               f"[{last}][s{k}]overlay=0:0:enable='between(t,{s},{e})'[v{k}];")
        last = f"v{k}"
    aname = asrc[4:] if asrc.startswith(EP1) else asrc
    fc += (f"[1:a]{notch(aname)}aresample=48000,aformat=channel_layouts=stereo,"
           f"afade=t=in:d=0.04,afade=t=out:st={d - 0.04}:d=0.04[a]")
    if o.get("vo") and a.mizan:
        k = len(o.get("subs", [])) + 2
        cmd += ["-i", a.mizan]
        ms = int(o["vo"][1] * 1000)
        # the line sits in the scene: production sound barely dipped, the voice band-limited like the
        # production dialogue, with a short outdoor reflection (a dry close voice is what sounded "recorded")
        fc = fc[:-3] + (f",volume=-3dB[bed];[{k}:a]aresample=48000,aformat=channel_layouts=stereo,"
                        f"highpass=f=160,lowpass=f=6000,equalizer=f=3000:t=q:w=1.2:g=-3,"
                        f"aecho=0.85:0.55:38|83:0.22|0.12,volume=8dB,adelay={ms}|{ms}[vo];"
                        f"[bed][vo]amix=inputs=2:duration=first:normalize=0[a]")
    cmd += ["-filter_complex", fc, "-map", f"[{last}]", "-map", "[a]", "-t", d,
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-c:a", "pcm_s16le", out]
    run(cmd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ep2", required=True, type=Path)
    ap.add_argument("--ep1", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--cache", type=Path, help="keep rendered shots here between versions")
    ap.add_argument("--mizan", type=Path, help="Mizan's 'Amma... Still sweet.' take (kept out of the repo)")
    a = ap.parse_args()
    (a.out / "shots").mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())
    cache = a.cache or a.out / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    code = hashlib.md5(Path(__file__).read_text().split("def run(")[1].encode()).hexdigest()

    def job(shot):  # unchanged shots come from the cache
        f = cache / (hashlib.md5((repr(shot) + code + str(a.mizan)).encode()).hexdigest()[:16] + ".mov")
        if not f.exists():
            part = f.with_suffix(".part.mov")
            render(a, tmp, 0, shot, part)
            part.rename(f)
        return f

    with ThreadPoolExecutor(3) as ex:
        files = list(ex.map(job, SHOTS))
    t, cut, lst = 0.0, [], []
    for i, (shot, f) in enumerate(zip(SHOTS, files)):
        out = a.out / "shots" / f"{i:02d}_{shot[0]}.mov"
        if not out.exists():
            os.link(f, out)
        d = round(shot[3] - shot[2], 3)
        cut.append({"i": i, "name": shot[0], "src": shot[1], "in": shot[2], "out": shot[3], "start": round(t, 3),
                    "end": round(t + d, 3), **{k: v for k, v in shot[4].items() if k != "subs"}})
        lst.append(f"file '{out.resolve()}'")
        t += d
        print(f"{i:02d} {shot[0]:22s} {cut[-1]['start']:7.2f}-{cut[-1]['end']:7.2f}")
    (tmp / "list.txt").write_text("\n".join(lst) + "\n")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", tmp / "list.txt",
         "-c:v", "copy", "-c:a", "pcm_s16le", a.out / "EP02_rough_dialogue.mov"])
    (a.out / "EP02_cut.json").write_text(json.dumps(cut, indent=1))
    print(f"total {t:.2f} s")


if __name__ == "__main__":
    main()
