# Episode 6, ROSA: editor's notes
Runtime 3:47 (picture 3:40, black 1.8, card 5.5). 68 shots. Source of the cut list: plan/ep06_build.py (writes edl/ep06.json).

## Shape
0:00 mule (20 s) · 0:21 title and gate · 0:41 arrival; Toofan is left outside the barn · 1:03 supper · 1:34 creek · 2:02 map of the ranch, porch · 2:11 fire · 2:41 the whistle · 3:12 grass · 3:40 black, one horse's breath · card.

## Where I left the plan, and why
- **The fire now has a cause for every step.** In SEASON.md Rakib runs in after the horses are already out. Here: Cutter opens the corral (yard horses) -> the barn, dark shapes of horses still in the flames -> Rakib runs in -> he swings a stall gate open (44198f26 0.1-1.6, unused in the plan) -> the horses burst out -> a crack, he looks up (44198f26 2.95-3.92) -> he runs for the daylight -> the beam. He is trapped because he saved Rosa's horses.
- **Beam, face, wide, whistle.** Added 44198f26 5.7-7.62: he pushes, fails, falls on his side. It lands in exactly the pose of the whistle close-up.
- **Cross-cut the ride:** gallop -> his face hearing the hooves (44198f26 10.3-11.5) -> Toofan goes in at the door. Dropped the second half of the gallop so he enters only once.
- **After the beam hits Toofan we go back to Rakib** still being pulled (f1399b0b 18.8-20.15): the horse is hurt and does not stop. Then out.
- The bar in Cutter's hands bends like rubber at 13.0-13.6: hidden by 0.8 s of the fire eating the barn from inside.
- The falling barn front (9cdaac2c 22.4) is out: the barn is whole in every later shot, and the horse is the climax.
- Porch is d75ded97 26.5 (pale line of first light on the horizon), not 27ade673: it carries the time jump to dawn. Hooves start 1.6 s under it.
- ad0e6ec9 19.6-25.0 is not used, checked by script.

## Geography
House left, corral in front, barn right (seen 3 times before the fire). Torches, Rakib's running entry and Toofan's gallop all head for the barn; Toofan always enters right to left and leaves left to right. Inside, daylight and the door are always right.

## Grades
Whistle close-ups: red taken out of the eye only (small soft mask). Pinned face cropped to lose most of the raw fist. Grass scene down a little, to sit nearer first light.

## For the composer (times in the episode)
Placeholder cues are in the cut list, chosen from the library's level tables; I have not heard them.
- 0:00-0:20 nothing. The mule is played dry.
- 0:21-0:28 one guitar phrase, out before Rakib strains. Nothing over "I loosened it." / "Yes."
- 1:07-1:23 far-back camp guitar, out before "Did your mother teach you that?"
- Creek: nothing. Night and porch 2:03-2:10: lonely harmonica that thins away as hooves arrive.
- 2:17 low drum enters on Cutter's face, not on the torches. 2:25 strain from Rakib's run.
- **2:41 everything stops dead. Two notes, a small fire, a horse's ears. No music for 5 s. Protect this.**
- 2:46.5 the ride, full. Cut off as the beam lands on Toofan at about 3:02.6. Nothing until the grass.
- 3:24 brothers' harmonica on the embrace, gone before the red hand at 3:31. Then silence to the card, which has only a whisper of a low note: do not put a sting there.

## Technical
Whistles are entered in `lines` as "(two notes)" so they get voice level (twonotes, tries, whistle). They are sounds, not dialogue: leave them out of any caption list.

## Weak spots
- Rakib is face down in `pinned`, on his back in `push`. Reads as struggle at speed.
- Horses in `inside`, `horse1` and `horses` leave by the same door in two takes; the first horse exits left, the others right.
- Rakib's hands are burnt red before the red-palm reveal; the streaks on the white coat do the telling.
- The grass is a paler, mistier morning than the fire.
- Supper bandage moves between forearm and upper arm; Rosa's cup shot has a different table corner.
- Fahim is not seen in the fire (his only shot there is rejected). The porch is his last image.
