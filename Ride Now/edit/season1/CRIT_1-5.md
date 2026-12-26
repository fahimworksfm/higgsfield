# CRIT, Episodes 1-5 (drafts of 25 Dec, 23:43-23:46)
Seconds are episode time. `clip in-out` is clip time. Every fault below was checked on enlarged frames; every crop, flip and grade marked TESTED was rendered as a still and looked at. Not judged: music, and I have no ears: speech was judged by level only (every line sits between about -10 and -15 dB and clears its background; no line is cut off).

**Season in one line:** the story reads. Nothing is revealed too early: the traitor's name, the grey sleeve and the second half of the 1887 shot are all still held back. No finger faults in the drafts I could find other than the kettle hand in Ep 4. Rakib and Udoy never wear a hat, but one shot makes it look so (Ep 4, no. 3).

## A. First viewing, written before opening any plan

**Ep 1.** Understood: a gloved hand sold men out ("the law was waiting... somebody told them where"). Udoy, a gentle outlaw bookkeeper who gambles sugar with his horse, is found by Fahim: poster, twelve years, riders an hour behind. They run, joke, a third man (Rakib) whistles from the rim. A man in a pale coat takes Udoy's letter. Felt: warm, funny, then a jolt. Expected next: why is it the wrong way? who is the pale coat? Not understood: that they are blood or milk brothers or just friends; how long the camp letter had been there (fine).
**Ep 2.** Understood: Rakib races his horse and cheats; thirty riders in the canyon; he drops a boulder; three reunited; an old wound, "You left Apurbo with Mizan"; the posse is "family"; pale coat holds Udoy's letter. Felt: best action so far, real hurt in the river talk. Expected: meeting Mizan. Not understood: the silent man standing in the canyon and in the dust (twice). I took him for a deserter or a ghost. "Twelve years": did Fahim leave him twelve years ago? Yes, but I had to work.
**Ep 3.** Understood: Mizan is a brother and wants the book; Rakib loses to the big man; Mizan stops guns and fists; Udoy gives himself up to save the others; six boys on a ship. Felt: strongest episode, the letter and "I'll go" land. Expected: rescue. Not understood: what "the book" is worth; the man lying in the grass.
**Ep 4.** Understood: a scout is caught; a cap man with a one-string lute feeds a dog; Udoy prisoner, beaten; lawyer Sumit; rich railroad man; Udoy is bait for Fahim; Fahim turns back; somebody throws a stone. Felt: charming but loose for two minutes; I lost the thread between the scout, the dog, the goat, the plates and the buggy. Expected: who threw the stone. Not understood on first pass: that the cap man is Apurbo (never named in the episode); what Fahim got out of the scout.
**Ep 5.** Understood: Moral crushes the boss's hat, counts with his back turned to let Apurbo go, his gun gives him away; climb, fight, Apurbo pulled up; a paper dated one day before the robbery; Udoy covers for him; they need Rosa. Felt: the count is the best comedy-suspense of the five. Expected: who is Rosa, who signed the paper. Not understood: what the paper says or who it accuses; who the old man on the wagon is.

**Compared with the plan.** Ep 1, 2, 3: I felt what was intended. Ep 4: the aim "the audience suspects Sumit" works (the slip is perfectly readable at 113-118); "the boy is alive in the same yard" only half works, see 4.4. Ep 5: "whose name is on the page?" works as a question, but the hook the viewer leaves with is "who is Rosa?", which is fine. The silent man (Niloy) reads as a riddle, not a mistake, from his second appearance on.

---
## B. Episode 1, RIDE NOW: 8/10
**Best moment:** 93.7-105.6, "Twelve years, nobody came." / "a long time to be lucky." / "Still too sweet."
Opens on a question, builds, turns at 111, two hooks at the end. Funny: horse's debt, "I did. I said ride."

1. **SHOULD. The chase turns round for five seconds.** `hooves`, `flatout`, `ledger` run RIGHT; `allahre`, `lookback`, `rope` (127.3-133.0) run LEFT; `fall` runs right again. It looks as if they are riding back at the pursuers, and the rope is thrown away from the man it catches. **Remedy, TESTED:** `"hflip": true` on those three shots only (0e689b51 3.2-5.8, 0e689b51 6.15-7.85, 670ecf4c 8.4-9.75). Nothing readable flips. Fahim then looks back LEFT, where the riders are, the rope trails LEFT, and the loop (0e689b51 11.1-12.2, leave as it is) flies LEFT. All seven shots agree. The notes accept this fault; it costs nothing to cure.
2. **COULD. Udoy's spectacles.** In `allahre` (127.3-129.9) and `stone` (108.5-111.2) they are squarish with a dark rim; everywhere else thin, round, steel. Keep `allahre` for the laugh; `stone` can start later, 739dc39d 15.3-17.25, when he is bending over.
3. **COULD. First slow patch, 27-34.** `nineteen` holds 13.6 s and nothing changes between about 28 and 33. It is one take and its framing never moves, so an inner cut would jump. I would leave it; only if the first minute still feels slow, take a second off `wash` (8c8bc12e 2.15-7.95).

## Episode 2, THE PASS: 8/10
**Best moment:** 136.6-150, "You left Apurbo with Mizan, Fahim." to Udoy between them.
Opens on joy, one clean action idea, a real turn at 136, strong hook. Funny: the horse waiting at the tree, the frightening face, "Don't all thank me at once, bhai."

1. **MUST. Two pale, elderly hands share the sugar.** `share` 134.0-136.6 (a66b9043 21.4-24.0): two pink, wrinkled white men's hands, in the sleeves of Rakib and Udoy, in close-up. The palms fill the frame; nobody will miss it. **Remedy, TESTED:** grade `colorbalance=rs=.06:bs=-.08:rm=.05:bm=-.1,eq=gamma=0.8`: they become warm brown and match the evening light of `drink`. If it still looks wrong in motion, cut the shot: `drink` 131.5-134.0 to `left1` works and the quarrel starts sooner.
2. **SHOULD. The title is the least readable of the five.** 18.5-23.5: ivory letters on a yellow sky right under the sun; "RIDE NOW" almost vanishes. **Remedy, TESTED** on `title` (b35cb76a 25.05-29.95): `"crop": "1600:900:320:180"` and grade `curves=all='0/0 0.6/0.42 1/0.78'`. The sun leaves the frame, "The Pass" stands half on dark grass, the tree grows, the horse stays visible.
3. **SHOULD. Sag 23.5-43.8.** With the race before it, that is 44 s of man and horse before a threat, and `whistle` does nothing for its first 1.3 s. **Remedy:** `whistle` 94fa37a2 1.2-5.3 (the loud whistle sits at 1.5-1.75 in the clip's sound, so it stays; check by ear); `scary` abd5e6fb 8.4-11.4 (the grimace builds from about 9; before that he only frowns). Dust arrives about 2 s sooner. Keep `hoof`: it gives the horse his name.
4. **SHOULD. The letter's subtitle: cut list and draft disagree.** The draft at 185-188 says "Amma, my salaam. The river is cold. The tea is still sweet."; edl/ep02.json now says "Amma, my salaam. The tea is still sweet." The longer one is what the page says (আম্মা, আমার সালাম নিবেন। এখানকার নদীর পানি খুব ঠান্ডা, তবু চা এখনো মিষ্টি।) and the page is in full view. Settle on the longer text, put it in the cut list, and use the same words in Ep 1 (176.5-179.2), so that the audience knows the letter again.
5. **COULD.** `bism` 92.7: Rakib suddenly has his scarf over his face; bare in `strain2` two seconds before. `grit` between them hides it well enough. Log: thick and branched on the push, a thin pole in `edge` (1.1 s). Leave both.

## Episode 3, SUNDOWN: 9/10
**Best moment:** 118.9-141.2, one letter, one hut, two closed eyes, "I'll go."
The strongest of the five: warm man, real threat, sacrifice, then the ship. Fight is clear, each blow leads to the next. Funny: Cutter puts his hat back on; only the horse left in frame; "Told you. Don't."

1. **SHOULD. A slow start after a cliffhanger.** Ep 2 ends on "My letter."; then 5.0 s of empty canyon and 6.4 s of silhouette: the first face comes at 11.4. **Remedy:** `title` ab0865fc 24.9-28.9 with `dur` 3.0, and `shape` 622c4d8c 11.8-16.8 (he still folds the paper and puts it away, 12-15). Face at about 9 s. The letter going into the coat is the join with Ep 2: keep all of that gesture.
2. **COULD. Fahim's hands are pale and smooth** in `oilcloth` 164.7-167.2 (9d1b6b3d 14.0-16.6), lavender against his face in `eyes`. Add `colorbalance=rm=.05:bm=-.06,eq=gamma=0.88`. Not tested in motion.
3. **COULD.** `specs` 181.7-185.0 after `clerk`: the smile is the point; 11ebad6b 22.0-24.6 is enough. The 38 s of 1886 are otherwise well earned.
4. Leave alone: the fight, `silent`, `letter`, the thumb on the boy with "You left him."

## Episode 4, THE BAIT: 7/10
**Best moment:** 156.2-182.8, two men pour a cup for somebody who isn't there; then the stone ticks it.
Terrific first 19 s and last 45 s. The middle is seven sketches. Funny: "Overruled.", "I want problems."

1. **MUST. The kettle pours by itself.** `pour` 159.4-160.8 (f074ba96 21.25-22.65): a flat hand with odd ringed knuckles rests against the lid and grips nothing, while the full kettle hangs and tilts in the air. It is the opening of the season's central image. **Remedy, TESTED:** `"crop": "1440:810:200:268"`: hand out of frame, spout, tea, white mug and blue mug all in, sharper as an idea too. Leave `handle` (24.1-25.55) wide: those hands are right.
2. **MUST. Mizan wears Pierce's white gloves.** `lapel` 103.4-107.1 (1a4bf76d 17.98-21.65): both men have white gloves; four seconds later, in `wipe`, Mizan's hands are bare. The white glove is the season's only fingerprint of the man who paid (Ep 1 at 3.7, Ep 4 at 94.6). On the wrong hand it points at the wrong man. **Remedy, TESTED:** `"crop": "1456:819:314:20"`: Mizan's glove and hat go below the frame, both heads and the flick on the lapel stay, one glove is left, on Pierce's cane.
3. **SHOULD. Rakib seems to wear a hat.** `ridge` 156.2-159.4 (fc13f85a 0.3-3.5): at normal size the dark roof edge behind his head makes a brim. Enlarged, it is hair. A viewer sees two hats. **Remedy, TESTED:** tighter and brighter, `"crop": "1100:619:330:330"`, gamma 1.25 instead of the present lift: hair, red collar and the fire below all read.
4. **SHOULD. Nobody says who the man in the cap is.** 19.2-35.3 and 77-89: Apurbo is never named in this episode; his name was last spoken in Ep 2 and his face last seen as a boy. I did not connect them. No existing shot cures it without breaking the night light. **Remedy, sound only:** the boy's tune on the ship (Ep 3, about 191-200) and the tune under `ektara`/`wall` (19.2-27.0) must be the SAME phrase. Tell whoever lays the score.
5. **SHOULD. Sag 61-89.** Five comic beats in a row (goat, plates, "Morol.", knot, bread) while the audience waits for the prisoner. **Remedy, trims only, about 3.3 s:** `papers` fdf6e183 2.1-3.4; `plates` 12939039 0.08-2.7 (after that he only stands there); `morol` 12939039 6.9-9.05; `problems` 12939039 22.75-28.3. Lines and the horse taking the bread stay whole, going by the frames (not rendered as a cut); the buggy arrives about 3.3 s sooner.
6. **COULD.** Udoy is beaten when we meet him again, with no cause shown. It works as an ugly surprise; I would not explain it here.

## Episode 5, THE KID: 8/10
**Best moment:** 31.5-45.5, Moral turns his back and counts; "Eleven..."; the gun.
Opens on a laugh, turns to danger by 24, reunion with the right silence, then the page. Funny: the flattened hat worn with dignity; "One... two..."

1. **SHOULD. A hat grows on Apurbo's head in the dissolve.** 83.9-86: from the bareheaded `wait` an 18-frame dissolve goes to the same man, same size, same place, in a big brown felt hat. At 85.4 he has two heads, and the eye is led straight to the continuity fault (flat cap at 59, bare at 63, felt hat at 86; Rakib's arm is suddenly bound too). **Remedy:** drop `wait` (ffeb033a 11.87-12.85) and dissolve from Fahim instead: `jani` ffeb033a 15.35-17.92, then `sumit` with the same `xf` (not rendered; check the "I know." subtitle has faded first); hold `jani` with `tail` 0.5 if the silence is too short. Different man, different size: it reads as "later", and the hat is just something that happened. Keep `out` of `jani` on a frame (17.9167) or the dissolve can flash.
2. **SHOULD. Too much standing still, 109.5-120.0.** Ten seconds on a blanket: kneel, stuffing, then `boots` d51ffbd2 7.85-12.85 waits two seconds for the hand. **Remedy:** `coat` 3.75-6.4 and `boots` 9.0-12.85. The fear is the boots stopping; get to it.
3. **SHOULD. The old man on the wagon comes from nowhere,** 146.0, as a cut from Apurbo's lowered eyes to a stranger already talking. **Remedy, sound only:** lay the wagon under the end of `paper` (142.4-146.0) with `over` {clip f790e054, in 10.8, out 11.6, at 2.7}; his line starts at 11.8, so no word leaks. The ear arrives before the eye. (`lead` on `chacha` would not do: it would fetch the sound of Apurbo's shot before 10.7.) Not listened to.
4. **COULD.** Subtitle at 79.7: "You took very long, brother." is translated English. "You took a long time, brother." is as true and has the reproach.
5. **COULD.** `tomorrow` 153.6-157.7: grey-blue sky between two peach ones. The warming already done is about as far as it can go; leave it.
6. Leave alone: the count, `hang`, `knees`, `look2`, "On the paper, I'm his."

---
## C. Joins between the episodes
- **1 to 2:** right. "You're riding the wrong way, bhai." heard again at 48.2 with "Says who?" puts us back exactly. The race before it reads as an earlier, happier day.
- **2 to 3:** right in story, slow in tempo (3.1).
- **3 to 4:** right: the smiling boy, then the lute. Depends on the tune (4.4).
- **4 to 5:** right. The replayed stone at 51.8 tells everyone where we are.
- **5 to 6:** "Then we need Rosa." is a direction, not a danger. Good enough, because "They ride tomorrow." stands just before it.
- Dissolves: I stepped through all seven frame by frame; none flashes.
