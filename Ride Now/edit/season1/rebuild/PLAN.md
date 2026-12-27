# THE PLAN (final, director). Episodes 3-10, rebuilt
Two pitches exist: v2/pitch/epic.md (E) and v2/pitch/thriller.md (T). They hold the shot lists. This page says which one wins where. Where silent, take the better idea of the two; you are the editor, make it sing. All ids/seconds must be re-checked by you on frames.
**Spine: ONE HAND** (E §1): in 1887 Fahim reached for a boy in the rain, closed his hand, rode away. **Engine: we know before Mizan knows we know** (T).
Voice of the show: warm, dangerous, funny, patient, then sudden. Like Eps 1 and 2, which the creator loves.

| Ep | Name | Opens on | Ends on | Aim |
|---|---|---|---|---|
| 3 | Sundown | one finger, a dozen riders rise | the hand closes on the boy in the rain, black, "You left him." | 3:45-4:30 |
| 4 | The Bait | the leap from the saddle | bloody fingers slip off the rock, black | 3:45-4:30 |
| 5 | The Kid | 1887 hand closing -> the hand that HOLDS | a masked rider with a torch: tonight | 3:00-3:45 |
| 6 | Two Notes | a wall of fire, two whistled notes, two ears go up, black | the red palm, the horse | 4:15-5:00 |
| 7 | The Man in the River | two pairs of hands | "You came alone." | 3:15-4:00 |
| 8 | Never Alone | "Somebody told them where." | dust crawling to the lone church, "Red Creek." | 4:00-4:50 |
| 9 | Forty-One | doors blown open, letters not gold, an apple | the green car's door SLAMS | 3:45-4:30 |
| 10 | The Last Ride | a man in the air, black | empty saddle into the sun; card; then "Arafat?" as a stinger | 4:15-5:00 |

**Ep 3**: T throughout. No coat memory here (it is in Ep 4). Fight dry, no onlookers. Ship boy, then smash to rain; never show the 1887 rider's face here (out of c1d97875 before it), nor any sleeve.
**Ep 4**: Cold open T/E. Then the boy grown with the dog (T: we learn he is alive in Mizan's yard). Pierce. ONE comic scene whole: plates, "Morol", "It wasn't me", "I want problems" with the horse and the bread (E 4). Then the two-fires scene intercut with gate/ridge (T's intercut, with the coat memory from the ship inside it; E's tea-pouring match warm to blue). Lawyer hides the page, passes it in the rice (E 5 end). Then E's escape set piece: whisper, count, BANG, cliff, fingers slip. Not T's pebble ending (use the pebble inside, as E does). Keep the yard readable: lift dark shots, at most 3 people in play at a time.
**Ep 5**: Opens with 3-4 s of the 1887 reach (c1d97875 8.05-13.6, trimmed), cut on the closing fist to the slipping fingers and the SLAM of the wrist. Reunion with 1887 rider's face (T: it was Fahim). Page, with the sleeve glimpse from 100394d7 (T; about 1.5 s, the grey sleeve must read; nobody says a name; drop "Mizan bhai never knew"). Dawn, the coat in the blanket. Bread (E 6, stomach growl). "Why'd he keep you?" LAST shot torch rider (T).
**Ep 6**: Cold open as in the table: NEVER show the horse entering there. Supper under threat, three torch cuts (T). Quit-to-a-mule laugh, pot in the creek with the failed whistle (keep "That's Rosa's bean pot" if it lands). Fire: merge T's numbered plan with E's silence-and-ears; barn front collapse; one take only of Toofan's entrance. The arsonist's mask (T5).
**Ep 7**: T, with E's lamp and dawn holds. 94fa37a2 sneeze only if it hurts more than it interrupts. No jokes near the death. Two seconds of true black.
**Ep 8**: T. Sleeve whole for the first time over "somebody told them where"/"two thousand dollars" (100394d7 2.65-7.6, E 1). Three duels and a theft. Say who is who: Kalu beside Mizan before he fights. Chase one direction only.
**Ep 9**: E's structure for the fist: raised fist -> hard cut to Amma's burnt rice (whole) -> back: it cannot fall -> CRUNCH of the apple (T). Then Agnes, papers, "She says eat.", he breaks, two cups, "Fridays". Then T's last coin: cuffs, hat, 1887 hand on the boy's shoulder (grade it to match), hat goes on. Slam.
**Ep 10**: T's train with E's "five cups". Breakfast held. After the train: "Mind your step", 1887, widows, railroad/so will we. Goodbye (letter line is allowed). "Last entry." Empty saddle to the end. Then the ONE end card, then the Arafat scene as a stinger after the card (like Ep 1's stinger idea). Riders count: see how the old W/v2/old/ep10.json solved the final wide (paint-fixed plate) and use the best honest version.

## Rules of the cut
- Rhythm must CONTRAST: some shots 6-9 s, some 8-16 frames. If your shot-length list looks even, it is wrong. A shot cut before its best moment is worse than no shot.
- Every cut has a reason: motion, eyeline, sound, thought. Look for match cuts (v2/sel/*.md lists).
- Dialogue: word times from `python3 W/words.py <id> <from> <to>` (one at a time; Bangla: words_bn.py). Air before and after. Never clip a word.
- Camera `move`: at most 1.00-1.12, slow, only on held faces or wides that need it; it must feel like a dolly, not a zoom effect. `smooth` slow motion only on 3-6 moments an episode; check for warping. `shake` tiny (4-10 px), only on real impacts.
- Grade so a scene matches itself; lift night shots so they read on a phone (aim mean luma > 35 on faces), keep blacks rich.
- Title: engine `title` with the new name, classy, where the picture is quiet, 3-4 s. End card: {"card":"end","name":"end"} once (Ep 10: before the stinger).
- Sound plan: name the silences. `music` cues must exist in W/cues (e3_*, e4_* ...) or P/music, new_score, score2: re-lay them against the new cut (from/to shot names, cue_in, offsets, clean fades; hard stops as fout 0.05-0.15 where the plan says cut dead). Silence is a cue too. `fx`: impacts/whooshes only if a real file exists; else use sound from the clips via `over`.
- Never: hats on Rakib/Udoy, bald glitches, extra fingers, the never-use seconds, repeated action (unless planned), flash frames at source cuts (stay 1-2 frames inside).
