# Ride Now: Episode 1 dailies verdict

Five critics reviewed the 13 Seedance 2.6 clips: director/DP, continuity, editor, historian and screenwriter.

**Overall: 6.5/10 as it stands, 8.5/10 after the fixes below.**

The wides, the chase, the ford and the stinger are strong. One fault runs through almost every clip: Udoy's **Element photo shows modern rectangular glasses**, so Seedance copies them into every close-up. The round spectacles only appear when he puts them on in B0.

## Clip by clip

| Clip | Verdict | Use in the edit (seconds) | Problem |
|---|---|---|---|
| A_1 | KEEP | 0–10 | None |
| B0_1 | PATCH | 0–2.7 fire, 11–20 tea, letter | 3–9: rectangular glasses on the rock. Replace with the wash from B0P_1 or Patch 3. |
| B0P_1 | KEEP (wudu only) | 0.4–4.4 wudu | The folded glasses still read dark. Skip its 6–9 if Patch 3 is shot. |
| B_1 / B_2 | PATCH (mix takes) | B_1 0–5 rider, B_2 5–10 hears hooves, B_1 10–13 dismount, **B_2 13–20 poster** (best; flash-forward still at about 16 s) | Shot 6 ("poor likeness") fails in both takes: rectangular glasses, and in B_2 he looks into the lens. Use **Patch 1**. |
| C1_1 | PATCH | 0–3.6 Fahim, 9.6–17 "I know" and ridge | 3.6–9.6: Udoy in rectangular glasses. Use **Patch 1**. |
| C2_2 | KEEP (master) | 5–20 | 0–5: Udoy's Bangla line in rectangular glasses (**Patch 1**). The letter at 18–19 s is fake script; cut before it can be read. Dust instead of a smoke column: add smoke in DaVinci. |
| C2_1 | DROP | none | No gamchha on Udoy; Fahim has no neckerchief. |
| D1_2 | KEEP | 0–15 | None. D1_1 failed (IP check), but it isn't needed. |
| D2_2 + D2_1 | KEEP (cut between) | D2_2 0–5.5, D2_1 5.9–7.9 (Fahim looks back left), D2_2 7.8–20 | Udoy grins at about 5 s: cut before it. |
| E_1 | PATCH | 0–8 gallop and pebbles, 18.6–30 hawk, rim, Rakib | 8–19: Udoy is bald and the horses face the wrong way. Use **Patch 2**. Rakib's "bhai": listen to it; if it's wrong, run E-P2 (already in the script) or record Rakib. The bird is a bald eagle; that's OK. |
| F_1 | KEEP + insert | 0–4, 8–15 | 4–8: the letter is fake Devanagari-style script. Use **Patch 4**. Grade it warm, and punch in to hide the small flame at 0–1 s. |

**Joins:** every cut between clips works. Runtime is about 2:15.

## Fix order

All Seedance work is free on the website until Dec 27.

**0. Fix Udoy's Element first (Nano Banana, website).**
- Image 1 is his current Element photo. Prompt:
  ```
  Image 1 is this man; keep his face, beard and hair exactly. Replace his glasses with small round steel wire-rimmed spectacles from the 1890s: thin silver-grey wire frames, perfectly round lenses about 4 cm across, a thin wire bridge and thin straight wire temples. No plastic, no tortoiseshell, no rectangular or thick frames. Same lighting, same expression, photorealistic.
  ```
- Replace the photo inside `@char_udoy_v1` with the result, so the tag name stays the same.

**0b. Finish the letter Element.** Run the spatter-removal edit on `@prop_udoy-s-letter`, so that মিষ্টি, আম্মা, নদীর and ঠান্ডা can be read.

### Patch 1: Udoy's camp close-ups (16 s). Replaces B shot 6, C1 3.6–9.6 and C2_2 0–5.
Attach: @char_udoy_v1, @loc_river-camp
```
@char_udoy_v1 is the man in his reference photos; keep his face exactly. He has a full head of thick black wavy hair and a full beard, and wears small round steel wire-rimmed spectacles in every shot: thin steel wire, round lenses, never black, tortoiseshell or rectangular frames. @loc_river-camp is the location. Only @char_udoy_v1 appears; Fahim is off-screen to the RIGHT of the frame. One line per shot. No music. No on-screen text or subtitles.
Cinematic western, 1899 American frontier, bright late morning, the same moment throughout. Three shots, 16 seconds. Behind him: the clear river, pine trees and snow-capped peaks of @loc_river-camp, soft and out of focus. Light: hard bright late-morning sun, crisp short shadows. @char_udoy_v1 sits on the fallen log in a dark brown tweed three-piece suit and a cream collarless shirt, a gamchha with large bold green-and-white checks over his left shoulder, no hat.
Shot 1 (0–5s): Close-up of @char_udoy_v1, looking up toward the RIGHT of the frame, never at the camera, a dry half-smile. He says, in English with a slight 1890s American frontier accent: "That's a poor likeness." Hold one second.
Shot 2 (5–11s): Close-up, slightly lower angle, of @char_udoy_v1 looking down toward the right at the fire, the smile gone, warm firelight flickering faintly on his face. He says quietly, in English with a slight 1890s American frontier accent: "That's from the ship. Six of us had that picture."
Shot 3 (11–16s): Three-quarter close-up of @char_udoy_v1, his head slightly bowed, looking at the fire. He says quietly, in Bangladeshi Bengali with a soft, natural Dhaka pronunciation, not Hindi, not Nepali: "BAH-roh BAW-chhor, bhy. BAH-roh BAW-chhor KAY-oo AH-shay-nee." Hold for the last second.
Style: Roger Deakins natural light, shallow depth of field, 35mm film grain, realistic motion, keep his face exactly as in the references.
Sound: the river, wind in the pines, the fire crackling, near silence under the lines.
```

### Patch 2: E creek banter, revised E-P1 (12 s). Replaces E 8–19. Use this instead of the old E-P1.
Attach: @char_fahim_v1, @char_udoy_v1, @prop_fahim-s-horse, @prop_udoy-s-horse, @prop_udoy-s-journal, @loc_granite-canyon
```
@char_fahim_v1 and @char_udoy_v1 are the men in their reference photos; keep their faces exactly. @char_udoy_v1 has a full head of thick black wavy hair, wet and messy from the river (NEVER bald, never shaved), and small round steel wire-rimmed spectacles sitting crooked, one lens higher than the other (never black or rectangular frames). @loc_granite-canyon is the location. One speaker at a time. Dialogue in English with a slight 1890s American frontier accent. No music. No on-screen text or subtitles.
Cinematic western, 1899 American frontier, early afternoon, bright sun at creek level in the granite canyon. Three shots, 12 seconds. Both horses stand still in the shallow creek, blowing, BOTH HORSES' HEADS POINTING TO THE RIGHT EDGE OF THE FRAME.
@char_udoy_v1 sits on @prop_udoy-s-horse, the red-brown chestnut, on the left of the frame: dark brown tweed suit, soaked, a gamchha with large bold green-and-white checks at his neck, @prop_udoy-s-journal, the leather ledger, clutched to his chest. @char_fahim_v1 sits on @prop_fahim-s-horse, the very dark, almost black horse, on the right of the frame: long brown duster, soaked, a gamchha with bold blue-and-white checks under the collar, black flat-brim hat.
Shot 1 (0–5s): Medium two-shot from the side. @char_udoy_v1, his thick wet hair plastered across his forehead, his spectacles crooked, the ledger clutched to his chest, turns his head to the right toward Fahim and says: "You could have warned me about the river."
Shot 2 (5–8s): Close-up of @char_fahim_v1, still, looking toward the left of the frame at Udoy, the faintest smile at one corner of his mouth, not a grin. He answers flatly: "I did. I said ride."
Shot 3 (8–12s): Wider two-shot from a lower angle, horses' heads still pointing right. A sharp two-note whistle echoes off the canyon walls. Both men look up toward the canyon wall on the LEFT of the frame; Udoy shades his eyes with one hand. Hold.
Style: Roger Deakins natural light, 35mm film grain, realistic horse motion, keep faces exactly as in the references.
Sound: the creek, the horses blowing, the two-note whistle and its echo.
```

### Patch 3: B0 wash with no glasses in frame (6 s). Replaces B0 3–9.
Optional: B0P_1's wudu can cover this.
Attach: @char_udoy_v1, @loc_river-camp
```
@char_udoy_v1 is the man in his reference photos; keep his face exactly. He has thick black wavy hair and a full beard. He is NOT wearing spectacles in this shot, and there are no spectacles anywhere in the frame. @loc_river-camp is the location. Only @char_udoy_v1 appears. No dialogue, no music. No on-screen text or subtitles.
Cinematic western, 1899 American frontier, early morning just after dawn: cold blue light turning gold on the snowy peaks, mist on the river, pine trees behind. One shot, 6 seconds.
@char_udoy_v1 wears a dark brown tweed waistcoat and trousers with his cream shirt sleeves pushed up to the elbow, and a gamchha with large bold green-and-white checks over one shoulder.
Shot 1 (0–6s): Medium shot at the river's edge, the camera on his left. @char_udoy_v1 crouches on bare wet stones; nothing lies beside him. Slowly and carefully, he washes his hands in the cold river, then his face, then his forearms up to the elbow, then passes his wet hands once back over his hair. Hold for the last second.
Style: Satyajit Ray stillness, Roger Deakins natural dawn light, 35mm film grain, realistic motion, keep his face exactly as in the references.
Sound: birdsong, the river, water splashing.
```

### Patch 4: F letter insert (4 s). Replaces F_1 4–8. Run it after step 0b.
Attach: @prop_udoy-s-letter, @loc_river-camp
```
Close-up insert, 4 seconds, late-afternoon golden light: the single handwritten sheet of @prop_udoy-s-letter, unchanged from the reference and exactly as written, lies flat on a weathered fallen log, a small grey river stone on top of it, its loose corner fluttering in the wind; the river blurred behind. No people. No music. No other text. Do not redraw or change the handwriting.
```
**Fallback:** if Seedance still scrambles the script, animate the Nano Banana letter still in DaVinci instead: a slow push-in plus a corner flutter, with no AI video involved.

## Check by ear

There's no music in any clip (checked from spectrograms).
- **B_1:** "That's a poor likeness." Fahim must not speak.
- **C1_1:** "It's a good enough one." / "I know."
- **C2_2:** "Twelve years is a long time to be lucky." / "Still too sweet." / "Leave the pot. Ride now." It must be crisp.
- **D2_2:** "AHL-lah ray!" Udoy re-records it if it sounds garbled.
- **E_1:** Rakib's "bh-eye" must be one syllable.
- **B0_1 and F_1:** a faint steady hum at about 196 Hz. Check for it; I'll notch it in Fairlight.

## Regenerate list

About 38 s of Seedance in total, all free on the website:
1. Element fixes: Udoy's glasses, and the letter spatters.
2. Patch 1 (16 s).
3. Patch 2 (12 s).
4. Patch 4 (4 s).
5. Patch 3 (6 s), optional.
6. E-P2, only if "bhai" sounds wrong.

## New wanted poster (23 Dec, the user's choice)
The new poster has a younger Udoy with a light beard. It replaces the old one everywhere. Shots with the old poster: B_2 13–20, the flash-forward still, and the Episode 2 recap (B_2 15–16.5). Retake them all with this setup; the rest of Clip B stays.

### Poster picture, one edit first (Nano Banana, 4:5) · attach the new poster · then swap it into `@prop_wanted-poster`
```
Keep this poster exactly the same: the same words, lettering, portrait, stains, paper and layout. Change only the four corners: remove the four iron nails and leave a small torn, rust-stained nail hole in each place. Nothing else changes.
```

### Poster setup (30 s) · first swap the picture in `@prop_wanted-poster` · attach `@prop_wanted-poster`, `@loc_river-camp`
```
@prop_wanted-poster is the printed poster in its reference image; keep its portrait, its words and its layout EXACTLY as in the reference in every shot, with nothing added or respelled; it reads "WANTED", "THE HINDOO BOOKKEEPER", "$500 REWARD", "PAYROLL ROBBERY · 1887". There are no nails in it. @loc_river-camp is the location. No faces of living people anywhere; one hand appears in shot 1 only. No dialogue. No music. No added on-screen text or subtitles.
Cinematic western, 1899 American frontier, bright late morning in a green mountain valley: a small campfire inside a ring of grey river stones, white and grey ash, a few low flames pale in the daylight; a fallen log just behind it, grass and a wall of dark pine trees beyond, no river in view. The sun is behind the scene: deep contrast, dark shaded stones and log, small patches of hard light, rich dark tones, never bright or washed out. Six separate shots with clean cuts, 30 seconds.
Shot 1 (0–4s): Medium close shot at ground level, side-on to the fire ring: a man's hand in a long brown duster sleeve reaches in from the RIGHT and drops the open yellowed poster. It lands face-up on the embers. The hand leaves.
Shot 2 (4–11s): Close-up from directly above: the whole poster lies flat and face-up on the embers, fully readable, still for two seconds; then small flames creep in from its edges and the paper browns and blackens slowly from the outside. The portrait stays untouched.
Shot 3 (11–16s): Extreme close-up of the printed portrait only: the young man's face and his small round spectacles. Heat shimmer wavers over the paper, thin smoke drifts across it, and a black burning edge creeps in from the RIGHT, stopping before it reaches his face.
Shot 4 (16–20s): Low side-on shot at the height of the stones: the burning poster curls upward, thin smoke rising, the dark log and pines out of focus behind.
Shot 5 (20–25s): Close-up from above: only the middle of the poster is left, the portrait; the flames close in on it from every side and the paper turns black.
Shot 6 (25–30s): Extreme close-up of the ash: one small scorched scrap is left, showing only the printed eyes behind round spectacles. A breath of wind lifts it out of the frame. Hold on the empty ash.
Style: Roger Deakins natural light, shallow depth of field, 35mm film grain, realistic fire and paper.
Sound (natural sound only, no music, no score, no musical tones): paper landing, fire catching and crackling, the river, wind in the pines.
```

**Poster setup shot (23 Dec 12:04), keep, no retake.** Cut times in the 30 s clip:

| Beat | In – out | Verdict |
|---|---|---|
| hand drops the poster on the embers | 0.4 – 3.9 | keep |
| whole poster, readable, edges start to burn | 4.2 – 10.5 | keep; spelling correct; also use 4.2 – 5.7 for the flash-forward and the Episode 2 recap |
| the portrait, burning edge from the right | 10.8 – 15.3 | keep; matches the ship photo |
| poster curls, smoke | 15.7 – 19.8 | keep |
| the portrait burns away | 20.1 – 24.4 | keep |
| scrap with one eye lifts off | 24.8 – 25.8 | optional; ends better on the portrait |
| empty ash | 26.3 – 29.9 | breather, spare |

**Cut order (Critics B):** shots 1 and 2, then "That's a poor likeness."; shot 3 on "That's from the ship. Six of us had that picture."; shots 4 to 6 only after that line and before the boot goes on the fire. If the floating scrap in shot 6 looks like magic, end on shot 5.
