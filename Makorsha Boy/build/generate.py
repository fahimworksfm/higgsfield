"""Builds the shot list, prompts, storyboards and dialogue sheet from bible.py + shots.py. Run: python3 generate.py"""
import re,csv,collections,pathlib
from bible import *; from shots import SHOTS
OUT=pathlib.Path(__file__).resolve().parent.parent
SC={"00":"Cold open","01":"Hill street","B1":"Breather: Hillside at night","02":"Dinner","03":"The spider","04":"Best night ever","05":"Upside down","05A":"One bathroom","06":"Three tests","06A":"First flight","07":"Lunch with June","B2":"Breather: dusk","08":"The choice","09":"The cast","09A":"The toolbox","10":"The black line","11":"Making up for it","11A":"The snowman","11B":"Right above you","12":"Boot prints","12A":"The van in the rain","13":"The same choice","B3":"Breather: one gap in the shoes","14":"Suraya in the rain","15":"Where were you?!","15A":"No more up","16":"Give me half","B4":"Breather: ice","17":"Top of the hill","18":"The mask on the door","19":"The catch","20":"Room for two more","B5":"Breather: the morning after","21":"I know a guy","21A":"The boiler room","22":"Warm","23":"Eight minutes","23A":"The last swing","24":"Credits scenes"}
CHAP={"00":"CHAPTER ONE: THE BITE","05A":"CHAPTER TWO: NOT MY PROBLEM","09A":"CHAPTER THREE: WHERE WERE YOU?!","16":"CHAPTER FOUR: GIVE ME HALF","B5":"CHAPTER FIVE: EIGHT","24":"CREDITS"}
ORD=list(SC)
MODEL={"S":"Seedance 2.5","A":"Kling 4.0","B":"Happy Wan"}
COST={"S":35,"A":18.75,"B":10}
sc=lambda s:s['id'].split('-')[0]
MASKED={"O_HERO"}
KEY={"OZIL":"O_","FAHIM":"F","SURAYA":"S","SAFURA":"SF","NANA":"N","PRUITT":"P","TEDDY":"T","JUNE":"J","MRS. CHEN":"C"}
def onscreen(s,who,vo):
    return not vo and any(w==KEY[who] or w.startswith(KEY[who] if KEY[who].endswith('_') else KEY[who]+'_') for w in s['who'])
def lipsync(s): return [d for d in s['say'] if onscreen(s,d[0],d[2]) and not (d[0]=="OZIL" and "O_HERO" in s['who'])]
def fn(s,i,d): return f"S{s['id']}_{d[0].lower().replace('. ','_').replace(' ','_')}{'' if len(s['say'])==1 else '_'+str(i+1)}.mp3"
def refs(s):
    r=[CH[w][2] for w in s['who']]+[s['loc']]+s['props']
    if sc(s)=='19' and s['id'] in ('19-04',): r=[x if x!='L13' else 'L13_web' for x in r]
    return list(dict.fromkeys(r))
def people(s):
    if s['ppl']: return s['ppl']
    n=len([w for w in s['who'] if w!="AAT"])
    return {0:"No people.",1:"Only one person in the frame.",2:"Exactly two people in the frame."}[n]
def still(s):
    rf=refs(s); im="; ".join(f"image {i+1} is {('the design of '+CH[[w for w in s['who'] if CH[w][2]==x][0]][0]) if x.startswith('C') else ('the location' if x.startswith('L') else 'the prop')}" for i,x in enumerate(rf))
    cl=" ".join(CH[w][1]+"." for w in s['who']); t,d,l=LOC[s['loc']]
    pr=" ".join("Prop: "+PROPS[p]+"." for p in s['props'])
    return (f"{im[0].upper()+im[1:]}. {STYLE}. {s['size']} shot. {s['still']}. {cl} {pr} Location: {d}. Light: {l}. {people(s)} "
            f"Match the materials, colour and lighting of the location image exactly. {NEG}").replace("  "," ")
def motion(s):
    ls=lipsync(s)
    sp=f" {ls[0][0].title()} speaks, mouth moving naturally, minimal head movement; no one else speaks." if ls else " No one speaks."
    return (f"{s['move']}.{sp} One continuous shot, {gen(s)} seconds. Keep character design, clothing, props and background exactly as in the first frame. "
            f"Stylised 3D animated film, weighty natural movement, 24fps, 16:9. No text.")
gen=lambda s:5 if s['dur']<=5 else 10
TOTAL=sum(s['dur'] for s in SHOTS); mm=lambda t:f"{int(t)//60}:{int(t)%60:02d}"
# ---- checks
err=[]
ids=[s['id'] for s in SHOTS]; assert len(set(ids))==len(ids)
BAN=r"\b(spider-?man|marvel|nini|grandmother|gun|blood|crash|weapon|horror|terror|dead|kill|arrest)\b"
for s in SHOTS:
    if len(s['who'])>2: err.append((s['id'],'>2 characters'))
    for p in (still(s),motion(s)):
        m=re.search(BAN,p,re.I)
        if m: err.append((s['id'],'word',m.group()))
    w=sum(len(re.findall(r"[\w']+",d[1])) for d in s['say'])
    if w/2.5>s['dur']: err.append((s['id'],'line too long'))
    if len(refs(s))>6: err.append((s['id'],'refs>6'))
for a,b in zip(SHOTS,SHOTS[1:]):
    if sc(a)==sc(b) and a['size']==b['size'] and a['who']==b['who'] and a['loc']==b['loc'] and a['who']: err.append((a['id'],b['id'],'same size+subject back to back'))
print("shots",len(SHOTS),"runtime",mm(TOTAL)); print("checks:",err or "clean")
# ---- shot list
o=[f"# Shot list\n\n{len(SHOTS)} shots, {mm(TOTAL)} of picture, average {TOTAL/len(SHOTS):.1f} s. Titles and credits add about 1 minute. Model tier: **S** = action, Seedance 2.5. **A** = hero, Kling 4.0. **B** = Happy Wan. **LS** = needs lip-sync. *Generated from `build/`; edit there, then run `generate.py`.*\n"]
t=0
for n in SC:
    ss=[s for s in SHOTS if sc(s)==n]
    if n in CHAP: o.append(f"\n## {CHAP[n]}\n")
    o.append(f"\n### Scene {n}: {SC[n]} ({mm(sum(s['dur'] for s in ss))}, starts {mm(t)})\n\n| # | Shot | Who | Picture | Dialogue | Sound | Sec | Tier |\n|---|---|---|---|---|---|---|---|")
    for s in ss:
        t+=s['dur']
        dl="<br>".join(f"**{d[0]}{' (off)' if d[2] else ''}:** {d[1]}" for d in s['say'])
        o.append(f"| {s['id']} | {s['size']} | {', '.join(CH[w][0] for w in s['who']) or '–'} | {s['still']} | {dl} | {s['snd']} | {s['dur']} | {s['tier']}{' LS' if lipsync(s) else ''} |")
(OUT/"04_SHOTLIST.md").write_text("\n".join(o)+"\n")
# ---- shot prompts, one file per chapter
d=OUT/"06_SHOT_PROMPTS"; d.mkdir(exist_ok=True)
for f in d.glob("*.md"): f.unlink()
starts=list(CHAP)
for i,c in enumerate(starts):
    end=starts[i+1] if i+1<len(starts) else None
    o=[f"# {CHAP[c]}: still and motion prompts\n\n**Still:** Nano Banana, 16:9, attach the references in the order listed. **Motion:** image-to-video, the approved still is the start frame, audio off, prompt enhancement off.\n"]
    for s in [s for s in SHOTS if ORD.index(c)<=ORD.index(sc(s))<(ORD.index(end) if end else 999)]:
        o.append(f"\n## {s['id']} · {SC[sc(s)]} · {s['size']} · {s['dur']} s in the edit · {MODEL[s['tier']]}\n\n**References:** {', '.join('`'+x+'`' for x in refs(s))}\n\n**Still**\n```\n{still(s)}\n```\n**Motion** (generate {gen(s)} s)\n```\n{motion(s)}\n```")
        for i2,x in enumerate(s['say']): o.append(f"**{x[0]}{' (off screen)' if x[2] else ''}:** \"{x[1]}\" → `{fn(s,i2,x)}`{' · lip-sync' if x in lipsync(s) else ''}  ")
        if s['snd']: o.append(f"**Sound:** {s['snd']}")
    (d/f"ch{i+1}_{re.sub('[^a-z]+','_',CHAP[c].split(': ')[-1].lower()).strip('_')}.md").write_text("\n".join(o)+"\n")
# ---- storyboards
def short(w): return {"O_HERO":"a tiny boy in a knitted pom-pom balaclava","O_":"a small boy in a hoodie","F_CAST":"a very tall man with one arm in a cast","F":"a very tall man in a parka","S":"a young woman with round glasses and a long braid","SF":"a tiny toddler with two pigtails","N":"a sturdy grandfather with a full grey beard, glasses and a shawl","B":"a moustached man in an apron","P":"a neat smiling man in an overcoat","T":"a tired man in a big pom-pom hat","J":"a small girl in a pom-pom hat","C":"a short older woman in a white coat","BP":"a tall old man in an overcoat","I":"a woman with a clipboard","AAT":"a tiny round spider"}
def desc(w):
    m=short(w)
    for k in (w,w.split('_')[0]+'_',w.split('_')[0]):
        if k in m: return m[k]
SK=[("Ozil","a small 5-year-old boy in a hoodie with a heart patch on the elbow and rain boots"),("Ozil as Makorsha Boy","the same small boy, hoodie hood down, wearing a chunky knitted balaclava with one stripe and a pom-pom on top that covers his head, nose and mouth and shows only his real eyes, no web lines"),("Fahim","a very tall, broad man with short curly hair and a full beard, open parka and tool belt"),("Suraya","a very short slim young woman with big round glasses and one long braid, in a cardigan"),("Safura","a tiny toddler girl with two pigtails sticking straight up, in a sleepsuit"),("Nana","a sturdy grandfather with a full grey beard, glasses and a shawl"),("Mr. Pruitt","a neat, slim, smiling older man in a long overcoat and gloves"),("Teddy and June","a tired man in a big pom-pom hat holding hands with a small girl in a matching small pom-pom hat")]
PG=[SHOTS[k:k+6] for k in range(0,len(SHOTS),6)]; pg=len(PG)
place=lambda s:LOC[{'L04':'L02','L05':'L02'}.get(s['loc'],s['loc'])][0].split(',')[0].lower()
o=["# Pencil storyboards\n\n**How to use:** make the cast page first. Then attach it to **every** page below and paste the block into Nano Banana. Approve all pages before any colour still: fixing a sketch is free, fixing a clip is not.\n\nNo photos are needed here. Real faces come in at the colour stage (`05_REFERENCE_KIT.md`).\n\n**If a page comes out wrong:** ask for one panel at a time: \"Redraw only panel 4: ...\". Upside-down panels are the likeliest to fail.\n\n**Approved:** page 1 (Dec 22, 2026). In the sketch the heart patch is on the wrong arm; colour stills follow `C02`, where it's on his left elbow.\n\n## Page 0: the sketch cast\n```\nA film character line-up page, eight simple figures standing in two rows of four, loose graphite pencil sketches with light grey shading, professional animation storyboard style, no colour. Each figure is full body with a clear, simple silhouette, drawn to scale with each other. Under each figure only a small number 1 to 8, no other text."]
o+=[f"{i+1}: {n}, {d_}." for i,(n,d_) in enumerate(SK)]+["```"]
HL={"L01","L09","L13","L14","L15"}
def prev(p_,q):
    r="Image 2 is the previous storyboard page: match its pencil style, paper and layout, but do not repeat its scenes. " if p_ else ""
    if any(s["loc"] in HL for s in q): r+=f"Image {3 if p_ else 2} is the family's street: their house is the peach-cream one in the middle. "
    return r
for p_,q in enumerate(PG):
    names=list(dict.fromkeys(SC[sc(s)] for s in q))
    o.append(f"\n## Page {p_+1}: {' / '.join(names)} ({q[0]['id']} to {q[-1]['id']})\n```\nImage 1 is the cast: use these exact designs. {prev(p_,q)}A film storyboard page, exactly {len(q)} panels in a two-column grid, each a 16:9 frame with a thin black border and a small number 1 to {len(q)} in the top-left corner. Loose graphite pencil sketches with light grey shading, professional animation storyboard style, no colour, no speech bubbles, no other text. Setting is Queens, New York: low buildings, a flat skyline, no hills or mountains in the distance; residential streets have detached two-storey houses, not shops."+(" The masked boy wears a chunky knitted balaclava with one stripe and a pom-pom on top, only his real eyes showing, no web lines. His hoodie hood is DOWN, and he wears pajama trousers and rain boots. No cape. The small heart patch is on his LEFT elbow." if any("O_HERO" in s["who"] for s in q) else ""))
    for i,s in enumerate(q):
        st=s['still'].split(' Staged upright')[0].split('. Ozil is staged')[0].rstrip('.')
        up=" The boy is upside down, as if gravity were reversed for him." if 'Staged upright' in s['still'] or 'staged upright' in s['still'] else ""
        o.append(f"Panel {i+1} ({place(s)}), {s['size'][0].lower()+s['size'][1:]}: {st}.{up}")
    o.append("```")
(OUT/"07_STORYBOARDS.md").write_text("\n".join(o)+"\n")
# ---- reference kit
o=["# Reference kit\n\nMake these **before any shot still**. 16:9 for everything except character sheets (3:2). Save with the exact file name: every shot prompt refers to it.\n\n## Order\n0. `C00` Ozil's cartoon face: **LOCKED Dec 22, 2026.**\n1. `C01` Ozil until he is perfect. He sets the style for the whole film.\n2. Every other character, with `C01` attached as the **style** reference.\n3. The height chart, then locations, then props.\n\n## Characters\n\n### `C00_ozil_face`: LOCKED\n**Approved by the director, Dec 22, 2026. Don't regenerate it.** The full-size original is the master; keep it backed up outside this public repository. What makes him Ozil: wide full cheeks, soft small chin, calm almond eyes with heavy lids, soft wide eyebrows, button nose, thin closed mouth, ears that stick out, black waves piled on top with short sides. The blue collar is not part of the design.\n\nThe steps below are the record of how he was made. **Ignore them unless he ever has to be rebuilt.**\n\n**Permission:** his parents have said yes. Show them this cartoon face before building on it.\n- Use one sharp, front-facing photo in daylight, relaxed face, **cropped to just his face and hair**.\n- This is the **only** step that uses his photo. Everything after it uses the cartoon, so his real photo isn't uploaded hundreds of times.\n- **Keep the photo out of this repository. It is public.**\n```\nImage 1 is a real 5-year-old boy. Turn him into a character from a 3D animated family film. Likeness is the most important thing: his family must recognise him instantly. Keep his real proportions and exaggerate only slightly. Keep exactly: a wide, full face with very round, chubby cheeks and a soft small chin; calm almond-shaped dark brown eyes with slightly heavy upper eyelids, only a little larger than in the photo; soft, wide, nearly straight eyebrows; a small rounded button nose; a wide mouth with thin lips, closed and relaxed, not smiling; ears that stick out a little; black hair with loose soft waves piled high on top, short and straight at the sides, forehead uncovered; warm light-brown skin with rosy cheeks; a short neck. Do not give him huge round eyes, ringlet curls, brown hair, arched eyebrows, full lips, a slim face or a pointed chin. Style: a fully rendered 3D character model with real volume, soft studio lighting and subtle hand-painted brush texture on the skin and hair. Not a flat 2D illustration, not photorealistic. Two views side by side: front view, and three-quarter view. Head and neck only, plain light grey background. No text.\n```\n**If the likeness is generic,** correct proportions, not details: head shape first, then eyes, then hair. Ask for a rendered 3D model, because *painted* alone drifts to a flat 2D illustration.\n\n**Check:** would his mother say *that's him* straight away? If not, change one thing at a time: *rounder cheeks*, *thicker eyebrows*.\n"]
seen={}
for k,(n,l,r) in CH.items(): seen.setdefault(r,(n,l))
EX={"C01_ozil_home":"Attach `C00_ozil_face`. **Don't attach his photo.**","C02_ozil_hero":"**LOCKED by the director, Dec 25, 2026** (monkey cap). Higgsfield tag: `@char_makorsha_boy`. Don't regenerate it; the prompt below is only the record.","C03_fahim":"Attach `F00_fahim_face` as image 1 and `C01_ozil_home` as image 2.","C04_fahim_cast":"Attach `C03_fahim`."}
FF="### `F00_fahim_face`: Fahim's cartoon face: LOCKED\n**Approved by the director, Dec 22, 2026. Don't regenerate it.** The full-size original is the master. The grey collar is not part of the design. The steps below are only the record of how he was made.\n\nAttach the close-up of the real Fahim as image 1 and `C00_ozil_face` as image 2.\n```\nImage 1 is a real man. Image 2 shows only the 3D rendering style to match; do not copy the boy's features. Turn the man in image 1 into a character from the same 3D animated family film as image 2. Likeness is the most important thing: his family must recognise him instantly. Keep his real proportions and exaggerate only slightly. Keep exactly: a broad, full, squarish face with a strong wide jaw and full cheeks; a high open forehead; thick black tightly wavy hair piled on top, neatly faded short at the sides; strong dark eyebrows, straight and angled slightly down toward the nose; calm dark brown almond eyes set fairly deep, slightly tired and kind; a broad rounded nose; full lips; a full, neat, thick dark brown-black beard joined to a moustache, thinner under the lower lip; medium warm brown skin; a thick strong neck. Expression: relaxed and warm, with the smallest hint of a smile. Do not give him huge round eyes, a slim face, a pointed chin, a thin beard, long hair or lighter skin. Style: a fully rendered 3D character model with real volume, soft studio lighting and subtle hand-painted brush texture on the skin, hair and beard, the same finish as image 2. Not a flat 2D illustration, not photorealistic. Two views side by side: front view, and three-quarter view. Head and neck only, plain light grey background. Only this one man, no boy. No text.\n```\n"
HM="### `H01_photo`: step 1, the right building: DONE\nArchitecture approved Dec 22, 2026, but it came out photographic. It's only the blueprint for step 2; never use it in a shot.\n\nHow it was made:\nAttach the cleaned street photo as image 1 and `C00_ozil_face` as image 2 (style only). **Never put the real address or house number in the film or in this public repository.**\n```\nImage 1 is a real street in Queens, New York. Image 2 shows only the 3D rendering style to match; do not include the boy. Recreate the peach-cream house in the middle of image 1, the one partly hidden by the tree, as a location in a 3D animated family film. Move the camera slightly so the whole house front is clearly visible, with the tree at the right edge. Keep its real architecture exactly: a tall narrow two-storey house with smooth peach-cream stucco walls and tan trim, two small peaked gables on a brown shingle roof, arched fan-topped white windows upstairs with an old air conditioner in one, a peaked porch roof over two side-by-side front doors, a wide three-part white window with an arched top to the right of the doors, stone steps with white iron railings, low pale brick pillars with a curved silver metal gate, and a narrow concrete driveway along its left side. Change only this: the left front door is painted green and has no grille; the right door keeps its white iron grille; the house is a little worn, with hairline cracks, a water stain and one crooked gutter. Keep the neighbours: the pale stone house with the white peaked roof on the left, the light blue and white vinyl-sided houses on the right, overhead wires. The street is in winter: the tree is completely bare. Overcast daylight. Style: smooth rendered 3D forms with real volume and subtle hand-painted texture, only slightly rounded and exaggerated. This is modern New York, not a fairy-tale or European village: no cobblestones, no chimneys, no lanterns, no crooked walls. No people, no cars. No text, no numbers, no logos. 16:9.\n```\n### `H01_sketch`: step 2, the drawing\nAttach the latest house picture only. Restyling a photo directly keeps its photographic texture; a drawing strips it out.\n```\nRedraw image 1 as a simple cartoon line drawing for an animated film background. Clean black outlines on white paper only: no colour, no shading, no texture. Keep the same layout and camera angle, and the same doors, windows, porch, steps, gate and tree. Simplify and exaggerate everything: fat rounded shapes, slightly crooked walls, oversized windows and doors with only a few thick panes, a big puffy porch roof, roofs with only a few large wavy shingles, stone walls with only about thirty big round stones, fences with fewer, thicker bars, a chunky curling tree, three thick drooping wires. The middle house leans a little and is the star. Remove small clutter: electric meters, pipes, flowers, bushes, bins and background trees. No people, no cars. No text. 16:9.\n```\n### `H01_house`: step 3, the cartoon house (the master; make this before `L01`)\n**LOCKED by the director, Dec 24, 2026. Don't regenerate it.** The full-size original is the master. The prompt below is only the record.\n\nAttach `H01_sketch` as image 1 and `C00_ozil_face` as image 2. **Don't attach any earlier house picture.**\n```\nImage 1 is a line drawing. Image 2 is a character from a 3D animated family film; do not include him. Turn the drawing into a finished 3D animated film set in the same style as the character: follow the drawing's fat, crooked, simplified shapes exactly, and do not make them realistic. Smooth matte surfaces like painted clay, soft hand-painted brush texture, no outlines. Colours: the middle house peach-cream with tan trim and a brown roof, its left door deep green, its right door brown behind a white grille, white railings, pale cream-grey brick pillars, a silver gate; the left house pale grey-cream stone with white trim; the houses on the right soft light blue and white; a plain warm grey sidewalk and road; a bare brown winter tree; dry pale winter grass. Nothing red anywhere. Soft pale winter daylight with gentle shadows and a few puffy clouds. No people, no cars. No text, no numbers. 16:9.\n```\nRed is kept for Ozil's hoodie, so no red brick or red fences here.\n\n### `H01_night`: the same house at night (also use it as `ST1` in the style pack)\nAttach `H01_house`.\n```\nImage 1 is an animated film location: keep the house, neighbours, tree, fences, camera angle and the soft 3D cartoon style exactly identical. Change only the time, the weather and one door. A freezing clear winter night: deep blue sky with a big pale moon, deep blue shadows, a thin dusting of old snow along the edges of the sidewalk, steps and roofs. In the middle house every window is frosted and glows warm amber from inside, with no clear view in; one warm porch lamp glows above the green front door. The houses on both sides are mostly dark, with one or two dim windows. One plain modern black steel street lamp with a curved arm stands at the curb on the left, casting a soft pool of warm light on the sidewalk. The small side door in the driveway is plain tan, so the only green door is the front one. The amber glow of the middle house is the brightest thing in the picture. Nothing red. Not a photograph. No people, no cars. No text, no numbers. 16:9.\n```\n"
HA={"L01":"H01_night","L09":"H01_night","L13":"L01","L14":"L09","L15":"L09"}
for r,(n,l) in seen.items():
    if r=="C03_fahim": o.append(FF)
    lead="Image 1 is the approved cartoon head of this man; keep his face, hair, beard and skin tone identical. Remove the grey collar. Image 2 is the art style only; do not include the boy, but give the man the same smooth, soft skin finish as the boy. " if r=="C03_fahim" else "Image 1 is the character to keep identical. " if r in("C02_ozil_hero","C04_fahim_cast") else "Image 1 is the approved cartoon head of this character; keep his face, hair, proportions, skin and rendering style identical. Remove the blue collar. " if r=="C01_ozil_home" else "Match the art style of image 1; this is a different character. "
    if r=="C03_fahim": l=l.replace("@FAHIM as designed in his character sheet","@FAHIM")
    kind="four views of the same creature: front, side, back, and curled asleep" if r=="C14_aat" else "full-body front view, side view and back view with neutral expression, plus one large face close-up"
    o.append(f"### `{r}`: {n}\n{EX.get(r,'' if r=='C01_ozil_home' else 'Attach `char_ozil` as image 1 (style), and the cropped photo of Nana as image 2 (his face).' if r=='C06_nana' else 'Attach `char_ozil` as style.')}\n```\n{lead}{'Image 2 is a photo of him: keep his likeness, redrawn as a cartoon in the style of image 1; ignore his clothes and the background. ' if r=='C06_nana' else ''}Animated film character model sheet, {kind}, plain light grey background, soft even light. {l}. {STYLE.replace(', 16:9 widescreen frame','').replace('film still','film design')}. No text, no letters, no logos.\n```")
o.append("""### `C15_heights`: height chart
Attach `C01`, `C03`, `C05`, `C06`, `C10`, `C16`.
```
Animated film character line-up on a plain light grey background, standing side by side on one floor line, left to right: a tiny toddler girl with two pigtails, reaching the boy's chest; a 5-year-old girl in a yellow pom-pom hat and a 5-year-old boy in a red hoodie, both the same height; a very short, slim young woman with round glasses, not quite one and a half times the boy's height; a sturdy grandfather with a full grey beard, glasses and a brown shawl, a head taller than her; @FAHIM, almost twice the boy's height, his head well above everyone. Keep every design identical to the attached sheets. Exactly six people. No text, no letters.
```
**Attach `C15_heights` as an extra reference to every shot where Ozil stands beside an adult.**

## Expressions
For Ozil, Fahim and Suraya make one extra sheet each (`C01x`, `C03x`, `C05x`):
```
Image 1 is the character to keep identical. Animated film expression sheet, eight head-and-shoulders views of the same character on plain light grey: calm, delighted, hurt, stubborn, frightened, trying not to cry, tender, asleep. Same clothing in every view. No text, no letters.
```

## Locations
No people in any plate. Pairs marked *reverse* are the two sides of one conversation: attach the first when making the second.
""")
o.append(HM)
for k,(t,d_,l) in LOC.items():
    o.append(f"### `{k}`: {t}\n"+(f"Attach `{HA[k]}`.\n" if k in HA else "")+f"```\n"+("Image 1 is this same house: keep its architecture, doors, railings and colours identical. " if k in HA else "")+f"{STYLE}. Wide establishing view, empty, camera at a child's eye height. {d_[0].upper()+d_[1:]}. Light: {l}. No people. {NEG}\n```")
o.append("""## The web, for the catch
### `L13_web`
Attach `L13` and `P05_web`. Make it once; use it for every wide in scene 19.
```
Image 1 is the location, image 2 is the web material. The same icy street, same camera. A single enormous shining web of thick smooth white threads stretches across the street between the two black steel street lamps, about eight strands meeting at the centre with four rings, glowing softly. No people, no vehicles. No text.
```
## Props
""")
for k,v in PROPS.items(): o.append(f"### `{k}`\n```\n{STYLE}. Single prop on a plain light grey background, three-quarter view, soft even light: {v}. No people, no hands. {NEG}\n```")
(OUT/"05_REFERENCE_KIT.md").write_text("\n".join(o)+"\n")
print("kit:",len(seen)+2+3,"character,",len(LOC)+3,"location,",len(PROPS),"prop")
# ---- dialogue + csv
o=["| File | Speaker | Line | Shot length | Lip-sync |\n|---|---|---|---|---|"]; nl=0; lsn=0; lss=0
for s in SHOTS:
    for i,x in enumerate(s['say']):
        nl+=1; l=x in lipsync(s); o.append(f"| `{fn(s,i,x)}` | {x[0].title()} | {x[1]} | {s['dur']} s | {'yes' if l else 'no, '+('masked' if not x[2] else 'off screen')} |")
    if lipsync(s): lsn+=1; lss+=s['dur']
p=OUT/"08_SOUND.md"; T=p.read_text(); H="### All lines\n"
p.write_text(T[:T.index(H)]+H+"\n".join(o)+"\n"+T[T.index("\n## Music"):])
with open(OUT/"build/edit_list.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow("shot,scene,start,seconds,generate_seconds,tier,characters,location,dialogue,sound,still_done,video_done,approved".split(",")); t=0
    for s in SHOTS: w.writerow([s['id'],SC[sc(s)],mm(t),s['dur'],gen(s),s['tier'],"+".join(CH[w_][0] for w_ in s['who']),s['loc']," / ".join(x[1] for x in s['say']),s['snd'],"","",""]); t+=s['dur']
tot=0
for k in "SAB":
    q=[s for s in SHOTS if s['tier']==k]; u=sum(gen(s)//5 for s in q); tot+=u*COST[k]; print(k,MODEL[k],len(q),"shots",u,"units",u*COST[k],"credits",mm(sum(s['dur'] for s in q)))
print("TOTAL one pass",tot,"+40%",round(tot*1.4),"| pages",pg,"lines",nl,"lipsync",lsn,"sec",lss)
for n in SC: print(n,SC[n],mm(sum(s['dur'] for s in SHOTS if sc(s)==n)),end=" | ")
