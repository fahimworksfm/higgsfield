# RIDE NOW, Episode 1: the edit, and what's left before it

Continues `HANDOFF.md` (20 Dec 2026). The clips are generated; this file covers the last fixes and the cut.

## 1. Fix the letter Element (`@prop_udoy-s-letter`)
Nano Banana, edit mode. Upload the current letter image as Image 1. Keep the aspect ratio of Image 1.
```
Image 1 is a handwritten letter on a single sheet of old paper. Remove every ink spatter, blot and splash that sits over the words or in the margins, and restore the paper underneath them so it matches the paper around it. Keep the handwriting exactly as it is: the same Bengali letters, the same lines, the same position, the same brown-black ink and the same slightly uneven hand. Keep ৭৮৬ at the top. Keep the paper's colour, texture, folds and edges. Change nothing else: no new words, no new marks, no Hindi or Devanagari letters.
```
If the edit changes the handwriting, make the letter again from scratch instead (Image 1 left out, aspect 3:4):
```
A single sheet of 1899 writing paper, flat and straight-on, filling the frame, cream paper slightly yellowed, one soft fold across the middle. Handwritten in brown-black iron-gall ink with a steel dip pen, in neat but slightly uneven Bengali script (never Hindi or Devanagari), clean, with no ink blots or spatters. At the top centre: "৭৮৬". Below it, these lines, left-aligned:
"আম্মা,"
"আমার সালাম নিবেন। এখানকার নদীর পানি খুব ঠান্ডা, তবু চা এখনো মিষ্টি।"
"সবাইকে বলবেন, আমি এখন কেরানি। প্রায় সত্যি।"
The last line stops short, as if the writer was interrupted. Nothing else on the page. Even soft daylight, sharp focus, photorealistic.
```
Then replace the image in `@prop_udoy-s-letter` and regenerate **Clip F** (prompt unchanged in `EP01_FINAL_CLIPS.md`).

## 2. Still to do (from the handoff)
- Udoy's Element: round steel spectacles portrait (prompt under "Stop the glasses drifting for good" in `EP01_FINAL_CLIPS.md`).
- Patches B0-P, E-P1, E-P2, then F (prompts in `EP01_FINAL_CLIPS.md`).
- Recordings: Udoy's letter voice-over and Mizan's stinger. Keep them out of the repo (it is public).

## 3. The cut is a script: `Ride Now/edit/`
- `ep01_edl.json`: the cut. Every segment, card, subtitle and voice-over spot, in seconds. Ordered as planned: burning poster → A (+ "1887") → TWELVE YEARS LATER → B0 cross-cut with the rider → B (tracker + name cards for Udoy and Fahim) → C1 → C2 (stone trimmed to 2 s) → D1 (tracker at the ford) → D2 → E with the E-P1 and E-P2 patches (tracker, Rakib's card) → 1 s black → F → RIDE NOW title → history card → end card.
- `cut.py`: builds everything from the clips. If a patch is missing it falls back to the original shot and says so.
- `fonts/`: Rye, Playfair Display, Homemade Apple, Special Elite, Source Serif (free Google Fonts, from the style sheet in `TEXT_AND_TITLES.md`).

**How to run it** (on any machine with Python 3, Pillow and ffmpeg):
1. Download the takes into one folder and rename them `A.mp4 B0.mp4 B0P.mp4 B.mp4 C1.mp4 C2.mp4 D1.mp4 D2.mp4 E.mp4 EP1.mp4 EP2.mp4 F.mp4`.
2. Put the recordings in the same folder as `VO_udoy_letter.wav` and `VO_mizan_stinger.wav` (optional; the production audio is ducked under them).
3. `python3 "Ride Now/edit/cut.py" --clips <that folder> --out <output folder>`

**It delivers:** `RIDE_NOW_EP01.mp4` (graded, subtitles burned in), `RIDE_NOW_EP01_clean.mp4`, `RIDE_NOW_EP01.fcpxml` for DaVinci (File → Import → Timeline; relink media if asked), `RIDE_NOW_EP01.srt`, `stems/production.wav` and `stems/voiceover.wav`, `cards/*.png`, `RideNow_Western.cube` (the grade: warm mids, slightly cool deep shadows, soft blacks, −10 % saturation) and `cut_report.txt` (the running time and every fallback).

**Running time of this first pass:** 2:58 with the cards (tested end to end with placeholder clips); the ford lands at 1:30. That's longer than the 2:05 plan: the clips have more story than the plan's timings allowed. After a first viewing, tighten B (the poster), C1 and the head of E, in that order.

**Not in the script, done in Resolve:** the score (harmonica from the rider, silence under C1/C2 with one cello note on "lucky", whistle and guitar from "Ride now" to the whistle in E, one drum hit on the black, hooves rumbling under F), the fire overlay on the flash-forward, the freeze-frame push-in under the name cards, and the pre-lap of the ridge wind under the boot. In/out points are first estimates from each prompt's shot timings: re-time them after watching the real takes.

## 4. Getting the clips to Claude
The cloud session's Higgsfield CLI isn't signed in, so it couldn't pull the clips. Either:
- run `cut.py` yourself (step 3 above), or
- put the twelve clips in a Google Drive folder and share the link in chat; Claude downloads them, cuts, and sends back the MP4 and the timeline.

## 5. Cut 1 (20 Dec 2026, 07:35)
Clips pulled read-only with the CLI (no generations). Takes used:
- A, B0, B0-P (06:36), C1, D1, E, F: the only Seedance 2.6 takes.
- **B: take 2 (04:56)**: gamchha on Udoy, the poster-drop shot, the poster flat and readable. Take 1 had no gamchha and no drop.
- **C2: take 2 (05:16)**: gamchhas on both and Fahim standing; take 1 lost the gamchhas.
- **D2: take 2 (05:44)**: gamchha continuity with C2, rope trails back taut.
- E-P1 and E-P2 not generated yet: the original E is used (Udoy's thinning hair shows in the creek two-shot).
Result: 2:56, ford at 1:30. Notes for cut 2: move the "1887" card up (it sits on the envelope); re-time the B0 cross-cut against the real takes; tighten B and C1.

## 6. Separate clips for the user's own DaVinci edit (20 Dec 2026, 09:45)
The user cuts Episode 1 themselves. They kept: "1887" on A, the RIDE NOW card (no episode line), the history card. They dropped: TWELVE YEARS LATER, name cards, time stamps, the credits card, my cut.
`edit/clips.py` makes full-length 1080p clips, no grade: `A_1887`, `B0_letter` (Udoy's letter written on in handwriting, upper left, 11.4–20 s), Bangla subtitles only on `UdoyCU_subs` (07:39 take, 10.8–16 s), `C2_subs` (take 2), `D2_subs` (take 2, "Oh God!"), plus `Title_RIDE_NOW` and `History_card`.
Not subtitled: the 09:12 Udoy take (4 s, all three lines squeezed); F (Mizan's "Amma…" is a voice-over added later).

## 7. Udoy re-voiced with his ElevenLabs clones (20 Dec 2026, 10:15)
Voices: Udoy EN `CEg5FW7WKTxEMVcmyOwC`, Udoy BN `JkebPv80i506ElpnA8cv`. About 1,080 ElevenLabs credits.
Recipe (ElevenLabs MCP, run from `claude -p` because the plugin loads only in a new session): upload the line window (WAV) → `voice-isolator` (min 4.6 s input) → `voice-changer` `eleven_multilingual_sts_v2` with the voice_id → download MP3. Hosts needed: `api.us.elevenlabs.io`, `elevenlabsusercontent.com`.
Mix: `edit/revoice.py` matches each new line to the original's loudness (LUFS), replaces only the line windows, fills them with the clip's own ambience (`--tone-at` for action shots), keeps the rest of the original audio, and writes a voice-only stem.
Windows (cut points from scene detection): B take 2 19.71–26.04 · C1 3.63–9.63 · C2 take 2 0–5.25 · D2 take 2 2.79–6.0 (sent as 2.79–7.5, ambience from 6.3 s) · Udoy close-up 07:39 0–10.67 EN, 10.67–16.04 BN · creek two-shot 07:50 0–4.83.
Letter voice-over: `eleven_v3` text to speech in Udoy BN, two takes (10.1 s tight, 13.3 s with a pause before "প্রায় সত্যি").

## 8. Fahim's own voice (20 Dec 2026)
Fahim recorded his six lines on a phone (no credits). **Kept: v2** (second memo, 24 s): cleaner, about 3 dB louder.
Each line was cut from the memo, sped up at most 20% (`atempo`, 0.85–1.2) to match his mouth length, placed at the measured onset of the Higgsfield line, and level-matched to it (then −4 dB on the short lines, where median matching ran hot).
Placements: C1 "It's a good enough one" 1.90 s, "I know" 11.12 s · C2 take 2 "lucky" 6.90 s, "Still too sweet" 11.34 s, "Leave the pot." 12.66 s, "Ride now." 13.66 s · creek two-shot 07:50 "I did." 5.63 s, "I said ride." 6.68 s.
Delivered: `C1_UDOY_FAHIM_v2`, `C2_subs_UDOY_FAHIM_v2`, `EP1_creek_UDOY_FAHIM_v2` and Fahim-only voice WAVs. Recordings are not in the repo.
Still waiting: Udoy's recording of "বারো বছর, ভাই। বারো বছর কেউ আসেনি।" (the cloned Bangla didn't sound like Bangla, because the voice changer keeps Higgsfield's pronunciation).

## 9. Udoy's own Bangla (20 Dec 2026)
Udoy's WhatsApp memo (32 s), transcribed with ElevenLabs Scribe (175 credits) to find the lines. Used only the Bangla: the letter (0.82–9.72 s, ends at "কেরানি", no "প্রায় সত্যি"), "বারো বছর ভাই, / বারো বছর কেউ আসেনি।" (20.38–21.94, 22.36–24.00), "আল্লাহরে!" (25.70–26.16). His English is not used; the English stays the ElevenLabs clone.
He speaks about twice as slowly as Higgsfield's mouth, so the two halves are sped up 15% and run past the lips inside the shot (head bowed, framed for re-voicing). Cleaned with highpass + `afftdn`.
Delivered v3: `C2_subs_UDOY_FAHIM_v3` (C2 subtitles now 1.8–3.45 / 3.5–5.2), `UdoyCU_subs_UDOY_v3` (11.2–13.0 / 13.1–15.0), `D2_subs_UDOY_v3` ("Oh God!" 4.4–5.7), `Letter_VO_Udoy_own_voice.wav`.

## 10. The 10:14 Udoy take, and "12 years" matched (20 Dec 2026)
- Udoy's memo "বারো বছর…" (memo 19.9–24.6 s, padded to 4.7 s for the isolator) went through `voice-isolator` + `voice-changer` with Udoy BN (117 credits), so it matches his other re-voiced lines and keeps his real Bangla. Used in C2 (v4), the 07:39 close-up (v4) and 10:14, sped up 15%.
- 10:14 take (`hf_20261220_101450…`, 18 s, cuts 4.54 / 11.21): English 0–11.21 converted to Udoy EN (280 credits); Bangla mouth 12.1–13.1 and 14.0–15.4; subtitles 11.9–13.5 / 13.8–15.6 (`UdoyCU1014` in `clips.py`).
- ElevenLabs spent this session: about 1,650 credits.
- v4 sounded like two people: the English is the Udoy EN clone, the Bangla went through Udoy BN. **v5** runs the cleaned Bangla through **Udoy EN** too (39 credits); the voice changer keeps his Bangla pronunciation. Rule from here: one clone per character for every language.

## 11. Fahim in his BN clone (alternative to his recording)
Fahim's Higgsfield lines (C1 0–4.7 and 9.63–14.5, C2 take 2 5.25–14.29, creek 07:50 4.83–9.6) → isolator → voice changer with **Fahim BN** `z2mArQihFmNr8yoVQoVh` (584 credits). Only the spoken spans are cut back in (C1 1.75–2.85, 10.97–11.67; C2 6.75–8.65, 11.19–12.19, 12.51–13.31, 13.51–14.26; creek 5.48–6.08, 6.53–8.03), so the cup and horse sounds stay. Gains by window LUFS; "I know" +6 dB after (that window was mostly wind).
Files: `C1_UDOY_FAHIMBN`, `C2_subs_UDOY_FAHIMBN` (Udoy v5 Bangla), `EP1_creek_UDOY_FAHIMBN`, voice stems. Exact lip sync (Higgsfield timing) vs the `_FAHIM_v2` files (Fahim's own read).
**Decision:** keep the Fahim BN clone (`_FAHIMBN` files) over his recording. Rule from here: brothers' lines are re-voiced with their own clone on top of the Higgsfield performance (exact lip sync); one clone per character for every language.
