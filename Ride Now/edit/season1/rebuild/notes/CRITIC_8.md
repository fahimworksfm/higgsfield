# CRITIC: Episode 8, NEVER ALONE (draft of 00:12)
Judged from frames (1 per second, 3 per second in brawl and chase), the draft's own sound levels and stems, and word times from the cut list. **I cannot hear.** "dB" = loudest 0.1 s on the draft unless it says average. Times in **bold** are cut times; clip times are source times. "Looked at" = checked on frames. I had read PLAN.md earlier; the editor's notes were opened only after the stranger pass.

| | first 10 s | middle | last 20 s |
|---|---|---|---|
| Ep 8 Never Alone | **9** | 7 | 7 |

Rules check: nobody says the seller's name, and Fahim never says "Mizan" (see question 5 for what the PICTURE says); no name tags or time cards; Rakib and Udoy never hatted or bald; no crew kill, the giant is seen breathing for 2.8 s; "Hermano." has its subtitle; no English line has one. The chase runs right to left, except the head-on gate shot.

## The special questions
**1. The brawl (0:47-1:44): do I always know who fights whom?** No, not for about 25 s.
- **Why Cutter leaves: clear.** "What's Pierce paying you to burn horses?", no answer, "Thought so." Best motive in the episode.
- **0:50-0:59, half clear.** We never see Mateo's face as he grabs Luis, only a silver-buttoned cuff. Then a man in a sombrero hits Cutter from behind. The link (he blames Cutter for taking his brother) is there, but only for a careful eye.
- **0:59-1:04, unclear side.** Fahim was last seen at night, at 0:12. Now it is dawn and he is mid-fight. Rakib was last seen behind a rock. Nobody arrives.
- **1:07.8, the real problem.** Cutter lost his hat at 0:55 and is now a huge bald man in grey. Nine seconds after we last see him, a huge bald man in grey stands beside Mizan and rolls up his sleeve. **A stranger thinks Cutter changed his mind and went back.** Our own clip log makes exactly this mistake: it calls this man Cutter. The Rakib duel then means the wrong thing.
- **1:15-1:37, perfectly clear.** Two men, one wins, he stops himself.

**2. The theft: seen and understood, yes.** Book in the dirt, hand, book rising to his face, empty place, saddlebag: five clear steps, and the book is large in frame each time. Two things weaken it: the rope shot between "empty" and "bag", and the colour.

**3. One book, one colour.** Measured: yard book hue about 20, dark red-brown; saddlebag book hue 50 to 60, olive. Ep 9 hands over a dark brown-olive book, so move the BAG shot toward brown, not the yard toward red. Tested on frames at 135.0, 135.5, 136.2:
- `bag`: `colorbalance=rs=.06:bs=-.05:rm=.05:gm=-.01:bm=-.05`. Book turns brown; grey sleeve and white horse hold; hand slightly warmer. Double these values burns the hand orange: do not go higher. A colour key on the book alone came out blotchy: do not use one.
- `hand`, `theft`, `book`: `huesaturation=saturation=-0.55:intensity=-0.15:colors=r+m:strength=1.6`. A small help only, it takes the edge off the red. The shape (strap here, cord there) still differs; at 1 to 3 s nobody will mind.
- The two painted plates (`book` **0:36.6**, `empty` **2:10.1**) have their own fault: the near ground is mauve and the far ground green, with a visible border. Near ground is 95/81/72, against 94/87/70 in the real shot. Raise green about 7% in the lower 40%, with a soft edge.

**4. "You wrote to me?" / "Yes, ma'am.": yes, it confuses.** The chase stops dead for a voice, a cape and a star we have never met. Worse: 2.5 minutes after "Somebody told them where", "you wrote" can sound as if SUMIT was the informer. Fix 2.

**5. The secret: fair.** A stranger now believes: Mizan sold them all in 1887 for $2,000 of railroad money; Fahim has known; Mizan admits it with "You knew." That is the truth of the season, and the page and the sleeve were planted in Ep 5. Nobody says the name, but the grey sleeve cut to the grey coat says it as plainly as a name. By the brief that is allowed after the page scene. If you want it still open here, end `sleeve` before the cut to his face; I would not.

---
**Verdict.** The first 47 seconds and the last minute before the chase are first class. The brawl has a great centre and a muddled entrance. One split shot repairs most of it.

**As a stranger, every 15 s**
- 0-15: "Never alone." and a man in the dark. I grin. A boy, lights on a track, two thousand dollars.
- 15-30: the smile goes out. "You knew." Best acting of the episode.
- 30-45: morning. "They never added up." A book in the dirt: I note it. A big man asks about burnt horses.
- 45-60: he walks out, a boy follows, a man in a sombrero attacks. Whose man is that?
- 60-75: Fahim is punched and does not blink: funny. Splash. The big man is back beside the boss? **Here I lose the thread.**
- 75-90: two giants, and between them a hand takes the book. Clever.
- 90-105: he does not kill him. The thief stands up against the sky.
- 105-120: "It wasn't me." Then the glasses, and the braid. The friend sees that the horse is dead. I stop breathing.
- 120-135: a horse calls, he looks, it is not his. Superb.
- 135-150: white rider, an empty second, black horse. Good.
- 150-162: the chase. Handsome, a little repetitive.
- 162-172: who is this woman? **I would not click away, but I frown.** The church makes me want the next one.

**Best moment:** the braid, from the glasses to Rakib looking for a horse that is not there, **1:50.9-2:10**. **Worst:** the bald man beside Mizan, **1:07.8-1:11.4**.

### Fix list
1. **MUST. Split `nod` in two, so Kalu exists before Cutter loses his hat.** No new footage (looked at).
   - Plant: 73614fc7 **5.25-6.9**, right after `walk` (**0:50.1**). Cutter, in hat and long coat, leaves the frame; cut to Mizan with ANOTHER big man standing at his shoulder. Two men, no doubt.
   - Payoff: 73614fc7 **6.9-8.87** where `nod` is now: he only rolls the sleeve and goes.
   Total length unchanged. Step drum: check that the hit after `walk` still lands.
2. **MUST. `wrote`: in 24.5** (was 21.7), out 26.05. Keep only "He's at the old church. / Red Creek." with the star in the corner. It gives the chase a destination in 1.5 s instead of stopping it for 4.3, and removes the false suspect. Ep 9 introduces her properly. "You wrote to me?" can go there if it is needed.
3. **SHOULD. `title`, 0:25.4: crop 1424:801:496:155.** A man is bent over the trough at the left: that is Rakib after his fall, 45 s too early. The crop removes him and makes Mizan and Kalu bigger, which also helps fix 1. Tested on one frame at 1440:810:480:150: it works, but a sliver of the bent man stays at the left edge, so this crop is a touch tighter; check that edge.
4. **SHOULD. `knot`, 2:11.8: drop (2.96 s).** An open palm with a rope says nothing to a stranger. Empty place -> book in the bag is one thought.
5. **SHOULD. Book colour and the two plates.** Values under question 3.
6. **SHOULD. `teeth2`, 2:39.5: drop (0.83 s).** Three near-identical faces of Fahim in 7 s. The side views do show the gap closing, but only by about a fifth, so the chase rises mostly by sound. Leap -> bank -> side2 -> teeth -> cut is a cleaner climb. Geography itself is clear.
7. **SHOULD. Order of the hits.** Mateo's ram -8.4 dB, slam -9.6, Fahim's punches -13.2 and -10.0, lift -12.2, the giants' fall -11.0. The fall ends the brawl and should be the biggest: raise it about 3 dB, the first punch about 3 dB, lower the ram 1 dB. "Two thousand dollars" (-9.7) is louder than the giants falling: lower that line 2 dB. Then "You knew." (-11.8) needs no help.
8. **SHOULD. `eyes`, 0:04:** the scarf still has small red patches near the neck. Turn them blue or darken that corner.
9. **TASTE. `mercy`, 1:31.7:** 5.25 s is right. If you need time, take it from `breath` (2.8 s), not here.
10. **TASTE. "It wasn't me.", 1:46:** the joke stands between the mercy and the braid. It works as a breath. Keep, but do not lengthen.
11. **Known, leave.** Free horses on the horizon, yet a saddled bay in the yard; Luis and Cutter simply vanish after the wall; Mateo, thrown at a wall, stands unmarked with his saddle; Rakib's gash shrinks between the trough and the braid; three weathers in the chase; `wrote` is sunny.

**Would help most if one thing could be shot:** Fahim and Rakib stepping into the yard at dawn, 2 s, just before the brawl.

Checked and fine: the 1887 view under "Twelve years ago"; five fingers on the hand that takes the book; Udoy's hair and glasses; no text on screen beyond title and subtitle; no line under competing music ("Hermano." has music 10 dB below it, the closest).

---
# HAND-OFFS
- **7 -> 8.** The best line join of the season: "You came alone." / black / "Never alone." The short black at the start is right; keep both.
- **8 -> 9.** Two small riders, one lonely church. Strong. With fix 2 the last words are "Red Creek." over the plain, which is all the next episode needs.
- **Silences.** The braid runs 19 s without music, with air and one far horse at -26 dB. The picture moves and there is sound, so it will not look broken on a phone. The horse call is quiet, though: on a phone speaker it may be lost, and Rakib's look then has no cause. Raise it about 6 dB.
