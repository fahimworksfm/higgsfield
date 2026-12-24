#!/usr/bin/env python3
"""The locked trailer for phones (9:16, 1080x1920): same shots, same frames, same sound, every shot framed by hand.
python3 trailer_vertical.py --work SCRATCH   reads SCRATCH/trailer/plan_LOCKED_v2.json, writes SCRATCH/vert/picture.mkv
X: where the middle of the tall window sits (0 left, 1 right); two values = the window glides from one to the other.
FIT: (left, right) part of the frame that must stay whole; the rest of the tall frame is filled from the shot itself."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

X = {1: .46, 2: .415, 3: (.68, .84), 4: .37, 5: .56, 6: .59, 7: .54, 9: (.46, .64), 10: .36, 11: .36, 12: .40, 13: (.42, .52), 14: (.48, .72), 15: (.42, .50),
     16: (.38, .48), 17: (.30, .33), 18: .42, 19: .605, 20: .53, 21: .53, 22: (.24, .46), 23: (.71, .67), 24: (.52, .61), 25: .56, 26: .44, 27: .71, 28: .29, 29: .44,
     30: (.35, .64), 31: .68, 32: .42, 33: .57, 34: .42, 35: (.29, .33), 36: (.595, .47), 37: .27, 38: (.47, .62), 39: .38, 40: .43, 41: .69, 42: .5, 43: .53, 44: (.74, .70),
     45: .68, 46: .40, 47: .48, 48: (.29, .36), 49: (.78, .83), 50: .45, 51: .52, 52: .40, 53: (.42, .39), 54: .61, 55: (.59, .56), 56: .43, 57: .645, 61: (.42, .46)}
FIT = {8: (.255, .755, "blur"), 58: (.27, .73, "mirror"), 60: (.18, .82, "black")}


def build(W, only=None):
    p = json.load(open(f"{W}/trailer/plan_LOCKED_v2.json")); D = f"{W}/vert/seg"; os.makedirs(D, exist_ok=True)

    def one(j):
        i, s = j; n = s["frames"]; o = f"{D}/{i:02d}.mkv"; pre = []   # the punch (23) is cropped in the wide trailer; here the full frame is used, both men stay in
        if s.get("hflip"): pre.append("hflip")
        fade = [f"fade=t=in:s=0:n={s['fade_in']}"] if s.get("fade_in") else []
        if s.get("fade_out"): fade.append(f"fade=t=out:s={n - s['fade_out']}:n={s['fade_out']}")
        if not s.get("src"): g = "null"
        elif i in FIT:
            a, b, how = FIT[i]; h = round(1080 / ((b - a) * 16 / 9) / 2) * 2; t = (1920 - h) // 2; w = f"crop=iw*{b - a}:ih:iw*{a}:0"
            base = ",".join(pre + ["fps=24"])
            if how == "mirror": g = f"{base},{w},scale=1080:{h}:flags=lanczos,format=yuv444p,pad=1080:1920:0:{t},fillborders=0:0:{t}:{1920 - h - t}:mirror"
            elif how == "black": g = f"{base},{w},scale=1080:{h}:flags=lanczos,pad=1080:1920:0:{t}"
            else: g = (f"{base},split[u][v];[v]crop=iw*.24:ih*.76:0:ih*.12,scale=1080:1920,gblur=sigma=14,curves=master='0/0 1/.7'[v];[u]{w},scale=1080:{h}:flags=lanczos,format=yuva444p,"
                       f"geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*min(1,min(Y,H-1-Y)/70)'[u];[v][u]overlay=0:{t}")
        else:
            c = X[i]; c0, c1 = c if isinstance(c, tuple) else (c, c); q = f"min(1,n/{max(1, n - 1)})"
            c = f"({c0}+({c1 - c0:.4f})*{q}*{q}*(3-2*{q}))".replace(",", "\\,")
            g = ",".join(pre + ["fps=24", "scale=3414:1920:flags=lanczos", f"crop=1080:1920:'max(0\\,min(iw-1080\\,iw*{c}-540))':0", "unsharp=5:5:.35:5:5:0"])
        vf = ",".join([g, *fade, "setsar=1", "format=yuv420p"])
        inp = ["-ss", str(s["in"]), "-i", s["src"]] if s.get("src") else ["-f", "lavfi", "-i", "color=black:s=1080x1920:r=24"]
        cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "2", *inp, "-an", "-filter_complex", f"[0:v]{vf}[o]", "-map", "[o]", "-frames:v", str(n), "-c:v", "libx264", "-threads", "2",
               "-preset", "veryfast", "-crf", "9", "-g", "24", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", o]
        if os.path.exists(o + ".key") and open(o + ".key").read() == repr(cmd): return
        subprocess.run(cmd, check=True); open(o + ".key", "w").write(repr(cmd))
    with ThreadPoolExecutor(3) as ex: list(ex.map(one, enumerate(p["shots"])))
    open(f"{D}/list.txt", "w").write("".join(f"file '{i:02d}.mkv'\n" for i in range(len(p["shots"]))))


def join(D, out, crf):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-vf", "setpts=N/24/TB", "-fps_mode", "passthrough", "-c:v", "libx264", "-preset", "medium",
                    "-crf", str(crf), "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], check=True)


if __name__ == "__main__":
    W = sys.argv[sys.argv.index("--work") + 1]; build(W)
    if "--segments-only" not in sys.argv: join(f"{W}/vert/seg", f"{W}/vert/picture.mkv", 14)
