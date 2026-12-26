#!/usr/bin/env python3
"""Ride Now, Season 1, the fresh edit: one episode from one cut list and one cue sheet.

    python3 season.py WORK NN picture | sound | final | draft | time
WORK holds src/<id8>.mp4 and edl/epNN.json (clips, recordings and renders are never in the repo). Times in the cut list are seconds in the clip.

epNN.json  {"title": "...", "bed": "b_camp", "shots": [...], "music": [...], "fx": [...]}
shot   clip,in,out,name; optional speed, crop ("w:h:x:y"), hflip, grade (ffmpeg), fin/fout (frames from/to black), xf (frames of dissolve from the shot before),
       gain (dB), mute, aud [clip, in] (other sound), lead / tail (s: its sound starts before / runs on after its picture), bed,
       lines [{at,to,who,text}], sub [{at,to,text}], over [{clip,in,out,at,db}] (at: s from the shot's start), title {at,dur,style}
       or {"black": s} or {"card": "end"}
music  {file, cue_in, from, offset, to, end_offset, db, fin, fout, duck}   from/to: shot names; end = end of "to" + end_offset
fx     {file, in, dur, shot, offset, db, fin, fout}
"""
import json, os, subprocess, sys, hashlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import cinematic as C
from ep02_sound import SR, S, amp, db, dec, put, ramp, bed_loop
from ep03 import tame

HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.abspath(sys.argv[1]); P = os.path.dirname(W) + "/"; NN = sys.argv[2].zfill(2)
END = 5.5; f24 = lambda t: int(round(t * 24)); D = f"{W}/work/{NN}"
X264 = ["-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", "14", "-g", "24", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
IVORY = (240, 230, 208)


def run(a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *map(str, a)], check=True)


def load():
    e = json.load(open(f"{W}/edl/ep{NN}.json")); at = 0
    for i, s in enumerate(e["shots"]):
        s["i"] = i; s.setdefault("name", f"s{i}")
        s["n"] = f24(s["black"]) if "black" in s else f24(s.get("dur", END)) if "card" in s else max(1, f24((s["out"] - s["in"]) / s.get("speed", 1)))
        s["t"] = at / 24; at += s["n"]
    e["n"] = at; return e


def title_png(text, no, style):
    """RIDE NOW small and wide, a hairline, the episode's name in a quiet old book face."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    o = f"{D}/title_{hashlib.md5((text + str(no) + style + '5').encode()).hexdigest()[:8]}.png"
    if os.path.exists(o): return o
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def row(t, font, size, track, y, x=None):
        f = ImageFont.truetype(f"{HERE}/fonts/{font}", size); w = sum(d.textlength(c, f) + track for c in t) - track; x = (1920 - w) / 2 if x is None else x
        for c in t: d.text((x, y), c, font=f, fill=IVORY + (255,), anchor="ls"); x += d.textlength(c, f) + track
        return w
    if text.lower() == "ride now":                                               # episode 1 carries the show's name: said once, large
        row("RIDE NOW", "Rye-Regular.ttf", 112, 16, 420, 985 - (sum(d.textlength(c, ImageFont.truetype(f"{HERE}/fonts/Rye-Regular.ttf", 112)) + 16 for c in "RIDE NOW") - 16) / 2); d.line([(925, 464), (1045, 464)], fill=IVORY + (190,), width=2); style = None
    left = 150 if style == "left" else None; y = {None: 0, "center": 560, "low": 860, "left": 850}[style]
    if style: row("RIDE NOW", "Rye-Regular.ttf", 34, 13, y - 126, left); w = row(text, "PlayfairDisplay.ttf", 104, 3, y, left)
    a = left if left is not None else 960 - 60
    if style: d.line([(a, y - 104), (a + 120, y - 104)], fill=IVORY + (170,), width=2)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, int(v * 1.1)))); sh.alpha_composite(im); sh.save(o); return o


def look(s):
    vf = ["crop=" + s["crop"].replace("crop=", "")] if s.get("crop") else []
    if s.get("hflip"): vf.append("hflip")
    if s.get("speed", 1) != 1: vf.append(f"setpts=PTS/{s['speed']}")
    vf += ["scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos", "crop=1920:1080", "fps=24", "setsar=1"]
    if s.get("grade"): vf.append(s["grade"])
    return ",".join(vf + ["format=yuv420p"])


def segment(e, s):
    n = s["n"]; os.makedirs(D, exist_ok=True); os.makedirs(f"{W}/seg", exist_ok=True); inp = []; g = []
    if "black" in s: inp = ["-f", "lavfi", "-i", "color=black:s=1920x1080:r=24"]; g.append("[0:v]setsar=1,format=yuv420p[a]")
    elif "card" in s: inp = ["-ss", "11.45", "-i", P + "crew5/design/endA.mp4"]; g.append(f"[0:v]scale=1920:1080,fps=24,setsar=1,fade=t=out:s={n - 12}:n=12,format=yuv420p[a]")
    else: inp = ["-ss", f"{s['in']:.4f}", "-i", f"{W}/src/{s['clip']}.mp4"]; g.append(f"[0:v]{look(s)}[a]")
    v = "a"; k = 1; prev = e["shots"][s["i"] - 1] if s["i"] else None
    if s.get("xf") and prev and "clip" in prev:
        m = s["xf"]; o = max(0, f24(prev["out"]) / 24 - .005); d = m / 24 * prev.get("speed", 1) + .2
        try: cuts = [c for c in json.load(open(f"{W}/info/{prev['clip']}.json"))["cuts"] if c > prev["in"] + .1 and c < o + d]
        except (OSError, KeyError): cuts = []
        if cuts: o = min(o, cuts[0] - .09); d = cuts[0] - .045 - o          # never dissolve out of the source's next shot: its last frame is held instead
        inp += ["-ss", f"{o:.4f}", "-t", f"{d:.3f}", "-i", f"{W}/src/{prev['clip']}.mp4"]
        g.append(f"[1:v]{look(prev)},setpts=PTS-STARTPTS,tpad=stop=-1:stop_mode=clone[o];[a][o]blend=all_expr='A*min((N+1)/{m + 1},1)+B*(1-min((N+1)/{m + 1},1))':shortest=1,format=yuv420p[b]"); v = "b"; k = 2
    f = []
    if s.get("fin"): f.append(f"fade=t=in:s=0:n={s['fin']}")
    if s.get("fout"): f.append(f"fade=t=out:s={n - s['fout']}:n={s['fout']}")
    texts = ""
    for j, u in enumerate(s.get("sub") or []):
        q = s.get("speed", 1); a, b = max(0, (u["at"] - s["in"]) / q), min(n / 24, (u["to"] - s["in"]) / q); t = f"{D}/{s['i']}_{j}_{hashlib.md5(u['text'].encode()).hexdigest()[:6]}.txt"; open(t, "w").write(u["text"]); texts += u["text"]
        al = f"if(lt(t,{a:.3f}),0,if(lt(t,{a + .12:.3f}),(t-{a:.3f})/.12,if(lt(t,{b - .12:.3f}),1,if(lt(t,{b:.3f}),({b:.3f}-t)/.12,0))))"
        f.append(f"drawtext=fontfile='{HERE}/fonts/SourceSerif4.ttf':textfile='{t}':fontsize=54:fontcolor=white:borderw=1:bordercolor=black@.45:shadowx=2:shadowy=2:shadowcolor=black@.6:x=(w-tw)/2:y=952:alpha='{al}'")
    if s.get("title"):
        z = s["title"]; png = title_png(z.get("text", e["title"]), NN, z.get("style", "center")); a, d = z.get("at", .3), z.get("dur", 3.2)
        inp += ["-loop", "1", "-r", "24", "-t", f"{n / 24 + 1:.2f}", "-i", png]
        g.append(f"[{k}:v]format=rgba,fade=t=in:st={a}:d={z.get('fin', .7)}:alpha=1,fade=t=out:st={a + d - .7:.3f}:d=0.7:alpha=1[t];[{v}][t]overlay=0:0:format=auto,format=yuv420p[c]"); v = "c"
    g.append(f"[{v}]{','.join(f) or 'null'}[z]"); g = ";".join(g)
    o = f"{W}/seg/{hashlib.md5(json.dumps([[str(x) for x in inp], g, n, texts]).encode()).hexdigest()[:16]}.mkv"
    if not os.path.exists(o):
        tmp = f"{o}.{os.getpid()}.mkv"; run([*inp, "-an", "-filter_complex", g, "-map", "[z]", "-frames:v", n, *X264, tmp]); os.rename(tmp, o)
    k = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", o], capture_output=True, text=True).stdout.strip().strip(",") or 0)
    if k != n: print("WRONG LENGTH", s["name"], n, k); os.remove(o)
    return o


def picture():
    e = load(); os.makedirs(D, exist_ok=True)
    with ThreadPoolExecutor(int(os.environ.get("JOBS", 3))) as ex: files = list(ex.map(lambda s: segment(e, s), e["shots"]))
    open(f"{D}/list.txt", "w").write("".join(f"file '{o}'\n" for o in files)); print(NN, "shots", len(files), "seconds", e["n"] / 24)


def audio_file(f):
    for p in (f, P + f, P + f + ".mp3", P + f + ".wav", f"{W}/{f}", f"{W}/{f}.wav", f"{W}/{f}.mp3"):
        if os.path.isfile(p): return p
    raise SystemExit("no such sound: " + f)


def sound():
    e = load(); L = e["shots"]; n = S(e["n"] / 24); y = np.zeros((n, 2), np.float32); speech = []; cache = {}; by = {s["name"]: s for s in L}
    hard = lambda z: z is None or "clip" not in z

    def add(to, x, t):
        p = S(t)
        if p < 0: x, p = x[-p:], 0
        x = x[:max(0, n - p)]; to[p:p + len(x)] += x

    def clip(i):
        if i not in cache:
            if len(cache) > 10: cache.pop(next(iter(cache)))
            cache[i] = dec(f"{W}/src/{i}.mp4")
        return cache[i]
    for q, s in enumerate(L):
        for o in s.get("over") or []:
            x = clip(o["clip"])[S(o["in"]):S(o["out"])].copy(); m = min(S(o.get("fade", .06)), len(x) // 2); x[:m] *= ramp(m); x[-m:] *= ramp(m, False)
            if o.get("line"):
                lev = np.percentile([db(x[z:z + 2400]) for z in range(0, max(1, len(x) - 2400), 1200)], 70); x *= amp(np.clip(-19.5 - lev, -9, 10)); speech.append((s["t"] + o["at"], s["t"] + o["at"] + len(x) / SR))
            add(y, x * amp(o.get("db", 0)), s["t"] + o["at"])
        if "clip" not in s or s.get("mute"): continue
        i, a0 = s["aud"] if s.get("aud") else (s["clip"], s["in"]); d = s["n"] / 24; v = s.get("speed", 1)
        pre = min(s.get("lead", 0 if hard(L[q - 1] if q else None) else .10), a0); post = s.get("tail", .45 if hard(L[q + 1] if q + 1 < len(L) else None) else .10)
        x = clip(i)[S(a0 - pre):S(a0 + (d + post) * v)].copy() if v == 1 else dec(f"{W}/src/{i}.mp4", "-ss", f"{max(0, a0 - pre):.3f}", "-t", f"{(d + post) * v + pre:.3f}", af=f"atempo={v}")
        quiet = np.percentile([db(x[z:z + 4800]) for z in range(0, max(1, len(x) - 4800), 4800)] or [-60], 80)
        g = np.full(len(x), (np.clip(-22 - quiet, -8, 0) if quiet > -24 else np.clip(-27 - quiet, -8, 5)) + s.get("gain", 0), float)
        for l in (s.get("lines") or []) if not s.get("aud") else []:
            a, b = (l["at"] - a0) / v + pre, (l["to"] - a0) / v + pre; u = x[S(max(0, a)):S(b)]
            if len(u) < 4800: continue
            lev = np.percentile([db(u[z:z + 2400]) for z in range(0, len(u) - 2400, 1200)], 70); g[max(0, S(a - .08)):S(b + .12)] = np.clip(-19.5 + l.get("db", 0) - lev, -9, 10)
            speech.append((s["t"] + a - pre, s["t"] + b - pre))
        r = S(.08); g = np.convolve(np.pad(g, r, "edge"), np.ones(2 * r + 1) / (2 * r + 1), "valid")[:len(x)]; x *= amp(g)[:, None].astype(np.float32)
        fi, fo = min(S(max(2 * min(pre, .3), .012)), len(x) // 3), min(S(max(.02, .2 if post <= .10 else min(.6, post))), len(x) // 2)
        if s.get("fin"): fi = min(len(x) // 2, S(s["fin"] / 24))
        if s.get("fout"): fo = min(len(x) // 2, S(s["fout"] / 24 + post))
        x[:fi] *= ramp(fi); x[-fo:] *= ramp(fo, False); add(y, x, s["t"] - pre)
    speech.sort(); speech = [(max(0, a), min(n / SR, b)) for a, b in speech]; json.dump(speech, open(f"{D}/speech.json", "w")); keep = C.protect(n, speech)
    y = tame(C.calm(C.weight(C.deharsh(tame(y, speech, -9.5), keep), keep), keep, -9.0), speech, -9.0); under = np.zeros_like(y); fx = np.zeros_like(y); mus = np.zeros_like(y)
    q = 0                                                                        # one quiet place under each run of shots
    while q < len(L):
        z = q; b = L[q].get("bed", e.get("bed"))
        while z + 1 < len(L) and "clip" in L[z + 1] and "clip" in L[q] and L[z + 1].get("bed", e.get("bed")) == b: z += 1
        if b and "clip" in L[q]:
            t0, t1 = L[q]["t"], L[z]["t"] + L[z]["n"] / 24; x = C.treat_bed(dec(audio_file(f"new_beds/{b}"))[S(.5):-S(.5)], far=-12); x = bed_loop(x, S(t1 - t0)) * amp(-37 - C.lufs(x)); m = min(S(.8), len(x) // 3); x[:m] *= ramp(m); x[-m:] *= ramp(m, False); add(under, x, t0)
        q = z + 1
    for f in e.get("fx") or []:
        x = dec(audio_file(f["file"]))[S(f.get("in", 0)):]; x = x[:S(f["dur"])] if f.get("dur") else x; x = x * amp(-1 - 20 * np.log10(np.abs(x).max() + 1e-9))
        a, b = min(S(f.get("fin", .01)), len(x) // 2), min(S(f.get("fout", .15)), len(x) // 2); x[:a] *= ramp(a); x[-b:] *= ramp(b, False); add(fx, x * amp(f.get("db", -14)), by[f["shot"]]["t"] + f.get("offset", 0))
    for c in e.get("music") or []:
        a = by[c["from"]]["t"] + c.get("offset", 0); b = by[c["to"]]["t"] + (by[c["to"]]["n"] / 24) + c.get("end_offset", 0); raw = dec(audio_file(c["file"])); i = S(c.get("cue_in", 0)); x = raw[i:i + S(b - a)].copy()
        if len(x) < S(b - a) - S(.3): print(f"  note: {c['file']} ends {b - a - len(x) / SR:.1f}s before its end point")
        r = np.array([db(raw[z:z + 4800]) for z in range(0, len(raw) - 4800, 4800)]); x *= amp(-20 - np.percentile(r, 80) + c.get("db", -5)); u, w = min(S(c.get("fin", .05)), len(x) // 2), min(S(c.get("fout", 1.5)), len(x) // 2)
        if u: x[:u] *= ramp(u)
        if w: x[-w:] *= ramp(w, False)
        add(mus, x, a); print(f"  music {a:6.1f}-{a + len(x) / SR:6.1f} {c['file']} from {c.get('cue_in', 0)}")
    put(f"{D}/stem_music.wav", mus); put(f"{D}/stem_clips.wav", y)
    mus = C.make_room(C.eq(mus, [(20, -12), (40, 0), (1500, 0), (2500, -2), (5000, -4), (20000, -7)]), y, speech, want=11, most=12, ease=.7); under = C.make_room(under, y, speech); fx = C.make_room(fx, y, speech, want=8, most=8, ease=.3)
    o, rep = C.final_bus(y + under + mus + fx, e.get("lufs", -16.4), -1.5, 8.0); put(f"{D}/mix.wav", o); print(NN, "seconds", n / SR, rep)


def encode(o, scale, a):
    e = load(); vf = "setpts=N/(24*TB)" + (f",scale={scale}:flags=lanczos" if scale else "")
    run(["-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-i", f"{D}/mix.wav", "-map", "0:v", "-map", "1:a", "-vf", vf, "-r", "24", *X264, *a, "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", o]); print(o, os.path.getsize(o) // 1000000, "MB", e["n"] / 24, "s")


def times():
    for s in load()["shots"]: print(f"{s['t']:7.2f} {s['n'] / 24:5.2f} {s['name']:22} {s.get('clip', '-')} {s.get('in', '')}  {' / '.join(l.get('text', '') for l in s.get('lines') or [])}")


if __name__ == "__main__":
    {"picture": picture, "sound": sound, "time": times, "draft": lambda: encode(f"{W}/draft/ep{NN}.mp4", "960:540", ["-threads", "4", "-crf", "24"]),
     "final": lambda: encode(f"{W}/out/RideNow_S1E{NN}_1080p.mp4", "", ["-threads", "4", "-preset", "medium", "-crf", "17", "-maxrate", "14000k", "-bufsize", "28000k"])}[sys.argv[3]]()
