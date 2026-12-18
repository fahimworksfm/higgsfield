"""Crop storyboard panels by finding the white gutters between them. Usage: cut_panels.py page.jpg outdir prefix"""
import sys
from PIL import Image
import numpy as np
page, outdir, prefix = sys.argv[1:4]
im = Image.open(page).convert("RGB"); g = np.asarray(im.convert("L")).astype(int)
H, W = g.shape; light = g > 195
def runs(mask, minlen):
    out=[]; s=None
    for i,v in enumerate(list(mask)+[False]):
        if v and s is None: s=i
        if not v and s is not None:
            if i-s >= minlen: out.append((s,i))
            s=None
    return out
# columns: non-gutter column runs across the whole page
colbands = runs(light.mean(axis=0) < 0.985, 200)
panels=[]
for ci,(x0,x1) in enumerate(colbands):
    rowbands = runs(light[:, x0:x1].mean(axis=1) < 0.998, 60)
    for ri,(y0,y1) in enumerate(rowbands):
        sub = light[y0:y1, x0:x1]
        cb = runs(sub.mean(axis=0) < 0.985, 150)
        l = x0 + cb[0][0] if cb else x0; r = x0 + cb[-1][1] if cb else x1
        panels.append((ri, ci, l, y0, r, y1))
panels.sort(key=lambda p:(p[0], p[1]))
for k,(ri,ci,l,t,r,b) in enumerate(panels,1):
    im.crop((l+4,t+4,r-4,b-4)).save(f"{outdir}/{prefix}_{k:02d}.png")
print(prefix, len(panels), sorted(set((r-l)//10*10 for _,_,l,t,r,b in panels)), sorted(set((b-t)//10*10 for _,_,l,t,r,b in panels)))
