#!/usr/bin/env python3
"""Ride Now, Episode 1: put the new wanted poster (Poster setup, 23 Dec) into the finished cut. Picture only.

    python3 ep01_poster_swap.py --cut E1-V3.mp4 --poster POSTER.mp4 --out E1-V4.mp4 --clips <folder>

The audio is copied untouched. Also writes each piece as its own 1080p clip for DaVinci, named by its timeline position.
"""
import argparse, subprocess
from pathlib import Path

FPS = 24
GRADE = "eq=gamma=1.13:saturation=1.05"  # the new setup is a little darker than the old shots around it
# (name, timeline in, timeline out, source in)
PIECES = [
    ("1_poster_dropped", 48.875, 50.917, 0.30),
    ("2_poster_burns", 50.917, 55.542, 5.70),
    ("3_portrait_on_Six_of_us", 64.500, 67.167, 12.40),   # over "Six of us had that picture."
    ("4_portrait_burns_away", 78.583, 80.583, 20.90),     # after "Twelve years nobody came."
]


def main():
    ap = argparse.ArgumentParser()
    for k in ("cut", "poster", "out", "clips"):
        ap.add_argument(f"--{k}", required=True, type=Path)
    a = ap.parse_args()
    a.clips.mkdir(parents=True, exist_ok=True)
    cmd, fc, segs, pos = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", a.cut], "", [], 0
    base = []
    for i, (name, t0, t1, s) in enumerate(PIECES, 1):
        f0, f1 = round(t0 * FPS), round(t1 * FPS)
        clip = a.clips / f"E1_{t0:07.3f}_{name}.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", str(s), "-i", a.poster, "-frames:v", str(f1 - f0),
                        "-an", "-vf", f"scale=1920:1080,fps={FPS},{GRADE},format=yuv420p", "-c:v", "libx264", "-preset",
                        "medium", "-crf", "14", clip], check=True)
        cmd += ["-i", clip]
        if f0 > pos:
            base.append(f"trim=start_frame={pos}:end_frame={f0}")
            segs.append(f"[b{len(base)}]")
        fc += f"[{i}:v]setpts=PTS-STARTPTS,setsar=1[p{i}];"
        segs.append(f"[p{i}]")
        pos = f1
        print(f"{name:26s} frames {f0}-{f1 - 1}")
    base.append(f"trim=start_frame={pos}")
    segs.append(f"[b{len(base)}]")
    fc = (f"[0:v]split={len(base)}" + "".join(f"[r{k}]" for k in range(1, len(base) + 1)) + ";"
          + "".join(f"[r{k}]{b},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[b{k}];" for k, b in enumerate(base, 1)) + fc
          + "".join(segs) + f"concat=n={len(segs)}:v=1:a=0[v]")
    subprocess.run(cmd + ["-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "17", "-c:a", "copy", "-movflags", "+faststart", a.out], check=True)


if __name__ == "__main__":
    main()
