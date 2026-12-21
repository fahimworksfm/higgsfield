# Score v2: Seedance style (21 Dec 2026)

The user disliked score v1 (esraj, dhol, busy cues) and asked for music like Seedance's own in the older 4:42 cut.
Seedance's recipe (from the old prompts' Sound lines): a lone harmonica; a whistled melody with reverb-drenched twangy guitar; a single sustained twangy guitar note; deep low brass swelling; one low drum hit after the big line; one low cello note; silence under key lines. The baked music centres on **A (A minor)**.

ElevenLabs Music `eleven_music_v2_5`, 15 cues, one take each, 2,662 credits, flow "Ride Now score v2 (Seedance style)". Every prompt starts: "Minimal Ennio Morricone spaghetti-western film score in A minor, sparse and spacious, lots of silence: lone harmonica, whistled melody, reverb-drenched twangy electric guitar, deep low brass, low cello, occasional single low drum hits. No esraj, no tabla, no dhol, no synths, no vocals, no choir."

Placements are in `edit/score_mix_v2.py` (cue, start, gain). Music ducks 8 dB under speech and sits 4–8 dB under each scene.
- **Episode 1 (E1-V1 times):** hist 0:10.08 · dawn 0:17.08 · poster 0:52.1 · cello 1:21.6 · chase 1:27.1 (drive from the scouts, stop on the creek cut 2:02) · rim 2:13.5 · stinger 2:26.4 (peak on the title).
- **4:42 cut:** camp 0:00 · canyon 0:19.6 · Mizan 0:53.35 · mission 1:24.9 · ridge 1:47.9 · brother 2:36 · stampede 3:58.9 · end 4:32.4.

Four deliveries: each video with the clone voices and without.
- Episode 1 "no clone": Udoy's clone lines back to Higgsfield's voice, but "বারো বছর" and "আল্লাহরে" stay Udoy's own recorded voice (Higgsfield's Bangla didn't sound like Bangla). Fahim and Rakib are Higgsfield's.
- Episode 1 "clone": Fahim (Fahim BN clone), Udoy (Udoy EN clone), Rakib (Rakib EN clone).
- 4:42 "no clone": the original audio; "clone": v3 (all clones except Apurbo and the supporting cast).

## Episode 1 v2 fixes (21 Dec 2026)
- **"বারো বছর" too loud:** matched to Udoy's line just before it ("That's from the ship…"): EQ toward that line's tone (±6 dB, 1/3-octave), level 1.5 dB under it, a touch of short early reflections for outdoor air. Result: 1.4–1.6 dB under the "ship" line in both versions. (`edit/ep01_fix_12years_and_train_tail.py`)
- **Sudden pause after the train:** the lantern shot's rain and whistle ring out over the history card (echo taps, 7.4 s fade) with a rain bed from the cold open; the history note moved to 0:12.8 (−9 dB); the dawn's birds and river pre-lap 1.2 s before the fire; the dawn cue starts 0:16.3 with a 1.5 s fade. The quietest moment is now about −44 dB (was digital silence).

## Episode 1 v4 (21 Dec 2026)
- **Fahim's clone removed** (user: his Seedance voice fits better). Rule from here: **Fahim keeps his Higgsfield/Seedance voice; no clone.** This settles the parked Fahim EN/BN question. Clones stay for Udoy, Rakib, Mizan, Sumit.
- **Camp ambience under "বারো বছর":** 4.8 s of river and air from the 10:14 close-up (1.6–7.6 s, no speech) laid under 75.4–80.2 s at the "ship" line's background level (−47 dB in the gaps), 0.5 s fades. The pause between the halves now holds at about −36 dB like the lines around it.
- **Letter-alone shot removed:** E1-V1 145.333–147.542 s (the letter on the log plus the first 6 frames before the hand). Rakib's shot cuts straight to the grey sleeve reaching in. The cut is now 2:36; the stinger moved to 144.19 s so its peak stays on the title.
- The 4:42 cut is on hold (user: work on Episode 1 only). Its no-Fahim-clone version exists (`OldCut_CLONE_newscore_v2`) but was not sent.

## Episode 1 v5: Rakib's new look (21 Dec 2026)
New clip `You_Riding_The_Wrong_Way_Bhai.mp4` (12 s: 0–2.9 wide silhouette on a dark rocky rim, 2.9–12 close-up, line 7.25–8.75 s). Rakib's new look: **bare-headed, swept hair**, red-and-white gamchha, black coat, maroon shirt and waistcoat.
Cut (v4 times): shot 35 (look up at the whistle) → eagle only, 134.0–135.2 → new clip 0–11.0 → the grey sleeve (v4 145.333). Total 2:37.
Clone version: the new line → Rakib EN (150 credits), CU ambience bed. Both versions level-matched to the old Rakib line. Stinger moved to 145.06 (peak on the title).
**Continuity for Episode 2:** the prompts still give Rakib the grey felt hat; update them to the new look before shooting.

## Episode 1 v6 (21 Dec 2026)
- **Eagle removed** (user didn't like it): shot 35 (look up) cuts straight to the new Rakib clip at 134.0 s. Total 2:35.8. Stinger at 143.86 s; Rakib's line about 141.1–142.9 s.
- **"বারো বছর" sounded deep:** measured pitch was not the cause in the clone version (115 Hz vs about 101 Hz on his previous lines); the line carried about 6 dB more at 600–1,000 Hz and 2 dB more at 250–600 Hz than the "ship" line. Fixed with an iterative band match to the ship line (3 passes, 1–3 kHz fixed): now within 0.1–0.6 dB in every band. No-clone version: also +2 semitones (rubberband, formants preserved), 96 → 110 Hz, toward Higgsfield's lighter Udoy voice (a full match would be +4.6).
