"""LUT for Udoy's laugh (clip 1C, teal) so it sits in Episode 1's warm grey creek. python3 mklaugh.py OUTDIR"""
import re, sys, os
import numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mklut.py")).read()
exec(src[:src.index("def make(")])
L, a, b = tolab(P)
h = np.degrees(np.arctan2(b, a)) % 360; C = np.hypot(a, b)
k = ss(h, 180, 200) * (1 - ss(h, 295, 325))          # teal and blue: rock, hair, haze. The green gamchha stays.
rock = k * ss(C, 2.5, 7)                              # rock has real colour in it, the suit almost none
L2 = L + rock * (8 * ss(L, 3, 16) + 14 * ss(L, 10, 30)) * (1 - ss(L, 55, 80))
L2 = L2 + 4 * ss(L, 5, 24) * (1 - ss(L, 60, 95)) * (1 - rock)
ta, tb = -.3 + 0 * L, 3.0 + 13.0 * ss(L, 8, 36)       # the creek's own stone: warm olive grey
a2 = a * (1 - k) + ta * k; b2 = b * (1 - k) + (tb * rock + 3.0 * (1 - rock)) * k
skin = ss(h, 15, 30) * (1 - ss(h, 85, 105))
b2 = b2 + skin * (2.0 + 11 * ss(L, 15, 55)); a2 = a2 + skin * 1.0 * ss(L, 15, 50)
b2 = b2 + 4.0 * (1 - k) * (1 - skin)                 # late, warm light on everything else
q = torgb(L2, a2, b2)
with open(os.path.join(sys.argv[1], "laugh.cube"), "w") as f:
    f.write(f"LUT_3D_SIZE {N}\n"); np.savetxt(f, q, "%.6f")
