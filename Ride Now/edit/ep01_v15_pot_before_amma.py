#!/usr/bin/env python3
"""Ride Now, Episode 1 v15: v13 + Udoy fills the tea pot downstream of Niloy's feet, just before the first cup is poured and "Amma" is written (Fahim's order), and the sip between the horse and the calm fish.

    python3 ep01_v15_pot_before_amma.py V13_MASTER V13_mix.wav V8_fx_stem.wav V8_music_stem.wav SOURCE_2c5939c1.mp4 WORKDIR OUT.mp4
"""
import os, subprocess, sys
import numpy as np
M, MIX, FXS, MUS, SRC, D, OUT = sys.argv[1:]; os.makedirs(D, exist_ok=True)
SR = 48000; P = 767; K0, C, K1 = 1386, 1485, 1557; DIP, SIP = (532, 617), (624, 703)       # v13: key frame, the cut to the fish, key frame; the clip: the pot, the sip
nd, ns = DIP[1] - DIP[0], SIP[1] - SIP[0]; N = nd + ns
run = lambda *c, **k: subprocess.run(["ffmpeg", "-v", "error", "-y", *c], check=True, **k)
T = "setpts=N/24/TB,setsar=1"; O = "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"; s = f"{K0/24 - .015:.4f}"
ENC = ["-r", "24", "-c:v", "libx264", "-preset", "fast", "-crf", "10", "-level", "4.0", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "24000"]
run("-i", SRC, "-an", "-vf", f"trim=start_frame={DIP[0]}:end_frame={DIP[1]},{T},format=gbrp10le,curves=master='0/0 .06/.07 .5/.51 .85/.83 1/.97',eq=saturation=.92,{O}", *ENC, f"{D}/pot.mp4")
g = (f"[0:v]trim=start_frame=0:end_frame={K1-K0},{T},format=yuv420p,split[a0][c0];[a0]trim=start_frame=0:end_frame={C-K0},{T}[a];[c0]trim=start_frame={C-K0}:end_frame={K1-K0},{T}[c];"
     f"[1:v]trim=start_frame={SIP[0]}:end_frame={SIP[1]},{T},format=gbrp10le,curves=master='0/0 .06/.08 .2/.255 .5/.56 .8/.82 1/1',{O}[d];[a][d][c]concat=n=3:v=1,settb=1/24000,setsar=1[v]")
run("-ss", s, "-i", M, "-i", SRC, "-filter_complex", g, "-map", "[v]", *ENC, f"{D}/mid.mp4")
run("-i", M, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", f"{P},{K0},{K1}", "-reset_timestamps", "1", "-segment_format_options", "video_track_timescale=24000", f"{D}/p%d.mp4")
open(f"{D}/list.txt", "w").write("file 'p0.mp4'\nfile 'pot.mp4'\nfile 'p1.mp4'\nfile 'mid.mp4'\nfile 'p3.mp4'\n")
for p in ("p0", "pot", "p1", "mid", "p3"): print(p, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_data_hash", "md5", "-show_entries", "stream=extradata_hash,nb_read_packets", "-of", "csv=p=0", f"{D}/{p}.mp4"], capture_output=True, text=True).stdout.strip())
dec = lambda p, *a: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, *a, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
S = lambda t: int(round(t * SR)); amp = lambda d: 10 ** (d / 20)
def fade(x, i, o):
    x = x.copy()
    if i: x[:S(i)] *= np.sin(np.linspace(0, np.pi / 2, S(i)))[:, None]
    if o: x[-S(o):] *= np.cos(np.linspace(0, np.pi / 2, S(o)))[:, None]
    return x
knee = lambda w, a, b: np.where(np.abs(w) > a, np.sign(w) * (a + b * np.tanh((np.abs(w) - a) / b)), w)
L, F, U, X = dec(MIX), dec(FXS) * amp(7.3), dec(MUS) * amp(7.3), dec(SRC, "-af", "highpass=f=70"); e = .16; t0 = C / 24; d1, d2 = nd / 24, ns / 24; off = t0 - 883 / 24       # episode time minus stem time at the fish
bed = np.concatenate([F[S(81.1):S(84.45)], F[S(81.1):S(84.45)][::-1], F[S(81.1):S(84.45)]])
y = np.zeros((len(L) + S(N / 24), 2))
def put(x, at): p = S(at); y[p:p + len(x)] += x
tp = P / 24; b = 4.0                                 # the first cup; episode time minus stem time there
put(fade(L[:S(tp - .5)], 0, .1), 0)                                                # v13; then its two stems, so the picture can open between them
put(fade(F[S(tp - .6 - b):S(tp + e - b)], .1, 2 * e), tp - .6)
put(fade(U[S(tp - .6 - b):S(35.6 - b)], .1, .4), tp - .6)                          # the harmonica's last note rings out over the river
put(fade(bed[:S(d1 + 2 * e)] * amp(1), 2 * e, 2 * e), tp - e)
put(fade(knee(X[S(DIP[0] / 24 + .02):S(DIP[1] / 24 + .1)] * amp(7), .4, .2), .04, .16), tp + .02)
put(fade(F[S(tp - e - b):S(35.7 - b)], 2 * e, .1), tp + d1 - e)
put(fade(L[S(35.6):S(t0 + e)], .1, 2 * e), 35.6 + d1)                               # his letter's music comes in where it always did
q = t0 + d1
put(fade(bed[S(2):S(2 + d2 + 2 * e)] * amp(-3), 2 * e, 2 * e), q - e)
put(fade(knee(X[S(SIP[0] / 24 - .06):S(SIP[1] / 24 + .1)] * amp(13), .3, .15), .1, .2), q - .06)
u = q + d2; put(fade(F[S(t0 - off - e):S(t0 - off + .6)], 2 * e, .1), u - e); put(fade(L[S(t0 + .5):], .1, 0), u + .5)
print("pot %.2f, first cup %.2f, sip %.2f, fish %.2f; peak %.3f" % (tp, tp + d1, q, u, np.abs(y).max()))
print("dB each half second from 29:", [int(round(20 * np.log10(np.sqrt((y[S(29 + k / 2):S(29.5 + k / 2)] ** 2).mean())))) for k in range(28)])
w = f"{D}/mix.wav"; run("-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", w, input=np.clip(y, -.9, .9).astype(np.float32).tobytes())
run("-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-video_track_timescale", "24000", "-movflags", "+faststart", OUT)
