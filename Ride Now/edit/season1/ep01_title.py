#!/usr/bin/env python3
"""Ep 1 only. season.py's title_png sets RIDE NOW small above the episode name; this episode IS called Ride Now, so it would print twice.
Writes one single large RIDE NOW in the cache place season.py looks at first. Run before `season.py W 01 picture` (again if work/01 is cleared)."""
import hashlib, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f"{W}/work/01"; os.makedirs(D, exist_ok=True)
F = "/home/user/higgsfield/Ride Now/edit/fonts/Rye-Regular.ttf"; I = (240, 230, 208); T = "RIDE NOW"; tr = 16; y = 420
f = ImageFont.truetype(F, 112); im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
w = sum(d.textlength(c, f) + tr for c in T) - tr; x = 985 - w / 2
for c in T: d.text((x, y), c, font=f, fill=I + (255,), anchor="ls"); x += d.textlength(c, f) + tr
d.line([(925, y + 44), (1045, y + 44)], fill=I + (190,), width=2)
sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(im.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: min(255, int(v * 1.2)))); sh.alpha_composite(im)
o = f"{D}/title_{hashlib.md5(('Ride Now' + '01' + 'center' + '4').encode()).hexdigest()[:8]}.png"; sh.save(o); print(o)
