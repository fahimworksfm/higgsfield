#!/usr/bin/env python3
"""Ride Now, Episode 1 v10: v9 + the deer between the fire and Udoy at the water, + Niloy finishing the tea at the empty camp after the floating hat.

    python3 ep01_v10_deer_niloy.py V9_MASTER WORK_V9 V8_fx_stem.wav V8_music_stem.wav DEER.mp4 NILOY.mp4 WORKDIR OUT.mp4   (the real voice on "nineteen": Fahim's pick)
"""
import os, subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
M, W9, FXS, MUS, DEER, NILOY, D, OUT0 = sys.argv[1:]
SR = 48000; A, B = 473, 4047; os.makedirs(D, exist_ok=True)     # v9 key frames: Udoy at the water, Fahim riding on
ND, NN, SK, NS = 96, 77, 8, 36                                          # frames used; the deer starts 8 frames in, Niloy 36 (the pot jumps as he sets it down)
run = lambda *c, **k: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *c], check=True, **k)
def enc(src, out, skip, n, look):                                # 24 fps film in a 30 fps file: every fifth frame is a repeat
    run("-i", src, "-an", "-vf", f"select='not(eq(mod(n,5),1))',setpts=N/24/TB,trim=start_frame={skip}:end_frame={skip+n},setpts=N/24/TB,format=gbrp10le,{look},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1",
        "-r", "24", "-c:v", "libx264", "-preset", "fast", "-crf", "10", "-level", "4.0", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "24000", out)
enc(DEER, f"{D}/deer.mp4", SK, ND, "eq=saturation=.88,curves=master='0/0 .1/.105 .5/.51 1/1'")
enc(NILOY, f"{D}/niloy.mp4", NS, NN, "curves=master='0/0 .06/.075 .2/.235 .5/.53 .8/.81 1/1'")
run("-i", M, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", f"{A},{B}", "-reset_timestamps", "1", "-segment_format_options", "video_track_timescale=24000", f"{D}/p%d.mp4")
L4 = ("p0", "deer", "p1", "niloy", "p2"); open(f"{D}/list.txt", "w").write("".join(f"file '{p}.mp4'\n" for p in L4))
for p in L4: print(p, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_data_hash", "md5", "-show_entries", "stream=extradata_hash,nb_read_packets", "-of", "csv=p=0", f"{D}/{p}.mp4"], capture_output=True, text=True).stdout.strip())
dec = lambda p, *a: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, *a, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
S = lambda t: int(round(t * SR)); amp = lambda d: 10 ** (d / 20)
def fade(x, i, o):
    x = x.copy()
    if i: x[:S(i)] *= np.sin(np.linspace(0, np.pi / 2, S(i)))[:, None]
    if o: x[-S(o):] *= np.cos(np.linspace(0, np.pi / 2, S(o)))[:, None]
    return x
G = amp(7.3); F, U = dec(FXS) * G, dec(MUS) * G; X, Y = dec(DEER, "-af", "highpass=f=70"), dec(NILOY, "-af", "highpass=f=70")
knee = lambda w, a, b: np.where(np.abs(w) > a, np.sign(w) * (a + b * np.tanh((np.abs(w) - a) / b)), w)
ta, tb, da, dn, e, sh = A / 24, B / 24, ND / 24, NN / 24, .16, 739 / 24 + 111 / 24       # sh: v9 time minus stem time, after both v8 and v9 inserts
bed = np.concatenate([F[S(81.1):S(84.45)], F[S(81.1):S(84.45)][::-1]])
def res(L, a, b, o): r = L[S(a):S(b)] - F[S(a - o):S(b - o)] - U[S(a - o):S(b - o)]; return round(20 * np.log10(np.sqrt((r ** 2).mean()) / np.sqrt((L[S(a):S(b)] ** 2).mean())), 1)
for k, out in ((0, OUT0),):
    L = dec(f"{W9}/mix{k}.wav"); y = np.zeros((len(L) + S(da) + S(dn), 2))
    if not k: print("stems against the mix, dB:", res(L, 16.9, 17.2, 0), res(L, 25, 26, 0), res(L, 167.2, 167.6, sh), res(L, 173, 174, sh))
    def put(x, at, i=e, o=e): x = fade(x, i, o); p = S(at); x = x[:len(y) - p]; y[p:p + len(x)] += x
    put(L[:S(17.1)], 0, 0, .1)
    f = fade(F[S(17.0):S(ta + e)], .1, 2 * e); put(f, 17.0, 0, 0)                  # the fire alone; the harmonica now comes in with the deer
    put(U[S(17.0):S(25.1)], 17.0 + da, .1, .1)
    put(bed[:S(da + 2 * e)] * amp(-4), ta - e, 2 * e, 2 * e)
    put(knee(X[S(SK / 24):S(SK / 24 + da + e)] * amp(11), .3, .15), ta, .1, e)
    put(F[S(ta - e):S(25.1)], ta + da - e, 2 * e, .1)
    put(L[S(25.0):S(167.4)], 25.0 + da, .1, .1)
    put(F[S(167.3 - sh):S(tb + e - sh)], 167.3 + da, .1, 2 * e)
    put(U[S(167.3 - sh):S(174.1 - sh)], 167.3 + da, .1, .1)                       # the whistle rings out over the empty camp
    put(bed[:S(dn + 2 * e)] * amp(-1), tb + da - e, 2 * e, 2 * e)
    put(knee(Y[S(NS / 24):S(4.68)] * amp(9), .35, .2), tb + da, .05, .1)
    put(F[S(tb - e - sh):S(174.1 - sh)], tb + da + dn - e, 2 * e, .1)
    put(L[S(174.0):], 174.0 + da + dn, .1, 0)
    a, b = S(167.0 + da), S(175.5 + da + dn); z = y[a:b]; pk = np.abs(z).max(1)     # the stems have no bus limiter: hold them where the locked mix is held
    g = np.minimum(1, .82 / np.maximum(maximum_filter1d(pk, S(.012)), 1e-6)); g = uniform_filter1d(g, S(.006)); y[a:b] = z * g[:, None]
    w = f"{D}/mix{k}.wav"; print("peak %.3f" % np.abs(y).max())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", w], input=np.clip(y, -.9, .9).astype(np.float32).tobytes(), check=True)
    run("-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-video_track_timescale", "24000", "-movflags", "+faststart", out)
