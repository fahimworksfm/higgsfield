# Episode 7, The Long Night: editor's notes
Runtime 3:38.8 (picture 3:30, blacks 3 s, card 5.5 s). 58 pictures (two of them split only for sound). Cut list W/edl/ep07.json, draft W/draft/ep07.mp4.

## Why it is cut this way
- **Night (0:00-0:28).** No sunny prologue (critic). Black, and the horse breath that closed Ep 6; then the blood. Doc closes his eyes; Rakib understands and goes on working, 7 s, not trimmed.
- **Title (0:28)** on the ash, darkened to before dawn, words low on the grey so the lone horse stays clear. Dissolve = the night passing.
- **Dawn (0:34-1:01).** The whole of c800e610 in its own order. The breath stops, 0.4 s later ALL sound stops, bed included: about 5 s of true silence over the hand that no longer strokes and the back view. Then wind creeps in alone. That is deliberate: do not fill it. The low voice at 14.55 of c800e610 (after "khachchhe") is removed; his smile is held over air.
- **Earth (1:02-1:18).** Dig, Fahim's bare hands, the braid. My addition: the hand on the mound dissolves into 2.4 s of the Ep 2 embrace (b35cb76a 21.6-24.0, no sound), then the lone tree. The embrace is the same gesture as the one 25 s earlier, forehead to forehead; without it the tree would be only a landscape to anyone who saw Ep 2 weeks ago. Far away under the tree: the two notes from the fire (44198f26 8.7), nobody answers. File W/edl/ep07_farwhistle.wav, made from the clip with ffmpeg.
- **Stay, string, trough.** Critic's order. The ektara is lifted to daylight so the light does not go dusk-noon-dusk. The trough is 29 s after the last silence and 12 s after the tree; hflip so the riders go right like every other ride here.
- **Creek (1:39-1:54).** Leaner than planned: leap, splash at the lens, straight to the punches, the hand on the wrist, the fist opening (6 s). Left out: 0fd25f98 10.6-12.2 and 16.0-16.7, where the forbidden red scarf and a bloody bandage are plain (the bandage is clean one shot later). In the last shot the scarf is killed by W/edl/ep07_red.cube.
- **Pool (1:58-2:26).** Kept whole. It ends with both brothers facing one far orange light; the next cut is that fire.
- **The sleepless mission (2:26-3:05).** New order: needle > Cutter looks over at Udoy > Udoy prays OUTSIDE, by that fire > Mizan breathes in the jute sack (two men, faces covered by their hands: a rhyme) > has it burned > sets the boy's cup > Udoy awake, who now seems to have watched him do it. That look makes "You knew." older and sadder.
- **Standoff (3:05-3:32).** One change: Sumit says "Two thousand dollars, from the railroad" on his own face; "He sold every one of us." falls on Mizan's smile, still smiling. Then it goes out. No 1887 flash. End on two fires in Udoy's glasses (speed 0.85), black, fire.

## Cue wishes
0:00-1:18 NO music at all, only the far whistle. 1:26 the plucked string must be alone. 1:35-1:42 low drum, no tune, dies in the splash. Creek and scarf: nothing. 2:19, after "I know.", one bare harmonica phrase, gone when the needle is offered. Needle and prayer: nothing. From Udoy awake (3:01) one low far note under Fahim's walk, out BEFORE "Twelve years ago". Nothing after that to the end of black. The end card must be very quiet (a note at -8 dB jumped far out of the silence; it is now -36).
Bug in the library, not in the engine: **new_score/m_quiet_t1 and t2 look like plain noise** (flat -45 dB, no pitch). Not used here; check them by ear before any other episode uses them.

## Known weak spots
- The mission walls are missing in Cutter's look across (3:03 s only).
- Luis has a waistcoat and his hat on at the sack, neither at the needle.
- Fahim's head is out of frame while he walks to Rakib (until he bends); the beaten man never moves.
- Rakib is dry at the scarf minutes after the creek; Fahim's hair is short at dawn and at the pool.
- "Never alone." has no Rakib in the picture.
- A few red threads of the old scarf can still be found in the "fist opens" shot if one looks for them.
- Mix judged from levels and word times, not by ear.
- **Level.** The episode is nearly all quiet, so the engine's -16.4 LUFS target lifts it 11.6 dB: room tone rises to about -21 dB RMS and the lines sit about 2 dB hotter than in the other episodes. It should be mastered 2 to 3 dB lower than its neighbours (needs a per-episode target in season.py; not touched). The mix also uses `gain` on quiet dawn shots (down) and on gallop, creek, leap, fist (up) so the rage is the one loud place.
