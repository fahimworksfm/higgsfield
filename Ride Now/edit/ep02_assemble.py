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
# grades, so neighbours match (critics' notes on v9)
SHADE = "curves=all='0/0.02 0.2/0.30 0.5/0.64 1/1',hue=s=0.65,colorbalance=rm=.05:bm=-.03"   # Setup 8, the creek
COOL = "colorbalance=rm=-.05:gm=.01:bm=.05:rs=-.02:bs=.03,eq=saturation=0.92"                  # W1 leans purple-brown
WARM = "selectivecolor=greens=0 .25 .1 .1:yellows=0 .08 -.05 .06,colorbalance=rm=.03:bm=-.03:rh=.03:bh=-.03,eq=saturation=0.9"                  # late gold, less green
HANDS = "selectivecolor=reds=0 .06 .10 .28:yellows=0 .04 .08 .22,eq=gamma=0.94,colorbalance=rm=.02:bm=-.03"
QUARREL = "curves=all='0/0 0.5/0.45 1/0.95',hue=s=0.78,colorbalance=rm=-.06:gm=.005:bm=.05:rs=-.02:bs=.03"      # Rakib to match Fahim
DUSK = "curves=all='0/0 0.5/0.38 1/0.82',colorbalance=rh=.04:bs=.05:bm=.04"                    # Udoy looks up, at dusk
SLIDE = "curves=all='0/0 0.5/0.43 1/0.88',colorbalance=rm=-.03:bm=.04"                         # U1 darker and bluer
RIM = "curves=all='0/0 0.6/0.57 1/0.9'"                                                        # B0's sky down to B2's
PINK = "eq=saturation=0.82,colorbalance=rm=-.02:gm=.01:rh=.02:bs=.02"                                     # Udoy at sunset
TAN = "colorbalance=rs=.04:rm=.06:gm=-.02:bm=-.04:rh=.04:gh=-.01:bh=-.04,eq=gamma=0.9:saturation=0.92"                   # S4's stone to match RD2
SUNSET = "eq=saturation=0.7,colorbalance=bm=.04:bh=.05"                                        # G3's sky towards G2

WALLS = {  # the canyon walls only; skin is untouched (colour tables keyed on hue, in luts/)
    'E0_the_way_down': 'lut3d=file=@wall_wide.cube:interp=tetrahedral',
    'E1_spectacles': 'lut3d=file=@wall_sun.cube:interp=tetrahedral',
    'E2_you_left_apurbo': "curves=all='0/0 0.5/0.45 1/0.95',hue=s=0.78,colorbalance=rm=-.06:gm=.005:bm=.05:rs=-.02:bs=.03,lut3d=file=@wall_rakib.cube:interp=tetrahedral",
    'E3_left_him_alive': 'lut3d=file=@wall_sun.cube:interp=tetrahedral',
    'E4_you_left_him': "curves=all='0/0 0.5/0.45 1/0.95',hue=s=0.78,colorbalance=rm=-.06:gm=.005:bm=.05:rs=-.02:bs=.03,lut3d=file=@wall_rakib.cube:interp=tetrahedral",
    'E3b_fahim_takes_it': 'lut3d=file=@wall_sun.cube:interp=tetrahedral',
    'E5_udoy_looks': 'lut3d=file=@wall_sun.cube:interp=tetrahedral',
    'F3_thats_family': 'lut3d=file=@wall_dusk.cube:interp=tetrahedral',
}
LUTS = str(Path(__file__).resolve().parent / "luts").replace(" ", "\\ ") + "/"

# options: subs, flip, zoom + anchor, box (crop x:y:w:h), grade, crush, memory
#   dis: dissolve into the next shot (frames; inside the in/out points)   fin / fout: fade from / to black (frames)
#   lead / trail: the sound starts before / runs on after the picture (seconds)   aud: (source, in) for the sound
SHOTS = [
    # Recap: four images as one memory
    ("recap_poster", "POSTER", 8.2, 10.2, {"memory": True, "dis": 8}),
    ("recap_lasso", EP1 + "D2_t2", 14.5, 16.6, {"memory": True, "dis": 8, "level": -6}),
    ("recap_rim", "R1", 0.3, 2.3, {"memory": True, "dis": 8}),
    ("recap_sleeve", EP1 + "F", 11.6, 14.4, {"vo": ("mizan", 0.35), "memory": True, "fout": 8, "trail": 0.4}),
    ("GAP", "black", 0, 1.0, {}),
    # A: cold open, Rakib and Toofan
    ("A1_rim_whistle", "P2", 0.2, 4.7, {"fin": 10, "lead": 0.6}),
    ("A2_hoof", "RA", 3.4, 6.7, {"subs": [(1.1, 3.1, "Easy, Toofan. Easy.")]}),
    ("A3_gur", "RA", 6.8, 11.62, {"subs": [(2.35, 3.55, "Eat your gur."), (3.75, 4.75, "The brothers are coming today.")]}),
    ("A3b_toofan_ears", "I", 12.0, 13.9, {"lead": 0.4}),
    ("A4_dust", "RA", 11.95, 16.0, {"dis": 14}),  # his line "...So's everybody else." is at 14.2-15.35: never cut before it
    # B: back to the present
    ("B_gallop_in", "S", 0.05, 3.55, {}),
    ("B_rakib_name", "1C", 22.1, 23.9, {}),                    # Fahim hears the whistle: "Rakib." (first time we hear the name)
    ("B0_wrong_way", "R1", 6.8, 9.35, {"grade": RIM}),
    ("B1_says_who", "S", 3.7, 7.0, {}),
    ("B2_thirty_riders", "R2", 4.1, 7.35, {"trail": 0.7}),  # "And a white horse." over Fahim
    ("B3_fahim_looks_back", "S8", 0.05, 3.3, {"grade": SHADE}),
    # C
    ("C1_posse_pours_in", "W1", 1.5, 5.6, {"grade": COOL}),
    ("C1b_white_horse", "Y", 4.95, 7.35, {"trail": 0.5}),
    ("C2_ride", "S8", 5.2, 7.65, {"grade": SHADE}),
    ("C3_gallop_out", "Y", 0.1, 3.85, {"trail": 0.4}),  # the old C take was a different-looking canyon
    # D: the boulder
    ("D1_run_to_boulder", "RD1", 0.5, 5.5, {}),
    ("D1x_udoy_looks_back", "S", 8.6, 11.1, {}),
    ("D1y_posse_hooves", "Y", 22.0, 23.6, {"trail": 0.4}),
    ("D1_come_on", "RD1", 7.7, 10.4, {}),
    ("D1_crack", "I", 4.9, 6.7, {"lead": 0.3}),
    ("D1x_fahim_drives", "Y", 12.4, 14.3, {}),
    ("D1_riders_below", "Y", 18.2, 20.6, {}),
    ("D2_bismillah", "RD2", 0.0, 3.2, {"subs": [(0.5, 1.75, "In God's name!")]}),
    ("S4_boulder_falls", "S", 13.42, 15.2, {"grade": TAN}),
    ("S5_wall_falls", "S", 15.7, 20.7, {"trail": 0.8}),       # the wall falls first...
    ("U1_udoy_escapes", "U1", 1.2, 4.1, {"grade": SLIDE}),    # ...then Udoy outruns the dust
    ("I3_hooves_skid", "I", 8.4, 10.4, {}),
    ("S6_posse_reins_in", "S", 20.9, 24.4, {}),
    ("S7_brothers_look_back", "S", 25.9, 29.6, {}),
    ("D2_thank_me", "RD2", 9.8, 14.95, {}),
    # E: the creek
    ("E0_the_way_down", "E0", 0.1, 8.04, {"lead": 0.5}),      # opens on the two of them waiting below
    ("E1_spectacles", "E", 0.0, 3.85, {}),
    ("E2_you_left_apurbo", "RC", 0.2, 2.6, {"grade": QUARREL, "trail": 1.1}),  # "Twelve years." over Fahim
    ("E3_left_him_alive", "E", 10.5, 13.2, {}),
    ("E4_you_left_him", "RC", 4.6, 7.7, {"grade": QUARREL}),
    ("E3b_fahim_takes_it", "E", 9.25, 10.95, {}),
    ("E5_udoy_looks", "E", 16.8, 19.8, {"dis": 14}),
    ("E6_horses_drink", "S8", 8.3, 11.4, {"zoom": 1.4, "anchor": "l", "grade": WARM, "lead": 0.5}),
    ("E4b_fahim_alone", "S8", 12.2, 15.8, {"zoom": 1.5, "anchor": "tl", "grade": WARM}),
    ("E7_sugar_shared", "S8", 21.1, 24.6, {"grade": HANDS, "dis": 8}),  # the gur is in Udoy's hand before it dissolves
    # F: dusk
    ("F0_ride_on", "T", 0.6, 4.6, {}),
    ("F0b_rakib_rides", "T", 4.8, 8.0, {}),
    ("F1_udoy_looks_up", "F", 0.0, 3.7, {"grade": DUSK}),
    ("F2_far_rim", "W2", 1.0, 5.5, {"aud": ("F", 5.0), "zoom": 1.15}),
    ("F3_thats_family", "RC", 8.1, 12.7, {}),
    # G: the valley
    ("G0a_spurs", "X", 23.2, 24.4, {"lead": 0.5}),
    ("G0_the_mouth", "T", 9.2, 12.7, {}),
    ("G0_into_sun", "T", 12.9, 16.6, {"dis": 12}),
    ("G1_valley", "T", 17.2, 20.9, {}),                       # the old G take had hats on all three
    ("G1a_dust_settles", "T", 22.9, 24.5, {"dis": 10}),        # the last hooves stop: they have pulled up
    ("G1b_udoy_sees", "S3", 28.35, 29.9, {"grade": PINK}),
    ("G2_white_horse", "G", 5.0, 9.5, {}),
    ("G3_letter", "Gremake", 10.3, 16.2, {"crush": True, "box": "1130:636:680:40", "grade": SUNSET}),  # closer: it reads as a letter, no text
    ("G4_ammar_chithi", "S3", 25.8, 29.2, {"subs": [(0.9, 2.2, "Amma's letter.")], "grade": PINK}),
    ("BLACK1", "black", 0, 1.2, {}),
    ("END", "card", 0, 8.0, {}),
    ("BLACK2", "black", 0, 1.0, {}),
    ("H_stinger", "H", 0.0, 8.0, {"box": "1536:864:0:0", "aud": ("F", 0.0), "fin": 12, "fout": 24, "lead": 0.5, "trail": 1.2}),
    ("BLACK3", "black", 0, 1.5, {}),
]

if not os.environ.get("RIDE_NEW_CLIPS"):   # every shot as the creator approved it (V11); only the ending breathes
    SHOTS = [("A1_rim_whistle", "RA", 0.0, 2.85, {"fin": 10, "lead": 0.6}) if s[0] == "A1_rim_whistle" else s for s in SHOTS if s[0] != "B_rakib_name"]
    WALLS = {}

for _s in SHOTS:
    if _s[0] in WALLS:
        _s[4]["grade"] = WALLS[_s[0]].replace("@", LUTS)


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-1500:]}")


def frames(shot):
    return round((shot[3] - shot[2]) * FPS)


def src_path(a, name):
    return (a.ep1 / f"{name[4:]}.mp4") if name.startswith(EP1) else (a.ep2 / f"{name}.mp4")


def notch(name):
    return "".join(f"equalizer=f={f}:t=q:w=8:g=-24," for f in HUM.get(name, []))


def render(a, tmp, i, shot, out):
    name, src, t0, t1, o = shot
    nf = frames(shot)
    d = nf / FPS  # whole frames only, or sound and picture drift apart over the episode
    if src == "black":
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-t", d, "-i", f"color=black:s={W}x{H}:r={FPS}",
             "-f", "lavfi", "-t", d, "-i", "anullsrc=r=48000:cl=stereo", "-vf", "format=yuv420p",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", os.environ.get("SEG_CRF", "15"), "-c:a", "pcm_s16le", "-shortest", out])
        return
    if src == "card":
        png = tmp / f"{name}.png"
        centre_card(png, [("RIDE NOW", font("Rye-Regular.ttf", 190), 200)])
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", FPS, "-t", d, "-i", png,
             "-f", "lavfi", "-t", d, "-i", "anullsrc=r=48000:cl=stereo",
             "-vf", f"fade=t=in:d=1.0,fade=t=out:st={d - 1.4}:d=1.4,format=yuv420p",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", os.environ.get("SEG_CRF", "15"), "-c:a", "pcm_s16le", "-shortest", out])
        return
    vf = [f"scale={W}:{H}"]
    if o.get("crop"):
        vf.append(f"crop={int(W / 1.5)}:{int(H / 1.5)}:0:{int(H * 0.2)},scale={W}:{H}")
    if o.get("memory"):  # the recap looks like a memory: faded, warm, grainy, vignetted
        vf.append("eq=saturation=0.3:contrast=1.06:brightness=-0.02,"
                  "colorchannelmixer=.9:.1:0:0:.05:.85:.05:0:0:.1:.75:0,vignette=PI/4.5,noise=alls=9:allf=t")
    if o.get("crush"):
        vf.append("curves=all='0/0 0.3/0.12 0.6/0.5 1/1'")
    if o.get("box"):
        vf.append(f"scale={W}:{H},crop={o['box']},scale={W}:{H}:flags=lanczos")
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
    if o.get("fin"):
        vf.append(f"fade=t=in:s=0:n={o['fin']}")
    if o.get("fout"):
        vf.append(f"fade=t=out:s={nf - o['fout']}:n={o['fout']}")
    vf.append(f"fps={FPS},format=yuv420p")
    asrc, ain = o.get("aud", (src, t0))  # the shot's own sound; the real mix is ep02_sound.py
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", t0, "-t", d + 0.2, "-i", src_path(a, src),
           "-ss", ain, "-t", d + 0.2, "-i", src_path(a, asrc)]
    fc = f"[0:v]{','.join(vf)}[v0];"
    last = "v0"
    for k, (s, e, text) in enumerate(o.get("subs", []), 1):
        png = tmp / f"{name}_{k}.png"
        sub_png(text, png)
        cmd += ["-loop", "1", "-framerate", FPS, "-t", d + 0.2, "-i", png]
        fc += (f"[{k + 1}:v]format=rgba,fade=t=in:st={s}:d=0.12:alpha=1,fade=t=out:st={e - 0.12}:d=0.12:alpha=1[s{k}];"
               f"[{last}][s{k}]overlay=0:0:enable='between(t,{s},{e})'[v{k}];")
        last = f"v{k}"
    aname = asrc[4:] if asrc.startswith(EP1) else asrc
    fc += (f"[1:a]{notch(aname)}aresample=48000,aformat=channel_layouts=stereo,"
           f"apad,atrim=end_sample={nf * 2000},afade=t=in:d=0.04,afade=t=out:st={d - 0.04}:d=0.04[a]")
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
    cmd += ["-filter_complex", fc, "-map", f"[{last}]", "-map", "[a]", "-frames:v", nf,
            "-c:v", "libx264", "-preset", "veryfast", "-crf", os.environ.get("SEG_CRF", "16"), "-c:a", "pcm_s16le", out]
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
    t, cut, groups = 0.0, [], [[]]
    for i, (shot, f) in enumerate(zip(SHOTS, files)):
        out = a.out / "shots" / f"{i:02d}_{shot[0]}.mov"
        if not out.exists():
            os.link(f, out)
        o, nf = shot[4], frames(shot)
        cut.append({"i": i, "name": shot[0], "src": shot[1], "in": shot[2], "out": shot[3], "start": round(t / FPS, 4),
                    "end": round((t + nf) / FPS, 4), **{k: v for k, v in o.items() if k != "subs"}})
        groups[-1].append((out.resolve(), nf, o.get("dis", 0)))
        if not o.get("dis"):
            groups.append([])
        t += nf - o.get("dis", 0)
        print(f"{i:02d} {shot[0]:22s} {cut[-1]['start']:7.2f}-{cut[-1]['end']:7.2f}")

    def joined(g):  # shots linked by dissolves become one piece
        if len(g) == 1:
            return g[0][0]
        f = (tmp / f"{g[0][0].stem}_dis.mov").resolve()
        cmd = ["ffmpeg", "-y", "-v", "error"]
        fc, last, off = "", "0:v", 0
        for k, (p, nf, dis) in enumerate(g):
            cmd += ["-i", p]
            if k:
                off += g[k - 1][1] - g[k - 1][2]
                fc += f"[{last}][{k}:v]xfade=transition=fade:duration={g[k - 1][2] / FPS}:offset={off / FPS}[x{k}];"
                last = f"x{k}"
        run(cmd + ["-filter_complex", fc.rstrip(";"), "-map", f"[{last}]", "-an", "-r", FPS, "-c:v", "libx264", "-preset",
                   "veryfast", "-crf", os.environ.get("SEG_CRF", "15"), "-pix_fmt", "yuv420p", f])
        return f

    with ThreadPoolExecutor(3) as ex:
        parts = list(ex.map(joined, [g for g in groups if g]))
    (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", tmp / "list.txt", "-map", "0:v",
         "-c:v", "copy", a.out / "EP02_picture.mov"])
    (a.out / "EP02_cut.json").write_text(json.dumps(cut, indent=1))
    print(f"total {t / FPS:.2f} s, {t} frames")


if __name__ == "__main__":
    main()
