# Sound rebuild: Episode 1 V5 and Episode 2 v11 (23 Dec 2026)

Pictures are unchanged (Ep 1 V4, Ep 2 v10). Only the sound is new. Checked by blind listening (`edit/listen.py`, `edit/ears.py`), not by a person: the last ear is Fahim's.

## What was wrong
- **The old score was mostly modern trailer sound** (risers, sub-bass booms, synth pads). Of the old cues only the cold-open harmonica, the Ep 1 dawn harmonica and guitar, and the `o5b_brother` harmonica have long clean acoustic stretches.
- **The video generator put its own synth music inside several clips.** Ep 1: 0:07-0:12, 0:36-0:42, 1:30-1:34, 1:43-2:00, 2:24-2:30. Ep 2: 0:03-0:05 and the last shot. No score laid on top could sound like 1899 there. **Prompt every future clip with "no music, natural sound only", and run a music check on each new clip.**
- Short looped backgrounds were heard as loops. Thirty-second outdoor recordings now run under every scene.

## What changed
| | Episode 1 V5 (`ep01_sound_v5.py`) | Episode 2 v11 (`ep02_sound.py`, `score_ep02.py --score acoustic`) |
|---|---|---|
| Music | cello, mandolin, guitar, whistle, harmonica | the same family |
| Backgrounds | camp fire, creek, prairie wind | prairie, rim wind, creek, dust |
| Baked-in music | those stretches rebuilt with real effects; 1:44.9-1:46.1 ("আল্লাহরে") untouched | recap rim shot and last shot rebuilt |
| Lines | "Still too sweet" was chopped at the cut: end of the word restored | "Udoy!" is now Rakib's Bangla clone; Rakib's three quarrel lines are one voice (voice changer) instead of one pasted word |
| Other | siren-like wail at 1:11 removed; 1.5 dB louder, to match Ep 2 | canyon echo on the shouts |

## Blind old-against-new (two listeners, order swapped)
Ep 1: new preferred in most windows, ridge 4 of 4. Ep 2: new preferred in most windows; the ambush (2:33-2:42) stays split 2-2: one listener hears the strings there as modern.

## Still open
- "Apurbo" (Ep 2, 1:51) is smooth now but listeners who don't know the name hear "a poor boat". Needs Rakib's own recording.
- "bhai" is heard as "pie" (Ep 2 0:29 and 1:37, Ep 1 2:31). Rakib's own recording again.
- The strings stop dead as the boulder goes (Ep 2, 1:15) and as the bandit hits the water (Ep 1, 1:57). That is on purpose; every listener notices it.

## The "12 years" line (Ep 1, 1:14)
The old version was Udoy's first memo sped up 15% and put through a noise remover and the voice changer: boxy, higher than his other lines (111-120 Hz against 97-102). He re-recorded it on 23 Dec: clean, the right length at its own pace, 95-98 Hz. Fahim chose that recording through Udoy's EN clone (option 2), with 0.3 s more air between the sentences (`edit/ep01_twelve_years.py`). Finals are at -15.5 LUFS, true peak about -1.4 dB.
Gemini's speech voices work through the OpenAI-style address (`chat/completions`, `modalities: ["audio"]`, lowercase voice names), but not its native address with our key. Not tried yet: the credit ran out. The dollar figures in `listen.py` for the hydrogen, neon and pro models are guesses and came out too low.

## Episode 1 V6 (24 Dec): re-cut around 1A, 1B, 1C and the Muse clip M12
Built by `edit/ep01_recut_v6.py` (shot list, colour, voices, beds and music in one place). 3:07.
- **In:** trout, second cup, trout gone, "Fahim bhai", 1B's camp talk with "Leave the pot. Ride now.", cup into the coat, riderless horse, canyon light, all of 1C, Toofan's tail, lone cup before the letter.
- **Out:** V4's camp close-ups, kicked dirt over the fire, long empty creek, falling stones, old creek talk, the rider on the skyline.
- **"Still too sweet":** 1B 24.30-25.62 (before that the pot is in frame), cropped 4x above the pot.
- **Home river (H1A, 0.5-3.1, mirrored):** what Udoy sees when he looks up from the letter.
- **Voices:** Udoy's new lines go through his English clone; "Baro bochhor" is the approved recording; "Fahim bhai" is his Bangla clone until he records it.
- **1A, 0-8 s, has a steady synth tone (196 and 393 Hz):** its sound is not used there.
- **Season whistle:** two notes, about 2050 then 1480 Hz, with canyon echo, taken from 1C 18.12-20.0 (the script writes `rakib_whistle_season.wav`). Not yet put into Episode 2's opening.
- **1887 to 1899:** undecided; the history card still sits between them.
- **Free line check:** sherpa-onnx with the whisper-turbo model from its GitHub releases runs locally, no credits.

## Episode 2, v12 (24 Dec)

v11 plus additions; 193.5 s became 206.75 s.
- Cold open: Rakib and Toofan (P2) before the rim shot. Its own whistle is replaced by the season's two-note recording
  (`--whistle`), at 0:10. The rim shot now starts after its old whistle, so there is only one.
- Clay pot drop (H1A) after the gur is shared, 2.4 s.
- Argument scene: the three wall colours (blue, green, olive) are graded to one grey: WIDE, WALL, QUARREL, EVENING.
- Already in v11, unchanged: Setup 8 "Ride!", horses drinking, Fahim alone, sharing the gur, Udoy's whisper.
- Left out for pace: wringing the gamchha, the canteen, all of M12.
- Still waiting: Rakib's own "Bismillah" (D2, 1:23).
