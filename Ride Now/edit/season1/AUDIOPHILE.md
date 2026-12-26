# Audiophile: second opinion on the season score
Read from waveforms, spectra and pitch tracking, not heard. **M** measured, **R** read, **EAR** only ears can settle. Nothing was changed. Score 7/10.

## Problems, worst first
**1. Apurbo's tune: replace it (boy_call3, boy_tune, boy_call2).** M
- The whistle itself is steady. But the drum attacks survive the filter inside the whistle's own band: `boy_tune` jumps 12-30 dB above 2.7 kHz at 1.63, 3.24, 4.89, 5.36, 6.12, 6.52 and 8.15 s, on a noise bed that lifts with them. Alone it can read as clicks on a thin whistle. EAR: Ep 3 at 192.4, 195.7, 197.4.
- Worse, it is in the wrong key. Ep 4 at 24.0-26.0: the cue holds a high D while the boy's own hum and string play A, C#, E (C# at 24.1-24.7). D against C#, both plain in the mix.
- Ep 3 at 194.7-197.7: its G-F-G lies over guitar chords on A, E, then B and F#.
- **Replacement:** `score2/o5a_ridge.mp3`, 15.40-22.2 s, a whistle phrase D-E-G-E used nowhere else in the season. The heartbeat under it stops below about 700 Hz, so it filters off cleanly (about 40 dB under the whistle, no large ticks).
- **Recipe:** filter [(20,-90),(700,-70),(850,-40),(1000,0),(20000,0)]; then play it slower and lower together by 3 semitones (plain resample, speed 0.841, no stretching). It becomes B-C#-E-C#, 8.1 s, and fits both the A chord of Ep 4 and the guitar of Ep 3. Fade in 0.04.
  - Ep 3: all of it, 8.1 s, fade out 1.2. Ep 4: source 15.40-19.0 (4.3 s), fade 0.8. Ep 5: source 15.40-17.9 (3.0 s), fade 1.0. Match the old levels. The new onsets differ, so re-check the picture hits.
  - Do not use 8.55-15 of the same file: A-E-D-E opens like Mizan's theme.

**2. Hiss on the Home harmonica (e1_home, e3_hut, e4_breath, e6_supper, e9_home, e10_camp; also the s1_dawn cues e6_dawn, e8_dawn, e10_breath).** M
- Above 8 kHz `o1_camp` is all hiss, no notes. The cues start and stop from digital silence, so the hiss switches with each phrase. In the finished Ep 9 mix the 8-16 kHz band rises from -57 to about -36 dB at 99.8 and from -54 to -32 at 113.5; Ep 1 at 8.3 and Ep 6 at 62.7 and 76.4 likewise.
- Fix: add a top cut to all nine: (4500,0),(6500,-10),(9000,-30),(20000,-60). It also brings them closer to the o5b_brother harmonica, which already ends near 7.5 kHz. Fade each phrase in over 0.12 s where the first note allows.
- EAR: whether it now sounds dull. If so, move the corner to 6 kHz.

**3. e9_hat, 5.3 s (Ep 9, 143.87).** M. The closing strum is cut from m_valley_t1 at 21.88, in the middle of a whistled note, so a whistle at -17 dB appears from nothing. Fix: use the clean home strum, m_valley_t1 0.30-3.45, for the third strum too, fade 1.5.

**4. e10_train, 24.5 s (Ep 10, 76.95).** M. The band ends on A flat major, then half a second of nothing, then the whistled tag in D major: the farthest key there is. Fix: tag up 1 semitone (E flat), which belongs to the A flat chord and leads to the B flat bass of e10_roof.

**5. e2_brother, 4.2 s (Ep 2, 18.75).** M. The two takes of the same held D cancel in the crossfade: 11-12 dB hole for 0.2 s. Fix: slide the second take by about 1.7 ms (half a cycle at 294 Hz), or search for the best phase as `splice` does.

**6. e2_posse, 1.1-1.4 s (Ep 2, 116.1-116.4).** M. The chord falls about 13 dB in 0.4 s just before the whistle, as if a fader were pulled. Fix: let the chord ring naturally (m_end_t2 0-2.9, fade 1.8) and lay the whistle over it, high-passed as in e10_train.

**7. The low cues disappear on a phone (above 400 Hz only).** M

| Cue | Music | Clip sound |
|---|---|---|
| e7_drum, Ep 7 at 95 | -71 | -25 |
| e4_pulse, Ep 4 at 134 | -69 | -38 |
| e5_pulse, Ep 5 at 45 | -66 | -33 |
| e8_step, Ep 8 at 30 | -40 | -25 |

Fix for the first three only: light saturation before the filter, so 250-800 Hz sits about 15-18 dB under the thump, and ease the e7_drum filter to (400,-8),(1000,-22),(2000,-45). No louder lows. EAR: the drum must stay a drum, with no tune coming back.

**8. Repeats.** R, taste. The same `m_recap_t1` cello note is heard six times (Ep 1, 3, 4, 5, 9, 9), twice within 82 s in Ep 9. Drop e9_pierce 3 semitones so the last one is darker. The first guitar strum of m_valley_t1 comes back in Ep 2, 3, 5, 6, 9 and 10; leave Ep 10, and if one must go, lose the second strum of e6_gate. The harmonica A-D (2, 3, 6) and Home are themes, not wear.

## Four systems
- Headphones: the hiss (2) and the ticks (1) show here; whistles are wide.
- Soundbar: most cues hold; pulses thin out below 120 Hz.
- Car: G2 cello and drums have weight, no build-up at 120-350 Hz that would cover voices.
- Phone: whistle, harmonica and chases hold; pulses vanish (7).
- Mono: worst loss 2.6 dB (e8_dry). Nothing collapses.

## What works
- Joins in e1_1887, e1_rim, e2_race, e3_face show no break. e1_rim repeats one bow change a second later (1.5 and 2.5 s); nobody will notice.
- No smeared attacks found; nearly every stretch is under 4%. Strums fall about 20 dB before they are faded.
- Chases are not harsh: 2.5-5 kHz stays well under the body.
- Hard stops (e1_ford, e4_hunt, e6_ride) keep an air tail.
- Silence between cues is generous.

**Goosebumps:** Ep 10, 171.1: the chord Ep 3 withheld, on black. **Breaks the spell:** Ep 4, 24.1: the boy hums in A and the score answers with a D.

## Only ears can judge
Warmth of the whistle after slowing; whether B-C#-E-C# feels like Apurbo; the harmonica after the top cut; whether the filtered pulses feel like a heart; whether the gallop layers (Ep 2 at 77-87, Ep 6 at 162) groove together.
