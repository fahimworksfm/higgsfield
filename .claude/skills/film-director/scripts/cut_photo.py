"""Crop panels from a storyboard page with dark gutters and captions. Usage: cut_photo.py page.jpg outdir prefix"""
import sys
from PIL import Image
import numpy as np
page, outdir, prefix = sys.argv[1:4]
im = Image.open(page).convert("RGB"); g = np.asarray(im.convert("L")).astype(int)
H, W = g.shape
def runs(mask, minlen):
    out=[]; s=None
    for i,v in enumerate(list(mask)+[False]):
        if v and s is None: s=i
        if not v and s is not None:
            if i-s >= minlen: out.append((s,i))
            s=None
    return out
# image content = pixels that are not near-black and not isolated text; use local variance proxy: non-dark fraction
def flat(a, axis):  # gutter = uniform and dark along the line
    return (a.std(axis=axis) < 6) & (a.mean(axis=axis) < 45)
cols = runs(~flat(g, 0), 150)
panels=[]
for ci,(x0,x1) in enumerate(cols):
    rows = runs(~flat(g[:, x0:x1], 1), 70)
    for ri,(y0,y1) in enumerate(rows):
        cc = runs(~flat(g[y0:y1, x0:x1], 0), 100)
        l = x0 + cc[0][0] if cc else x0; r = x0 + cc[-1][1] if cc else x1
        panels.append((ri, ci, l, y0, r, y1))
panels.sort(key=lambda p:(p[0], p[1]))
for k,(ri,ci,l,t,r,b) in enumerate(panels,1):
    im.crop((l+2,t+2,r-2,b-2)).save(f"{outdir}/{prefix}_{k:02d}.png")
print(prefix, len(panels), sorted(set((r-l)//10*10 for *_,l,t,r,b in panels)), sorted(set((b-t)//10*10 for *_,l,t,r,b in panels)))
