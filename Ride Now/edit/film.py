#!/usr/bin/env python3
"""Ride Now, the one-movie rough cut: finished Episodes 1-3 joined without cards and recaps, then chapters 4-10 from cut lists.

    python3 film.py WORK picture | sound A|B|C | join | final FRAME     (FRAME: where part 2 starts)
WORK holds src/<id8>.mp4, edl_A|B|C.json (chapter editors), music_*.json; clips, recordings and renders are not in the repo.
"""
import json, os, subprocess, sys, hashlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import cinematic as C
from ep02_sound import SR, S, amp, db, dec, put, ramp, bed_loop

HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.abspath(sys.argv[1]); P = os.path.dirname(W) + "/"
FIN = P + "final/RideNow_S1E"
# The episodes: file, from, to. Out: the title cards, the recap, the second "wrong way, bhai", the empty creek, the scouts after the card.
EPS = [(FIN + "1_1080p_v7_MASTER.mp4", 0, 139.5), (FIN + "1_1080p_v7_MASTER.mp4", 142.9167, 144.5), (FIN + "1_1080p_v7_MASTER.mp4", 145.7083, 157.5833),
       (FIN + "1_1080p_v7_MASTER.mp4", 171.4583, 184.0), (FIN + "2_1080p_v15_MASTER.mp4", 8.875, 181.0833), (FIN + "3_1080p_v2.mp4", 0, 217.625)]
BED = {"4": "b_camp", "5": "b_rimwind", "6": "b_camp", "7": "b_rimwind", "8": "b_dust", "9": "b_prairie", "10": "b_prairie"}
CUE = {  # feel: cues, used in turn; (file, cue in, dB)
    "quiet": [("new_score/m_quiet_t1", 0, -6), ("score2/o1_camp", 0, -7), ("new_score/m_quiet_t2", 0, -6)],
    "tense": [("score2/o4_mission", 0, -6), ("new_score/n_rim_t1", 0, -6), ("new_score/m_far_t1", 0, -6), ("new_score/n_sting_t1", 0, -6)],
    "chase": [("new_score/p_chase_t1", 0, -2), ("score2/o7_stampede", 11, -2), ("new_score/n_chase_t1", 4, -2), ("new_score/n_race_t1", 0, -3)],
    "fight": [("new_score/p_fight_t1", 0, -3), ("new_score/m_strain_t2", 0, -3), ("score2/o5a_ridge", 24, -3)],
    "grief": [("score2/o5b_brother", 0, -5), ("new_score/m_recap_t1", 0, -6), ("new_score/m_far_t2", 0, -6)],
    "home": [("new_score/m_valley_t1", 0, -5), ("score2/s1_dawn", 0, -5), ("new_score/m_valley_t2", 0, -5)],
    "mizan": [("score2/o3_mizan", 0, -5), ("score2/o3_mizan", 30, -5)],
    "ridge": [("score2/o5a_ridge", 0, -5), ("new_score/n_build_t1", 0, -5)],
    "end": [("new_score/m_valley_t2", 0, -3), ("score2/o8_end", 0, -4)]}
f24 = lambda t: int(round(t * 24))


def edl(k):
    out = json.load(open(f"{W}/edl_{k}.json"))
    for i, s in enumerate(out):
        s["part"], s["i"] = k, i; s["n"] = f24(s["black"]) if "black" in s else max(1, f24((s["out"] - s["in"]) / s.get("speed", 1)))
    return out


def run(a): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *a], check=True)


X264 = ["-c:v", "libx264", "-threads", "2", "-preset", "veryfast", "-crf", os.environ.get("CRF", "15"), "-g", "24", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
MUSE = "hue=s=0.78,colorbalance=rs=0.02:bs=0.02:rh=0.05:bh=-0.04,curves=all='0/0.02 0.25/0.23 0.5/0.48 0.8/0.77 1/0.95',gblur=sigma=0.7,noise=alls=5:allf=t"


def picture():
    os.makedirs(f"{W}/seg", exist_ok=True); jobs = []
    for f, a, b in EPS:
        n = f24(b) - f24(a); jobs.append((["-ss", f"{max(0, f24(a) / 24 - .01):.4f}", "-i", f], "fps=24,setsar=1", n))
    for s in edl("A") + edl("B") + edl("C"):
        if "black" in s: jobs.append((["-f", "lavfi", "-i", "color=black:s=1920x1080:r=24"], "setsar=1", s["n"])); continue
        vf = [s["crop"]] if s.get("crop") else []
        if s.get("hflip"): vf.append("hflip")
        if s.get("speed", 1) != 1: vf.append(f"setpts=PTS/{s['speed']}")
        vf += ["scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos", "crop=1920:1080", "fps=24", "setsar=1"]
        if s.get("muse") and s["clip"] != "a5b6d1ad": vf.append(MUSE)
        if s.get("grade"): vf.append(s["grade"])
        if s.get("fin"): vf.append(f"fade=t=in:s=0:n={s['fin']}")
        if s.get("fout"): vf.append(f"fade=t=out:s={s['n'] - s['fout']}:n={s['fout']}")
        for j, u in enumerate(s.get("sub") or []):
            v = s.get("speed", 1); a, b = max(0, (u["at"] - s["in"]) / v), min(s["n"] / 24, (u["to"] - s["in"]) / v); t = f"{W}/seg/{s['part']}{s['i']}_{j}.txt"; open(t, "w").write(u["text"])
            al = f"if(lt(t,{a:.3f}),0,if(lt(t,{a + .12:.3f}),(t-{a:.3f})/.12,if(lt(t,{b - .12:.3f}),1,if(lt(t,{b:.3f}),({b:.3f}-t)/.12,0))))"
            vf.append(f"drawtext=fontfile='{HERE}/fonts/SourceSerif4.ttf':textfile='{t}':fontsize=54:fontcolor=white:borderw=1:bordercolor=black@.45:shadowx=2:shadowy=2:shadowcolor=black@.6:x=(w-tw)/2:y=952:alpha='{al}'")
        jobs.append((["-ss", str(s["in"]), "-i", f"{W}/src/{s['clip']}.mp4"], ",".join(vf), s["n"]))
    jobs.append((["-ss", "11.45", "-i", P + "crew5/design/endA.mp4"], "scale=1920:1080,fps=24,setsar=1,fade=t=out:s=130:n=12", 144))

    def one(j):
        i, vf, n = j; subs = "".join(open(x.split("'")[0]).read() for x in vf.split("textfile='")[1:]); o = f"{W}/seg/{hashlib.md5(json.dumps([i, vf, n, subs]).encode()).hexdigest()[:16]}.mkv"
        if not os.path.exists(o):
            run([*i, "-an", "-vf", vf, "-frames:v", str(n), *X264, o + ".tmp.mkv"]); os.rename(o + ".tmp.mkv", o)
        return o
    with ThreadPoolExecutor(3) as ex: files = list(ex.map(one, jobs))
    bad = []
    for o, j in zip(files, jobs):
        k = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", o], capture_output=True, text=True).stdout.strip().strip(",") or 0)
        if k != j[2]: bad.append((j[0], j[2], k))
    print("segments", len(files), "frames", sum(j[2] for j in jobs), "WRONG LENGTH" if bad else "lengths ok", bad)
    open(f"{W}/list.txt", "w").write("".join(f"file '{o}'\n" for o in files))


def voices(i, x):
    """Udoy's and Mizan's own (cloned) voices in place of the clip's: the words' own air is lifted out and the scene's quiet air laid in."""
    todo = [(w, l) for w in ("Udoy", "Mizan") if os.path.exists(f"{W}/vc/{w}.json") for l in json.load(open(f"{W}/vc/{w}.json")) if l["clip"] == i]
    if not todo: return x
    x = x.copy(); y0 = x.copy(); busy = np.zeros(len(x) // 4800 + 1, bool); lv = np.array([db(y0[z:z + 4800]) for z in range(0, len(x), 4800)])
    for k in "ABC":
        for s in edl(k):
            if s.get("clip") == i:
                for l in s.get("lines") or []: busy[max(0, int(l["at"] * 10 - 2)):int(l["to"] * 10 + 3)] = True
    for w, l in todo:
        p, q = S(l["at"] - .10), S(l["to"] + .16); best = None
        for z in range(2, len(lv) - 9):
            if busy[z:z + 8].any(): continue
            c = lv[z:z + 8].mean() + 1.5 * lv[z:z + 8].std() + .5 * abs(z / 10 - l["at"])
            if best is None or c < best[0]: best = (c, z)
        n = S(.06); z = best[1]; b = bed_loop(y0[z * 4800:(z + 8) * 4800], q - p)
        b[:n] = b[:n] * ramp(n) + x[p:p + n] * ramp(n, False); b[-n:] = b[-n:] * ramp(n, False) + x[q - n:q] * ramp(n); x[p:q] = b
        v = dec(f"{W}/vc/{w}_1.mp3", "-ss", f"{l['src'] + .18 - .10:.3f}", "-t", f"{l['to'] - l['at'] + .26:.3f}", af="highpass=f=85,equalizer=f=280:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=1.5,lowpass=f=12000")
        loud = lambda u: np.percentile([db(u[j:j + 2400]) for j in range(0, max(1, len(u) - 2400), 1200)], 70)
        v *= amp(loud(y0[S(l["at"]):S(l["to"])]) - loud(v)); m = S(.03); v[:m] *= ramp(m); v[-m:] *= ramp(m, False); x[p:p + len(v)] += v
        print(f"  voice {w} {i} {l['at']:.2f} {l['text']}  air {z / 10:.1f} at {lv[z:z + 8].mean():.0f} dB")
    return x


def sound(k):
    L = edl(k); at = 0; T = []; cache = {}; n = S(sum(s["n"] for s in L) / 24); y = np.zeros((n, 2), np.float32); speech = []

    def clip(i):
        if i not in cache:
            if len(cache) > 12: cache.pop(next(iter(cache)))
            cache[i] = voices(i, dec(f"{W}/src/{i}.mp4"))
        return cache[i]
    for q, s in enumerate(L):
        s["t"] = at / 24; at += s["n"]; T.append(s)
        if "black" in s or s.get("mute"): continue
        i, a0 = s["aud"] if s.get("aud") else (s["clip"], s["in"]); d = s["n"] / 24; v = s.get("speed", 1)
        hard = lambda z: z is None or "black" in z
        pre = 0 if hard(L[q - 1] if q else None) else min(.10, a0); post = .45 if hard(L[q + 1] if q + 1 < len(L) else None) else .10
        x = clip(i)[S(a0 - pre):S(a0 + d * v + post)].copy()
        if v != 1: x = dec(f"{W}/src/{i}.mp4", "-ss", f"{max(0, a0 - pre):.3f}", "-t", f"{d * v + post:.3f}", af=f"atempo={v}")
        g = np.zeros(len(x)); quiet = np.percentile([db(x[z:z + 4800]) for z in range(0, max(1, len(x) - 4800), 4800)] or [-60], 80)
        g[:] = np.clip(-27 - quiet, -8, 5) + s.get("gain", 0)                        # places sit at one level, loud action keeps some of its size
        if quiet > -24: g[:] = np.clip(-22 - quiet, -8, 0) + s.get("gain", 0)
        for l in (s.get("lines") or []) if not s.get("aud") else []:
            a, b = (l["at"] - a0) / v + pre, (l["to"] - a0) / v + pre; u = x[S(max(0, a)):S(b)]
            if len(u) < 4800: continue
            lev = np.percentile([db(u[z:z + 2400]) for z in range(0, len(u) - 2400, 1200)], 70); g[max(0, S(a - .08)):S(b + .12)] = np.clip(-19.5 - lev, -9, 10)
            speech.append((s["t"] + a - pre, s["t"] + b - pre))
        r = S(.08); g = np.convolve(np.pad(g, r, "edge"), np.ones(2 * r + 1) / (2 * r + 1), "valid")[:len(x)]; x *= amp(g)[:, None].astype(np.float32)
        fi, fo = S(max(2 * pre, .012)), S(max(.02, .2 if post == .10 else .4)); x[:fi] *= ramp(fi); x[-fo:] *= ramp(fo, False)
        p = S(s["t"] - pre); x = x[:n - p]; y[p:p + len(x)] += x
        if s.get("whistle") is not None:
            w = dec(P + "final/RideNow_Rakib_whistle_SEASON.wav"); w *= amp(-9 - 20 * np.log10(np.abs(w).max() + 1e-9)); p = S(s["t"] + (s["whistle"] - s["in"]) / v); w = w[:max(0, n - p)]; y[p:p + len(w)] += w
    speech.sort(); json.dump(speech, open(f"{W}/speech_{k}.json", "w")); keep = C.protect(n, speech)
    from ep03 import tame                                                       # shouted peaks of a line held down, or the whole film comes out too quiet
    y = tame(C.calm(C.weight(C.deharsh(tame(y, speech, -9.5), keep), keep), keep, -9.0), speech, -9.0); under = np.zeros_like(y)
    ch = {}
    for s in T: ch.setdefault(str(s["ch"]), [s["t"], 0]); ch[str(s["ch"])][1] = s["t"] + s["n"] / 24
    for c, (a, b) in ch.items():
        x = C.treat_bed(dec(P + f"new_beds/{BED[c]}.mp3")[S(.5):-S(.5)], far=-12); x = bed_loop(x, min(n, S(b)) - S(a)) * amp(-37 - C.lufs(x)); m = S(1.0); x[:m] *= ramp(m); x[-m:] *= ramp(m, False); under[S(a):S(a) + len(x)] += x
    mus = np.zeros_like(y); turn = {}; by = {s.get("name"): s for s in T}
    for e in json.load(open(f"{W}/music_{k}.json")):
        if e["feel"] in ("none", None): continue
        if e.get("from") not in by or e["to"] not in by: print("music: no such shot", e); continue
        a = by[e["from"]]["t"] + e.get("offset", 0); b = by[e["to"]]["t"] + by[e["to"]]["n"] / 24
        while b - a > 4:                                                         # a long scene gets one cue, then air: never a loop under a whole scene
            z = turn.get(e["feel"], (hash(k) % 1)); f, c0, g = CUE[e["feel"]][z % len(CUE[e["feel"]])]; turn[e["feel"]] = z + 1
            raw = dec(P + f + ".mp3"); x = raw[S(c0):S(c0) + S(b - a)].copy(); r = np.array([db(raw[i:i + 4800]) for i in range(0, len(raw) - 4800, 4800)]); x *= amp(-20 - np.percentile(r, 80) + g)
            u, w = S(.05 if e["feel"] in ("chase", "fight") else 1.5), S(min(3, len(x) / SR / 3)); x[:u] *= ramp(u); x[-w:] *= ramp(w, False); p = S(a); x = x[:n - p]; mus[p:p + len(x)] += x
            print(f"  {k} {e['feel']:6} {a:6.1f}-{a + len(x) / SR:6.1f} {f}"); a += len(x) / SR + (1.0 if e["feel"] in ("chase", "fight") else 60)
    mus = C.make_room(C.eq(mus, [(20, -12), (40, 0), (1500, 0), (2500, -2), (5000, -4), (20000, -7)]), y, speech, want=11, most=12, ease=.7)
    under = C.make_room(under, y, speech)
    o, rep = C.final_bus(y + under + mus, -16.4, -1.5, 8.0); put(f"{W}/part_{k}.wav", o); print(k, "seconds", n / SR, rep)


def join():
    parts = []
    for f, a, b in EPS: parts.append(dec(f)[S(f24(a) / 24):S(f24(b) / 24)])
    parts += [dec(f"{W}/part_{k}.wav") for k in "ABC"]
    m = dec(P + "new_score/m_end_t1.mp3"); e = np.zeros((S(6), 2), np.float32); m = m[:S(5.6)] * amp(-20 - C.lufs(m)); m[-S(1.6):] *= ramp(S(1.6), False); e[S(.1):S(.1) + len(m)] += m[:len(e) - S(.1)]; parts.append(e)
    n = S(.03)
    for i, x in enumerate(parts):
        k = S(.25) if i in (4, 5, 6) else n; x[:k] *= ramp(k); x[-k:] *= ramp(k, False)
    put(f"{W}/film.wav", np.concatenate(parts)); print("sound", sum(map(len, parts)) / SR)


def final():
    """Two 1080p parts and one small whole. Frames are counted, not timed: joined segments drift 3 s over the film otherwise."""
    F = int(sys.argv[3]); a = [*X264, "-threads", "4", "-preset", "medium", "-crf", "18", "-r", "24", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "256k"]; cap = lambda k: ["-maxrate", f"{k}k", "-bufsize", f"{2 * k}k"]
    run(["-f", "concat", "-safe", "0", "-i", f"{W}/list.txt", "-i", f"{W}/film.wav", "-filter_complex",
         f"[0:v]setpts=N/(24*TB),split=3[a][b][c];[a]trim=end_frame={F}[p];[b]trim=start_frame={F},setpts=PTS-STARTPTS[q];[c]scale=1280:720:flags=lanczos[w];[1:a]asplit=3[x][y][z];[x]atrim=end={F / 24}[m];[y]atrim=start={F / 24},asetpts=PTS-STARTPTS[n]",
         "-map", "[p]", "-map", "[m]", *a, *cap(3500), f"{W}/p1.mp4", "-map", "[q]", "-map", "[n]", *a, *cap(3500), f"{W}/p2.mp4", "-map", "[w]", "-map", "[z]", *a, *cap(1900), f"{W}/whole.mp4"])


if __name__ == "__main__":
    {"picture": picture, "sound": lambda: sound(sys.argv[3]), "join": join, "final": final}[sys.argv[2]]()
