# Mix check, all ten episodes (26 Dec)
All judged by numbers and speech recognition (local whisper on a phone-band copy, 350 Hz to 6 kHz). Nobody has listened. Scripts and tables: `tmp/mixcheck/` (first pass `NN.txt`, after fixes `v2/NN.txt`, recognition `asr.txt`, old cut lists `edl/`).

"Lines" = K-weighted level of the typical spoken line. "ST max" = loudest 3 s.

| Ep | LUFS | True peak | ST max | Lines before | Lines now | First 10 s | Last 10 s before card | Card, 5.5 s |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.4 | -1.6 | -10.9 | -11.1 | -10.7 | -15.6 | -17.4 | -21.4 |
| 2 | -16.4 | -1.6 | -12.2 | -12.1 | -11.6 | -15.1 | -23.7 | -23.0 |
| 3 | -16.5 | -1.6 | -12.0 | -10.0 | -10.0 | -19.6 | -21.0 | -20.8 |
| 4 | -16.5 | -1.6 | -11.2 | -9.7 | -9.3 | -12.5 | -25.2 | silent |
| 5 | -16.5 | -1.6 | -12.4 | -9.8 | -9.9 | -16.2 | -13.3 | -18.2 |
| 6 | -16.4 | -1.6 | -11.7 | -10.7 | -10.5 | -17.4 | -27.4 | silent |
| 7 | -18.5 | -1.6 | -11.4 | -9.4 | -9.4 | -17.7 | -18.2 | silent |
| 8 | -16.5 | -1.6 | -12.3 | -11.8 | -11.8 | -20.4 | -17.6 | -23.6 |
| 9 | -16.4 | -1.6 | -11.9 | -9.8 | -9.8 | -16.7 | -13.6 | -22.1 |
| 10 | -16.5 | -1.6 | -12.9 | -13.5 | -11.6 | -22.1 | -20.9 | silent |

## Changed (cut list only: `gain`, `db`), all re-rendered
| Ep | Change | Why (measured) |
|---|---|---|
| 1 | `e1_ford` 0 to -1.5; `rim` gain -4; "Allah re!" line db -1.2 | gallop was the loudest 3 s in the season; wind jumped at the cut; the engine's peak holder was shaving about 1 dB off one syllable of "Allah re!", now its clip sound gets one constant gain |
| 2 | `e2_race`, `e2_out` -2 to -3.5; `e2_pass` 0 to -1.5 | loud action pushed the talk below the other episodes |
| 3 | `jas_na` gain -4 | background rose at the cut inside one scene |
| 4 | the seven hunt shots gain -3; `e4_hunt` -2 to -4 | opening 9 dB louder than Ep 3's card |
| 5 | `finger`, `morol` gain -5 | background jump at the cut |
| 6 | `shut` gain -4; whistles db -3 and -2 | background jump; two-note whistle 3 dB over the voices |
| 7 | `nod`, `never` gain -4 | background jump |
| 8 | "You knew." -5 to -3.5 | 4.5 dB under its answer; still the quieter one, as meant |
| 10 | 15 train shots gain -2; train, jump, brothers music -3, roof +1 to -2; `clerks` gain -3; whistle db -3 | talk was about 4 dB under Ep 9's |

**Do not lose these:** `tmp/composer/cues.py` still holds the old music levels. Running it again rewrites the `music` lists. Copy in: e1_ford -1.5; e2_race -3.5, e2_pass -1.5, e2_out -3.5; e4_hunt -4; e10_train -3, e10_roof -2, e10_jump -3, e10_brothers -3.

## Clean
- No clipping in the mixes or in the used source ranges, no isolated clicks, no mono loss (0.5 dB at most), every mix is exactly as long as its picture.
- The sharp steps found (Ep 2 at 70.75 and 77.08) are drum hits in the score. Ep 5 at 112.78 and Ep 7 at 85.93 are effects in the clips.
- No steady 50/60 Hz family found; the strong tones line up with the music. There is a 97 Hz peak in a few shots (Ep 1 `glove`, `flame`, `rim`; Ep 5 `look1`), some of it under cello.
- Digital silence only on blacks and silent cards, plus Ep 7 53.3-57.8, which the notes ask for.
- Every English line came back recognisable, apart from single words and names. Bangla cannot be judged by this English model.
- Ep 9's last line came back word for word: no music or bed under it, and it is the loudest 3 s of the episode.

## Left as it is
- Talk level still differs by up to 2.5 dB between episodes (Ep 7 -9.4, Ep 8 -11.8). More would mean flattening the action in 8.
- "Bismillah!" in Ep 2 (91.0) sits only 8 dB over the hooves recorded with it; no level change can part them.
- Ep 10 `rider` (193.88) comes in about 10 dB over the quiet camp; it carries the editor's own +3, so it is taken as wanted.

## Engine (not edited), `season.py` line 138
`quiet` is measured over the whole shot, speech included. A shot with a line therefore gets its background set about 10 dB lower than a shot without one, which is the cause of most jumps above. Fix: leave the line windows out of that percentile. It changes every talk scene, so not before this delivery without a listen.

## Needs an ear
Ep 1 128.7 "Allah re!" and 160.4 (wind at the cut); Ep 2 91.0 "Bismillah!"; Ep 5 91.2 and 122.8; Ep 8 13.1 "You knew."; Ep 9 156.2 (last line starts out of full silence: natural or pasted in?); Ep 10 61-110 (does the train still hit hard enough?) and 193.9.

Notes: speech recognition ran on the mixes before these fixes, not again after. Ep 4's opening is still about 8 dB over Ep 3's card (first 10 s -11.7 to -12.5). The drafts in `draft/` carry the old sound.
