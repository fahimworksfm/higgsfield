# Episode 10, THE LAST RIDE: editor's notes
Runtime 3:26.4 (picture 3:17, blacks 3.9, card 5.5). 60 shots. Source: plan/ep10_build.py (cut list) + plan/ep10_music.py (cues) write edl/ep10.json: change those, not the json. Repaired plates: plan/ep10_plates.py -> edl/ep10_{tea2,car,riders}.mkv, which must stay beside the cut list.

## Shape
0:00 title, weather leaving, a train far off · 0:05 creek, the ball held out to nobody · 0:26 five cups of tar · 0:45 the train (72 s) · 1:57 clerks, "For eighteen eighty-seven" · 2:23 the unanswered whistle, goodbyes, last entry, the line of riders · 2:51 black, it feels finished · 2:53 the last fire, "Arafat?", "Put it away.", the rider · 3:20 black, card.

## Where I left the plan, and why
- **The name stops the cup.** Plan: cup stops, then "Arafat?". Now: his smile goes, "Arafat?", THEN Fahim's cup rises and stops halfway, then a cut to the two men asleep, then his face, 3.7 s of silence, "Put it away." Cause and effect; and his eyes go to the sleepers: they must not hear it.
- **The same train whistle as 1887** (100394d7 8.05-9.9) is far off under the title and nearer over Fahim's face after the tea; it cuts to the locomotive. The night that made them calls again.
- **The robbery as five clear steps:** the target (hold until the green car passes) / the team (Fahim, Rosa with the spare horse, Rakib) / each gets on / the brakeman / the pin, with Fahim on the wrong half. Two looks straight down at the gap, before and after he runs, the second wider.
- **The club fight is split round Rakib's leap:** Fahim is swung at, Rakib leaps, hangs and laughs, Fahim ducks. His joy and his friend's trouble at the same moment.
- **060cfa7f 26.2-29.9 is in** (plan and clip map said drop: coach windows). I boarded up the windows in green. It is the one shot that shows the plan worked: one car alone, the train going on without it. A small man on its roof lifts an arm: Niloy, whose train is leaving.
- The brakeman in the sand ends at 11.2, before a windowed coach passes behind him.
- "Good." keeps the throw: the tea was a blood-red arc, now brown. The joke needs it. The sipping two-shot is out, as the critic asked.
- Riders at 0.72 speed with real in-between frames (5 s). Full frame, never cropped.
- The guard's cavalry trousers behind "So will we." are grey now. The paper in d02f9233 is pulled to the cream of Ep 9's.
- Grasshopper and Pierce are out. The last smile is "Udoy will." (2:36), 43 s before the last picture ends.
- Toofan dies in Ep 7. Here only the held-out ball and the unanswered whistle speak of him; no music on either.

## For the composer (placeholders are in, chosen from level tables, not heard; times in the episode)
- 0:00 one harmonica breath. Nothing over "That's our breakfast." 0:14 a camp scrap, gone before the fish slaps. Tea dry.
- 0:45 loco and rods alone, their own rhythm. Score enters on the tilt up to Fahim (0:52.5), low, and must open up by the grab (1:01) or the boy aboard (1:07.6). The placeholder is too quiet until 1:07: a cue that opens earlier would be better.
- Flare across Rakib's face 0:59.6: a hit would sit there. Splinters 1:13. The laugh 1:16.8-1:19 wants major, free air.
- **Hard stop on the bare soles (1:29). Nothing until the arm reaches down (1:38.4).** The wind and "No." are the joke.
- Back in on the reach; the pin lets go about 1:41; last beat as Fahim hangs in the air (1:49); he lands in silence. No music on the car alone or the clerks.
- 2:17.5 the handshake, short. Out before the whistle.
- 2:23-2:36 nothing. From "Where to?" the brothers' theme, full on the riders (2:46), rung out in the black.
- **After 2:53 not a note, no sting, none on the card.** Any end note at -15 or lower.

## Weak spots
- The payroll car changes build between clips (coach, boxcar). Apurbo wears a cap getting on and a felt hat at the coupling: cropped to arm and jaw.
- Two different brakemen: the first is only small or a silhouette. Sky goes gold, blue, gold in the middle of the train.
- Morning tea to late-afternoon train has only the whistle to carry it. Nobody says "we rob it"; Ep 9's last line must.
- Fahim's bruise is heavy at the tea and lighter later. The dark figure may read as standing, not riding.
- "(two notes)" in `lines` is a whistle, not a caption.

## Change, 26 Dec
- The last ride showed six riders; Mizan is under arrest, so it now shows five (`ep10_five.py`, local paint-out, also used in the trailer). Clip 17 replaces it: five riders and the white horse with an empty saddle.
