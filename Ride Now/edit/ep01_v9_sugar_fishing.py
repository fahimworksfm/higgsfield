#!/usr/bin/env python3
"""Ride Now, Episode 1 v9: v8 + the sugar account after the letter + the fishing after the calm fish, minus the cup shot at 2:56.

    python3 ep01_v9_sugar_fishing.py V8_MASTER V8_mix.wav V8_fx_stem.wav V8_music_stem.wav HORSE.mp4 FISHING.mp4 HOME_cue.wav CLONE_line WORKDIR OUT_seedance.mp4 OUT_clone.mp4
"""
import os, subprocess, sys
import numpy as np
M, MIX, FXS, MUS, HORSE, FISH, HOME, CLONE, D, OUT0, OUT1 = sys.argv[1:]
SR = 48000; FPS = 24; os.makedirs(D, exist_ok=True)
K0, C1, K1, X0, X1 = 755, 883, 955, 4226, 4310        # v8 frames: letter shot (key), fish shot, two cups (key), cup shot (key), river letter (key)
SG, TW, CU = (8, 86), (92, 421), (427, 526)           # horse clip: laying out the sugar, "nineteen", forgiven
run = lambda *c: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *c], check=True)
nh = sum(b - a for a, b in (SG, TW, CU)); nf = 233
if not os.path.exists(f"{D}/mid.mp4"):
    h = "+".join(f"between(n,{a},{b-1})" for a, b in (SG, TW, CU)); T = "setpts=N/24/TB,setsar=1"
    # fishing: 24 fps film in a 30 fps file, drop the repeats (their beat moves by one at the second cut)
    g = (f"[0:v]trim=start_frame={0}:end_frame={C1-K0},{T},format=yuv420p[a];[3:v]trim=start_frame={C1-K0}:end_frame={K1-K0},{T},format=yuv420p[c];"
         f"[1:v]select='{h}',{T},format=gbrp10le,curves=master='0/0 .06/.08 .2/.25 .5/.56 .8/.83 1/1',eq=saturation=.95,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[b];"
         f"[2:v]select='if(lt(n,166),not(eq(mod(n,5),1)),not(eq(mod(n,5),0)))',{T},format=gbrp10le,curves=master='0/0 .06/.07 .2/.22 .5/.52 1/1',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[d];"
         "[a][b][c][d]concat=n=4:v=1,settb=1/24000,setsar=1[v]")
    s = f"{K0/24 - .015:.4f}"          # the file rounds its times down to the millisecond: seek a little early or the first frame is lost
    run("-ss", s, "-i", M, "-i", HORSE, "-i", FISH, "-ss", s, "-i", M, "-filter_complex", g, "-map", "[v]", "-r", "24", "-c:v", "libx264", "-preset", "fast", "-crf", "10", "-level", "4.0",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "24000", f"{D}/mid.mp4")
    run("-i", M, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", f"{K0},{K1},{X0},{X1}", "-reset_timestamps", "1", "-segment_format_options", "video_track_timescale=24000", f"{D}/p%d.mp4")
open(f"{D}/list.txt", "w").write("".join(f"file '{p}.mp4'\n" for p in ("p0", "mid", "p2", "p4")))
for p in ("p0", "mid", "p2", "p4"):
    print(p, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_data_hash", "md5", "-show_entries", "stream=extradata_hash,nb_read_packets", "-of", "csv=p=0", f"{D}/{p}.mp4"], capture_output=True, text=True).stdout.strip())
# --- sound
dec = lambda p, *a: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, *a, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
S = lambda t: int(round(t * SR)); amp = lambda d: 10 ** (d / 20); fr = lambda n: n / FPS
def lvl(v): d = np.array([20 * np.log10(np.sqrt((v[i:i + 2400] ** 2).mean()) + 1e-9) for i in range(0, len(v) - 2400, 2400)]); return float(np.median(d[d > d.max() - 12]))
def fade(x, i, o):
    x = x.copy()
    if i: x[:S(i)] *= np.sin(np.linspace(0, np.pi / 2, S(i)))[:, None]
    if o: x[-S(o):] *= np.cos(np.linspace(0, np.pi / 2, S(o)))[:, None]
    return x
L, G = dec(MIX), amp(7.3); F, U = dec(FXS) * G, dec(MUS) * G       # the stems at their level in the locked mix
H, W, Q = dec(HORSE, "-af", "highpass=f=70"), dec(FISH, "-af", "highpass=f=60"), dec(HOME)
r = L[S(33):S(36.5)] - F[S(33):S(36.5)] - U[S(33):S(36.5)]; print("stems against the mix, dB:", round(20 * np.log10(np.sqrt((r ** 2).mean()) / np.sqrt((L[S(33):S(36.5)] ** 2).mean())), 1))
t0 = fr(C1); t1 = t0 + fr(nh); t2 = t1 + fr(K1 - C1); t3 = t2 + fr(nf); a1 = fr(nh + nf)       # sugar, fish, fishing, two cups
e = .16                                            # every ambience overlaps the cut by this much on each side
xf = S(.45); q = np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
bed = F[S(81.1):S(84.45)].copy()                   # v7's own river and wind, no events in it
for i in range(12):
    a, b, rev = [(93.0, 95.0, 0), (81.1, 84.45, 1), (93.0, 95.0, 1), (81.3, 84.4, 0)][i % 4]
    p = F[S(a):S(b)][::-1 if rev else 1].copy(); p *= amp(np.clip(lvl(bed) - lvl(p), -3, 3)); bed[-xf:] = bed[-xf:] * q[::-1] + p[:xf] * q; bed = np.concatenate([bed, p[xf:]])
knee = lambda w, a, b: np.where(np.abs(w) > a, np.sign(w) * (a + b * np.tanh((np.abs(w) - a) / b)), w)
def horse(clone):
    x = H.copy(); g = np.full(len(x), 6.0); k = S(.05)
    ref = lvl(H[S(15.48):S(16.62)])
    if clone:                                     # his line out, the clip's own air in its place, the clone on top at the same time and level
        a, b = S(15.40), S(16.72); air = H[S(13.55):S(14.25)]; air = np.concatenate([air, air[::-1], air])[:b - a].copy(); w = np.linspace(0, 1, k)[:, None]
        air[:k] = air[:k] * w + x[a:a + k] * w[::-1]; air[-k:] = air[-k:] * w[::-1] + x[b - k:b] * w; x[a:b] = air
        v = dec(CLONE, "-af", "highpass=f=80"); v = v[:S(1.45)]; v = fade(v, .02, .1); v *= amp(ref - lvl(v))
        o, c = v.mean(1), H[S(15.3):S(16.9)].mean(1); n = len(o) + len(c); ev = lambda s: np.convolve(np.abs(s), np.ones(960) / 960, "same"); cc = np.fft.irfft(np.fft.rfft(ev(c), n) * np.conj(np.fft.rfft(ev(o), n)), n); s = int(np.argmax(cc)); s = s if s < n // 2 else s - n
        s = int(np.clip(s, -S(.12), S(.12))); print(f"clone line moved {s/SR*1000:+.0f} ms onto his lips"); x[S(15.3) + s:S(15.3) + s + len(v)] += v
    g[S(15.40):S(16.72)] = 9.5; g[S(16.8):S(17.4)] = 1.5                      # the horse's snort stays under the line
    g = np.convolve(np.pad(g, 2400, "edge"), np.ones(4801) / 4801, "valid"); return knee(x * amp(g)[:, None], .4, .2)
def build(clone):
    n = len(L) + S(a1) - S(fr(X1 - X0)); y = np.zeros((n, 2))
    def put(x, at, i=e, o=e): x = fade(x, i, o); p = S(at); x = x[:n - p]; y[p:p + len(x)] += x
    put(L[:S(34.2)], 0, 0, .1)                    # v8 itself up to here, then its two stems so the picture can open between them
    f = fade(F[S(34.1):S(t0 + e)], .1, 2 * e); y[S(34.1):S(34.1) + len(f)] += f
    m = fade(U[S(34.1):S(43.0)], .1, .5); y[S(34.1):S(34.1) + len(m)] += m                     # the letter's music rings out over the sugar
    put(bed[:S(t1 - t0 + 2 * e)] * amp(.5), t0 - e, 2 * e, 2 * e)
    h = horse(clone); at = t0
    for a, b in (SG, TW, CU):
        s, z = fr(a), fr(b); pre, post = .08, .08; put(h[S(s - pre):S(z + post)], at - pre, .16, .16); at += z - s
    put(F[S(t0 - e):S(fr(K1) + e)], t1 - e, 2 * e, 2 * e)
    put(bed[S(3):S(3 + t3 - t2 + 2 * e)] * amp(0), t2 - e, 2 * e, 2 * e)
    put(knee(W[S(5.36):S(9.72)] * amp(3.5), .5, .2), t2 + 5.36, .14, .1)      # the clip's own sound from the catch on; before that it carries its own music
    put(F[S(fr(K1) - e):S(45.0)], t3 - e, 2 * e, .1)
    put(Q * amp(3.0), t1 - .15, .002, .01)        # HOME on the harmonica: first phrase on the fish, second on his face, gone before the two cups are full
    put(U[S(43.0):S(45.0)], t3 + 43.0 - fr(K1), .5, .1)
    # v8 again, up to the end of Apurbo's line
    sh = 4.625; A = 169.0 + sh; put(L[S(44.9):S(A)], 44.9 + a1, .1, .1)
    d = fr(X1 - X0); x0, x1 = fr(X0), fr(X1); B = x1 + 1.6
    f1, f2 = fade(F[S(A - .1 - sh):S(x0 + e - sh)], .1, 2 * e), F[S(x1 - e - sh):S(B - sh)]
    put(f1, A - .1 + a1, 0, 0); put(f2, x1 - e - d + a1, 2 * e, .1)
    put(U[S(171.2):S(B - sh)], 171.2 + sh - d + a1, .05, .1)     # the same cue, starting under his silence in place of the cup
    put(L[S(B - .1):], B - .1 - d + a1, .1, 0)
    pk = np.abs(y).max(); print("clone" if clone else "seedance", "peak %.3f" % pk); return np.clip(y, -.9, .9)
for clone, out in ((0, OUT0), (1, OUT1)):
    y = build(clone); w = f"{D}/mix{clone}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", w], input=y.astype(np.float32).tobytes(), check=True)
    run("-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-video_track_timescale", "24000", "-movflags", "+faststart", out)
print("sugar %.2f  fish %.2f  fishing %.2f  two cups %.2f  end cut %.2f" % (t0, t1, t2, t3, fr(X0) + a1))
