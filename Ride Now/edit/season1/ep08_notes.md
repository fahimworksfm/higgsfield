# Episode 8, Dawn: editor's notes
Runtime 2:29.5 (picture 2:23, black 0.9, card 5.5). 45 picture shots. Cut list edl/ep08.json, draft draft/ep08.mp4. It is short on purpose: every good second of the dawn footage is in it.

## Why it is cut this way
- **1887 (0:00).** Whole at last, rain only. The giver's cuff is now near black and the taker's sleeve Mizan's pale grey, tracked frame by frame: edl/ep08_1887.mkv, laid over the shot by its `grade`; made by plan/ep08_sleeves.py. **Never delete the mkv; if `in` of shot `sale` (2.65) changes, change IN in the script and render it again.** The flame dissolves into the first line of dawn.
- **"You knew."** (475255f4 25.18-25.74) is heard again, low, as the title leaves; then Udoy answers it. The break between the episodes needs that bridge.
- **The brawl (0:37-1:15): four causes, not a pile of blows.** Mateo rams Cutter; the embers. A man in a checked shirt swings at Rakib, misses, and the next frame a fist lands on Fahim, who does not notice; he shoves the man away; Rakib takes a checked shirt into the trough. Then one long duel with Kalu (slam, foreheads, boots, foreheads, lift, fall), with the other pair of brothers cut into it: Cutter throws Mateo while Rakib's heels hold. The splash and the fall are the two big hits; music stops on each.
- **What it cost.** Out of Kalu's dust comes Udoy, saving Sumit who named the crime and also kept quiet; Cutter bent double beside the man he beat; Rakib hears a man fight for breath and sits back. HOLD, no music. Nobody is looking when the grey hand takes the ledger.
- **Horses, gate** as planned. **Braid (1:41-2:01)** whole, wind only, no note.
- **Chase (2:01-2:13)**, six pieces, right to left; the creek leap is one uncut wide. One new shot, 23.42-24.12 cropped: Mizan turns back to the ride (the wrong face and the brown box are outside the frame).
- **"Red Creek."** is heard over the empty plain and the church; then the riders enter. The plan had it on Sumit's face.

## Cue wishes for the composer
0:00 rain and the train whistle only. 0:09.7 one breath of the dawn theme, gone before "You knew.". Nothing in the talk. 0:30 pulse on Cutter's first step, rising through "Hermano" and the first half of the fight; **dead stop on the splash (0:47.3)**. 0:48.8 sawed strain on the slam, tightening; **dead stop on the ground hit (1:02.8)**. Nothing at all to 1:28: breath. Dry whistle after "It wasn't me." 1:36 gallop when the horse comes out of the dust, cut off at 1:41. **1:41-2:01 no music.** 2:01 the chase at full, cut dead on "You wrote to me?". 2:19 one low bowed note under the church into black.
Rough cues are in the cut list, chosen by level curves, not by ear.

## Known weak spots
- The pickup shots (saddles, rope, "It wasn't me.") are bluer and earlier in light than the yard; warmed, not equal.
- Mizan's horse was cream in `side`, `looks`, `leap`, `side2`; it is now graded to a dusty white frame by frame (`plan/ep08_horse.py` -> `edl/ep08_<shot>_white.mkv`, laid over the shot inside its `grade`; sound, lengths and names unchanged). Left: hooves and lowest legs stay dust-brown, a few frames have a faint grey smear in the blurred grass by the hind legs, nose and bridle stay brown. If a piece is made again, give it a new file name or the engine reuses the old segment.
- Ledger: clean red-brown here, other looks elsewhere.
- Mateo's grimace at the wall (0:57.8 and 1:08) can read as a grin; Cutter's bloody mouth there is toned down.
- Rakib's bandaged hand in the forehead shots has a hairy texture at lower right.
- Udoy's lips move slightly with no line after he saves Sumit (1:06).
- Lines checked with the recogniser in the finished mix; "Hermano" alone was not recognised there (it is in the source).
- The card chord new_score/n_end_t2 at -8 dB is the loudest peak and held the whole mix 4 dB down; it is at -15 here. Ep 7 has the same problem (its mix ends at -23.9 LUFS).
