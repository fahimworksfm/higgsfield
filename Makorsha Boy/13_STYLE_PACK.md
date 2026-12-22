# Style pack: "Makorsha Painted 3D"

For **Anime Studio → Style → Custom style** (up to 10 reference images; seen in the app Dec 22, 2026). It reads colours, linework and textures.

**Rules**
- Six images, one style. Make `ST1` until you love it, then attach it to every other prompt.
- **No main characters and no real photos.** A photo would pull the style toward photography, and a face could leak into everyone.
- Different subjects and light, so it learns the *painting*, not one picture.
- 16:9, made in Nano Banana.

### `ST1` street, blue night (makes the style)
```
Stylised 3D animated feature film frame, smooth rendered forms with real volume and a subtle hand-painted brush texture, soft rounded shapes, slightly wobbly hand-made edges, no outlines, real-world cinematic lighting. A narrow brick house on a steep street on a cold winter night, frosted windows glowing warm from inside, one black lamp post, deep blue shadows with small pools of amber light. No people. No text, no letters, no logos. 16:9.
```
### `ST2` kitchen, amber
```
Image 1 is the art style: match its rendering, shapes and materials exactly. A small old kitchen glowing deep amber, a steel pot steaming on the stove, a wooden spoon, brass and steel dishes, peeling pale blue paint. No people. No text, no letters. 16:9.
```
### `ST3` a face
```
Image 1 is the art style: match its rendering, shapes and materials exactly. Close-up of an invented elderly shopkeeper with a kind wrinkled brown face and a wool hat, natural eyes only slightly enlarged, soft smooth skin with a subtle painted texture, warm lamp light on one side and blue night on the other. Only one person. No text, no letters. 16:9.
```
### `ST4` rooftops, sunset
```
Image 1 is the art style: match its rendering, shapes and materials exactly. Low flat city rooftops with washing lines and billowing white sheets in front of an enormous orange and pink winter sunset, long shadows, painted clouds. No people. No text, no letters. 16:9.
```
### `ST5` hands and cloth
```
Image 1 is the art style: match its rendering, shapes and materials exactly. Close-up of two rounded painted hands folding a red-and-white checked cotton cloth on a wooden table, thick visible weave, soft window light. Only two hands. No text, no letters. 16:9.
```
### `ST6` ice and glowing thread
```
Image 1 is the art style: match its rendering, shapes and materials exactly. A bare tree branch and an iron railing sealed in clear ice under moonlight, one thick smooth glowing white thread stretched between them, sparkling painted highlights. No people. No text, no letters. 16:9.
```

**Ozil's approved face sets the finish.** Put `ST1` beside `C00_ozil_face`: they should look like the same film. If `ST1` is rougher or more painterly than he is, redo `ST1`.

## In Anime Studio
1. Upload `ST1` to `ST6`, name it **Makorsha Painted 3D**, press **Create style**.
2. Pick that style for every character, place and scene. Leave **Base, Face and Hair on Auto**: presets would fight the real likeness.
3. Count **1/4**, one change at a time.
4. **Test before trusting it:** make Fahim with the prompt below. If it comes out as flat 2D anime, the style didn't take: add two more close-ups like `ST3` and rebuild it.

### Fahim, first test
```
@Fahim redesigned as a character in a hand-painted 3D animated film, clearly recognisable as himself: same hair, beard, build and proportions, but stylised, with proportions only slightly exaggerated, natural eyes and soft smooth 3D shapes. Full body, facing camera, relaxed, a small warm smile. Very tall and broad, wearing an open camel-brown winter parka over a navy blue button-up shirt, charcoal trousers, navy sneakers and a worn brown leather tool belt. Plain light grey background, soft even light. Only one person. No text.
```
Save the winner as a **new look** on Fahim and use that look in scenes, never the photo.

### Ozil
Create his character from the finished cartoon `C00_ozil_face`, **not his photo**, then use the `C01` prompt from `05_REFERENCE_KIT.md`.
