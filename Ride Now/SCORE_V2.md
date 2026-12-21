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
