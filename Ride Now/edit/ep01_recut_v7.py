#!/usr/bin/env python3
"""Ride Now, Episode 1: the approved picture with the creator's additions (sent as v6), or --locked for the approved picture alone (v5).

    python3 ep01_recut_v7.py --work SCRATCH [--sound-only | --picture-only] [--locked]

"V4" is new23/E1-V4_new_poster.mp4 (the version the creator loved; its shots are never regraded). 1A, 1B, 1C and M12 are the later clips.
Added at the creator's request: the fish, Udoy pouring, "Fahim bhai", "I know. Riders. An hour behind me.", "Leave the pot. Ride now.",
Udoy's laugh, and the camp with the coffee pot before the hand takes the letter.
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 24
RGB, OUT = "format=gbrp10le,", ",scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"  # never eq=saturation/gamma here: it tints green
LIFT = RGB + "curves=master='0/0 .06/.09 .2/.267 .5/.566 .8/.833 1/1'" + OUT
WARM = RGB + "curves=master='0/0 .06/.082 .2/.265 .5/.575 .8/.84 1/1',colorbalance=rm=.035:bm=-.03:rh=.01:bh=-.015" + OUT  # Fahim in 1B, towards V4's sun
SEG = [  # name, source, in, out, look, mirrored
    ("open", "V4", 0, 36.792), ("fish", "1A", 4.5, 7.5, LIFT), ("pour", "1A", 8.458, 12.125, LIFT), ("scatter", "1A", 12.875, 14.5, LIFT),
    ("rider", "V4", 36.792, 41.667), ("fahim_bhai", "1A", 17.917, 20.167, LIFT), ("looks_up", "V4", 43.083, 45.375), ("camp", "V4", 45.375, 67.167),
    ("riders", "1B", 8.708, 13.042, WARM), ("turn", "V4", 70.583, 71.667), ("ridge", "V4", 71.667, 85.917), ("stone", "V4", 85.917, 88.292),
    ("leave_the_pot", "1B", 26.292, 28.958, WARM, True), ("chase", "V4", 88.75, 138.417), ("i_said_ride", "V4", 138.417, 141.417),
    ("laugh", "1C", 13.875, 17.0, "LAUGH"), ("look_up", "1C", 17.25, 19.875, "LAUGH"), ("rim", "V4", 144.167, 156.208), ("pot", "POT", 0, 3.5, "POT"), ("ending", "END", 0, 431 / 24)]
LOCKED = [("camp", "V4", 0, 156.208), ("ending", "END", 0, 431 / 24)]
SUB = {"fahim_bhai": (1.30, 2.95, "Brother Fahim."), "looks_up": (-.95, .70, "Brother Fahim.")}   # one subtitle across the cut
f = lambda t: round(t * FPS)


def layout(SEG):
    t, out = 0, {}
    for n, s, a, b, *_ in SEG:
        out[n] = {"src": s, "in": f(a) / FPS, "nf": f(b) - f(a), "at": t / FPS, "end": (t + f(b) - f(a)) / FPS}
        t += f(b) - f(a)
    return out, t


def picture(W, SEG, out):
    src = {"V4": f"{W}/new23/E1-V4_new_poster.mp4", "END": f"{W}/crew5/design/endA.mp4", **{k: f"{W}/new24/{k}.mp4" for k in ("1A", "1B", "1C")}, "POT": f"{W}/new27/M12_pot.mkv"}
    D = f"{W}/new27/seg8"; os.makedirs(D, exist_ok=True)
    subprocess.run([sys.executable, f"{HERE}/luts/mklaugh.py", D], check=True)
    subprocess.run([sys.executable, f"{HERE}/fire_out.py", f"{W}/new24/M12.mp4", "9.25", "84", src["POT"]], check=True)
    blob = lambda x, y, rx, ry: f"color=black:s=1920x1080:r=24,format=gray,geq=lum='255*clip(1.6-1.6*hypot((X-{x})/{rx},(Y-{y})/{ry}),0,1)',trim=end_frame=1,loop=-1:1"

    def one(j):
        i, (n, s, a, b, *o) = j; look, mir = (o + ["null", False][len(o):])[:2]; nf = f(b) - f(a); dst = f"{D}/{i:02d}.mkv"
        if look == "LAUGH": g = f"[0:v]{RGB}lut3d=file={D}/laugh.cube:interp=tetrahedral,curves=master='0/0 .1/.118 .3/.345 .6/.64 1/1'{OUT}"
        elif look == "POT":  # Fahim stamped the fire out: no flame, only smoke; and a little more light on the pot
            g = (f"[0:v]scale=1920:1080:flags=lanczos,unsharp=5:5:.5,format=gbrp,split[x][z];[z]curves=master='0/0 .1/.17 .3/.4 1/1'[z];"
                 f"{blob(325, 580, 170, 160)},format=gbrp[m];[x][z][m]maskedmerge,format=gbrp10le{OUT}")
        else: g = "[0:v]" + ("hflip," if mir else "") + look
        if n in SUB:
            p, q, t = SUB[n]; open(dst + ".txt", "w").write(t)
            al = f"if(lt(t,{p}),0,if(lt(t,{p}+.2),(t-({p}))/.2,if(lt(t,{q}-.2),1,if(lt(t,{q}),({q}-t)/.2,0))))"
            g += f",drawtext=fontfile='{HERE}/fonts/SourceSerif4.ttf':textfile='{dst}.txt':fontsize=54:fontcolor=white:borderw=1:bordercolor=black@.45:shadowx=2:shadowy=2:shadowcolor=black@.6:x=(w-tw)/2:y=952:alpha='{al}'"
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "2", "-ss", f"{max(0, f(a) / FPS - .004):.4f}", "-i", src[s], "-an", "-filter_complex", g + ",setsar=1,format=yuv420p[v]", "-map", "[v]",
               "-frames:v", str(nf), "-r", "24", "-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "10", "-g", "24", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", dst]
        if os.path.exists(dst) and os.path.exists(dst + ".key") and open(dst + ".key").read() == repr(cmd): return
        subprocess.run(cmd, check=True); open(dst + ".key", "w").write(repr(cmd))
    with ThreadPoolExecutor(3) as ex: list(ex.map(one, enumerate(SEG)))
    open(f"{D}/list.txt", "w").write("".join(f"file '{i:02d}.mkv'\n" for i in range(len(SEG))))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-vf", "setpts=N/24/TB", "-fps_mode", "passthrough",  # count frames: joined files leave gaps
                    "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], check=True)


if __name__ == "__main__":
    from ep01_sound_v7 import sound
    W = sys.argv[sys.argv.index("--work") + 1]; locked = "--locked" in sys.argv
    S, nm = (LOCKED, "V2L") if locked else (SEG, "V8")
    L, t = layout(S)
    for n, s in L.items(): print(f"{s['at']:7.2f}-{s['end']:7.2f} {n}")
    if "--picture-only" not in sys.argv: sound(W, L, t / FPS, nm)
    if "--sound-only" not in sys.argv: picture(W, S, f"{W}/new27/{nm}_picture.mkv")
