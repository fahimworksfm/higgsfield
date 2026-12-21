# Ride Now: reference kit

Make these stills once, then attach only what each clip shows (about 6 references at most per clip).
Model: **Nano Banana Pro** on Higgsfield, or Nano Banana in Gemini. Aspect 16:9 for everything except the costume sheets (9:16).
Rule for every image: one subject, one face (or none), plain and well lit. Check each result before saving.

---

## 1. Characters in costume (most important)

For each character make **4 images**: front, side, back, face close-up. Upload their two face references first: the portrait from `Cast/<Name>/` and `Cast/<Name>/split/<Name>_front.jpg`. Where listed, also upload a costume frame from the scenes.

Then create a new Element for each, named **"<Name> (Ride Now)"**, with the 4 images plus the original portrait. Use these Elements for every Ride Now clip.

### How to make the 4 views
Paste the character's prompt below as it is for the **front** view. For the other views, replace the first sentence ("Full-body studio photo… facing the camera") with:
- **Side:** `Full-body studio photo of @Name standing in a three-quarter view, body turned 45 degrees to the right, looking slightly off camera, arms relaxed.`
- **Back:** `Full-body studio photo of @Name standing with his back to the camera, arms relaxed, head facing away.`
- **Close-up:** `Head-and-shoulders studio portrait of @Name facing the camera, mouth closed, calm expression.`

### Fahim
Extra reference: `scene1_frames/s1_camp_two_shot_clean.jpg` (costume).
```
Image 1 and image 2 are @Fahim. Image 3 shows his costume. Full-body studio photo of @Fahim standing straight, facing the camera, arms relaxed at his sides, calm composed expression. He wears an 1899 frontier costume: a weathered, knee-length brown canvas duster coat worn open, a grey tweed waistcoat over a cream button-front henley shirt, dark brown wool trousers, worn brown leather boots, a plain brown leather belt, and a black flat-brim hat. Plain light grey seamless studio background, soft even studio lighting, whole body in frame from head to boots, sharp focus, photorealistic. Only one person in the image.
```

### Udoy
Extra reference: `scene2_frames/s2_take1_udoy_lookup_clean.jpg` (face, glasses, costume).
```
Image 1 and image 2 are @Udoy. Image 3 shows his costume and glasses. Full-body studio photo of @Udoy standing straight, facing the camera, arms relaxed at his sides, thoughtful expression, wearing his glasses. He wears an 1899 frontier costume: a dark brown tweed three-piece suit (jacket, waistcoat and trousers), a cream collarless shirt, worn brown leather ankle boots, and no hat. Plain light grey seamless studio background, soft even studio lighting, whole body in frame from head to boots, sharp focus, photorealistic. Only one person in the image.
```

### Rakib
Extra reference: `scene2_frames/s2_take1_rakib_line1_clean.jpg` (costume).
```
Image 1 and image 2 are @Rakib. Image 3 shows his costume. Full-body studio photo of @Rakib standing straight, facing the camera, arms relaxed at his sides, tough serious expression. He wears an 1899 frontier costume: a black wool coat worn open over a maroon shirt and a maroon waistcoat, a dark red bandana tied at his neck, dark trousers, scuffed black leather boots, a plain brown leather belt; NO HAT (his own short black hair, swept back, short on the sides). Plain light grey seamless studio background, soft even studio lighting, whole body in frame from head to boots, sharp focus, photorealistic. Only one person in the image.
```

### Mizan
Extra reference (optional): a clean frame of Mizan from your scene 3 result.
```
Image 1 and image 2 are @Mizan. Full-body studio photo of @Mizan standing straight, facing the camera, hands clasped calmly in front of him, composed, faintly smiling. He has a long full black beard. He wears an 1899 frontier costume: a knee-length pale grey frock coat, a black waistcoat, a white shirt with a black string tie, charcoal trousers, polished black boots, and a light grey wide-brim hat. Plain light grey seamless studio background, soft even studio lighting, whole body in frame from head to boots, sharp focus, photorealistic. Only one person in the image.
```

### Sumit
```
Image 1 and image 2 are @Sumit. Full-body studio photo of @Sumit standing straight, facing the camera, one hand resting in his trouser pocket, polished and confident, a small smile. He wears an 1899 gentleman's costume: a sharp black three-piece suit, a white wing-collar shirt, a black silk cravat, a gold pocket-watch chain across the waistcoat, polished black shoes, and a black bowler hat. Plain light grey seamless studio background, soft even studio lighting, whole body in frame from hat to shoes, sharp focus, photorealistic. Only one person in the image.
```

**Check each image:** the face matches the real person; Udoy has his glasses and no hat; Mizan has his long beard; the costume matches the text exactly; nothing extra (no gun belt or holster, no second person).

---

## 2. Horses

One side-view image each. Extra reference: `scene1_frames/s1_ride_away_clean.jpg` for Fahim's and Udoy's horses.
```
Full side view of a single saddled horse standing still, facing left, whole horse in frame from ears to hooves, no rider, no people. [HORSE]. Open grassland, overcast soft daylight, plain blurred background, sharp focus, photorealistic, 16:9.
```
Replace `[HORSE]` with:
- **Fahim's:** `A very dark brown, almost black horse with a worn brown leather saddle and bridle and a rolled grey blanket tied behind the saddle`
- **Udoy's:** `A chestnut brown horse with a lighter brown leather saddle and bridle and a canvas saddlebag`
- **Rakib's:** `A black-and-white paint horse with large black and white patches, a black leather saddle and bridle`
- **Mizan's:** `A pure white horse with a polished black leather saddle and bridle trimmed with small silver studs`

Save as `props/horse_fahim.jpg`, `horse_udoy.jpg`, `horse_rakib.jpg`, `horse_mizan.jpg`. Optionally make each an Element (category: Object).

---

## 3. Props

### The journal
```
A single worn brown leather journal with a leather strap, lying closed on a rough wooden table, 1899, the leather scuffed and darkened at the corners. Beside it, the same journal shown open: yellowed pages filled with neat handwritten columns of numbers and names in brown ink. No people, no hands. Soft warm lantern light from the left, dark background, sharp focus, photorealistic, 16:9.
```
Save as `props/journal.jpg`.

### The wanted poster
Already made: `props/wanted_poster_udoy.jpg`.

---

## 4. Location: the mission courtyard (scene 4, and later)

Two empty plates. Make the front first, then upload it as Image 1 for the reverse.

**Front**
```
Empty courtyard of an abandoned adobe Spanish mission at night, 1899 American frontier. Wide shot at eye level. A bonfire burns in the centre on bare dirt. Behind it, a crumbling adobe wall with three arched doorways, an iron lantern hanging in each arch glowing warm. A single wooden crate on the left of the fire. A sky full of stars above the wall. No people, no horses. Roger Deakins night look, bonfire and lanterns as the only warm light against deep blue moonlight, 35mm film grain, photorealistic, 16:9.
```

**Reverse (camera turned 180°)**
```
Same courtyard as image 1, same night and lighting, camera turned 180 degrees to face the other way. The open mission gateway, a broken wooden gate hanging off its hinges, and beyond it a dark ridge rising against the starry sky. The bonfire glow lights the ground in the foreground from behind the camera. Horses tied along the inside wall, no people. Roger Deakins night look, 35mm film grain, photorealistic, 16:9.
```
Save as `locations/mission_front.jpg` and `locations/mission_reverse.jpg`. Optionally make a Location Element, "Mission (Ride Now)".

---

## Using the kit in a clip
- Characters seen → their "(Ride Now)" Element.
- Location → its plate, only if the clip is there.
- Prop or horse → only if visible in that clip.
- About 6 references at most per clip.

---

## Kit for Episodes 6–9 (added 19 Dec 2026)
Locations in Cinema Studio **Soul Location** (free, "Ride Now" colour preset, Anamorphic, **4:3**), except the mission at dawn, which is a Gemini edit of the Scene 4 frames so it stays the same building. Horses in Soul too. Each becomes an Element: locations `loc_…`, horses `prop_horse-…`. Full prompts are in the chat of 19 Dec 2026 and below.

| Element | Made from |
|---|---|
| `loc_misson-dawn` | Gemini edit of `scene4_frames/scene4_courtyard_take?` and `scene4_ridge_take?` |
| `loc_church-exterior`, `loc_church-interior` | Soul Location |
| `loc_river-people-camp` | Soul Location |
| `loc_town-street`, `loc_saloon` | Soul Location |
| `loc_train-plain` | Soul Location |
| `prop_mizan-s-horse` white · `prop_rosa-s-horse` palomino · `prop_elijah-s-horse` grey · `prop_joseph-s-horse` spotted grey pony · `prop_tara-s-horse` liver chestnut with flaxen mane · `prop_cutter-s-horse` black with white blaze · `prop_mateo-s-horse` dark bay · `prop_luis-s-horse` chestnut with white socks | Soul, one full side view each |
