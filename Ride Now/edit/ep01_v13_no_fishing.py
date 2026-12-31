#!/usr/bin/env python3
"""Ride Now, Episode 1 v13: v12 without Udoy's fishing (three shots) and without the harmonica cue that was laid under it. Nothing else moves.

    python3 ep01_v13_no_fishing.py V12_MASTER V12_mix.wav V8_fx_stem.wav V8_music_stem.wav HOME_cue.wav WORKDIR OUT.mp4
"""
import os, subprocess, sys
import numpy as np
M, MIX, FXS, MUS, HOME, D, OUT = sys.argv[1:]; os.makedirs(D, exist_ok=True)
SR = 48000; A, B = 1557, 1790; T1, K1, sh = 1485 / 24, 955 / 24, 835 / 24       # v12: first fishing frame, two cups; fish shot; two cups in v8; v12 time minus v8 time after them
run = lambda *c, **k: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *c], check=True, **k)
run("-i", M, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", f"{A},{B}", "-reset_timestamps", "1", "-segment_format_options", "video_track_timescale=24000", f"{D}/p%d.mp4")
open(f"{D}/list.txt", "w").write("file 'p0.mp4'\nfile 'p2.mp4'\n")
for p in ("p0", "p1", "p2"): print(p, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f"{D}/{p}.mp4"], capture_output=True, text=True).stdout.strip())
dec = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
S = lambda t: int(round(t * SR)); G = 10 ** (7.3 / 20)
L, F, U, Q = dec(MIX), dec(FXS) * G, dec(MUS) * G, dec(HOME) * 10 ** (3 / 20)
n = S(.002); Q[:n] *= np.sin(np.linspace(0, np.pi / 2, n))[:, None]
R = L.copy(); p = S(T1 - .15); q = Q[:S(5)]; R[p:p + len(q)] -= q                    # the cue out again, sample for sample
def mix(a, b, w): n = S(w); q = np.sin(np.linspace(0, np.pi / 2, n))[:, None] ** 2; return np.concatenate([a[:-n], a[-n:] * (1 - q) + b[:n] * q, b[n:]])   # the same sound on both sides: straight fade
j = A / 24 - .3; z = K1 - .3                                                       # same moment in the episode and in the stem
U[:S(43.0)] = 0                                                                    # the tail of the letter music already rang out over the sugar
n = min(len(F), len(U)); mid = (F[:n] + U[:n])[S(z) - S(.1):S(45.0)]
y = mix(R[:S(j)], mid, .1); y = mix(y, L[S(44.9 + sh):], .1)
want = len(L) - S((B - A) / 24); print("length off by", len(y) - want, "samples; peak %.3f" % np.abs(y).max()); y = y[:want]
o = S(44.9 + sh); r = y[o - S((B - A) / 24) + S(.2):]; m = min(len(r), len(L) - o - S(.2)); print("after the cut, difference from v12: %.6f" % np.abs(r[:m] - L[o + S(.2):o + S(.2) + m]).max())
w = f"{D}/mix.wav"; run("-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", w, input=np.clip(y, -.9, .9).astype(np.float32).tobytes())
run("-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-video_track_timescale", "24000", "-movflags", "+faststart", OUT)
