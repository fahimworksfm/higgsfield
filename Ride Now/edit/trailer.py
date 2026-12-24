#!/usr/bin/env python3
"""Ride Now, film trailer: builds picture and sound from one plan file.   python3 trailer.py --work SCRATCH [--sound-only]
SCRATCH/trailer/plan.json holds shots, lines, sfx, beds, music, silences and the title (clips and recordings are not in the repo)."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import cinematic as C
from ep02_sound import SR, S, amp, bed_loop, db, dec, put, ramp

HERE = os.path.dirname(os.path.abspath(__file__))


def picture(D, p, subs):
    os.makedirs(f"{D}/seg", exist_ok=True); at = 0; jobs = []
    for i, s in enumerate(p["shots"]):
        n = int(s["frames"]); vf = []
        if s.get("crop"): vf.append(s["crop"])
        if s.get("hflip"): vf.append("hflip")
        vf += ["scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos", "crop=1920:1080", "fps=24", "setsar=1"]
        if s.get("grade"): vf.append(s["grade"])
        if s.get("fade_in"): vf.append(f"fade=t=in:s=0:n={s['fade_in']}")
        if s.get("fade_out"): vf.append(f"fade=t=out:s={n - s['fade_out']}:n={s['fade_out']}")
        t0 = at / 24
        for j, (a, b, t) in enumerate(subs):
            a, b = a - t0, b - t0
            if b > 0 and a < n / 24:
                f = f"{D}/seg/{i:02d}_{j}.txt"; open(f, "w").write(t)
                al = f"if(lt(t,{a:.3f}),0,if(lt(t,{a + .15:.3f}),(t-{a:.3f})/.15,if(lt(t,{b - .15:.3f}),1,if(lt(t,{b:.3f}),({b:.3f}-t)/.15,0))))"
                vf.append(f"drawtext=fontfile='{HERE}/fonts/SourceSerif4.ttf':textfile='{f}':fontsize=54:fontcolor=white:borderw=1:bordercolor=black@.45:shadowx=2:shadowy=2:shadowcolor=black@.6:x=(w-tw)/2:y=952:alpha='{al}'")
        jobs.append((i, s, n, ",".join(vf + ["format=yuv420p"]))); at += n

    def one(j):
        i, s, n, vf = j; o = f"{D}/seg/{i:02d}.mkv"
        key = json.dumps([s, n, vf])
        if os.path.exists(o) and os.path.exists(o + ".key") and open(o + ".key").read() == key: return
        inp = ["-ss", str(s["in"]), "-i", s["src"]] if s.get("src") else ["-f", "lavfi", "-i", "color=black:s=1920x1080:r=24"]
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "2", *inp, "-an", "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-threads", "2",
                        "-preset", "veryfast", "-crf", os.environ.get("SEG_CRF", "13"), "-g", "24", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", o], check=True)
        open(o + ".key", "w").write(key)
    with ThreadPoolExecutor(3) as ex: list(ex.map(one, jobs))
    open(f"{D}/seg/list.txt", "w").write("".join(f"file '{i:02d}.mkv'\n" for i in range(len(jobs))))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/seg/list.txt", "-vf", "setpts=N/24/TB", "-fps_mode", "passthrough",   # joined segments leave small gaps that drift out of sync: count frames instead
                    "-c:v", "libx264", "-preset", "fast", "-crf", os.environ.get("OUT_CRF", "15"), "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", f"{D}/picture.mkv"], check=True)


def piece(e, a, b, fi=.03, fo=.06):
    x = dec(e["src"], "-ss", f"{max(0, a - .0):.3f}", "-t", f"{b - a:.3f}")
    x[:S(fi)] *= ramp(S(fi)); x[-S(fo):] *= ramp(S(fo), False); return x


def lvl(x):
    d = np.array([db(x[i:i + 2400]) for i in range(0, len(x) - 2400, 2400)]); return float(np.median(d[d > d.max() - 12]))


def sound(D, p):
    n = S(sum(s["frames"] for s in p["shots"]) / 24)
    z = lambda: np.zeros((n, 2), np.float32); voice, fx, bed, mus, tail = z(), z(), z(), z(), z(); o = p.get("opts", {})   # opts: new settings of trailer v3; without them the locked v2 mix is unchanged

    def lay(t, x, at):
        q = S(at)
        if q < 0: x, q = x[-q:], 0
        x = x[:max(0, n - q)]; t[q:q + len(x)] += x
    lines = []
    for l in p["lines"]:
        a, b = l["in"], l["out"]; pad = l.get("pad", .06)
        x = piece(l, max(0, a - pad), b + pad, .04, .08); x *= amp(l["level"] - lvl(x)); lay(voice, x, l["at"] - min(pad, a)); lines.append((l["at"], l["at"] + b - a))
        if l.get("echo"): lay(voice, C.reverb(np.concatenate([x, np.zeros((S(2.5), 2), np.float32)]), "canyon") * amp(l["echo"]), l["at"] - min(pad, a))
    for e in p["sfx"]:
        x = piece(e, e["in"], e["out"], max(.01, e.get("fade_in") or .01), max(.03, e.get("fade_out") or .03))
        lay(fx, x * amp(e["gain_db"]), e["at"])
    keep = C.protect(n, [(e["at"], e["at"] + e["out"] - e["in"]) for e in p["sfx"] if e.get("keep")])   # the whistle stays as recorded
    fx = C.weight(C.deharsh(fx, keep), keep, 5)
    fx += C.reverb(fx * (1 - keep[:, None]), "valley") * amp(-17) + C.reverb(fx * keep[:, None], "canyon") * amp(-7)
    for e in p["beds"]:
        x = C.treat_bed(dec(e["src"])[S(.5):-S(.5)], far=-12); ln = S(min(e["to"], n / SR)) - S(e["from"])
        x = bed_loop(x, ln) * amp(e["lufs"] - C.lufs(x)); k = S(min(1.2, ln / SR / 3)); x[:k] *= ramp(k); x[-k:] *= ramp(k, False); lay(bed, x, e["from"])
    low = C.air_low(n, "canyon"); bed += low * amp(-44 - db(low))
    for e in p["music"]:
        raw = dec(e["src"]); x = raw[S(e["cue_in"]):S(e["cue_in"] + e["length"])].copy()
        r = np.array([db(raw[i:i + 4800]) for i in range(0, len(raw) - 4800, 4800)]); x *= amp(-20 - np.percentile(r, 80) + e["gain_db"])
        a, b = max(.02, e["fade_in"]), max(.05, e["fade_out"]); x[:S(a)] *= ramp(S(a)); x[-S(b):] *= ramp(S(b), False)
        if e.get("ramp"): x *= amp(np.interp(np.arange(len(x)) / SR, *zip(*e["ramp"])))[:, None].astype(np.float32)   # [[seconds into the cue, dB], ...]
        lay(mus, x, e["at"])
        if e.get("tail"):   # the last second rings on after a hard stop
            y = np.concatenate([x[-S(1.2):], np.zeros((S(2.5), 2), np.float32)]); y[:S(.6)] *= ramp(S(.6)); lay(tail, C.reverb(y, "canyon") * amp(e["tail"]), e["at"] + len(x) / SR - 1.2)
    g = np.ones(n, np.float32)
    for a, b in p["silences"]:
        k = np.interp(np.arange(n) / SR, [a - .08, a, b, b + .05], [1, 0, 0, 1]); g = np.minimum(g, k)
    mus *= g[:, None]
    mus = C.eq(mus, [(20, -12), (40, 0), (1500, 0), (2500, -2), (5000, -4), (20000, -7)])
    mus = C.make_room(mus, voice, lines, want=11, most=o.get("duck", 16), ease=o.get("ease", .4)) + tail
    if "limit" in o: voice = C.limiter(voice, o["limit"], release=.12)[0]; fx = C.limiter(fx, o["limit"], release=.25)[0]
    fb = C.make_room(fx + bed, voice, lines, want=11, most=14, ease=.3)
    out, rep = C.final_bus(voice + fb + mus, o.get("lufs", -14.5), -1.5, o.get("most", 5.0)); print(rep)
    put(f"{D}/mix.wav", out)
    for t, x in (("voice", voice), ("fx", fx), ("bed", bed), ("music", mus)): put(f"{D}/stem_{t}.wav", x)
    json.dump(lines, open(f"{D}/lines.json", "w"))


if __name__ == "__main__":
    D = sys.argv[sys.argv.index("--work") + 1] + "/trailer"; p = json.load(open(f"{D}/plan.json"))
    if "--picture-only" not in sys.argv: sound(D, p)
    if "--sound-only" not in sys.argv: picture(D, p, [(l["at"], l["at"] + l["out"] - l["in"] + .25, l["subtitle"]) for l in p["lines"] if l.get("subtitle")])
