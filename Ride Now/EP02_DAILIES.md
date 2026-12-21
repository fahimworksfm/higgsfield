# Ride Now, Episode 2: dailies verdict

**Reviewed by:** director/DP, continuity, editor, screenwriter and historian.
**Clips:** 11. H is still rendering.

**Score:** DP 7/10 now, 8.7 after the fixes below. The historian passes every clip.

**Two main problems:**
1. **Two key wides came back empty.**
   - C shot 1 should show the posse pouring in.
   - F shot 2 should show the riders on the far rim, led by the white horse.

   The `@loc_granite-canyon` Element got pasted in as a still and overpowered the crowd. **The fix is to attach no location Element to the wides.**
2. **Rakib's face.** Every Ep 2 close-up has the same thinner face, and AP3 has it too. The approved Ep 1 E-P2 face is rounder and heavier. **You need to decide which one is the real Rakib** (see the end of this page).

## Verdict per clip

| Clip | Verdict | Use (s) | Note |
|---|---|---|---|
| A_1 | KEEP | 0–6.2, 11.6–16 | The face shot depends on the Rakib decision. |
| AP3_1 | Depends on the Rakib decision | 0–5 | DP: the horse came out dark, not the paint. |
| B_1 | KEEP | 0–10.5, 11–15 **flipped** | Fahim must look back to the LEFT; flip it in Resolve. |
| C_1 | PATCH | 5–15 | Shot 1 is empty; replace it with **W1**. |
| D1_1 | KEEP | 0.5–7.6, 9.8–16 | Skip Rakib's grin at 8–9 s. |
| D3_1 | KEEP | 2–12 | Skip 0–2, where the boulder tips with nobody pushing it. |
| D2_1 | KEEP | 0–15 | Strong. |
| E_1 | KEEP | 0–20 | The glasses beat lands. Rakib's face depends on the decision. |
| F_1 | PATCH | 0–3.8 **flipped**, 9.7–14 | Shot 2 is empty; replace it with **W2**, keeping F_1's audio line "That's not the law". |
| I_1 | PATCH | 4–15 | I1 has Udoy on a black horse; replace it with **U1**. |
| G_1 | KEEP | 0–15.5 | The best clip. Cut before 15.5, where Udoy drifts toward the lens. |

## Patches (generate one at a time, free on the website)

### W1 · The posse pours in (6 s): replaces C 0–5
Attach: **nothing**.
```
Cinematic western, 1899 American frontier, early afternoon. One shot, 6 seconds. A deep canyon with sheer grey columnar rock walls, pine trees along both rims and a shallow creek winding along its gravel floor; the canyon floor in deep blue shade, the rims in hard sun. No faces anywhere: every rider is a small dark silhouette with a hat. No music. No on-screen text or subtitles.
Shot 1 (0–6s): Extreme wide shot from high on the LEFT rim, looking down the length of the canyon: down on the canyon floor beside the creek, a thick rolling wall of pale dust, and out of it about thirty riders at full gallop pour in from the far LEFT end and charge toward the RIGHT, close enough to see the horses' legs and the riders' hats, a dense column filling the creek bed. Nobody on top of either rim. Hold.
Style: Roger Deakins natural light, 35mm film grain, realistic horse motion and weight.
Sound: a rising roar of many hooves on gravel and splashing water, echoing off rock.
```

### W2 · The far rim (6 s): replaces F 4–10
Attach: `@prop_mizan-s-horse` only.
```
Cinematic western, 1899 American frontier, late afternoon. One shot, 6 seconds. No faces anywhere. No dialogue, no music. No on-screen text or subtitles.
Shot 1 (0–6s): Wide shot from the floor of a deep canyon of grey columnar rock, the camera low by a creek, looking up toward the canyon rim on the RIGHT of the frame. The canyon walls are in deep shadow; only the top of the far rim is lit warm gold by the low sun, a pale gold sky above. Along that sunlit skyline, a line of about twenty riders, clearly visible as black silhouettes against the sky, moves quickly from LEFT to RIGHT at a canter. At the head of the line, furthest to the RIGHT, a rider on @prop_mizan-s-horse, the pure white horse, bright and unmistakable against the dark horses behind. Hold as they keep moving right.
Style: Roger Deakins golden light, long-lens compression, 35mm film grain, realistic horse motion.
Sound: wind down the canyon, a faint rumble of hooves high above.
```
*If the white horse comes out large or close, generate again, adding "tiny and far away".*

### U1 · Udoy escapes the slide (5 s): replaces I 0–4
Attach: `@char_udoy_v1`, `@prop_udoy-s-horse`, `@prop_udoy-s-journal`. **No location Element.**
```
@char_udoy_v1 is the man in his reference photos; keep his face EXACTLY as in the references: the same face shape, nose, eyes and beard, no younger, no thinner; thick black wavy hair (never bald), small round steel wire-rimmed spectacles sitting crooked (never black or rectangular frames). @prop_udoy-s-horse is his horse: a bright RED-BROWN CHESTNUT with a copper-red coat, never black, never dark brown. Nobody looks at the camera. No dialogue, no music. No on-screen text or subtitles.
Cinematic western, 1899 American frontier, early afternoon, the floor of a deep canyon of grey columnar rock in deep blue shade, a shallow creek. One shot, 5 seconds.
Shot 1 (0–5s): Medium side shot, the camera tracking with him: @char_udoy_v1, soaked, in a dark brown tweed suit with a gamchha with bold green-and-white checks knotted at his neck, gallops on the red-brown chestnut from the LEFT of the frame to the RIGHT along the creek, the leather ledger @prop_udoy-s-journal clutched under one arm. A wall of grey dust and falling rock billows up just behind his horse's tail; he glances back over his shoulder toward the LEFT. Hold.
Style: Roger Deakins natural light, 35mm film grain, realistic horse motion and weight, keep his face exactly as in the references.
Sound: pounding hooves on gravel and water, a roar of falling rock behind.
```

## The Rakib decision (yours)
- **If the Ep 2 face (thinner) is the real Rakib:** keep all the Ep 2 footage. Regenerate only Ep 1's E-P2 (8 s) so the two episodes match.
- **If the Ep 1 face (rounder) is the real Rakib:**
  1. First add 2–3 real photos to `@char_rakib_v1`.
  2. Then run the director's two Rakib patches: R-RIM (15 s: the A sugar shot, B's line, D1's heave) and R-CREEK (12 s: E's two lines, F's "That's family").

  These are saved in `review/ep2/clips/director/` and I'll give them to you once you decide.

## For the editing session
- **Flips:** B 11–15 (Fahim) and F 0–3.8 (Udoy).
- **D order:** D1 → D2 0–4.5 → D3 2–10 → U1 → I 7.8–10.5 (hooves) → D2 4.5–15.
- **Audio:**
  - A steady 110 Hz hum in F_1. Notch it out or replace the ambience.
  - Milder hums in E_1 and AP3_1.
  - No music beds anywhere. Peaks are fine.
- **Udoy's whisper in G** ("Ammar chi-thi"): check by ear for the double m (Amma's letter) and no English "th". Udoy re-voices it if it's off.
- **The letter in G** reads আম্মু ("Ammu") where the script has আম্মা ("Amma"). Only Bangla readers will notice; accept it.
- **Runtime:** about 2:30 with the recap and H. The boulder goes over at about 1:04.
