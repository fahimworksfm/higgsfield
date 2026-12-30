#!/usr/bin/env python3
"""Episode 1 YouTube thumbnails from the locked episode's own frames.  python3 ep01_thumbnails.py V12_MASTER.mp4 OUTDIR"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
V, OUT = sys.argv[1:]; HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 1920, 1080
def frame(t):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", V, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombytes("RGB", (W, H), b)
def look(im, gamma=1.0, con=1.0, sat=1.0, warm=0.0):          # exposure and colour only, nobody's face is altered
    a = np.asarray(im, np.float32) / 255; a = a ** (1 / gamma); a = np.clip((a - .45) * con + .45, 0, 1); g = a.mean(2, keepdims=True); a = g + (a - g) * sat
    a *= np.array([1 + warm, 1, 1 - warm]); return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(3, 60, 2))
def crop(im, x, y, w): h = round(w * 9 / 16); return im.crop((x, y, x + w, y + h)).resize((W, H), Image.LANCZOS)
def shade(im, m): a = np.asarray(im, np.float32); return Image.fromarray(np.clip(a * m[..., None], 0, 255).astype(np.uint8))
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def word(im, s, size, x, y, fill=(150, 27, 22), edge=(247, 235, 208), track=6, st=13):   # the trailer poster's red letters with a cream edge
    f = ImageFont.truetype(f"{HERE}/fonts/Rye-Regular.ttf", size); w = sum(f.getlength(c) + track for c in s) - track
    if x is None: x = (W - w) / 2
    def draw(d, dx, dy, **k):
        p = x + dx
        for c in s: d.text((p, y + dy), c, font=f, **k); p += f.getlength(c) + track
    sh = Image.new("L", (W, H)); draw(ImageDraw.Draw(sh), 0, 8, fill=255, stroke_width=st + 14); im.paste((0, 0, 0), mask=sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .75)))
    d = ImageDraw.Draw(im); draw(d, 7, 9, fill=(40, 18, 12), stroke_width=st, stroke_fill=(40, 18, 12)); draw(d, 0, 0, fill=fill, stroke_width=st, stroke_fill=edge); return w
def save(im, n): im.save(f"{OUT}/{n}.jpg", quality=93, subsampling=0); print(n, os.path.getsize(f"{OUT}/{n}.jpg") // 1024, "KB")
# A: the man and the poster, laid over the frame like a sheet of paper
u = crop(look(frame(127.12), 1.3, 1.12, 1.12, .02), 60, 0, 1800); p = look(frame(97.43), 1.15, 1.12, 1.08, .05)
q = [(590, 196), (1336, 208), (1462, 1006), (542, 982)]                       # the poster's corners in its own shot
tw, th = 700, 930; dst = [(0, 0), (tw, 0), (tw, th), (0, th)]
M = np.array([r for (x, y), (X, Y) in zip(dst, q) for r in ([x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y])], float)
flat = p.transform((tw, th), Image.PERSPECTIVE, np.linalg.solve(M, np.array([c for t in q for c in t], float)), Image.BICUBIC).convert("RGBA").rotate(-5, Image.BICUBIC, expand=True)
sh = Image.new("L", (W, H)); sh.paste(flat.getchannel("A"), (1105, 45)); u.paste((0, 0, 0), mask=sh.filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .7))); u.paste(flat, (1090, 25), flat)
f = 1 - .5 * np.clip((yy - 780) / 300, 0, 1) * np.clip((1100 - xx) / 120, 0, 1); u = shade(u, f); word(u, "RIDE NOW", 172, 45, 835); save(u, "RideNow_E1_thumb_A_wanted")
# B: the ride
r = crop(look(frame(149.2 + 24 / 24), 1.5, 1.2, 1.2, .03), 330, 20, 1580); r = shade(r, 1 - .4 * np.clip((yy - 780) / 300, 0, 1)); word(r, "RIDE NOW", 190, 50, 830); save(r, "RideNow_E1_thumb_B_ride")
# C: the debt
h = crop(look(frame(56.9), 1.45, 1.12, 1.1, .02), 60, 20, 1700); h = shade(h, 1 - .45 * np.clip((yy - 800) / 280, 0, 1)); word(h, "YOU OWE ME 19", 170, None, 850); save(h, "RideNow_E1_thumb_C_horse")
