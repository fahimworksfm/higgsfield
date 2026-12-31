#!/usr/bin/env python3
"""Ride Now, Episode 1 v16: v15 with "You could have warned me about the river" swapped to the take where Udoy wears the round glasses.
The voice stays the approved one: both takes have the same rhythm, so only 18 frames of plain river before the line are taken out.

    python3 ep01_v16_round_glasses.py V15_MASTER V15_mix.wav SOURCE_851d4cf7.mp4 WORKDIR OUT.mp4 [--cu]      (--cu also takes Fahim's reply from the same clip)
"""
import os, subprocess, sys
import numpy as np
CU = "--cu" in sys.argv; M, MIX, SRC, D, OUT = [a for a in sys.argv[1:] if a != "--cu"]; HERE = os.path.dirname(os.path.abspath(__file__)); os.makedirs(D, exist_ok=True)
SR = 48000; A, B, E = 4451, 4570, 4642; IN, CUT = 94, 18; N = B - A - CUT; CUIN = 216    # v15: the shot, Fahim's reply, Udoy's laugh; first frame in the clip; frames taken out
run = lambda *c, **k: subprocess.run(["ffmpeg", "-v", "error", "-y", *c], check=True, **k)
subprocess.run([sys.executable, f"{HERE}/luts/mklaugh.py", D], check=True)
def enc(a, n, out):    # the look of the laugh, which is from this same clip
    run("-i", SRC, "-an", "-vf", f"trim=start_frame={a}:end_frame={a+n},setpts=N/24/TB,format=gbrp10le,lut3d=file={D}/laugh.cube:interp=tetrahedral,curves=master='0/0 .1/.118 .3/.345 .6/.64 1/1',scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1",
        "-r", "24", "-c:v", "libx264", "-preset", "fast", "-crf", "10", "-level", "4.0", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-video_track_timescale", "24000", out)
enc(IN, N, f"{D}/talk.mp4")
if CU: enc(CUIN, E - B, f"{D}/cu.mp4")
run("-i", M, "-map", "0:v", "-c", "copy", "-f", "segment", "-segment_frames", f"{A},{B},{E}", "-reset_timestamps", "1", "-segment_format_options", "video_track_timescale=24000", f"{D}/p%d.mp4")
L4 = ("p0", "talk", "cu" if CU else "p2", "p3"); open(f"{D}/list.txt", "w").write("".join(f"file '{p}.mp4'\n" for p in L4))
for p in L4 + ("p1",): print(p, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_data_hash", "md5", "-show_entries", "stream=extradata_hash,nb_read_packets", "-of", "csv=p=0", f"{D}/{p}.mp4"], capture_output=True, text=True).stdout.strip())
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", MIX, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
S = lambda t: int(round(t * SR)); d = S(CUT / 24); x = S(.35); c = S(187.5); q = np.sin(np.linspace(0, np.pi / 2, x))[:, None]
z = np.concatenate([y[:c], y[c:c + x] * q[::-1] + y[c + d:c + d + x] * q, y[c + d + x:]]); print("sound", len(y), len(z), len(y) - len(z) == d, "peak %.3f" % np.abs(z).max())
w = f"{D}/mix.wav"; run("-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_f32le", w, input=z.astype(np.float32).tobytes())
run("-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-video_track_timescale", "24000", "-movflags", "+faststart", OUT)
