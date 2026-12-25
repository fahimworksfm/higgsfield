# Episode 3, SUNDOWN: editor's notes
Runtime 3:43.5 (with 0.8 s black and end card). Cut list edl/ep03.json; needs edl/ep03_trousers.cube beside it. Draft draft/ep03.mp4.

## Shape
Title on settling dust (0:00) · Mizan as a shape, then a warm face (0:05) · terms, the canyon closes, "Don't." (0:22) · the fight, dry (0:37-1:23) · after: walks off, hand off the gun, forehead, scarf (1:25) · "get old", riders step, Niloy (1:39) · letter and hut (1:57) · "I'll go." (2:18) · he goes; hard cut gold to blue (2:33-2:45) · 1886 (2:47) · photograph, "You left him." (3:26) · two riders into the dark (3:34).

## Where it leaves the plan, and why
- Fight: Fahim's hand on the gun moved from after the first tackle to just before Mizan's finger, preceded by 42e27597 0.3-3.6 (he starts forward and stops himself). Now the pressure rises to a gun and one finger stops it.
- The throw is one action over three shots: 74e4fa90 lift, 9a022e30 21.4-22.04 slam, 74e4fa90 9.2 landing. The pale trousers are taken down to a brown silhouette by a small LUT.
- Added: Rakib winded (8925bfe1) and Cutter walking off rubbing his jaw (74e4fa90 24.8): Rakib did hurt him.
- Letter: "Same Amma." runs over the hut; then Udoy shuts his eyes; then Mizan's silent look; then "I'll go." Mizan's face causes the decision.
- 1886: the photograph dissolves into the ship, the six men fade off an empty deck (frames nearly match). The ship ends on the lens cap, which cuts to the photograph; the thumb now reaches the boy after we know him, and Rakib's "You left him." is heard there. Critic's three SHOULDs are in; 11ebad6b 9-12.2 is out, 22.0-25.3 (Udoy tries to look like a clerk) is in.
- Six backs are cropped 1024x576 (above the plate camera): slightly soft, but the camera makes no sense if seen.
- Fahim's line: sound ends 10.70, picture 10.667. The M of the name starts at 10.72, NOT after 10.80 as the log says. Checked by ear-software on the mix: "He's not going anywhere with you."
- Radio mast covered in away, blue and dark by a patch of the sky beside it (delogo left a smudge).

## Cues for the composer
- title: wind only. shape 0:05.3 to closed: o3_mizan thin, out by 0:31.
- belt to not_going: NOTHING. forehead (1:30.8-1:35.2): the plan's two harmonica notes would go here; not laid yet.
- hut 2:07 to shuts_eyes: harmonica; must be gone before silent (2:14.5). "I'll go." in silence.
- book, right after the line (2:27.5) to specks: brothers' theme broad, dies on the hard cut to blue (2:40.9).
- blue, oilcloth: crickets only.
- ship 2:48.6 to lens 3:26: warm; let the boy (3:04) and "Come. With us." (3:17) breathe. Stop with the lens cap; photograph dry under Rakib's line (3:28).
- eyes, when his eyes lift (3:35.6): one cello note. End card is silent; an end note is your choice.

## Weak spots
- Udoy barely moves in away (cut to 4.3 s). Mizan's first close-up has hills behind, the others flat prairie.
- Cutter's hat looks round from below in fist (1.5 s). Six backs soft on a big screen.
- Dusk shots are dark on phones.

## Engine bug (season.py, not changed)
A dissolve can show ONE clean frame of the incoming shot before it starts (a flash) when the outgoing shot's `out` is not close to a frame time: 16.6 (398.4 frames) failed; 24.9583 and 18.25 are fine. Keep `out` of the shot before any `xf` at a whole number /24.
