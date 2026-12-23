# Ride Now, Episode 2 "The Pass": rough cut v1 (22 Dec 2026, overnight)

**Runtime:** 2:49, with the recap, end card and stinger. The boulder goes over at about 1:21.
**Built from:** the 18 Seedance takes on Higgsfield, all of them already generated. No Higgsfield credits were used.
**Follows:** `EP02_EDL.md` and the director's notes, then the critics' free fixes (`EP02_REVIEW_V1.md`).
**Tools** (in `edit/`):
- `ep02_assemble.py` builds the cut and each separate shot.
- `score_ep02.py` lays the score.
- `revoice_multi.py` swaps Udoy's voice.

## What the overnight cut does
- **Recap (8 s):** the poster burns → the lasso splash → Rakib on the rim → the grey sleeve pockets the letter, with **Mizan's "আম্মা… Still sweet."** (Ep 1, take 2) over it. This tells a new viewer who the grey sleeve is.
- **Cold open:** no "EARLIER THAT MORNING" card, because the "12 YEARS LATER" card fell flat in Ep 1. The same rim and the column of dust carry the time jump.
  - New insert: Toofan's ears flick and his head comes up (Insert I 12–14.5) before Rakib sees the dust.
- **Title:** RIDE NOW (Rye), with no episode name, as in Ep 1.
- **Back to the present:** Ep 1's E_1 0–2.5 (Fahim and Udoy ride into the canyon) goes before Rakib's "wrong way, bhai".
- **Flips removed** on B0 (Rakib) and F1 (Udoy). The raw takes already look the right way: Rakib down-right to the brothers, Udoy up-right to the far rim. The EDL had them flipped, which turned their eyes away.
- **New breather:** F_1 4–7, the empty canyon in late light, between the creek quarrel and Udoy looking up.
- **New insert:** a crack opening at the base of the boulder (Insert I 4–6.8), before the high angle on the riders.
- **Trims:**
  - C1 starts at 1.5 s.
  - D1 high angle: 2.5 s with a slight punch-in.
  - Riders reining in: 3.5 s.
  - A2: 3.4 s.
  - F2 far rim: W2 1.0–5.5 with a punch-in. Udoy's "That's not the law" plays under it.
- **G4** cuts to black on Udoy's last word.
- **Sound:**
  - The hum is notched per clip: 110.7 Hz in F; 90 Hz in R1, E and RC; about 117 Hz in W2, H and B; 109 Hz in RA.
  - H's sound is replaced with quiet canyon wind.
- **Subtitles** only on the non-English lines:
  - "Easy, Toofan. Easy."
  - "Eat your gur." / "The brothers are coming today."
  - "In God's name!"
  - "Amma's letter."
- **Voices:** only Udoy is cloned (his EN voice changer on his two lines). Fahim and Rakib keep their Seedance voices. A no-clone version is included too.
- **Score:** 13 new Seedance-style cues (A minor; harmonica, whistle, twangy guitar, low brass; no esraj or dhol).
  - Each cue is pinned to its shot.
  - The score dips gently under lines: 6 dB normally, deeper only where a line would be buried, with 0.35 s ramps. No hard ducking.
  - Half a second of only wind as the boulder tips, a big boom on the impact, and a hard cut to black after "Ammar chithi".

## Check by ear (I can't listen)
1. **C2: Fahim says "Run!", not "Ride."** The transcript hears "Run!". "Ride" matters for the show's name. Re-record it, or keep it.
2. **G4: Udoy's whisper sounds like "আমার ছেতি" (amar), not "আম্মার চিঠি" (Ammar chithi).** That changes "Amma's letter" to "my letter". **Ask Udoy to record "আম্মার চিঠি" as a whisper**, and I'll drop it in.
3. **"Bismillah"** is muffled by the gamchha, as the dailies warned. Rakib's phone re-record would fix it.
4. **Mizan's line in the recap:** check that it reads as Mizan, and as a memory.

## Missing shots: the critics' list (prompts in `EP02_REVIEW_V1.md` §5)
| Rank | Shot | Goes between | Length |
|---|---|---|---|
| MUST | **E0 The way down**: Rakib comes down the goat trail and the three are together for the first time; he says "OO-doy" | D2_thank_me → E1 | 7 s |
| SHOULD | **F0 Ride on**: the three in single file, late gold light (a breather) | E5 → F1 | 5 s |
| SHOULD | **G0 The mouth**: the three gallop toward the gold canyon opening | F3 → G1 | 4 s |
| NICE | **D1b Too close**: the posse thirty yards behind the brothers | D1_crack → D1_riders_below | 4 s |
| NICE | **C1b White horse in the dust** | C1 → C2 | 3 s |

**Expected score:** about 8.2 now with the free fixes, about 8.7 with E0, F0 and G0.

## Lessons from Episode 1 used here
- **Clarity first.** The friend who felt lost is why the recap now names the letter's thief by voice, and why E0 (the three together, Udoy named) is the MUST.
- **No time or name cards.** The year card and the RIDE NOW title are fine.
- **Subtitles only on foreign lines,** bottom centre, same font as Ep 1.
- **Only Udoy is re-voiced,** and his clone is a voice changer, never TTS.
- **Gentle score dips.** Never re-time or process a line that sits on lip sync.
- **Continuous ambience under swapped lines,** so nothing sounds recorded in a booth.
- **No eagles or hawks,** and no shot of a letter alone.
- **Fahim cuts the final in DaVinci.** Give him the assembly, the separate shots, a full-mix WAV and a score stem.
- **Check eyelines against the raw frames,** not the notes: two "flip" notes were wrong.
- **Transcribe the assembled cut** to catch missing or misspoken lines. It caught "Run!" and "amar".

## Credits used overnight
- **ElevenLabs:**
  - Transcript: 901.
  - Score (13 cues): about 1,275.
  - Udoy's two lines: about 120.
  - **Total: about 2,300.**
- **Higgsfield:** 0.

## Rough cut v3 (22 Dec, evening): 3:19
New footage, all of it from 30-second coverage clips, cut in post:

| Shot | From | Where it goes |
|---|---|---|
| E0 The way down | E0 0–8.04 | after "Don't all thank me…" |
| F0 Ride on | X 4.8–8.9 | between the creek quarrel and Udoy looking up; replaces the empty-canyon breather |
| G0 The mouth, into the sun | X 15.8–18.9 and 20.6–22.2 | between "That's family" and the valley |
| C1b The white horse in the posse | Y 4.2–7.3 | after the posse pours in |
| Udoy looks back / Fahim drives on | Y 7.6–10.9 and 11.3–14.6 | intercut with Rakib at the boulder |
| D1b Too close | Y 0–3.9 | after the crack |
| High angle | Y 18.2–21.4 | replaces the old D1 high angle, where the riders were too small |
| Posse charges | Y 21.8–24.2 | between Udoy's escape and the wall coming down |

**Spares:**
- **X:** 0–4.6 (side-on ride; Udoy wears a hat in it), 9.1–11.9 (hooves), 12–14.8 (hand on satchel), 23–26 (hooves) and 26.2–30 (empty canyon mouth).
- **Y:** 14.8–18 (hooves) and 25.8–30 (empty narrows).

**Lesson:** riders without a character Element get hats, so write "NO HAT" for every hatless brother.

## Rough cut v8 (23 Dec): 2:57
- **Recap:** it now plays as a memory (faded sepia, grain, a vignette), then 1.2 s of black and silence before the cold open in full colour. There's no card; Fahim found two RIDE NOW cards odd.
- **Mizan's "আম্মা… Still sweet.":** the production sound is now only 3 dB down, not 8. The voice is band-limited like the production dialogue, with a short outdoor echo, so it no longer sounds recorded in a booth.
- **Word fixes** (ElevenLabs v3, clone voices, spliced onto the lips):
  - **E0:** "Udoy" (Rakib's EN clone).
  - **E2:** only the word "Apurbo" (Rakib's EN clone). I took 0.17 s out of the pause before "Twelve years", so the rest of the line stays in sync.
  - **G4:** "আম্মার চিঠি" (Udoy's BN clone, take 3, at 1.2× speed).

## Voice test (23 Dec): keep the clones
I tested ElevenLabs Voice Design for Rakib against his clone: three candidates, Bengali accent with a frontier drawl worn in. **Fahim chose to keep the clone.** The designed voice is saved but unused: "Rakib frontier (design)" `SxaGVhcEsF2ugBOS5zCn`. Remixing an existing clone isn't possible with the MCP tools.

## Rough cut v9 (23 Dec): 3:05, with the new pick-ups
Cut times come from the director's session (`EP02_EDL.md` and `EP03_EDL_NOTES.md` on `main`).

| Shot | Source | Note |
|---|---|---|
| Recap poster | POSTER 4.2–5.8 | the new wanted poster |
| Fahim hears the posse | S8 0.6–3.6 | replaces B 11.2–14.0; shadows lifted, blue warmed |
| "RIDE!" | S8 4.6–7.6 | replaces C2 ("Run!"); same grade |
| Fahim alone | S8 12.2–15.8 | after "You left him."; 150 %, top left, hides three stray riders |
| Horses drink | S8 8.6–11.0 | 140 %, left, hides the wrong third horse |
| Sugar shared | S8 21.5–24.5 | Rakib gives Udoy the gur; pays off the cold open |
| "আম্মার চিঠি" | S3 26.05–27.95 | new whisper, confirmed by Fahim; own sound, so the ElevenLabs take is out |

- **Not used:** the canteen (reads as a liquor flask) and the gamchha wringing (spare, S8 17.5–20.6).
- **Score:** the cold open's harmonica returns from the horses to Rakib riding alone. The far-rim cue now starts on Udoy looking up, so it no longer runs out before "That's family."
- **Mizan's recap line** is about 10 dB louder; v8 had it too low.
- **Tools:** `ep02_assemble.py` renders in parallel with `--cache`; `ep02_dialogue.py` does the voice passes; `ep02_speech.json` holds every line in source time.

## Episode 1 V4: the new poster (23 Dec)
`edit/ep01_poster_swap.py` puts it into E1-V3. Picture only; the audio is copied untouched.

| Timeline | Poster clip | Shot |
|---|---|---|
| 48.875–50.917 | from 0.30 | the poster is dropped on the fire |
| 50.917–55.542 | from 5.70 | it starts to burn |
| 64.500–67.167 | from 12.40 | the portrait, over "Six of us had that picture." (new cutaway) |
| 78.583–80.583 | from 20.90 | the portrait burns away, after "Twelve years nobody came." (new cutaway) |

## v10 (23 Dec): 3:13, the cutting pass
Both critics panels judged every cut of v9 (`EP02_REVIEW_V9.md`), then checked v10. Runtime was not a limit.

**What was wrong in v9, and is fixed**
- **Sound drift.** Shots weren't whole frames, so sound slipped about 0.3 s against picture by the end. Every shot is now an exact number of frames.
- **A lost line.** v7 trimmed off Rakib's "...So's everybody else." (RA 14.2–15.35). A4 now runs to 16.0. Never cut it before 15.4.
- **The slide was out of order.** Now: heave, boulder, wall falls, Udoy outruns the dust, posse skids, brothers look back, the cough.
- **Hats in the valley.** G1 is now T 17.2–20.9.
- **Hard sound cuts.** `ep02_sound.py` builds the production track from the source clips: a crossfade at every cut, a continuous bed per scene, sound leads and trails, and even dialogue levels.

**New beats:** the brothers waiting below (E0 0.1–2.4); "And a white horse." and "Twelve years." over Fahim's face; Fahim silent after "You left him."; hooves digging in before the race; the dust settling, then Udoy seeing the riders.

**Dissolves** only where time passes: inside the recap, morning to canyon, quarrel to rest, rest to dusk, canyon to valley, and the brothers pulling up.

**Lesson:** when a review says "trim", check the line list first. A line that isn't in `ep02_speech.json` isn't protected.
