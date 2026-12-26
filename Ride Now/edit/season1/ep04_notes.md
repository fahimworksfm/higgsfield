# Episode 4, THE BAIT: editor's notes
Runtime 3:09.1 (picture 3:02.8, black 0.8, card 5.5). 58 shots. Cut list W/edl/ep04.json; draft W/draft/ep04.mp4.

## Shape
Hunt (0:00) · the boy, a dog, a white horse (0:19) · rain and title (0:39/0:44) · the lawyer, the goat (0:49) · Moral (1:08) · Pierce (1:29) · Sumit reads, hides a slip (1:50) · "It's about Fahim" (1:58) · the gate (2:17) · two cups (2:36) · the stone (2:56).
All CRITIC MUST/SHOULD items are in: slip straight after Mizan wipes his lapel; no Niloy on the arch, no ribbon, no Udoy watching; nothing between Mizan's steam and the stone.

## Where I left the plan, and why
1. **The cups are intercut, not laid end to end.** Mizan pours (tea still running) > Fahim pours > "He's not here, bhai." > "I know." > Mizan's hand turns the blue mug to the empty side > his face, steam. The turned handle now answers "I know.". It also skips f074ba96 22.7-24.1, where the hands overlap oddly.
2. **The ridge wide (fc13f85a 0.3-3.5) stands BEFORE the cups**, not before the stone. Without it nobody knows the two have pulled back from the gate; with it one fire is seen from both sides. Cropped so the mission reads and Rakib's hair is less like a cap.
3. **Pierce's glove sits between Mizan's hat on and hat off.** Cut together those two halves jump. Now a glove comes down and a hat comes off: cause and effect.
4. Sumit squaring his papers (fdf6e183 1.3-3.4) before the goat: 2 s of set-up for "Overruled."
5. The slip knot runs on to Moral's stare (to 14.9): a clearer plant for Ep 8. His own knot is left out: it looks like a noose. So the straw in his hair is unexplained; it plays as "it went badly".
6. The scout shot starts at 19.5, so we see the rifle come within reach before he is dragged back.
7. The lamp (COULD) stayed: Fahim's hand arrives before his face.
Repairs: red lip desaturated by a soft patch in "It's about Fahim" only; ridge, gate and arrival lifted about a third of a stop, blacks kept.

## Cues (first sheet is in the json; composer please refine)
- 0:00-0:14 n_chase_t2 from its quiet part; its full entry lands on the leap (0:05). Dead on the boot (0:14). Nothing on Fahim's face.
- 0:19-0:39 no score. His own hum. No music on the white horse.
- 0:44 one struck note as the yard and title appear; gone by the bowl.
- 0:49-1:28 dry. Comedy without help.
- 1:29-1:38 one bowed low note under buggy and glove, gone before Pierce speaks (1:39).
- 1:50 Sumit reads: silence. 1:54 low sting under the slip, out by the wide of the fire. Suspicion, not villainy.
- 2:08-2:16 o3_mizan far back under "Late. But he comes." Tender.
- 2:17-2:35 o5a_ridge pulse, out under Fahim's arm.
- 2:36 to the end: nothing. One harmonica breath after "I know." (2:42.5) is the only thing I would allow. Nothing on the stone or the palm.

## Weak spots
- The gate shows many men in the arches; the fire scene just before shows an empty yard.
- Mizan has white gloves in Pierce's scene (visible in the lapel two-shot), bare hands when he wipes the lapel.
- "Sleep well." is laid over a man being carried down; no lips are visible.
- The two ektara shots differ (drum and ribbon); different sizes hide it.
- In the ridge wide Rakib can still read as hatted on a phone (checked at full size: hair).
- Word times are from the level detector inside words.py (the recogniser confirmed only two clips; the queue was blocked). Sound was checked by levels, not by ear.

## season.py, for every editor
**A dissolve can flash.** If the outgoing shot's `out` is not on a frame, frame 0 of the dissolve shows the NEW shot alone. Cure: make the previous `out` a hair under a frame, out = k/24 - 0.002 (19.55 flashed, 19.54 is clean). Check every `xf`. Also remember a dissolve reads `xf` frames past `out`: they must not cross a source cut.
