"""Render a motion comic (16:9 MP4) from cut storyboard panels.
Usage: motion_comic.py <panels_dir> <fonts_dir> <out_dir> <edition: sketch|photoreal> <episode numbers...>"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

panels_dir, fonts_dir, out_dir, edition = sys.argv[1:5]
episodes = [int(x) for x in sys.argv[5:]]
W, H, FPS, FADE = 1920, 1080, 24, 0.35
BG = (13, 11, 9)
CREAM = (238, 226, 200)
TITLES = {1: "Ride Now", 2: "The Pass", 3: "Sundown", 4: "The Bait", 5: "The Kid",
          6: "Rosa", 7: "Dawn", 8: "Red Creek", 9: "The Last Ride"}
# words in each panel's speech bubbles (sets how long the panel holds)
WORDS = {1: [0, 0, 0, 9, 7, 16, 0, 6], 2: [0, 8, 0, 8, 7, 7, 0, 0], 3: [0, 7, 7, 1, 7, 10, 2, 6],
         4: [0, 8, 9, 0, 15, 13, 0, 0], 5: [0, 3, 6, 9, 7, 4, 10, 4], 6: [0, 12, 7, 8, 8, 13, 9, 7],
         7: [0, 4, 13, 10, 11, 2, 9, 0], 8: [0, 2, 0, 0, 14, 6, 12, 9], 9: [2, 7, 0, 7, 5, 8, 2, 1]}
rye = lambda s: ImageFont.truetype(f"{fonts_dir}/Rye.ttf", s)
pfi = lambda s: ImageFont.truetype(f"{fonts_dir}/Playfair-Italic.ttf", s)

def card(lines):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    total = sum(f.size * 1.25 for _, f in lines); y = (H - total) / 2
    for text, f in lines:
        w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=CREAM); y += f.size * 1.25
    return im

def panel_frames(img, secs, k):
    """Slow push-in on odd panels, gentle sideways drift on even panels; never crops the panel."""
    sc = min(1700 / img.width, 940 / img.height); base_w = int(img.width * sc)  # fit any panel shape
    big = img.resize((int(img.width * sc * 1.09), int(img.height * sc * 1.09)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    n = int(secs * FPS)
    for i in range(n):
        t = i / max(n - 1, 1); e = t * t * (3 - 2 * t)  # ease in-out
        if k % 2:  # push in
            z = 1.0 + 0.08 * e
            w, h = int(base_w * z), int(img.height * sc * z)
            fr = big.resize((w, h), Image.BILINEAR); x = (W - w) // 2
        else:      # drift
            w, h = int(base_w * 1.04), int(img.height * sc * 1.04)
            fr = big.resize((w, h), Image.BILINEAR); x = int((W - w) / 2 + 40 - 80 * e)
        canvas = Image.new("RGB", (W, H), BG); canvas.paste(fr, (x, (H - h) // 2)); yield canvas

def hold(im, secs):
    for _ in range(int(secs * FPS)): yield im

def render(ep):
    out = f"{out_dir}/RideNow_S1E{ep:02d}_motion_comic{'_' + edition if edition != 'sketch' else ''}.mp4"
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
                           "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    segs = [hold(card([("RIDE NOW", rye(150)), (f"Episode {ep}: {TITLES[ep]}", pfi(56))]), 3.0)]
    for k in range(1, 9):
        img = Image.open(f"{panels_dir}/EP{ep}_{k:02d}.png").convert("RGB")
        secs = min(max(2.8 + 0.38 * WORDS[ep][k - 1], 2.8), 7.5)
        segs.append(panel_frames(img, secs, k))
    segs.append(hold(card([("RIDE NOW", rye(90)), (f"Season 1 · Episode {ep}", pfi(44)), (f"Storyboard animatic · {edition}", pfi(32))]), 2.5))
    prev_tail = None; frames = 0
    for seg in segs:
        seg = list(seg); nf = int(FADE * FPS)
        if prev_tail is not None:  # crossfade the end of the last segment into the start of this one
            for j in range(nf):
                a = (j + 1) / (nf + 1); ff.stdin.write(Image.blend(prev_tail[j], seg[j], a).tobytes()); frames += 1
            seg = seg[nf:]
        body, prev_tail = (seg[:-nf], seg[-nf:]) if len(seg) > nf else (seg, None)
        for fr in body: ff.stdin.write(fr.tobytes()); frames += 1
    if prev_tail:
        for fr in prev_tail: ff.stdin.write(fr.tobytes()); frames += 1
    ff.stdin.close(); ff.wait()
    print(f"EP{ep}: {frames / FPS:.1f}s -> {out}", flush=True)

for ep in episodes:
    render(ep)
