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

## LOCKED (24 Dec): Episode 1 v2 and the first Episode 2 are the approved cuts

The creator: "stick with ep 1 v2 and ep 2 v1". Don't put new clips (1A, 1B, 1C, M12, H1A, the long Rakib and Toofan clip) into Episodes 1 or 2.
The two re-cut briefs of 24 Dec, and the notes elsewhere that ask for those clips in Episodes 1 and 2, are withdrawn. The clips are kept for later episodes.
Music stays. No credits without asking.

- Delivered: Ep 1 "v5" and Ep 2 "v13". Every shot is the approved one (checked frame against frame); only the sound around the voices and the ending are new.
- `edit/cinematic.py`: darker, calmer, narrower backgrounds, softened spikes, more low end, canyon air, one slow limiter. The voices are not processed.
- Ep 1: `ep01_recut_v7.py` (sound in `ep01_sound_v7.py`); ending `titles/ep01_titles.py endA`: the coat holds, slow fade, a breath of black, then RIDE NOW.
- Ep 2: `ep02_assemble.py`, `ep02_sound.py`, `score_ep02.py`, then `cinematic.final_bus`; the title card holds 8 s.
- `--new-clips` / `RIDE_NEW_CLIPS=1` builds the unused alternatives.
- Crew's advice for the spare clips: one short step back per episode at most, at a moment of loss, entered on a matching object. First to try: Episode 4, the second cup.

## Later the same day: Episode 1 v6 and trailer v2 (asked for by the creator)

- **Episode 1 v6** (3:13) is v5 plus only what the creator named: the fish and Udoy pouring coffee, "Fahim bhai", "Riders. An hour behind me.", "Leave the pot. Ride now.", Udoy laughing and fixing his glasses after "I said ride", and the pot at the empty camp before the hand takes the letter. `ep01_recut_v7.py` builds it (`--locked` still builds v5), `ep01_sound_v7.py` the sound. No other new clips go into Episodes 1 or 2 unless the creator asks.
- `fire_out.py` takes the flames out of the pot shot (Fahim has stamped the fire out by then); `luts/mklaugh.py` makes the grade that brings the laugh into the creek's colours.
- **Trailer v2**: courtyard in rain, hand on the book, dog and bread are out. In their place, same number of frames: the mission fire from afar, Udoy and Sumit at the fire, Fahim's jump on the torch man, Udoy's prayer. Score and line times did not move.
- All eight trailer lines are the brothers' clones (isolator, then voice changer on the existing take, so timing stays): `trailer_voices.py`, then `trailer.py`. The isolator needs at least 4.6 s of sound: join short lines into one file.
- **Trailer v2 is LOCKED** (creator: "Trailer is perfect too. Lock it in."). File `RideNow_Trailer_v2_1080p.mp4`, 1:46, 2538 frames. Don't change picture, lines or score unless the creator asks.
- **Episode 1 v7** is v6 with one picture change the creator asked for: after Udoy's laugh (2:37-2:39) the two of them look up in the same clip (1C 17.25-19.875, `look_up`), then the ridge as before. Sound and length are the same as v6. The creator called everything else perfect.
- **Trailer for TikTok / Reels** (1080x1920, 1:46, same shots, frames and sound): `trailer_vertical.py`. Every shot is framed by hand (`X`), the poster and the eight riders are shown whole (`FIT`). High-bitrate master of the wide one: `SEG_CRF=5 OUT_CRF=11 trailer.py --picture-only`, muxed with the locked sound.
- **Episode 1 v7 is LOCKED** (creator: "Yes, lock Episode 1 v7. It is perfect."). File `RideNow_S1E1_1080p_v7.mp4`, 3:13, 4630 frames; `_MASTER` is the same film at a higher bitrate. Don't change it unless the creator asks.

## Episode 2 v14 (24 Dec 2026)
- Same cut and length as v13 (4819 frames, 3:20.8). Only 78 frames of picture change (908 to 985, 0:37.8 to 0:41): Fahim's leather-coat shot is now 43 frames of clip 1C in the tan coat, and the posse shot starts 1.46 s earlier. `edit/ep02_picture_v14.sh`.
- Three lines moved to the brothers' clones, voice changer on the same take: Rakib "Says thirty riders. And a white horse." and "Don't all thank me at once, bhai.", Fahim "I left him alive." `--clones` in `edit/ep02_sound.py`.
- After five reviews: a 6 ms tick taken out before "I left him alive", that line made a little darker, "horse" +3.5 dB, 160 Hz -2.5 dB under "thank me", early hooves +3 dB.
- Tried and dropped: clones for "Says who?" and "Ride!", and recolouring the leather coat (it looked flat). The leather coat stays for "Ride!" (0:47.5 to 0:50); no tan-coat take of that line exists.
- -16.5 LUFS, -1.6 dBTP. ElevenLabs credits used: about 166. Higgsfield: 0.

## Trailer v3, narrated (work in progress, 24 Dec 2026)
- Asked for after two friends saw v2: "I didn't understand what's going on", "what makes it a trailer is missing: looted money, betrayal, torture". Udoy narrates a letter to Amma. The words are the creator's choice (`TRAILER_V3_KIT.md`); a longer version that explained the plot was dropped ("this narration says everything").
- The narrator is a free local computer voice until Udoy records. No credits used.
- `edit/trailer.py` got optional settings (`opts`, and `ramp` and `tail` on a music cue). A plan without them builds as before.
- The stand-in had "no feeling, expression, depth", so the narrator is now Udoy's own clone on `eleven_v4`, whole script in one go so the emotion carries from line to line. Nine takes, three blind listens by Gemini (as an LLM step in the ElevenLabs flow, sound inside a labelled video; about 200 credits each, although it shows a hold of over 3,000).
- In the cut: Udoy BN (`JkebPv80i506ElpnA8cv`), "[strong Bengali accent] [low, weary, cinematic storyteller]" and one feeling per line; Amma as /ˈamːa/, Fahim as /ˈfaːɦim/. Runner-up: the same words with Udoy EN, more grit. Stage directions such as sighs and breaths were judged overacted.
- The accent still reads as mostly American. Only Udoy's recording fixes that.
- Waiting for: clips T1 and T2. Udoy's recording is now optional.
- Barn fire added at 1:02 to 1:08 from f1399b0b (beam 2.75, face 7.0, horse back to the barn 11.05, horse bursts in 13.2, dragged by the rope 17.08). Four filler shots came out; the length is the same. Keep out of the trailer: f1399b0b 21.0 to 24.5 (the timber hits Toofan), all of 09d81168 (blood on the shoulder) and 444eeb3c (the Doc): together they give away Toofan's death. All three are for the barn episode.
- Creator: "I like the last version", two words to fix. `edit/trailer_v3_words.py`: the "mm" of the opening "Amma" is 0.14 s longer at the same pitch; "wait up" had no stop before the t, so it now has the clear t of "plate" from the same take, with 0.04 s of silence before it and 0.03 s after. No new recording.
- Creator: Rakib's "No. That's family." should sound like him. It was the generator's take through his clone with the voice changer, which kept the generator's delivery (a speaker check put it no nearer to Rakib than Udoy's narration is). Now his EN clone on `eleven_v3` (stability 0.5, `[low, grim, quiet] No. [long pause] [heavy, bitter] That's family.`), set on his lips by `edit/trailer_v3_rakib.py`. The locked trailer v2 still has the old one.
- Creator: "i like this version of the trailer. give me the highest quality." `RideNow_Trailer_v3_1080p_MASTER.mp4`: `SEG_CRF=5 OUT_CRF=11 trailer.py --picture-only`, same sound as v3c. 1950 frames.

## Episode 2 v15 (24 Dec 2026)
- v14 with one line changed: "No. That's family." (2:29.8) is the same new read as in trailer v3 (`--family` in `edit/ep02_sound.py`). Picture identical, sound identical outside 2:29 to 2:33, -16.5 LUFS.
- Rakib's other English lines in the episode also score low on the speaker check ("Says thirty riders", "Come on", "Don't all thank me", "You left Apurbo", "You left him"). Creator, 24 Dec: "Keep Episode 2 as is". v15 stands; do not change it unless asked.
- Highest quality: `RideNow_S1E2_1080p_v15_MASTER.mp4`, about twice the bitrate of v15 (11.0 Mb/s), every shot rendered again from the source clips: `SEG_CRF=5 edit/ep02_assemble.py`, then `CUT= PRESET=slow OUT_CRF=13 OUT= edit/ep02_picture_v14.sh` (larger settings went over the 400 MB sending limit), muxed with the v15 sound. Same 4819 frames. Needs about 3 GB of free disk.
- Bigger still: `RideNow_S1E2_1080p_v15_MASTER_BIG_part1.mov` and `_part2.mov` (`SEG_CRF=5`, `PRESET=fast OUT_CRF=11`, 22 Mb/s), split without re-encoding at frame 2251 (1:33.8, start of "Don't all thank me"). Sound is v15's own track decoded to 24-bit PCM so the join is exact; `cut35/acoustic_AUDIO.wav` is NOT the v15 mix.
