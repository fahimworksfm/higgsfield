# RIDE NOW: all shot prompts, scenes 2–7

Scene 1 is already shot. Story: `STORY.md`. Sketches: `STORYBOARDS.md`.

## How to read this file
- **[SOUL]** = Higgsfield web app, Soul (free). Prompt enhancement **off**, **no character**, aspect **16:9**. Only for images with no recognisable faces.
- **[NB]** = Gemini, Nano Banana (unlimited). Anything with a face. Upload the listed references **in the order given**, aspect **16:9**.
- **[VIDEO]** = Higgsfield web app, Seedance 2.5 with **Draft ON** (free), Reference mode, audio on, 16:9. Start frame = the clip's first still; references = the clip's second still, the location plate and the characters seen.
- File names in `code` are what to save each result as, and how later prompts refer to it.

## Reference names

### Characters (already set up in Higgsfield and Gemini)
| Name | Costume line (pasted into every prompt) | Horse |
|---|---|---|
| @Fahim | long brown duster coat, grey tweed waistcoat, cream henley shirt, black flat-brim hat | `H_fahim` very dark brown, almost black |
| @Udoy | his glasses, dark brown tweed three-piece suit, cream collarless shirt, no hat | `H_udoy` chestnut brown |
| @Rakib | black wool coat, maroon shirt and waistcoat, dark red bandana at the neck, wide-brim grey felt hat | `H_rakib` black-and-white paint |
| @Mizan | long full black beard, pale grey frock coat, black waistcoat, black string tie, light grey wide-brim hat | `H_mizan` pure white |
| @Sumit | black three-piece suit, white wing collar, black silk cravat, gold watch chain, black bowler hat | `H_sumit` bay with a white blaze |
| @Apurbo | short and slight; faded blue work shirt with rolled sleeves, brown braces, patched brown trousers, worn flat cap, small grey scarf | `H_apurbo` small dun pony |

### Spoken names (spell them like this in any line a video model speaks)
Mizan → **Meezaan**, Fahim → **Faheem**, Udoy → **Oodoy**.

---

## KIT A: Locations [SOUL]

`L2_canyon`
```
A long, deep granite canyon in bright afternoon sun, 1899 American frontier, a shallow clear creek running along the bottom, the trail following the creek straight ahead and opening into a wide sunlit valley in the far distance, tall pines on the rims, deep shade on one wall and hard sun on the other. No people, no horses. Wide shot from creek level. Cinematic natural light, 35mm film grain, photorealistic.
```
`L3_valley_sunset`
```
A wide golden grassland valley at sunset, 1899 American frontier, the sun low on the horizon directly ahead, long shadows across the grass, the narrow mouth of a granite canyon behind the camera on one side, distant mountains. No people, no horses. Warm amber backlight, dust glowing in the air, cinematic, 35mm film grain, photorealistic.
```
`L4_mission_night`
```
Empty courtyard of an abandoned adobe Spanish mission at night, 1899 American frontier. Wide shot at eye level. A bonfire burns in the centre on bare dirt. Behind it, a crumbling adobe wall with three arched doorways, an iron lantern glowing in each arch. A single wooden crate on the left of the fire. A starry sky above the wall. No people, no horses. Bonfire and lanterns as the only warm light against deep blue moonlight, 35mm film grain, photorealistic.
```
`L5_mission_gate_night`
```
The courtyard of an abandoned adobe Spanish mission at night, 1899 American frontier, looking toward its open gateway; a broken wooden gate hangs off its hinges; beyond it a dark ridge rises against a starry sky. Warm bonfire glow on the dirt in the foreground. Horses tied along the inside wall, no people. Deep blue moonlight, 35mm film grain, photorealistic.
```
`L6_ridge_night`
```
A rocky ridge top at night, 1899 American frontier, scattered pines and boulders in silver moonlight, the ground dropping away to a dark valley far below where a small ruined mission glows with firelight. Two saddled horses tied to a pine, one very dark brown and one black-and-white paint. No people. Deep blue moonlight, cinematic night photography, 35mm film grain, photorealistic.
```
`L7_mission_dawn`
```
The courtyard of an abandoned adobe Spanish mission at dawn, 1899 American frontier, the bonfire burnt down to grey smoke, cold blue morning light turning gold where the first sun comes over the wall, mist drifting through the open gateway, three arched doorways, horses saddled along the walls. No people. Cinematic natural light, 35mm film grain, photorealistic.
```
`L8_valley_morning`
```
A wide sunlit valley in clear morning light, 1899 American frontier, golden grass, a long ridge line against a pale blue sky, mountains far away, a dirt trail winding up toward the ridge. No people, no horses. Fresh, open, hopeful light, cinematic, 35mm film grain, photorealistic.
```

## KIT B: Horses [SOUL]
```
Full side view of a single saddled horse standing still on open grassland, facing left, whole horse in frame from ears to hooves, no rider, no people. [HORSE]. 1899 American frontier, overcast soft daylight, softly blurred background, 35mm film grain, photorealistic.
```
- `H_fahim`: A very dark brown, almost black horse with a worn brown leather saddle and bridle and a rolled grey blanket behind the saddle
- `H_udoy`: A chestnut brown horse with a lighter brown leather saddle and bridle and a canvas saddlebag
- `H_rakib`: A black-and-white paint horse with large black and white patches, a black leather saddle and bridle
- `H_mizan`: A pure white horse with a polished black leather saddle and bridle trimmed with small silver studs
- `H_sumit`: A bay horse with a white blaze down its face, a polished dark leather saddle and bridle
- `H_apurbo`: A small dun pony with a dark mane, a plain worn saddle and a rope bridle

## KIT C: Props
`P_journal` [SOUL]
```
A single worn brown leather journal with a leather strap lying open on a rough wooden table, 1899, scuffed corners, yellowed pages with neat handwritten columns of numbers and names in brown ink. No people, no hands. Warm lantern light from the left, dark background, shallow depth of field, 35mm film grain, photorealistic.
```
`P_page` [NB] (the torn page; Nano Banana handles the writing better)
```
A single page torn from an old ledger, yellowed paper with a ragged torn edge, lying on dark rough wood, 1899. Neat handwritten columns of numbers and names in brown ink. One line near the bottom is underlined twice and reads, in clear handwriting: "MIZAN — PAID BY RAILROAD". Soft moonlight from above, shallow depth of field, 35mm film grain, photorealistic. No people, no hands.
```
`P_poster`: already made (`wanted_poster_udoy`).

**→ Send me the kit before the shots.**

---

## SCENE 2: The Pass (afternoon). Location `L2_canyon`

`S2-01` [SOUL]
```
Aerial tracking shot from behind and above, bright afternoon. Two riders, seen only from behind and small in the frame, gallop along a shallow creek down a long, deep granite canyon, water splashing: on the left a very dark brown horse, on the right a chestnut brown horse. The canyon stretches far ahead and opens into a sunlit valley. 1899 American frontier, cinematic natural light, 35mm film grain, photorealistic.
```
`S2-02` [NB]: @Fahim, @Udoy, `H_fahim`, `H_udoy`, `L2_canyon`
```
@Fahim and @Udoy, then their horses, then the location. Medium two-shot at creek level in the canyon of the last image, bright afternoon. @Fahim on his very dark brown horse and @Udoy on his chestnut brown horse have stopped in the shallow creek, water around the hooves. Both look up at the top of the left canyon wall. @Udoy shades his eyes with one hand. @Fahim: long brown duster coat, grey tweed waistcoat, cream henley shirt, black flat-brim hat. @Udoy: his glasses, dark brown tweed three-piece suit, cream collarless shirt, no hat. Only these two people. Roger Deakins natural light, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the canyon image exactly.
```
`S2-03` [SOUL]
```
Low-angle shot from a creek looking straight up the tall left wall of a granite canyon, bright afternoon. High on the rim, small against the bright blue sky, a single rider in a wide-brim hat sits still on a black-and-white paint horse, a dark silhouette looking down. Face not visible. 1899 American frontier, cinematic, 35mm film grain, photorealistic.
```
`S2-04` [NB]: @Rakib, `H_rakib`, `L2_canyon`
```
@Rakib, then his horse, then the location. Low-angle close-up of @Rakib on his black-and-white paint horse on top of the canyon rim, the camera below him, blue sky and pine tops behind his head, bright afternoon sun. He looks down toward riders far below, serious, mouth slightly open as if calling down. Black wool coat, maroon shirt and waistcoat, dark red bandana at the neck, wide-brim grey felt hat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the canyon image exactly.
```
`S2-05` [NB]: @Fahim, `L2_canyon`
```
@Fahim, then the location. High-angle close-up of @Fahim from above, as if seen from the canyon rim, the creek water behind him, bright afternoon. He looks up toward the rim, calm and steady. Long brown duster coat, grey tweed waistcoat, cream henley shirt, black flat-brim hat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the canyon image exactly.
```
`S2-06` [SOUL]
```
Low-angle wide shot from a creek at the bottom of a granite canyon looking up at the rim, bright hazy afternoon. A long line of about thirty riders on horseback stands still along the rim in silhouette against the bright sky, small dark shapes with no visible faces, dust rising behind them, tall pines at both sides. 1899 American frontier, cinematic, 35mm film grain, photorealistic.
```
`S2-07`: keep your take 1 Udoy close-up (`s2_take1_udoy_lookup_clean`).

`S2-08` [NB]: @Rakib, `L2_canyon`
```
@Rakib, then the location. Low-angle close-up of @Rakib on the canyon rim, blue sky behind him, bright afternoon. He looks away to his left across the canyon toward something far off, serious and grim. Black wool coat, maroon shirt and waistcoat, dark red bandana, wide-brim grey felt hat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the canyon image exactly.
```

**Scene 2 video clips** (refs: the second still + `L2_canyon` + the characters seen)
- **2A** start `S2-01`, ref `S2-02`, 8 s: `Two shots. Shot 1 (0–4s): aerial tracking shot following @Fahim on his very dark brown horse and @Udoy on his chestnut brown horse galloping along the creek down the long canyon toward the distant valley. Shot 2 (4–8s): a sharp two-note whistle echoes; they rein to a stop in the creek and both look up at the top of the left canyon wall; @Udoy shades his eyes. No dialogue. Sound: hooves splashing, the whistle, then wind.`
- **2B** start `S2-03`, ref `S2-04`, 8 s: `Two shots. Shot 1 (0–4s): low angle up the canyon wall; @Rakib sits still on his black-and-white paint horse on the rim, a silhouette against the sky. Shot 2 (4–8s): low-angle close-up of @Rakib on the rim looking down; he calls down in a rough, low voice: "You're riding the wrong way, brother." No one else speaks.`
- **2C** start `S2-05`, ref `S2-06`, 8 s: `Two shots. Shot 1 (0–3s): high-angle close-up of @Fahim in the creek looking up at the rim; he answers calmly: "Says who?" No one else speaks. Shot 2 (3–8s): low-angle wide from the creek; a line of about thirty silhouetted riders with no visible faces stands along the rim, dust rising; a low rumble like thunder, a sustained twangy guitar note and low brass.`
- **2D** start `s2_take1_udoy_lookup_clean`, ref `S2-08`, 7 s: `Two shots. Shot 1 (0–3s): close-up of @Udoy looking up, worried; he says quietly: "That's not the law." No one else speaks. Shot 2 (3–7s): low-angle close-up of @Rakib on the rim looking across the canyon; he says quietly: "No. That's Meezaan." Silence, then one low drum hit.`

---

## SCENE 3: Sundown (golden hour). Location `L3_valley_sunset`

`S3-01` [SOUL]
```
Aerial shot at sunset. Three riders, small and seen from above and behind, gallop out of a narrow granite canyon mouth into a wide golden valley: a very dark brown horse, a chestnut brown horse and a black-and-white paint horse. Long shadows, dust glowing in the low sun. No faces visible. 1899 American frontier, cinematic golden hour, 35mm film grain, photorealistic.
```
`S3-02` [SOUL]
```
Side-on wide shot at sunset in a golden grassland valley. Three riders have pulled up their horses on the left of the frame. Far ahead on the right, a single rider on a white horse waits completely still with the setting sun directly behind him, his long shadow stretching toward them. All riders are small silhouettes with no visible faces. 1899 American frontier, cinematic golden hour, 35mm film grain, photorealistic.
```
`S3-03` [NB]: @Mizan, `H_mizan`, `L3_valley_sunset`
```
@Mizan, then his horse, then the location. Low-angle medium shot of @Mizan sitting calmly on his white horse in the golden valley, the setting sun directly behind him making a golden rim around his hat and shoulders, his face in soft shadow, both hands resting on the saddle horn. Long full black beard, pale grey frock coat, black waistcoat, black string tie, light grey wide-brim hat. Only one person. Roger Deakins golden-hour backlight, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S3-04` [SOUL]
```
Wide shot at sunset from behind the shoulder of a man on a white horse, his back and pale grey hat in the foreground, out of focus. In the middle of the golden valley ahead, three riders sit small on their horses. Far behind them, at a canyon mouth, a long line of about thirty silhouetted riders closes the way back. No visible faces. 1899 American frontier, cinematic golden hour, 35mm film grain, photorealistic.
```
`S3-05` [NB]: @Mizan, `L3_valley_sunset`
```
@Mizan, then the location. Close-up of @Mizan at eye level at sunset, warm golden light on one side of his face, long full black beard, light grey wide-brim hat, pale grey frock coat collar and black string tie. He looks slightly toward the left of the frame, calm, almost kind, lips parted as if speaking. Only one person. Roger Deakins golden-hour light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S3-06` [NB]: @Udoy, `P_journal`, `L3_valley_sunset`
```
@Udoy, then the journal, then the location. Close-up of @Udoy on horseback at sunset, the sunset reflected in his glasses, one hand pressed flat against the worn leather journal inside his coat, glancing sideways toward the right of the frame. Dark brown tweed three-piece suit, cream collarless shirt, no hat. Only one person. Roger Deakins golden-hour light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S3-07` [NB]: @Fahim, `L3_valley_sunset`
```
@Fahim, then the location. Close-up of @Fahim on horseback at sunset, eye level, low sun on his face, jaw set, looking straight ahead. Long brown duster coat, grey tweed waistcoat, cream henley shirt, black flat-brim hat. Only one person. Roger Deakins golden-hour light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S3-08` [NB]: @Udoy, `H_udoy`, `P_journal`, `L3_valley_sunset`
```
@Udoy, then his horse, then the journal, then the location. Medium shot from behind two riders whose backs and hats fill the left and right edges of the frame, out of focus. Between them, @Udoy rides his chestnut brown horse forward, away from camera, toward the setting sun, holding up the worn leather journal in one hand, his face turned slightly so his glasses catch the light. Only @Udoy's face is partly visible. Roger Deakins golden-hour backlight, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```

**Scene 3 video clips** (refs: second still + `L3_valley_sunset` + characters seen)
- **3A** start `S3-01`, ref `S3-02`, 8 s: `Two shots. Shot 1 (0–4s): aerial; three riders gallop out of the canyon mouth into the golden valley. Shot 2 (4–8s): side-on; they pull up hard; far ahead a single rider on a white horse waits, the sun behind him. No dialogue. Sound: hooves, then wind and horses breathing.`
- **3B** start `S3-03`, ref `S3-04`, 7 s: `Two shots. Shot 1 (0–4s): low-angle medium of @Mizan on his white horse, rim-lit by the setting sun, completely still. Shot 2 (4–7s): from behind @Mizan's shoulder, the three riders small in the valley; behind them a line of silhouetted riders closes the canyon mouth. Sound: a distant rumble of hooves, a slow whistled melody.`
- **3C** start `S3-05`, ref `S3-06`, 8 s: `Two shots. Shot 1 (0–4s): close-up of @Mizan; he says calmly: "Evening, Oodoy. You've got something of mine." No one else speaks. Shot 2 (4–8s): close-up of @Udoy, his hand pressed on the journal inside his coat, glancing sideways; he says nothing.`
- **3D** start `S3-07`, ref `S3-08`, 8 s: `Two shots. Shot 1 (0–4s): close-up of @Fahim, jaw set; he says quietly: "He's not going anywhere with you." No one else speaks. Shot 2 (4–8s): from behind two riders, @Udoy rides his chestnut horse forward toward the sunset holding up the journal; without turning he says quietly: "I'll go." A hand reaches out after him. One low cello note.`

---

## SCENE 4: The Bait (night). Locations `L4_mission_night`, `L6_ridge_night`

`S4-01` [SOUL]
```
Extreme wide establishing shot at night, 1899 American frontier. In the middle of a dark valley, a small ruined adobe mission glows from a bonfire in its courtyard and lanterns in its arches. A starry sky above, a dark ridge on the right. No people visible. Deep blue moonlight with warm firelight, cinematic night photography, 35mm film grain, photorealistic.
```
`S4-02` [NB]: @Udoy, @Mizan, `P_journal`, `L4_mission_night`
```
@Udoy, then @Mizan, then the journal, then the location. Medium-wide shot at eye level across the bonfire in the mission courtyard of the last image, night. On the left of the fire, @Udoy sits on a wooden crate, hands on his knees, firelight on his glasses, looking toward the right of the frame. On the right of the fire, @Mizan stands holding the closed leather journal, looking toward the left of the frame. @Udoy: his glasses, dark brown tweed three-piece suit, cream collarless shirt, no hat. @Mizan: long full black beard, pale grey frock coat, black waistcoat, black string tie, light grey wide-brim hat. Only these two people. Roger Deakins night look, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the mission courtyard image exactly.
```
`S4-03` [NB]: @Sumit, `P_journal`, `L4_mission_night`
```
@Sumit, then the journal, then the location. Medium shot at eye level. @Sumit steps out of a lantern-lit arched doorway into the mission courtyard at night, his face clearly visible and lit warm by the lantern. A hand in a pale grey coat sleeve, from the left edge of the frame, holds out the closed leather journal; he reaches for it with a small, polite nod. Black three-piece suit, white wing collar, black silk cravat, gold watch chain, black bowler hat. Only @Sumit's face is visible. Roger Deakins night look, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the mission courtyard image exactly.
```
`S4-04` [NB]: @Sumit, `P_journal`, `L4_mission_night`
```
@Sumit, then the journal, then the location. Close-up of @Sumit at night, lit by an iron lantern beside him, looking down at the open journal in his hands, handwritten columns of numbers. A small, knowing smile, lips slightly parted. Black bowler hat, black cravat, gold watch chain just visible. Only one person. Roger Deakins night look, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the mission courtyard image exactly.
```
`S4-05` [NB]: @Mizan, `L4_mission_night`
```
@Mizan, then the location. Close-up of @Mizan at night, eye level, firelight on the left side of his face, the right side in deep blue shadow, looking toward the left of the frame, calm and certain. Long full black beard, light grey wide-brim hat, pale grey frock coat collar, black string tie. Blurred lantern-lit arches behind him. Only one person. Roger Deakins night look, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the mission courtyard image exactly.
```
`S4-06` [NB]: @Udoy, `L4_mission_night`
```
@Udoy, then the location. Close-up of @Udoy at night, eye level, firelight reflected in his glasses, looking toward the right of the frame, eyes widening as he realises something. Dark brown tweed jacket, cream collarless shirt, no hat. Blurred adobe wall behind him. Only one person. Roger Deakins night look, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the mission courtyard image exactly.
```
`S4-07` [NB]: @Sumit (for the clothes only), `P_journal`, `L4_mission_night`
```
The first image shows the clothing only, then the journal, then the location. Extreme close-up insert, hands only, no face. Two hands in black suit cuffs with white shirt cuffs, a gold watch chain on a black waistcoat just visible, carefully tearing one page out of the open leather journal and slipping it inside the waistcoat. Warm lantern light, dark background, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the mission courtyard image exactly.
```
`S4-08` [SOUL]
```
Extreme wide shot at night from a dark ridge high above a valley. Far below, small, a ruined adobe mission glows with a bonfire and lanterns. In the foreground, two riders sit still on horseback, seen only from behind as dark silhouettes against the deep blue starry sky: on the left a very dark horse and a rider in a long duster coat and black flat-brim hat, on the right a black-and-white paint horse and a rider in a wide-brim grey hat. No faces visible. Moonlight and distant firelight, 35mm film grain, photorealistic.
```

**Scene 4 video clips** (refs: second still + `L4_mission_night` + characters seen)
- **4A** start `S4-01`, ref `S4-02`, 8 s: `Two shots. Shot 1 (0–4s): extreme wide of the glowing mission in the dark valley under stars. Shot 2 (4–8s): across the bonfire, @Udoy sits on a crate on the left; @Mizan stands on the right turning the leather journal over in his hands. No dialogue. Sound: crackling fire, horses shifting, a distant coyote.`
- **4B** start `S4-03`, ref `S4-04`, 10 s: `Two shots, only @Sumit seen clearly. Shot 1 (0–5s): @Sumit steps out of a lantern-lit archway and takes the journal from a hand in a pale grey sleeve with a polite nod. Shot 2 (5–10s): close-up of @Sumit reading the journal by lantern light; he says smoothly, without looking up: "Twelve years of numbers. Every dollar, every name."`
- **4C** start `S4-05`, ref `S4-06`, 8 s: `Two shots. Shot 1 (0–4s): close-up of @Mizan, looking toward the left of the frame; he says calmly: "It was never about the book." @Udoy does not speak. Shot 2 (4–8s): close-up of @Udoy, looking toward the right of the frame, realising; he says quietly: "It's about Faheem." @Mizan does not speak.`
- **4D** start `S4-07`, ref `S4-08`, 8 s: `Two shots, no faces. Shot 1 (0–4s): hands in black suit cuffs tear a page from the journal and slip it inside the waistcoat. Shot 2 (4–8s): from a dark ridge, two riders seen from behind look down at the glowing mission far below. Sound: a page tearing, then wind and one low twangy guitar note.`

---

## SCENE 5: The Kid (night). Location `L6_ridge_night`

`S5-01` [SOUL]: use `L6_ridge_night` as this shot (the plate already shows the tied horses and the mission below).

`S5-02` [NB]: @Fahim, @Rakib, `L6_ridge_night`
```
@Fahim, then @Rakib, then the location. Three-quarter shot from behind and slightly to the side, night, on the rocky ridge of the last image. @Fahim and @Rakib crouch side by side at the edge of the ridge among the boulders, looking down at the small glowing mission far below; their faces are seen in profile, lit faintly by moonlight. @Fahim on the left: long brown duster coat, black flat-brim hat. @Rakib on the right: black wool coat, dark red bandana, wide-brim grey felt hat. Only these two people. Roger Deakins night look, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the ridge image exactly.
```
`S5-03` [NB]: @Rakib, `L6_ridge_night`
```
@Rakib, then the location. Close-up of @Rakib at night on the ridge, moonlight on his face, turning his head sharply toward the dark rocks on the left of the frame, alert, listening. Black wool coat, dark red bandana, wide-brim grey felt hat. Empty hands. Only one person. Roger Deakins night look, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the ridge image exactly.
```
`S5-04` [NB]: @Apurbo, `P_page`, `L6_ridge_night`
```
@Apurbo, then the torn page, then the location. Medium shot at night on the ridge. @Apurbo, short and slight, climbs over a boulder into the silver moonlight, out of breath, holding a folded yellowed paper in one hand, his face clearly visible. Faded blue work shirt with rolled sleeves, brown braces, patched brown trousers, worn flat cap, small grey scarf. Only one person. Roger Deakins night look, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the ridge image exactly.
```
`S5-05` [NB]: @Fahim, @Apurbo, `L6_ridge_night`
```
@Fahim, then @Apurbo, then the location. Two-shot at night on the ridge, eye level with @Apurbo. @Fahim, much taller, kneels on one knee on the right of the frame so his face is level with @Apurbo, and puts a hand on his shoulder. @Apurbo stands on the left, short and slight, looking at him. Their faces in moonlight, both clearly visible. @Fahim: long brown duster coat, grey tweed waistcoat, black flat-brim hat. @Apurbo: faded blue work shirt, brown braces, worn flat cap, small grey scarf. Only these two people. Roger Deakins night look, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the ridge image exactly.
```
`S5-06` [NB]: `P_page`, `L6_ridge_night`
```
The torn page, then the location. Extreme close-up insert at night: two large hands in the sleeves of a long brown duster coat unfold the torn ledger page in silver moonlight. The underlined handwritten line "MIZAN — PAID BY RAILROAD" is clearly readable. No faces. Shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the ridge image exactly.
```
`S5-07` [NB]: @Apurbo, `L6_ridge_night`
```
@Apurbo, then the location. Close-up of @Apurbo at night, moonlight on his face, looking up toward the right of the frame at someone taller, earnest and a little afraid, lips parted as if speaking. Worn flat cap, small grey scarf, faded blue work shirt. Only one person. Roger Deakins night look, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the ridge image exactly.
```
`S5-08` [NB]: @Fahim, `L6_ridge_night`
```
@Fahim, then the location. Close-up of @Fahim at night on the ridge, moonlight on one side of his face, the faint warm glow of the distant mission fire in his eyes, looking down toward the valley, decided. Long brown duster coat, black flat-brim hat. Only one person. Roger Deakins night look, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the ridge image exactly.
```

**Scene 5 video clips** (refs: second still + `L6_ridge_night` + characters seen)
- **5A** start `L6_ridge_night`, ref `S5-02`, 8 s: `Two shots. Shot 1 (0–3s): the ridge at night, two horses tied to a pine, the mission glowing far below. Shot 2 (3–8s): @Fahim and @Rakib crouch at the ridge edge, looking down at the mission. No dialogue. Sound: wind in the pines, a distant coyote.`
- **5B** start `S5-03`, ref `S5-04`, 8 s: `Two shots. Shot 1 (0–3s): close-up of @Rakib turning his head sharply toward the rocks on the left, alert; loose stones rattle. Shot 2 (3–8s): @Apurbo climbs over a boulder into the moonlight, out of breath, holding a folded paper. No dialogue.`
- **5C** start `S5-05`, ref `S5-06`, 8 s: `Two shots. Shot 1 (0–4s): @Fahim kneels so his face is level with @Apurbo and puts a hand on his shoulder; @Fahim says quietly: "Little brother." @Apurbo does not speak. Shot 2 (4–8s): insert, hands only: large hands unfold the torn ledger page in moonlight; the underlined line is readable. No dialogue.`
- **5D** start `S5-07`, ref `S5-08`, 8 s: `Two shots. Shot 1 (0–4s): close-up of @Apurbo looking up at @Fahim; he says: "Sumit says it's time they knew." No one else speaks. Shot 2 (4–8s): close-up of @Fahim looking down at the distant mission; he says quietly: "Then we ride in at dawn." No one else speaks. One low guitar note.`

---

## SCENE 6: Dawn. Location `L7_mission_dawn`

`S6-01` [SOUL]
```
Extreme wide shot at dawn, 1899 American frontier. Mist lies in a wide valley; a ruined adobe mission stands in the middle with its gateway open. A single rider on a very dark horse rides slowly toward the gate, small, a silhouette against the rising sun, no face visible. Cold blue turning to gold, cinematic natural light, 35mm film grain, photorealistic.
```
`S6-02` [SOUL]
```
From inside the courtyard of a ruined adobe mission at dawn, looking toward the open gateway. A rider on a very dark horse enters through the gate, backlit by the rising sun, a dark silhouette in a long coat and flat-brim hat, no face visible. Along both walls, about twenty men stand beside their horses as dark shapes with no visible faces. Mist drifts through the gate. Cinematic, 35mm film grain, photorealistic.
```
`S6-03` [NB]: @Mizan, @Udoy, `L7_mission_dawn`
```
@Mizan, then @Udoy, then the location. Medium shot at dawn in the mission courtyard of the last image. @Mizan steps forward on the left, calm, looking toward the right of the frame. @Udoy stands just behind his shoulder on the right, wearing his glasses, watching. Cold blue light with the first gold sun on their faces. @Mizan: long full black beard, pale grey frock coat, black waistcoat, black string tie, light grey wide-brim hat. @Udoy: his glasses, dark brown tweed three-piece suit, cream collarless shirt, no hat. Only these two faces visible; men in the background are out-of-focus shapes. Roger Deakins natural light, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the dawn courtyard image exactly.
```
`S6-04` [NB]: @Mizan, `L7_mission_dawn`
```
@Mizan, then the location. Close-up of @Mizan at dawn, eye level, the first gold sunlight on his face, looking toward the right of the frame, a faint confident smile, lips parted as if speaking. Long full black beard, light grey wide-brim hat, pale grey frock coat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the dawn courtyard image exactly.
```
`S6-05` [NB]: @Fahim, `H_fahim`, `L7_mission_dawn`
```
@Fahim, then his horse, then the location. Low-angle close-up of @Fahim sitting on his very dark brown horse at dawn, the rising sun behind his shoulder, looking toward the left of the frame, calm and unafraid. Long brown duster coat, grey tweed waistcoat, cream henley shirt, black flat-brim hat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the dawn courtyard image exactly.
```
`S6-06` [NB]: `P_page`, `L7_mission_dawn`
```
The torn page, then the location. Low-angle insert at dawn: a hand in the sleeve of a long brown duster coat holds the torn ledger page high against the pale gold morning sky, the underlined line "MIZAN — PAID BY RAILROAD" readable, light glowing through the paper. No faces. 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the dawn courtyard image exactly.
```
`S6-07` [NB]: @Sumit, `H_fahim`, `L7_mission_dawn`
```
@Sumit, then the dark horse, then the location. Medium shot at dawn. @Sumit steps out from among the men along the wall and stands beside the very dark brown horse on the right of the frame, turning to face the men off-screen to the left, speaking calmly, his face clearly visible in the gold light. Black three-piece suit, white wing collar, black silk cravat, gold watch chain, black bowler hat. Only @Sumit's face is visible; the rider on the horse is cut off at the waist by the top of the frame. Roger Deakins natural light, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the dawn courtyard image exactly.
```
`S6-08` [SOUL]
```
The courtyard of a ruined adobe mission at dawn, seen from behind a line of men. One by one, about twenty men lead their horses out through the open gateway into the misty gold morning, all seen only from behind, no faces visible, leaving the courtyard emptying. Cinematic natural light, 35mm film grain, photorealistic.
```
`S6-09` [NB]: @Mizan, @Udoy, `L7_mission_dawn`
```
@Mizan, then @Udoy, then the location. Close-up of @Mizan at dawn standing alone, the confidence gone from his face, staring ahead. Behind him, out of focus, @Udoy walks away toward the gate, seen from behind, recognisable by his tweed suit. The courtyard behind them is nearly empty. Long full black beard, pale grey frock coat, light grey wide-brim hat. Only @Mizan's face is visible. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the dawn courtyard image exactly.
```

**Scene 6 video clips** (refs: second still + `L7_mission_dawn` + characters seen)
- **6A** start `S6-01`, ref `S6-02`, 8 s: `Two shots. Shot 1 (0–4s): a single rider on a very dark horse rides slowly through the misty valley toward the mission gate at dawn. Shot 2 (4–8s): from inside the courtyard, the rider enters through the gate, backlit, while silhouetted men along the walls turn to look. No dialogue. Sound: hooves on dirt, wind, a single harmonica note.`
- **6B** start `S6-03`, ref `S6-04`, 8 s: `Two shots. Shot 1 (0–4s): @Mizan steps forward with @Udoy behind his shoulder. Shot 2 (4–8s): close-up of @Mizan; he says with a faint smile: "You came alone." No one else speaks.`
- **6C** start `S6-05`, ref `S6-06`, 8 s: `Two shots. Shot 1 (0–4s): low-angle close-up of @Fahim on his horse; he answers calmly: "Never alone." No one else speaks. Shot 2 (4–8s): his hand lifts the torn ledger page high against the gold sky. A low brass swell.`
- **6D** start `S6-07`, ref `S6-08`, 10 s: `Two shots. Shot 1 (0–5s): @Sumit steps beside @Fahim's horse and turns to the men; he says clearly: "Twelve years. He sold every one of you." No one else speaks. Shot 2 (5–10s): from behind, the men lead their horses out of the gate one by one into the misty morning. Silence, only hooves.`
- **6E** start `S6-09`, ref `L7_mission_dawn`, 5 s: `One shot. Close-up of @Mizan standing alone, his confidence gone; behind him, out of focus, @Udoy walks away toward the gate. No dialogue. Wind, then silence.`

---

## SCENE 7: The Last Ride (morning). Location `L8_valley_morning`

`S7-01` [NB]: @Udoy, `P_journal`, `L8_valley_morning`
```
@Udoy, then the journal, then the location. Close-up of @Udoy on horseback in clear morning light, wearing his glasses, writing a last line in the worn leather journal resting on the saddle, a small peaceful smile. Dark brown tweed three-piece suit, cream collarless shirt, no hat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S7-02` [NB]: @Rakib, @Apurbo, `H_rakib`, `H_apurbo`, `L8_valley_morning`
```
@Rakib, then @Apurbo, then their horses, then the location. Two-shot in morning light. @Rakib on his black-and-white paint horse on the left and @Apurbo on his small dun pony on the right ride side by side at a walk; @Apurbo sits much lower. @Rakib glances at him with a small smile. Both faces clearly visible. @Rakib: black wool coat, maroon shirt and waistcoat, dark red bandana, wide-brim grey felt hat. @Apurbo: faded blue work shirt, brown braces, worn flat cap, small grey scarf. Only these two people. Roger Deakins natural light, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S7-03` [NB]: @Sumit, `H_sumit`, `L8_valley_morning`
```
@Sumit, then his horse, then the location. Close-up of @Sumit on his bay horse in morning light, adjusting his shirt cuff, looking toward the right of the frame, lips parted as if asking a question, relaxed. Black three-piece suit, white wing collar, black silk cravat, gold watch chain, black bowler hat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S7-04` [NB]: @Fahim, `L8_valley_morning`
```
@Fahim, then the location. Close-up of @Fahim on horseback in morning light, looking toward the far horizon on the left of the frame, a quiet smile, lips parted as if speaking. Long brown duster coat, grey tweed waistcoat, cream henley shirt, black flat-brim hat. Only one person. Roger Deakins natural light, shallow depth of field, 35mm film grain, photorealistic. Match the colour grade, lighting, film grain and atmosphere of the valley image exactly.
```
`S7-05` [SOUL]
```
Long-lens wide shot in morning light: far away and small, a bearded man in a pale grey frock coat and light grey hat sits alone on the steps of an empty ruined adobe mission, a white horse standing beside him, the courtyard deserted. His face is too far away to see. 1899 American frontier, cinematic natural light, 35mm film grain, photorealistic.
```
`S7-06` [SOUL]
```
Extreme wide shot in morning light. Five riders in a line ride slowly along the top of a long ridge, small dark silhouettes against a pale blue sky, no faces visible: a very dark brown horse in front, then a chestnut horse, a black-and-white paint horse, a bay horse and a small dun pony at the back. The wide golden valley below. 1899 American frontier, epic large-format scale, cinematic, 35mm film grain, photorealistic.
```

**Scene 7 video clips** (refs: second still + `L8_valley_morning` + characters seen)
- **7A** start `S7-01`, ref `S7-02`, 8 s: `Two shots. Shot 1 (0–4s): @Udoy writes a last line in the journal on his saddle, then closes it and says quietly: "Last entry." No one else speaks. Shot 2 (4–8s): @Rakib and @Apurbo ride side by side at a walk; @Rakib glances at @Apurbo with a small smile. No dialogue.`
- **7B** start `S7-03`, ref `S7-04`, 8 s: `Two shots. Shot 1 (0–4s): close-up of @Sumit adjusting his cuff; he asks lightly: "Where to?" No one else speaks. Shot 2 (4–8s): close-up of @Fahim looking at the horizon; he answers with a quiet smile: "Somewhere they've never heard of us." No one else speaks.`
- **7C** start `S7-05`, ref `S7-06`, 10 s: `Two shots, no faces. Shot 1 (0–4s): far away, a bearded man sits alone on the steps of the empty mission, his white horse beside him. Shot 2 (4–10s): extreme wide; five riders ride in a line along the ridge against the morning sky, slowly, into the distance. Sound: a whistled melody, harmonica and twangy guitar rising to the end.`

**Title card (edit):** RIDE NOW.

---

## Voices
Udoy's lines → **Udoy EN** (Voice Changer). Sumit's lines → **Sumit EN** (Voice Changer). Everyone else uses Seedance's voices until their clones exist.
