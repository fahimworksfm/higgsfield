# Ride Now: score book
## Themes
| Theme | Notes | Source | Heard in |
|---|---|---|---|
| Home / Amma | G-E-D-E, harmonica | score2/o1_camp 1.9-15.1 | 1 whole; 3 two notes; 4 one breath; 6 in scraps; 9 whole, twice; 10 the answer |
| Mizan | A-E-D-C-A, whistle | score2/o3_mizan 1.7-10, down a semitone | 1 without the last A; 2 completed; 3 whole; 4 far back |
| Rakib and Toofan | A-D, harmonica | score2/o5b_brother 1.0-7.4 | 2 embrace; 3 forehead; 6 embrace; 7 only the answer, D-F |
| Apurbo | B-C#-E-C#, whistle | score2/o5a_ridge 15.40-22.2, heartbeat filtered out, 3 semitones down by plain slowing | 3 the smiling boy, whole; 4 the cap and the dog, B-C#-E-C#, in the A of his own hum; 5 "Jani.", B-C#-E |
| The brothers | G-Am-C-D, guitar, whistle | new_score/m_valley_t1, t2 | 2 strums; 3 whole; 5 the road; 6 two strums; 9 the hat, closed; 10 whole, with the last chord Ep 3 withheld |
| Pierce / 1887 | one G, cello | new_score/m_recap_t1 | 1 the glove; 3 the dark; 4 the glove; 5 the page; 9 the papers and Pierce |
| Riding | gallop in .909 s bars | n_race_t2, p_chase_t1, t2 | 1 ford; 2 pass; 6 ride; 7 drum alone; 8 the horses |
| The race | A-G-E, A-G-E-D-C | n_race_t1 | 2 the race and the way out; 10 the jump |
| Dawn | E-F-E, harmonica | score2/s1_dawn 1.5-9.7 | 6 the porch; 8 one breath; 10 one breath |
| Season's end chord | G and D | n_end_t1 as cues/card | cards of 1, 2, 3. Cards of 4, 6, 7 and 10 are silent; 5, 8 and 9 let their last cue ring out |

## Every cue
| Ep | Cues in order |
|---|---|
| 1 | e1_1887, e1_home, e1_lucky, e1_title, e1_ford, e1_rim, e1_letter, card |
| 2 | e2_race, e2_brother, e2_dust, e2_pass, e2_posse, e2_glasses, e2_family, e2_out, card |
| 3 | e3_face, e3_terms, e3_toofan, e3_hut, e3_away, e3_ship, boy_tune, e3_brothers, e3_dark, card |
| 4 | e4_hunt, boy_call3, e4_yard, e4_buggy, e4_slip, e3_mizan, e4_pulse, e4_breath |
| 5 | e5_sly, e5_pulse, e5_fight, boy_call2, e5_page, e5_road |
| 6 | e6_gate, e6_supper, e6_dawn, e6_fire, e6_ride, e6_toofan |
| 7 | e7_drum, e7_answer, e7_far |
| 8 | e8_dawn, e8_step, e8_saw, e8_dry, e8_gallop, e8_chase, e8_church |
| 9 | e9_ours, e9_papers, e9_home, e9_hat, e9_pierce |
| 10 | e10_breath, e10_camp, e10_train, e10_roof, e10_jump, e10_hand, e10_brothers |

Times and reasons are in `score_epNN.md`.

**Close to worn out:** m_recap_t1 (1, 3, 4, 5, 9), m_valley_t1 (1, 2, 3, 5, 6, 9), o1_camp (1, 3, 4, 6, 9), m_strain_t1 (2, 6, 8). Rest them where the later episodes allow.

## What the files really contain
Read from spectrograms and pitch analysis, not heard.
- `m_quiet_t1`, `m_quiet_t2`: noise, no harmonica or any pitch. Used nowhere in the season. The Home theme comes from o1_camp instead.
- `s1_cello`: a two-note whistle, not a cello. `s1_rim`: thunder.
- `m_far_t1`, `m_far_t2`: a low G only, no whistle. `n_dust_t1`: drum and bass, no whistle.
- `o1_camp`: drum hit at 15.25, stop before it. `o5b_brother`: drum hit at 33.76.
- `n_end_t2`: a very low drum that pulls the whole mix down on a card. Use `cues/card`.

## Loudness
| Ep | Music on | Mix LUFS | Limiter at most, dB |
|---|---|---|---|
| 1 | 34% | -16.4 | 4.2 |
| 2 | 53% | -16.4 | 4.1 |
| 3 | 35% | -16.5 | 2.1 |
| 4 | 31% | -16.5 | 3.1 |
| 5 | 31% | -16.5 | 3.5 |
| 6 | 32% | -16.4 | 4.6 |
| 7 | 11% | -18.5 | 5.9 |
| 8 | 45% | -16.5 | 5.7 |
| 9 | 28% | -16.4 | 1.9 |
| 10 | 34% | -16.4 | 2.7 |

Episode 7 is mastered 2 dB lower on purpose. In the finished mixes chases and fights sit around -14 to -18 dB, themes around -18 to -24, single far notes lower.
