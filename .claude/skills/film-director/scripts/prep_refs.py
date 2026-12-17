"""Build Higgsfield-style prepared character references.

Layout: [front full body, face blanked | back full body | portrait].
Only one visible face per image (the portrait).
Usage: python prep_refs.py <src_dir> <out_dir>
Needs: pip install "opencv-python-headless<5" pillow numpy
Input: <Name>_Full_Body.jpg (front | side | back sheet) and <Name>_*Portrait*.jpg
"""
import sys, glob, os
import cv2
import numpy as np
from PIL import Image, ImageDraw

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def face_box(pil):
    g = cv2.cvtColor(np.array(pil.convert("RGB")), cv2.COLOR_RGB2GRAY)
    f = casc.detectMultiScale(g, 1.1, 6, minSize=(40, 40))
    if len(f) == 0:
        return None
    return max(f, key=lambda r: r[2] * r[3])

for sheet in sorted(glob.glob(os.path.join(src, "*_Full_Body.jpg"))):
    name = os.path.basename(sheet).split("_")[0]
    portrait = (glob.glob(os.path.join(src, f"{name}_*Portrait*.jpg")) or [None])[0]
    im = Image.open(sheet).convert("RGB")
    w, h = im.size
    pw = w // 3
    front = im.crop((0, 0, pw, h))
    back = im.crop((2 * pw, 0, 3 * pw, h))
    fb = face_box(front)
    if fb is None:
        print(name, "NO FACE FOUND in front view"); continue
    x, y, fw, fh = fb
    d = ImageDraw.Draw(front)
    # blank the face (brow to chin), keep hair visible like the Higgsfield example
    d.ellipse((x - fw * 0.05, y + fh * 0.12, x + fw * 1.05, y + fh * 1.12), fill=(245, 245, 245))
    p = Image.open(portrait).convert("RGB")
    pb = face_box(p)
    cx = (pb[0] + pb[2] / 2) if pb is not None else p.width / 2
    ph = p.height
    cw = int(ph * pw / h)
    left = int(min(max(cx - cw / 2, 0), p.width - cw))
    pc = p.crop((left, 0, left + cw, ph)).resize((pw, h))
    sheet_out = Image.new("RGB", (pw * 3, h), "white")
    for i, panel in enumerate((front, back, pc)):
        sheet_out.paste(panel, (i * pw, 0))
    dst = os.path.join(out, f"{name}_Prepared_Reference.jpg")
    sheet_out.save(dst, quality=93)
    print(name, "face", fb, "->", dst)
