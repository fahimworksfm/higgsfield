#!/usr/bin/env python3
"""Ride Now, Episode 1: separate 1080p clips with only the text they need, for cutting in DaVinci.

    python3 clips.py --clips <folder of takes> --out <folder>

- Subtitles only on foreign-language lines (bottom centre, white serif).
- Udoy's letter written on, line by line, in handwriting, upper left of B0 (it is what he writes, not dialogue).
- "1887" on Clip A.
- RIDE NOW title card and the history card as their own clips.
No grade, no name cards, no time stamps. Clips keep their full length; trims happen in DaVinci.
"""
import argparse, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"
W, H, FPS = 1920, 1080, 24
CREAM = (240, 230, 206)

# source file (without .mp4) -> list of (start, end, text)
SUBS = {
    "C2": [(1.8, 3.45, "Twelve years, brother."), (3.5, 5.2, "Twelve years nobody came.")],
    "D2": [(4.4, 5.7, "Oh God!")],
    "UdoyCU1014": [(11.9, 13.5, "Twelve years, brother."), (13.8, 15.6, "Twelve years nobody came.")],
    "UdoyCU": [(11.2, 13.0, "Twelve years, brother."), (13.1, 15.0, "Twelve years nobody came.")],
}
LETTER = {  # Udoy's letter in B0: (appears at, text); each line writes on over 1.4 s and stays to the end
    "src": "B0",
    "lines": [(11.4, "Amma, my salaam to you."),
              (13.2, "The river water here is very cold,"),
              (14.6, "but the tea is still sweet."),
              (16.4, "Tell everyone I'm a clerk now."),
              (18.2, "It's almost true.")],
}


def run(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-1500:]}")


def font(name, size, wght=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if wght:
        try:
            axes = [a["name"] if isinstance(a["name"], str) else a["name"].decode() for a in f.get_variation_axes()]
            f.set_variation_by_axes([wght if "eight" in n or n == "wght" else 20 for n in axes])
        except Exception:
            pass
    return f


def shadowed(text_draw_fn, blur=6, alpha=170):
    """Draw text twice: a blurred dark shadow, then the text."""
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    text_draw_fn(ImageDraw.Draw(sh), (0, 0, 0, alpha))
    img = sh.filter(ImageFilter.GaussianBlur(blur))
    text_draw_fn(ImageDraw.Draw(img), None)
    return img


def sub_png(text, path):
    f = font("SourceSerif4.ttf", 52, 600)
    def draw(d, col):
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, H - 140), text, font=f, fill=col or (255, 255, 255, 255))
    shadowed(draw, blur=3, alpha=255).save(path)


def centre_card(path, lines):
    img = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(img)
    total = sum(h for _, _, h in lines)
    y = (H - total) / 2
    for text, f, h in lines:
        w = d.textlength(text, font=f)
        d.text(((W - w) / 2, y), text, font=f, fill=CREAM)
        y += h
    img.save(path)


def burn(src, out, overlays):
    """overlays: list of (png, start, end, fade)"""
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", src]
    fc, last = "", "0:v"
    for i, (png, a, b, fade) in enumerate(overlays, 1):
        cmd += ["-loop", "1", "-framerate", FPS, "-i", png]
        fc += (f"[{i}:v]format=rgba,fade=t=in:st={a}:d={fade}:alpha=1,fade=t=out:st={b - fade}:d={fade}:alpha=1[o{i}];"
               f"[{last}][o{i}]overlay=0:0:shortest=1:enable='between(t,{a},{b})'[v{i}];")
        last = f"v{i}"
    cmd += ["-filter_complex", fc.rstrip(";"), "-map", f"[{last}]", "-map", "0:a?",
            "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "copy",
            "-movflags", "+faststart", out]
    run(cmd)


def letter_clip(src, out, tmp, dur):
    f = font("HomemadeApple-Regular.ttf", 42)
    x0, y0, step = 110, 150, 78
    lines = LETTER["lines"]
    start = lines[0][0]
    seq = tmp / "letter"
    seq.mkdir()
    widths = []
    probe = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    for _, t in lines:
        widths.append(probe.textlength(t, font=f))
    n_frames = int(round((dur - start) * FPS))
    for k in range(n_frames):
        t = start + k / FPS
        def draw(d, col, t=t):
            for i, (at, text) in enumerate(lines):
                if t < at:
                    continue
                p = min(1.0, (t - at) / 1.4)  # write-on progress
                y = y0 + i * step
                # reveal by drawing the text clipped to a growing width
                layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(layer).text((x0, y), text, font=f, fill=col or CREAM + (255,))
                cut = int(x0 + widths[i] * p + 6)
                layer.paste((0, 0, 0, 0), (cut, y - 20, W, y + step))
                d._image.alpha_composite(layer)
        frame = shadowed(draw, blur=4, alpha=255)
        frame.save(seq / f"{k:04d}.png")
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-framerate", FPS, "-i", seq / "%04d.png",
         "-filter_complex", f"[1:v]setpts=PTS+{start}/TB,format=rgba[l];[0:v][l]overlay=0:0:eof_action=pass[v]",
         "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p",
         "-c:a", "copy", "-movflags", "+faststart", out])


def card_clip(png, out, dur):
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", FPS, "-t", dur, "-i", png,
         "-f", "lavfi", "-t", dur, "-i", "anullsrc=r=48000:cl=stereo",
         "-vf", f"fade=t=in:d=0.5,fade=t=out:st={dur - 0.5}:d=0.5,format=yuv420p",
         "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-c:a", "aac", "-shortest", out])


def duration(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp())

    # 1887 on A, upper third, 3-6 s
    if (a.clips / "A.mp4").exists():
        f = font("PlayfairDisplay.ttf", 150, 700)
        def draw(d, col):
            w = d.textlength("1887", font=f)
            d.text(((W - w) / 2, H * 0.16), "1887", font=f, fill=col or CREAM + (255,))
        shadowed(draw, blur=12, alpha=200).save(tmp / "1887.png")
        burn(a.clips / "A.mp4", a.out / "A_1887.mp4", [(tmp / "1887.png", 3.0, 6.5, 0.5)])
        print("A_1887.mp4")

    # foreign-language subtitles
    for name, subs in SUBS.items():
        src = a.clips / f"{name}.mp4"
        if not src.exists():
            continue
        ovs = []
        for i, (s, e, text) in enumerate(subs):
            p = tmp / f"{name}_{i}.png"
            sub_png(text, p)
            ovs.append((p, s, e, 0.12))
        burn(src, a.out / f"{name}_subs.mp4", ovs)
        print(f"{name}_subs.mp4")

    # Udoy's letter
    src = a.clips / f"{LETTER['src']}.mp4"
    if src.exists():
        letter_clip(src, a.out / f"{LETTER['src']}_letter.mp4", tmp, duration(src))
        print(f"{LETTER['src']}_letter.mp4")

    # cards
    centre_card(tmp / "title.png", [("RIDE NOW", font("Rye-Regular.ttf", 190), 200)])
    card_clip(tmp / "title.png", a.out / "Title_RIDE_NOW.mp4", 4.0)
    hf = font("PlayfairDisplay.ttf", 46, 400)
    hist = ["In the late 1800s and early 1900s,", "Bengali peddlers and seamen made their way to America.", "",
            "Many settled into Black communities", "from New Orleans to Harlem.", "",
            "Their story was almost forgotten. This one is imagined."]
    centre_card(tmp / "history.png", [(l, hf, 66 if l else 30) for l in hist])
    card_clip(tmp / "history.png", a.out / "History_card.mp4", 7.0)
    print("Title_RIDE_NOW.mp4\nHistory_card.mp4")


if __name__ == "__main__":
    main()
