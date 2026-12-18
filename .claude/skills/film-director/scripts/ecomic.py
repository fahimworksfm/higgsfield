"""Build the Ride Now Season 1 e-comic as PDF and CBZ from the sketch pages.
Usage: ecomic.py <pages_dir> <panels_dir> <fonts_dir> <out_dir>"""
import sys, zipfile, textwrap
from PIL import Image, ImageDraw, ImageFont

pages_dir, panels_dir, fonts_dir, out_dir = sys.argv[1:5]
W, H = 1800, 1200
INK, PAPER, CREAM, DARK, ACC = (34, 22, 13), (243, 236, 222), (238, 226, 200), (18, 15, 12), (140, 110, 70)
F = lambda n, s: ImageFont.truetype(f"{fonts_dir}/{n}", s)
rye, pf, pfi, fr = (lambda s: F("Rye.ttf", s)), (lambda s: F("Playfair.ttf", s)), (lambda s: F("Playfair-Italic.ttf", s)), (lambda s: F("Franklin.ttf", s))

EPS = [
 (1, "Ride Now", "Twelve years after a job went wrong, Fahim burns a wanted poster with Udoy's face on it. They have until sundown. A river chase, a lasso, a canyon, and a whistle from the rim."),
 (2, "The Pass", "Rakib brings down half a canyon wall to save them, and an old wound between brothers opens. Thirty riders. A white horse."),
 (3, "Sundown", "Mizan, the only Sylheti among them, waits in the golden valley. Rakib fights Cutter in the dust. Udoy rides away to close the book."),
 (4, "The Bait", "At a ruined mission, the railroad's Colonel Pierce makes his claim, Sumit reads twelve years of numbers, and one page quietly disappears."),
 (5, "The Kid", "A fight in the dark on the ridge, and the little brother they left behind climbs into the moonlight carrying the truth."),
 (6, "Rosa", "A horse ranch, an old almost-love, a Buffalo Soldier, a drunk doctor, and a stampede that proves who the Ledger Boys are."),
 (7, "Dawn", "One rider at the mission gate. One torn page. Mizan's own men turn on him, and the courtyard erupts."),
 (8, "Red Creek", "The money was never buried. Brother fights brother in a church full of widows' letters."),
 (9, "The Last Ride", "One last job on Pierce's payroll train, for 1887. Then eight riders on a ridge, and a new poster on a wall."),
]
CAST = [
 ("THE LEDGER BOYS", [("Fahim", "Chittagong", "The leader. Calm, few words."), ("Udoy", "Chittagong", "Keeper of the ledger."),
   ("Rakib", "Dhaka", "Enforcer. Loyal, short fuse."), ("Apurbo", "Dhaka", "The little brother left behind."),
   ("Sumit", "Dhaka", "Mizan's lawyer, until he isn't."), ("Rosa Delgado", "", "Horse trader. Hides them."),
   ("Elijah Stone", "", "Ex-cavalry. Best tracker alive."), ("Doc Whitlock", "", "Disgraced surgeon.")]),
 ("THE RAILROAD RIDERS", [("Mizan", "Sylhet", "Their old leader."), ("Cutter", "", "Mizan's right hand."),
   ("Mateo & Luis Ortega", "", "Hired riders.")]),
 ("ABOVE AND OUTSIDE", [("Col. Harlan Pierce", "", "The railroad."), ("Agnes Beaumont", "", "Pinkerton detective."),
   ("Joseph Two Rivers", "", "The River People.")]),
]

def page(bg=PAPER):
    im = Image.new("RGB", (W, H), bg); return im, ImageDraw.Draw(im)

def centred(d, y, text, font, fill):
    w = d.textlength(text, font=font); d.text(((W - w) / 2, y), text, font=font, fill=fill)

def wrap(d, x, y, text, font, fill, width_chars, lead=1.45):
    for line in textwrap.wrap(text, width_chars):
        d.text((x, y), line, font=font, fill=fill); y += font.size * lead
    return y

out = []
# cover
im, d = page(DARK)
art = Image.open(f"{panels_dir}/EP1_02.png").convert("RGB"); aw = 1500; art = art.resize((aw, int(art.height * aw / art.width)), Image.LANCZOS)
im.paste(art, ((W - aw) // 2, 330))
centred(d, 90, "RIDE NOW", rye(190), CREAM)
centred(d, 330 + art.height + 50, "Season 1 · Two Flags", pfi(60), CREAM)
centred(d, H - 110, "Created by Fahim Alam", fr(34), (190, 175, 150))
out.append(im)
# foreword
im, d = page(DARK)
lines = ["In the late 1800s and early 1900s, Bengali peddlers", "and seamen made their way to America.", "",
         "Many settled into Black communities", "from New Orleans to Harlem.", "",
         "Their story was almost forgotten.", "This one is imagined."]
y = 330
for l in lines:
    if l: centred(d, y, l, pf(52), CREAM)
    y += 72
centred(d, H - 150, "Further reading: Vivek Bald, Bengali Harlem and the Lost Histories of South Asian America (2013)", fr(26), (170, 155, 130))
out.append(im)
# cast
im, d = page()
d.text((110, 80), "The cast", font=rye(96), fill=INK)
d.text((110, 200), "1899. Two gangs born from one crew of Bengali brothers, and the railroad above them both.", font=pfi(36), fill=ACC)
x, y = 110, 300
for gi, (group, people) in enumerate(CAST):
    if gi == 1: x, y = 1000, 300
    d.text((x, y), group, font=fr(30), fill=ACC); y += 56
    for name, origin, line in people:
        d.text((x, y), name, font=pf(40), fill=INK)
        if origin:
            nw = d.textlength(name, font=pf(40)); d.text((x + nw + 16, y + 10), origin, font=pfi(28), fill=ACC)
        y += 46; d.text((x, y), line, font=fr(28), fill=(80, 65, 50)); y += 50
    y += 30
out.append(im)
# episodes
for n, title, blurb in EPS:
    im, d = page(DARK)
    centred(d, 360, f"EPISODE {n}", fr(44), (190, 175, 150))
    centred(d, 430, title, rye(150), CREAM)
    for k, line in enumerate(textwrap.wrap(blurb, 60)):
        centred(d, 660 + k * 62, line, pfi(42), CREAM)
    out.append(im)
    pg = Image.open(f"{pages_dir}/EP{n}.jpg").convert("RGB")
    sc = min((W - 80) / pg.width, (H - 80) / pg.height)
    pg = pg.resize((int(pg.width * sc), int(pg.height * sc)), Image.LANCZOS)
    im, d = page((250, 248, 242)); im.paste(pg, ((W - pg.width) // 2, (H - pg.height) // 2))
    d.text((40, H - 34), f"RIDE NOW · Episode {n}: {title}", font=fr(20), fill=(150, 140, 125))
    out.append(im)
# credits
im, d = page(DARK)
centred(d, 300, "RIDE NOW", rye(120), CREAM)
centred(d, 450, "Season 1 · Two Flags", pfi(48), CREAM)
for k, line in enumerate(["Created by Fahim Alam", "Starring Fahim, Udoy, Rakib, Mizan, Sumit and Apurbo",
                          "Storyboards made with AI tools (Nano Banana / Gemini)", "To be continued in Season 2."]):
    centred(d, 600 + k * 70, line, fr(34), (200, 188, 165))
out.append(im)

pdf = f"{out_dir}/RideNow_Season1_ecomic.pdf"
out[0].save(pdf, save_all=True, append_images=out[1:], resolution=150, quality=88)
cbz = f"{out_dir}/RideNow_Season1_ecomic.cbz"
with zipfile.ZipFile(cbz, "w", zipfile.ZIP_STORED) as z:
    for i, p in enumerate(out, 1):
        path = f"{out_dir}/_p{i:03d}.jpg"; p.save(path, quality=88); z.write(path, f"{i:03d}.jpg")
print(len(out), "pages")
