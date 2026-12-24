#!/usr/bin/env python3
"""python3 design.py endA|endB|letter|y1887|history  -> silent 1080p24 mp4 beside this file.
endA/endB replace v2 from frame 3749 (156.208 s) to its end. letter replaces v2 frames [672,883). y1887 replaces [66,187). history replaces [242,408)."""
import subprocess, sys, os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib"))  # pip install --no-deps --target lib opencv-python-headless
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = "/tmp/claude-0/s/715059960935/scratchpad"; O = os.path.dirname(os.path.abspath(__file__))
FT = "/home/user/higgsfield/Ride Now/edit/fonts/"; W, H = 1920, 1080; CREAM = (240, 230, 206)
cv2.setNumThreads(2)

def read(f, a, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-i", f, "-vf", f"select='between(n,{a},{a+n-1})',scale=1920:1080:in_color_matrix=bt709,format=rgb24", "-vsync", "0", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
    p.stdout.close(); p.wait()

def writer(name):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "24", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-threads", "2", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", f"{O}/{name}.mp4"], stdin=subprocess.PIPE)

RNG = np.random.default_rng(7)
def put(w, x, dither=False):
    if dither: x = x + RNG.random((H, W, 1), dtype=np.float32) - .5   # no banding in the fades
    w.stdin.write(np.clip(x + .5, 0, 255).astype(np.uint8).tobytes())
def ss(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def zoom(x, z, flags=cv2.INTER_CUBIC):
    if z == 1: return x
    return cv2.warpAffine(x, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]]), (W, H), flags=flags, borderMode=cv2.BORDER_REPLICATE)
def mask(draw):
    m = Image.new("L", (W, H), 0); draw(ImageDraw.Draw(m)); return np.asarray(m, np.float32)[..., None] / 255
def over(x, m, a, col=CREAM): return x * (1 - m * a) + np.float32(col) * m * a
def blur(m, r): return cv2.GaussianBlur(m, (0, 0), r)[..., None]

def ending(kind):
    f = ImageFont.truetype(FT + "Rye-Regular.ttf", 190)
    title = mask(lambda d: d.text((W / 2, H / 2), "RIDE NOW", font=f, fill=255, anchor="mm")); glow = np.clip(blur(title, 40) * 1.2, 0, 1)
    if kind == "endA": hold, fade, black, tin, thold, tout, tail = 42, 36, 18, 24, 84, 36, 36
    else: hold, dim, thold, pfade, alone, tout, tail = 30, 48, 60, 36, 30, 36, 36
    F = list(read(f"{S}/clips_raw/F.mp4", 191, 170)); LAST = 155   # F[155] = v2 3904, F 346: the hand has left
    n_after = hold + fade if kind == "endA" else hold + dim + thold + pfade
    w = writer(kind); n = 0; coat0 = 83                             # F[83] = first coat frame (v2 3832)
    N = LAST + n_after; marks = {}
    def coat(i):  # the 14 still frames that exist, slowed; then a slow push carries the hold
        if i < LAST: x = F[i]
        else:
            q = LAST + (len(F) - 1 - LAST) * (1 - (1 - (i - LAST) / n_after) ** 1.6)
            k = min(int(q), len(F) - 2); x = F[k] * (1 - (q - k)) + F[k + 1] * (q - k)
        u = max(0, i - coat0) / (N - coat0); return zoom(x, 1 + .07 * u * u * (1.6 - .6 * u))
    def tit(x, a, z): 
        m = zoom(title, z)[..., None] if z != 1 else title
        return over(x, m, a)
    zero = np.zeros((H, W, 3), np.float32)
    if kind == "endA":
        for i in range(N):
            g = 1 - ss((i - LAST - hold) / fade); put(w, coat(i) * g, i > LAST + hold); n += 1
        marks = {"hand gone": LAST, "fade starts": LAST + hold, "black": N, "title starts": N + black}
        for _ in range(black): put(w, zero); n += 1
        T = tin + thold + tout
        for i in range(T):
            a = ss(i / tin) * (1 - ss((i - tin - thold) / tout)); put(w, tit(zero, a, 1 + .025 * i / T)); n += 1
        marks.update({"title full": n - tout - thold, "title leaves": n - tout, "title gone": n})
    else:
        T = 30 + thold + pfade + alone + tout; t0 = LAST + hold + dim - 30
        marks = {"hand gone": LAST, "dim starts": LAST + hold, "title starts": t0, "title full": t0 + 30, "picture fades": LAST + hold + dim + thold, "black": N, "title leaves": t0 + T - tout, "title gone": t0 + T}
        for i in range(t0 + T):
            x = zero
            if i < N:
                x = coat(i) * (1 - .8 * ss((i - LAST - hold) / dim)) * (1 - ss((i - LAST - hold - dim - thold) / pfade))
            if i >= t0:
                k = i - t0; a = ss(k / 30) * (1 - ss((k - T + tout) / tout)); x = x * (1 - .5 * glow * a); x = tit(x, a, 1 + .025 * k / T)
            put(w, x, LAST + hold < i < N); n += 1
    for _ in range(tail): put(w, zero); n += 1
    w.stdin.close(); w.wait()
    print(kind, n, "frames", round(n / 24, 2), "s"); [print(f"  {k:14s} f{v:4d} {v/24:6.2f} s | on v2 clock f{3749+v} {(3749+v)/24:.2f}") for k, v in marks.items()]

def letter():
    f = ImageFont.truetype(FT + "HomemadeApple-Regular.ttf", 46); x0, y0, step = 110, 140, 84
    # frames from the start of this piece (v2 672 = 28.0 s = B0 270); each line writes on in 28 frames
    lines = [(2, "Amma, my salaam to you."), (40, "The river water here is very cold,"), (76, "but the tea is still sweet."), (112, "Tell everyone I'm a clerk now."), (146, "It's almost true.")]
    M = [mask(lambda d, i=i, t=t: d.text((x0, y0 + i * step), t, font=f, fill=255, stroke_width=1)) for i, (_, t) in enumerate(lines)]
    X = np.arange(W, dtype=np.float32)[None, :, None]; E = [np.nonzero(m.any(0))[0].max() + 24 for m in M]
    w = writer("letter")
    for n, x in enumerate(read(f"{S}/clips_raw/B0.mp4", 270, 211)):
        m = np.zeros((H, W, 1), np.float32)
        for i, (at, _) in enumerate(lines):
            if n >= at:
                e = x0 + (E[i] - x0) * min(1, (n - at) / 28); m = np.maximum(m, M[i] * np.clip((e - X) / 14, 0, 1))  # whole height, soft edge: no stray tails
        sh = np.clip(blur(m, 5) * 1.5, 0, 1) * .55 + np.clip(blur(m, 26) * 1.6, 0, 1) * .38
        put(w, over(x * (1 - np.clip(sh, 0, .8)), m, 1))
    w.stdin.close(); w.wait()

def y1887():
    f = ImageFont.truetype(FT + "PlayfairDisplay.ttf", 150); f.set_variation_by_axes([700]); w = writer("y1887")
    m = mask(lambda d: d.text((W / 2, 173), "1887", font=f, fill=255, anchor="mt", features=["onum"] if False else None)); sh = np.clip(blur(m, 12) * 1.2, 0, 1)
    for n, x in enumerate(read(f"{S}/clips_raw/A.mp4", 66, 121)):
        a = ss((n + 66 - 72) / 12) * (1 - ss((n + 66 - 128) / 16)); put(w, over(x * (1 - .6 * sh * a), m, a))   # leaves over 128-144
    w.stdin.close(); w.wait()

def history():
    f = ImageFont.truetype(FT + "PlayfairDisplay.ttf", 58); f.set_variation_by_axes([450]); w = writer("history")
    L = [("In the late 1800s and early 1900s,", 0), ("Bengali peddlers and seamen made their way to America.", 84), ("Many settled into Black communities", 204), ("from New Orleans to Harlem.", 288), ("Their story was almost forgotten. This one is imagined.", 408)]
    m = mask(lambda d: [d.text((W / 2, 336 + y), t, font=f, fill=255, anchor="mm") for t, y in L])
    for n in range(166): put(w, over(np.zeros((H, W, 3), np.float32), m, ss(n / 12) * (1 - ss((n - 154) / 12))))
    w.stdin.close(); w.wait()

for k in sys.argv[1:]: ending(k) if k.startswith("end") else {"letter": letter, "y1887": y1887, "history": history}[k]()
