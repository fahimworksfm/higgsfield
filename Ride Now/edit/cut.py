#!/usr/bin/env python3
"""Ride Now, Episode 1: assemble the cut from the generated clips.

    python3 cut.py --clips /path/to/clips [--out /path/to/out] [--placeholders]

The clips folder holds the Seedance takes named after the EDL sources:
A, B0, B0P, B, C1, C2, D1, D2, E, EP1, EP2, F (any video extension).
Optional voice-over files sit in the same folder: VO_udoy_letter.*, VO_mizan_stinger.*

Delivers in --out:
  RIDE_NOW_EP01.mp4          graded 1080p24 cut, subtitles burned in
  RIDE_NOW_EP01_clean.mp4    same without subtitles
  RIDE_NOW_EP01.fcpxml       DaVinci Resolve timeline (File > Import > Timeline)
  RIDE_NOW_EP01.srt          English subtitles
  stems/production.wav       dialogue + effects from the clips, cut to picture
  stems/voiceover.wav        recorded voice-over placed to picture (if any)
  cards/*.png                every title and name card, 1920x1080 with alpha
  RideNow_Western.cube       the grade, a 33-point LUT for Resolve
  cut_report.txt             what was used, what fell back, the running time

--placeholders makes labelled test clips first, to check the pipeline.
"""
import argparse, json, math, os, shutil, subprocess, sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"
VIDEO_EXT = (".mp4", ".mov", ".webm", ".mkv", ".m4v")
AUDIO_EXT = (".wav", ".mp3", ".m4a", ".aac", ".flac")
CREAM = (238, 226, 198)
INK = (58, 36, 20)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r.stdout


def probe(path):
    out = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]))
    v = next((s for s in out["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in out["streams"] if s["codec_type"] == "audio"), None)
    num, den = (v["r_frame_rate"].split("/") if v else ("24", "1"))
    return {"duration": float(out["format"]["duration"]), "has_audio": a is not None,
            "fps": float(num) / float(den), "w": int(v["width"]) if v else 0, "h": int(v["height"]) if v else 0}


def find(folder, name, exts):
    for ext in exts:
        for cand in (folder / f"{name}{ext}", folder / f"{name}{ext.upper()}"):
            if cand.exists():
                return cand
    return None


# ---------------------------------------------------------------- cards
def font(name, size, weight=None):
    f = ImageFont.truetype(str(FONTS / name), size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight] if "Playfair" in name else [32, weight])
        except Exception:
            pass
    return f


def centered(draw, y, text, fnt, fill, W):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def paper_strip(w, h):
    import random
    rnd = random.Random(7)
    img = Image.new("RGBA", (w, h), (226, 208, 170, 245))
    px = img.load()
    for y in range(h):
        for x in range(w):
            n = rnd.randint(-10, 10)
            edge = min(x, w - 1 - x, y, h - 1 - y)
            burn = max(0, 18 - edge) * 3
            r, g, b, a = px[x, y]
            px[x, y] = (max(0, r + n - burn), max(0, g + n - burn), max(0, b + n - burn - 6), a)
    return img


def make_card(key, spec, W, H, path):
    style = spec["style"]
    bg = (0, 0, 0, 255) if style in ("black", "black_center", "title", "history", "credits") else (0, 0, 0, 0)
    img = Image.new("RGBA", (W, H), bg)
    d = ImageDraw.Draw(img)
    s = W / 1920
    if style == "big":
        f = font("PlayfairDisplay.ttf", int(150 * s), 700)
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        centered(ImageDraw.Draw(shadow), H * 0.40, spec["text"], f, (0, 0, 0, 200), W)
        img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(12 * s)))
        centered(ImageDraw.Draw(img), H * 0.40, spec["text"], f, CREAM + (255,), W)
    elif style == "black_center":
        f = font("PlayfairDisplay.ttf", int(64 * s), 500)
        centered(d, H * 0.46, spec["text"], f, CREAM, W)
    elif style == "tracker":
        f = font("SpecialElite-Regular.ttf", int(38 * s))
        d.text((int(110 * s), int(80 * s)), spec["text"], font=f, fill=CREAM + (180,))
    elif style == "ledger":
        f = font("HomemadeApple-Regular.ttf", int(40 * s))
        tw = d.textlength(spec["text"], font=f)
        sw, sh = int(tw + 110 * s), int(120 * s)
        strip = paper_strip(sw, sh)
        ImageDraw.Draw(strip).text((int(55 * s), int(22 * s)), spec["text"], font=f, fill=INK + (255,))
        img.alpha_composite(strip.rotate(-1.2, expand=True, resample=Image.BICUBIC), (int(110 * s), int(H - 300 * s)))
    elif style == "title":
        f = font("Rye-Regular.ttf", int(190 * s))
        centered(d, H * 0.33, spec["text"], f, CREAM, W)
        f2 = font("PlayfairDisplay-Italic.ttf", int(54 * s), 400)
        centered(d, H * 0.60, spec["sub"], f2, CREAM, W)
    elif style == "history":
        f = font("PlayfairDisplay.ttf", int(46 * s), 400)
        lines = [l for t in spec["lines"] for l in wrap(d, t, f, W * 0.7) + [""]][:-1]
        y = H / 2 - len(lines) * 30 * s
        for l in lines:
            centered(d, y, l, f, CREAM, W)
            y += (64 if l else 30) * s
    elif style == "credits":
        y = H * 0.34
        for i, l in enumerate(spec["lines"]):
            f = font("Rye-Regular.ttf", int(60 * s)) if i == 0 else font("PlayfairDisplay-Italic.ttf", int(42 * s), 400)
            centered(d, y, l, f, CREAM, W)
            y += (110 if i == 0 else 70) * s
    img.save(path)


# ---------------------------------------------------------------- LUT
def write_lut(path, n=33):
    """Warm western day grade: lifted warm mids, slightly cool deep shadows, soft highlight roll-off, -10% saturation."""
    def curve(x):  # gentle S
        return 0.65 * x + 0.35 * (3 * x * x - 2 * x * x * x)
    with open(path, "w") as fh:
        fh.write('TITLE "RideNow_Western"\nLUT_3D_SIZE %d\n' % n)
        for b in range(n):
            for g in range(n):
                for r in range(n):
                    R, G, B = r / (n - 1), g / (n - 1), b / (n - 1)
                    R, G, B = curve(R), curve(G), curve(B)
                    L = 0.2126 * R + 0.7152 * G + 0.0722 * B
                    R, G, B = (L + 0.9 * (c - L) for c in (R, G, B))
                    warm = 4 * L * (1 - L)          # strongest in the mids
                    cool = max(0.0, 0.25 - L) * 4    # only deep shadows
                    R += 0.035 * warm - 0.010 * cool
                    G += 0.012 * warm
                    B += -0.030 * warm + 0.015 * cool
                    R, G, B = (min(1.0, max(0.0, 0.015 + c * 0.975)) for c in (R, G, B))  # milky blacks, rolled whites
                    fh.write(f"{R:.6f} {G:.6f} {B:.6f}\n")


# ---------------------------------------------------------------- placeholders
PLACEHOLDER_LEN = {"A": 10, "B0": 20, "B0P": 9, "B": 26, "C1": 17, "C2": 20, "D1": 15, "D2": 20,
                   "E": 30, "EP1": 12, "EP2": 8, "F": 15}


def make_placeholders(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for i, (name, dur) in enumerate(PLACEHOLDER_LEN.items()):
        out = folder / f"{name}.mp4"
        if out.exists():
            continue
        txt = f"{name}  %{{pts\\:hms}}"
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"testsrc2=s=1920x1080:r=24:d={dur}",
             "-f", "lavfi", "-i", f"sine=f={220 + 40 * i}:d={dur}:sample_rate=48000",
             "-vf", f"drawtext=fontfile={FONTS / 'SpecialElite-Regular.ttf'}:text='{txt}':fontsize=96:fontcolor=white:box=1:boxcolor=black@0.6:x=(w-tw)/2:y=h-200",
             "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(out)])


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=HERE / "out")
    ap.add_argument("--edl", type=Path, default=HERE / "ep01_edl.json")
    ap.add_argument("--placeholders", action="store_true")
    ap.add_argument("--no-grain", action="store_true")
    a = ap.parse_args()

    edl = json.loads(a.edl.read_text())
    FPS, W, H = edl["fps"], edl["width"], edl["height"]
    out, clips = a.out.resolve(), a.clips.resolve()
    if a.placeholders:
        make_placeholders(clips)
    work = out / "work"
    for p in (out, work, out / "cards", out / "stems"):
        p.mkdir(parents=True, exist_ok=True)
    report = []

    # resolve sources
    def src_path(key):
        ref = edl["sources"][key]
        if "/" in ref:
            p = (a.edl.parent / ref).resolve()
            return p if p.exists() else None
        return find(clips, ref, VIDEO_EXT)

    info = {}
    for key in edl["sources"]:
        p = src_path(key)
        if p:
            info[key] = {"path": p, **probe(p)}

    # cards
    cards = {}
    for key, spec in edl["cards"].items():
        p = out / "cards" / f"{key}.png"
        make_card(key, spec, W, H, p)
        cards[key] = p
    write_lut(out / "RideNow_Western.cube")

    # resolve segments, frame-accurate
    f = lambda t: int(round(t * FPS))
    segs, t = [], 0
    for s in edl["segments"]:
        s = dict(s)
        if "card" in s:
            s["kind"], s["frames"] = "card", f(s["dur"])
        else:
            use = s
            if s["src"] not in info and "alt" in s:
                use = s["alt"]
                report.append(f"{s['id']}: {s['src']} missing, used {use['src']} {use['in']}-{use['out']} s")
            if use["src"] not in info:
                sys.exit(f"missing clip for segment {s['id']}: {use['src']} (looked in {clips})")
            src = info[use["src"]]
            i0, i1 = f(use["in"]), f(min(use["out"], src["duration"]))
            if use["out"] > src["duration"] + 0.05:
                report.append(f"{s['id']}: {use['src']} is only {src['duration']:.2f} s, out point clipped")
            s.update(kind="clip", src=use["src"], fin=i0, frames=i1 - i0)
        s["start"] = t
        t += s["frames"]
        segs.append(s)
    total = t
    by_id = {s["id"]: s for s in segs}

    # render each segment to a normalised intermediate
    parts = []
    for n, s in enumerate(segs):
        part = work / f"{n:02d}_{s['id']}.mkv"
        dur = s["frames"] / FPS
        ov = s.get("overlays", [])
        cmd = ["ffmpeg", "-y", "-v", "error"]
        if s["kind"] == "card":
            cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur}", "-i", str(cards[s["card"]]),
                    "-f", "lavfi", "-t", f"{dur}", "-i", "anullsrc=r=48000:cl=stereo"]
            vf = f"[0:v]scale={W}:{H},format=yuv420p,fade=t=in:d=0.3,fade=t=out:st={max(0, dur - 0.3)}:d=0.3[v]" if s["card"] != "black" else f"[0:v]scale={W}:{H},format=yuv420p[v]"
            amap = "1:a"
        else:
            src = info[s["src"]]
            cmd += ["-ss", f"{s['fin'] / FPS:.4f}", "-t", f"{dur:.4f}", "-i", str(src["path"])]
            if not src["has_audio"]:
                cmd += ["-f", "lavfi", "-t", f"{dur}", "-i", "anullsrc=r=48000:cl=stereo"]
            for o in ov:
                cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur}", "-i", str(cards[o["card"]])]
            first_ov = 2 if not src["has_audio"] else 1
            vf = (f"[0:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,format=yuv420p[b0]")
            last = "b0"
            for k, o in enumerate(ov):
                a0, a1 = o["at"], o["at"] + o["dur"]
                vf += (f";[{first_ov + k}:v]format=rgba,fade=t=in:st={a0}:d=0.4:alpha=1,fade=t=out:st={a1 - 0.4}:d=0.4:alpha=1[o{k}]"
                       f";[{last}][o{k}]overlay=0:0:enable='between(t,{a0},{a1})'[b{k + 1}]")
                last = f"b{k + 1}"
            vf += f";[{last}]null[v]"
            amap = "1:a" if not src["has_audio"] else "0:a"
        cmd += ["-filter_complex", vf, "-map", "[v]", "-map", amap, "-frames:v", str(s["frames"]),
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", "-af", f"apad,atrim=0:{dur:.4f}", str(part)]
        run(cmd)
        parts.append(part)

    # concat
    lst = work / "list.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = work / "joined.mkv"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined)])

    # subtitles
    def tc(sec, sep=","):
        ms = int(round(sec * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"
    srt = out / "RIDE_NOW_EP01.srt"
    with open(srt, "w") as fh:
        for k, sub in enumerate(edl["subtitles"], 1):
            st = by_id[sub["anchor"]]["start"] / FPS + sub["at"]
            fh.write(f"{k}\n{tc(st)} --> {tc(st + sub['dur'])}\n{sub['text']}\n\n")

    # audio: production stem + voice-over stem + mix
    prod = out / "stems" / "production.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(joined), "-map", "0:a", "-c:a", "pcm_s24le", str(prod)])
    vo_inputs = []
    for v in edl.get("voiceover", []):
        p = find(clips, v["file"], AUDIO_EXT)
        if p:
            st = by_id[v["anchor"]]["start"] / FPS + v["at"]
            vo_inputs.append((p, st, v.get("gain_db", 0)))
            report.append(f"voice-over {v['file']} placed at {st:.2f} s")
        else:
            report.append(f"voice-over {v['file']}: not recorded yet ({v['note']})")
    mix_in = str(prod)
    if vo_inputs:
        vo = out / "stems" / "voiceover.wav"
        cmd = ["ffmpeg", "-y", "-v", "error"]
        for p, _, _ in vo_inputs:
            cmd += ["-i", str(p)]
        fc = ";".join(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(st * 1000)}:all=1[v{i}]"
                      for i, (_, st, g) in enumerate(vo_inputs))
        fc += ";" + "".join(f"[v{i}]" for i in range(len(vo_inputs))) + f"amix=inputs={len(vo_inputs)}:normalize=0,apad,atrim=0:{total / FPS:.4f}[a]"
        run(cmd + ["-filter_complex", fc, "-map", "[a]", "-c:a", "pcm_s24le", str(vo)])
        # duck production audio under the voice-over
        mix = work / "mix.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(prod), "-i", str(vo), "-filter_complex",
             "[0:a][1:a]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=400[d];[d][1:a]amix=inputs=2:normalize=0[a]",
             "-map", "[a]", "-c:a", "pcm_s24le", str(mix)])
        mix_in = str(mix)

    # grade + finish
    lut = out / "RideNow_Western.cube"
    grain = "" if a.no_grain else ",noise=alls=5:allf=t"
    base_vf = f"lut3d='{lut}'{grain},fade=t=out:st={total / FPS - 1.0:.3f}:d=1.0"
    sub_style = ("FontName=Source Serif 4,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H80000000,"
                 "BorderStyle=1,Outline=1,Shadow=1,MarginV=38")
    for name, vf in (("RIDE_NOW_EP01_clean.mp4", base_vf),
                     ("RIDE_NOW_EP01.mp4", base_vf + f",subtitles='{srt}':fontsdir='{FONTS}':force_style='{sub_style}'")):
        run(["ffmpeg", "-y", "-v", "error", "-i", str(joined), "-i", mix_in, "-map", "0:v", "-map", "1:a",
             "-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
             "-movflags", "+faststart", "-c:a", "aac", "-b:a", "320k", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
             str(out / name)])

    write_fcpxml(out / "RIDE_NOW_EP01.fcpxml", segs, info, cards, FPS, W, H, total)

    lines = [f"Running time: {total / FPS:.1f} s ({int(total / FPS) // 60}:{int(total / FPS) % 60:02d})",
             f"The ford (D1 shot 2) lands at {(by_id['d1']['start'] / FPS + 6):.1f} s", ""]
    lines += [f"{s['start'] / FPS:7.2f}  {s['id']:<11} {s.get('src', s.get('card')):<9} {s['frames'] / FPS:5.2f} s  {s.get('note', '')}" for s in segs]
    lines += ["", *report]
    (out / "cut_report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    shutil.rmtree(work, ignore_errors=True)


def write_fcpxml(path, segs, info, cards, FPS, W, H, total):
    from xml.sax.saxutils import quoteattr as q
    r = lambda frames: f"{frames * 100}/{FPS * 100}s"
    res = [f'<format id="fmt" name="FFVideoFormat{H}p{FPS}" frameDuration="100/{FPS * 100}s" width="{W}" height="{H}"/>',
           '<format id="still" name="FFVideoFormatRateUndefined" width="1920" height="1080"/>']
    for key, v in info.items():
        res.append(f'<asset id="a_{key}" name={q(key)} start="0s" duration="{r(int(v["duration"] * FPS))}" hasVideo="1" '
                   f'hasAudio="{1 if v["has_audio"] else 0}" format="fmt" audioSources="1" audioChannels="2" audioRate="48000">'
                   f'<media-rep kind="original-media" src={q(v["path"].as_uri())}/></asset>')
    for key, p in cards.items():
        res.append(f'<asset id="c_{key}" name={q(key)} start="0s" duration="0s" hasVideo="1" format="still">'
                   f'<media-rep kind="original-media" src={q(p.as_uri())}/></asset>')
    spine = []
    for s in segs:
        conn = []
        for o in s.get("overlays", []):
            base = s["fin"] if s["kind"] == "clip" else 0
            conn.append(f'<video ref="c_{o["card"]}" lane="1" name={q(o["card"])} offset="{r(base + int(o["at"] * FPS))}" '
                        f'duration="{r(int(o["dur"] * FPS))}" start="0s"/>')
        if s["kind"] == "card":
            conn.append(f'<video ref="c_{s["card"]}" lane="1" name={q(s["card"])} offset="0s" duration="{r(s["frames"])}" start="0s"/>')
            spine.append(f'<gap name={q(s["id"])} offset="{r(s["start"])}" start="0s" duration="{r(s["frames"])}">{"".join(conn)}</gap>')
        else:
            spine.append(f'<asset-clip ref="a_{s["src"]}" name={q(s["id"])} offset="{r(s["start"])}" start="{r(s["fin"])}" '
                         f'duration="{r(s["frames"])}" tcFormat="NDF">{"".join(conn)}</asset-clip>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n<fcpxml version="1.10">\n<resources>\n'
           + "\n".join(res) + '\n</resources>\n<library>\n<event name="Ride Now EP01">\n'
           f'<project name="RIDE NOW EP01 cut 1">\n<sequence format="fmt" duration="{r(total)}" tcStart="0s" tcFormat="NDF" audioLayout="stereo" audioRate="48k">\n<spine>\n'
           + "\n".join(spine) + "\n</spine>\n</sequence>\n</project>\n</event>\n</library>\n</fcpxml>\n")
    Path(path).write_text(xml)


if __name__ == "__main__":
    main()
