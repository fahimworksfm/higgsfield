"""The camp shot after Fahim has stamped the fire out: takes the flames out of clip M12, keeps the smoke. python3 fire_out.py M12.mp4 IN FRAMES OUT.mkv"""
import subprocess, sys
import numpy as np
src, t0, n, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
W, H = 1280, 720; X0, X1, Y0, Y1 = 300, 580, 170, 400   # the fire, left of the cup
def box(a, r):
    for ax in (0, 1):
        p = [(0, 0)] * a.ndim; p[ax] = (r + 1, r); c = np.cumsum(np.pad(a, p, "edge"), ax)
        i = [slice(None)] * a.ndim; j = list(i); i[ax] = slice(2 * r + 1, None); j[ax] = slice(None, -2 * r - 1); a = (c[tuple(i)] - c[tuple(j)]) / (2 * r + 1)
    return a
def read(ss, k):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{ss:.4f}", "-i", src, "-frames:v", str(k), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3)
A = read(8.75, 100)[:, Y0:Y1, X0:X1].astype(np.float32)
heat = lambda a: np.clip((a[..., 0] - 1.18 * a[..., 1] - 6) / 14, 0, 1) * np.clip((a[..., 0] - 38) / 20, 0, 1)
hot = np.stack([box(np.where(box(heat(x), 2) > .12, 1., 0.), 3) for x in A])
w = (1 - np.clip(hot * 2, 0, 1))[..., None] + 1e-4
plate = (A * w).sum(0) / w.sum(0); known = np.clip(w.sum(0) / 6, 0, 1)      # each point as it looks when no flame crosses it
g = plate @ np.array([.3, .59, .11], np.float32)
coal = np.minimum(g, 60)[..., None] * np.array([.62, .57, .53], np.float32) * .75  # points that are never free of fire: dull coal
plate = plate * known + coal * (1 - known)
yy, xx = np.mgrid[Y0:Y1, X0:X1]; edge = np.clip(np.minimum.reduce([xx - X0, X1 - 1 - xx, yy - Y0, Y1 - 1 - yy]) / 25, 0, 1)[..., None]
e = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                      "-c:v", "libx264", "-preset", "fast", "-crf", "6", "-pix_fmt", "yuv444p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
for f in read(t0, n):
    f = f.copy(); a = f[Y0:Y1, X0:X1].astype(np.float32)
    m = box(np.clip(box(np.where(box(heat(a), 2) > .08, 1., 0.), 4) * 2.2, 0, 1), 3)[..., None] * edge
    f[Y0:Y1, X0:X1] = np.clip(a * (1 - m) + plate * m + .5, 0, 255); e.stdin.write(f.tobytes())
e.stdin.close(); e.wait()
