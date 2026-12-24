#!/usr/bin/env python3
"""Ride Now, Episode 1 V7 (sent as v5): the approved V4 picture again, with four short new inserts, crew grades and a real ending.

    python3 ep01_recut_v7.py --work SCRATCH [--sound-only]

"V4" is new23/E1-V4_new_poster.mp4 (the version the creator loved). Grades: ep01_v7_grades.json, by V4 time. Out in V7: the home river,
new camp talk, riderless horse, canyon light and all of 1C. Rakib's name is first said in Episode 2.
"""
import json, os, subprocess
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 24
RGB, OUT = "format=gbrp10le,", ",scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"  # never eq=saturation/gamma here: it tints green
LIFT = RGB + "curves=master='0/0 .06/.09 .2/.267 .5/.566 .8/.833 1/1'" + OUT
PUSH = "scale=3840:2160:flags=lanczos,zoompan=z='1+0.14*on/69':x='(iw-iw/zoom)*0.30':y='(ih-ih/zoom)*0.42':d=1:s=1920x1080:fps=24"
SEG = [  # name, source, in, out
    ("open", "V4", 0, 36.792), ("trout", "1A", 4.60, 6.20), ("rider", "V4", 36.792, 40.00), ("trout_gone", "1A", 12.92, 14.42),
    ("fahim_bhai", "1A", 17.50, 20.17), ("camp", "V4", 45.375, 88.75), ("chase", "V4", 90.458, 126.45), ("pebbles", "V4", 131.20, 132.80),
    ("creek_rim", "V4", 133.458, 155.50), ("black", None, 0, 0.75), ("ending", "END", 0, 431 / 24)]  # titles/ep01_titles.py endA: hand, coat, slow fade, a breath of black, RIDE NOW
LOCKED = [("camp", "V4", 0, 156.208), ("ending", "END", 0, 431 / 24)]  # the default: every shot as the creator approved it; new sound and ending only
MIRROR = (103.083, 111.792)   # the brothers gallop right all the way through
SUB = {"fahim_bhai": (1.75, 2.62, "Brother Fahim.")}
f = lambda t: round(t * FPS)


def layout(SEG=SEG):
    t, out = 0, {}
    for n, s, a, b in SEG:
        out[n] = {"src": s, "in": f(a) / FPS, "nf": f(b) - f(a), "at": t / FPS, "end": (t + f(b) - f(a)) / FPS}
        t += f(b) - f(a)
    return out, t


def pieces():
    """The segments, cut again wherever a grade or the mirror begins or ends."""
    G = json.load(open(f"{HERE}/ep01_v7_grades.json"))["grades"]
    for n, s, a, b in SEG:
        marks = {f(a), f(b)}
        if s == "V4":
            marks |= {f(x) for g in G for x in (g["in"], g["out"]) if f(a) < f(x) < f(b)} | {f(x) for x in MIRROR if f(a) < f(x) < f(b)}
        m = sorted(marks)
        for i, (p, q) in enumerate(zip(m, m[1:])):
            vf = []
            if s == "V4":
                if f(MIRROR[0]) <= p < f(MIRROR[1]): vf.append("hflip")
                g = next((g for g in G if f(g["in"]) <= p < f(g["out"])), None)
                if g and g["name"] == "rim_silhouette": vf.append(PUSH)
                if g: vf.append(g["vf"])
            elif s == "1A": vf.append(LIFT)
            yield f"{n}_{i:02d}", n, s, p, q - p, ",".join(vf) or "null"


def picture(W):
    src = {"V4": f"{W}/new23/E1-V4_new_poster.mp4", "1A": f"{W}/new24/1A.mp4", "END": f"{W}/crew5/design/endA.mp4"}
    D = f"{W}/new27/seg"; os.makedirs(D, exist_ok=True)
    font = f"{HERE}/fonts/SourceSerif4.ttf"
    P = list(pieces())

    def one(x):
        name, seg, s, p, nf, vf = x
        o = f"{D}/{name}.mkv"
        if seg in SUB:
            a, b, t = SUB[seg]; open(o + ".txt", "w").write(t)
            al = f"if(lt(t,{a}),0,if(lt(t,{a}+.2),(t-{a})/.2,if(lt(t,{b}-.2),1,if(lt(t,{b}),({b}-t)/.2,0))))"
            vf += f",drawtext=fontfile='{font}':textfile='{o}.txt':fontsize=54:fontcolor=white:borderw=1:bordercolor=black@.45:shadowx=2:shadowy=2:shadowcolor=black@.6:x=(w-tw)/2:y=952:alpha='{al}'"
        inp = ["-ss", f"{max(0, p / FPS - .004):.4f}", "-i", src[s]] if s else ["-f", "lavfi", "-i", "color=black:s=1920x1080:r=24"]
        key = repr((inp, vf, nf))
        if os.path.exists(o) and os.path.exists(o + ".key") and open(o + ".key").read() == key: return
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "2", *inp, "-an", "-vf", f"{vf},setsar=1,format=yuv420p", "-frames:v", str(nf), "-r", "24",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "10", "-g", "24", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", o], check=True)
        open(o + ".key", "w").write(key)
    with ThreadPoolExecutor(3) as ex: list(ex.map(one, P))
    open(f"{D}/list.txt", "w").write("".join(f"file '{x[0]}.mkv'\n" for x in P))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-c", "copy", f"{W}/new27/V7_picture.mkv"], check=True)


if __name__ == "__main__":
    import sys
    from ep01_sound_v7 import sound
    W = sys.argv[sys.argv.index("--work") + 1]
    locked = "--new-clips" not in sys.argv
    L, t = layout(LOCKED if locked else SEG)
    for n, s in L.items(): print(f"{s['at']:7.2f}-{s['end']:7.2f} {n}")
    if "--picture-only" not in sys.argv: sound(W, L, t / FPS, "V2L" if locked else "V7")
    if "--sound-only" not in sys.argv and not locked: picture(W)  # locked: V4's file up to frame 3749, then endA
