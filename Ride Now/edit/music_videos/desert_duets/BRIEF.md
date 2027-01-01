# Music video directors' brief: Ride Now desert duets
Work in MV=/tmp/claude-0/s/715059960935/scratchpad/mv (run everything from there). You direct ONE video, number N (5 Widow's Well, 6 White as Lime, 7 A Little Way Behind).
You own only `ed/N.py` and `ed/N.md`. Do not edit any other file, do not render the whole video (the lead does), do not use git, do not generate or buy anything, do not use the network.
The show: a western, 1899, six Bengali Muslim brothers. Rakib (pinto horse Toofan, no hat), Udoy (round glasses, no hat), Fahim (black hat, dark horse), Apurbo, Niloy, Mizan (the betrayer, rides a WHITE horse). Full lyrics: "/home/user/higgsfield/Ride Now/THEME_SONG.md", last part.

## Tools
- `cat0.jpg, cat1.jpg ...` : catalogue, every allowed shot, label `clip.shot length`. Look at all pages with Read. ONLY shots in the catalogue may be used. `cat.json` = [clip, shot, start, end].
- `sheets/CLIP_*.jpg` : 12 frames across one clip, to see movement and content.
- `python3 mvx.py N check` (seconds): timing, slow shots, repeats. `python3 mvx.py N still` : graded contact sheet `stN.jpg` (label: index: clip.shot second). `python3 mvx.py N test K` : six finished frames of shot K in `tN_K.jpg`; use it for titles, effects and dissolves-heavy shots.
- 4 CPUs shared with two other directors: run one command at a time, each under 60 s (put `timeout 90` in front).

## ed/N.py
`E` = the cut list, entries split by `;` or newline: `LENGTH clip.shot flags`. LENGTH is in BARS (fractions fine, cut on whole or half bars as a rule). The grid follows the real performance, bar 0 = first downbeat. Last entry is `E clip.shot` and runs to the end of the song.
Flags: `dN` dissolve in over N bars, `h` small push on the hit, `oS` start S seconds into the shot, `sN` speed (.5 to 1; default slows only if the shot is too short; keep speed at .6 or more unless dreamlike), `r` reverse, `f` flip, `m` mirror, `k` kaleidoscope, `xC.S` double exposure with shot C.S, `yN` vertical crop 0 top to 1 bottom, `gN` gamma (1.3 brightens).
`TITLE=[(text,size,font,y,letterspacing),...]` fonts: PlayfairDisplay.ttf, PlayfairDisplay-Italic.ttf, Rye-Regular.ttf, SpecialElite-Regular.ttf, HomemadeApple-Regular.ttf, SourceSerif4.ttf. `TITLE_T=(in,out)` seconds, `TITLE_BGR`.
`def grade(x,o,t)` : x = BGR uint8 804x1920, o = the shot dict (o['c'], o['s'], o['b'] = bar), t = seconds. Return the same shape. This is the look. Keep it fast (under 60 ms a frame): use cv2, LUTs, quarter-size masks.
Optional: `def extra(x,o,j,N,t)` before the grade (j = frame in shot, N = frames in shot), `def overlay(c,t)` on the finished 1080x1920 frame with letterbox, `GRAIN`, `VIG`, `HIT`, `FADE_IN`.
The last 4 s fade to black with the RIDE NOW card by itself. Picture is 2.39:1, 24 fps.

## Rules (the creator's own)
- Ride Now Seedance shots only (= the catalogue). Nothing that looks like a blooper, behind the scenes or a joke. No alcohol, no eagles or hawks. No lyrics on screen. No fake period dates or name tags.
- Rakib and Udoy never in hats, nobody bald. Do not change anybody's face or body, and nothing that mocks or degrades them.
- Be really creative, nothing generic: one clear idea that a viewer could describe in a sentence, a visual motif that returns and changes, a beginning, a turn and an ending image. Match picture to the words by meaning, not by literal listing. Use contrast of pace: long holds in verses, faster cutting in the break.
- No shot twice, except one deliberate callback or motif. At most 3 shots from any clip in a row. Watch eyelines, screen direction, light and place from cut to cut; no jump cuts inside the same clip.
- Every shot readable on a phone: nothing near black.
- Target 45 to 75 shots.

## Timing (seconds; good to about half a second; `a/sN_grid.json` has pulses)
5 Widow's Well, bar 1.23 s: intro guitar 0 | well beyond salt flats 10 | wagons never turn 13 | rope hangs down 17.5 | lamp that will not burn 20.5 | went there with my brother 25 | noon white as bone 27.5 | two shadows went to water 32 | but one came walking home 35 | CHORUS lower me down 42 | cool dark room, tired men go 45.5 | knows my name 51 | don't haul again 56.5 | WOMAN sweet before they dug me 66 | rain upon the stone 69 | rings and buttons 73.5 | men who drank alone 76.5 | lean in my darling 80.5 | see your face far below 84 | waiting there to meet you 89 | long before you thought to go 92 | BREAK trumpet and cello 97 | CHORUS 122.5 to 141 | quiet: grass has took the wheel ruts 145 | rope has gone to thread 150 | bucket comes knocking 156 | floorboards by my bed 165 to 168 | guitar alone to 187
6 White as Lime, bar 1.44 s: intro tremolo guitar, whistle 0 | came up with the evening 23 | horse white as lime 25.5 | father's manners 28.7 | all kinds of time 31.5 | hat on my table 34.6 | asked after my kin 37.3 | dog that feared no devil 39.7 | crept out 42.7 | CHORUS don't you run 53 | only follow slow 58.5 | sun behind his shoulder 62 | name sewn in his coat 66 | WOMAN lamp in the window 76.4 | bread upon the sill 80 | stranger or a brother 83 | dust upon the hill 86 | came was neither 90 | came was both 97 | broke that bread so gently 101 | sworn an oath 106 | BREAK trumpet and fiddle 112 | CHORUS 141 to 160 | saw him in the water 161 | knelt to wash my face 169.8 | wearing my own collar 173 | standing in my place 178.6 | ends 187
7 A Little Way Behind, bar 1.38 s: intro guitar, harmonica 0 | (mother) who's that coming up the road 23 | river in his shoes 26 | (son) Mother, it's your oldest son 28.5 | (mother) coat I stitched 34 | ring your father wore 37 | (son) coat to a colder man 41 | ring to a man at the door 46.5 | CHORUS lantern's low 54 | oil is nearly gone 60.5 | six went out by the western gate 66.5 | count them one by one 71.5 | BREAK fiddle and cello 77 | (mother) where's your brother 107 | swore you'd mind 111 | (son) walking slow 117 | (mother) grass upon your hands 120 | why won't you come in near 123 | (son) I lie in the western ground 128.6 | lain there all this year 132 | CHORUS slower 140 | oil nearly gone 148 | six went out 151 | count them, one by one, whispered 157 to 161 | long quiet instrumental end 165 to 197

## Your report (under 150 words)
The idea in one sentence, the motif, the turn, the ending image, the look, number of shots, anything you are unsure of. Put the longer shot-by-shot reasoning in ed/N.md.
