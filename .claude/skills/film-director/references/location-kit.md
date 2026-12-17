# Location kit

Build one kit per location before any shot stills. It gives every camera angle a consistent background and lets the video model keep its sense of direction.

## 1. Visual anchors (2–3 per location)
Pick distinctive, fixed objects that are visible from most angles and easy for a model to repeat:
- one **light source** (red neon "CHA" sign, single sodium street lamp, green banker's lamp),
- one **architectural feature** (arched brick doorway, rusted shutter, tall window with blinds),
- one **object** (wall clock at 3:10, steel kettle on a gas ring, framed photo).

Write a fixed one-line description for each and reuse it word for word in every still and motion prompt for that location. Say where each anchor sits ("neon sign on the left wall").

## 2. Four-angle plates
Four empty wide shots, same camera height (eye level, ~1.6 m), same time of day, weather and light, no people:
- **Front** (master view, facing the main wall),
- **Back** (reverse, camera turned 180°: what is behind the master camera),
- **Left** and **Right** (camera turned 90°).

Prompt template:
`Empty [location], [time + weather], wide establishing shot facing [front/back/left/right] wall, camera at eye level in the centre of the space. Visible: [anchors on this side]. [Anchors on the other walls] are behind camera and not visible. [Light logic: neon on the left wall casts red on the floor]. No people. [Cinematographer anchor], 35mm film grain, photorealistic, vertical 9:16 frame.`

Generate front first, then pass it as Image 1 for the others with "same room, same lighting and materials as image 1, camera rotated 180° / 90° left / 90° right".

## 3. Reverse angles
For every two-person exchange, the shot and the reverse use **opposite plates** (front behind A, back behind B). Eyelines mirror; the light source hits A and B from opposite sides. Never put the same wall behind both speakers.

## 4. Using the kit
For each shot, upload the matching plate after the character references and say which it is: "Image 3 is the tea-stall plate, back view." Keep faces out of plates; if a plate shows a person, crop or blur them before use.

## 5. File naming
`<Film>/08_locations/<location>_front.jpg`, `_back`, `_left`, `_right`, plus `<location>_anchors.txt` with the fixed anchor lines.
