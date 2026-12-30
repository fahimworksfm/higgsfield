#!/usr/bin/env python3
"""Ride Now, Episode 1: put the "twelve years" close-up into the locked v7 (1:24.5), every other frame copied untouched.

    python3 ep01_v7_twelve_years_closeup.py MASTER.mp4 LOCKED_sound.wav V8_fx_stem.wav CLIP.mp4 WORKDIR OUT.mp4
"""
import os, subprocess, sys
import numpy as np
M, SND, FXS, CLIP, D, OUT = sys.argv[1:]
HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000; A, B, NF = 2027, 2127, 211      # frames cut from v7; frames of the clip at 24 fps
run = lambda *c, **k: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *c], check=True, **k)
os.makedirs(D, exist_ok=True)
# --- picture. The clip is 24 fps film in a 30 fps file: every fifth frame is a repeat, drop it.
g = ("select='not(eq(mod(n,5),3))',setpts=N/24/TB,format=gbrp10le,"
     "curves=master='0/0 .06/.075 .2/.235 .5/.54 .8/.815 1/1',colorbalance=rm=.012:bm=-.012,"
     "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p")
for i, (p, q, t) in enumerate([(.42, 2.35, "Twelve years, brother."), (3.15, 5.0, "Twelve years nobody came.")]):
    open(f"{D}/s{i}.txt", "w").write(t)
    al = f"if(lt(t,{p}),0,if(lt(t,{p}+.2),(t-{p})/.2,if(lt(t,{q}-.2),1,if(lt(t,{q}),({q}-t)/.2,0))))"
    g += (f",drawtext=fontfile='{HERE}/fonts/SourceSerif4.ttf':textfile='{D}/s{i}.txt':fontsize=54:fontcolor=white:borderw=3:bordercolor=black@.6:"
          f"shadowx=2:shadowy=2:shadowcolor=black@.75:x=(w-tw)/2:y=952:alpha='{al}'")
run("-i", CLIP, "-an", "-vf", g + ",setsar=1", "-frames:v", str(NF), "-r", "24", "-c:v", "libx264", "-preset", "fast", "-crf", "10", "-pix_fmt", "yuv420p", "-level", "4.0",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "24000", f"{D}/new.mp4")
run("-i", M, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", f"{A},{B}", "-reset_timestamps", "1", "-segment_format_options", "video_track_timescale=24000", f"{D}/p%d.mp4")
hsh = lambda p: subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_data_hash", "md5", "-show_entries", "stream=extradata_hash,nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip()
for p in ("p0", "new", "p2"): print(p, hsh(f"{D}/{p}.mp4"))
open(f"{D}/list.txt", "w").write("".join(f"file '{p}.mp4'\n" for p in ("p0", "new", "p2")))
# --- sound: v7's locked mix outside the shot, v7's own valley air under it, his voice from the clip
dec = lambda p, *a: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, *a, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
L, F, V = dec(SND), dec(FXS), dec(CLIP, "-af", "highpass=f=80"); S = lambda t: int(round(t * SR)); amp = lambda d: 10 ** (d / 20)
F = F * amp(7.3)                                  # the stem at the level it has in the locked mix
def lvl(v): d = np.array([20 * np.log10(np.sqrt((v[i:i + 2400] ** 2).mean()) + 1e-9) for i in range(0, len(v) - 2400, 2400)]); return float(np.median(d[d > d.max() - 12]))
xf = S(.45); r = np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
bed = F[S(81.1):S(84.45)].copy()
for a, b, rev in [(93.0, 95.0, 0), (81.1, 84.45, 1), (88.75, 90.6, 0), (93.0, 95.0, 1), (81.3, 84.4, 0)]:
    p = F[S(a):S(b)][::-1 if rev else 1].copy(); p *= amp(np.clip(lvl(bed) - lvl(p), -3, 3)); bed[-xf:] = bed[-xf:] * r[::-1] + p[:xf] * r; bed = np.concatenate([bed, p[xf:]])
ta, tb, n = A / 24, B / 24, NF / 24; e = S(.2)
bed = bed[:S(n) + 2 * e]; assert len(bed) == S(n) + 2 * e
head, tail = L[:S(ta)].copy(), L[S(tb):].copy(); mid = bed[e:-e].copy()
q = np.sin(np.linspace(0, np.pi / 2, e))[:, None]
head[-e:] = head[-e:] * q[::-1] + bed[:e] * q                       # the air changes just before the picture does
pre = L[S(tb) - e:S(tb)]; mid[-e:] = mid[-e:] * q[::-1] + pre * q    # and is v7's own again as the next shot arrives
v = np.zeros((S(n), 2)); ref = lvl(L[S(84.7):S(88.0)])
for a, b in [(.38, 1.62), (3.12, 4.62)]:
    p = V[S(a):S(b)].copy(); p[:S(.06)] *= np.linspace(0, 1, S(.06))[:, None]; p[-S(.15):] *= np.linspace(1, 0, S(.15))[:, None]; v[S(a):S(a) + len(p)] += p
gain = ref - .5 - lvl(V[S(.45):S(4.4)]); v *= amp(gain); pk = np.abs(v).max(); print(f"voice gain {gain:+.1f} dB, peak {pk:.2f}; old line {ref:.1f}")
mid += np.tanh(v / .84) * .84 if pk > .8 else v
y = np.concatenate([head, mid, tail]); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", f"{D}/mix.wav"], input=y.astype(np.float32).tobytes(), check=True)
run("-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-i", f"{D}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-video_track_timescale", "24000", "-movflags", "+faststart", OUT)
