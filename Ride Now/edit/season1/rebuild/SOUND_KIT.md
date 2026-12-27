# RIDE NOW sound kit

90 files, 48 kHz stereo WAV, peak -3 dB. Judged by measurement only, nobody has listened yet: listen once in context.

**Use:** `{"file":"sfx/<name>.wav","shot":"<shot name>","offset":s,"db":-10,"in":0,"dur":s,"fout":0.3}`. The engine sets the peak to -1 dB, then applies db; the db column is a starting point.
- "attack" = where the sound starts; "peak" = its loudest moment. When peak is late, put the PEAK on the picture: offset = picture time - peak (negative offset is fine).
- One hit = one or two layers. If the clip already has a good impact, add only sub_impact or drum_low 6 dB lower.
- Before a big hit leave 0.2-0.5 s of near silence (wind_silence at -28, music out). That makes it big, not the level.
- Beds are level from start to end with 0.6 s fade out. To go longer, overlap two copies by 1 s. They are not seamless loops.
- `band` = the range that holds 80 % of the energy. Top below 150 Hz: phones will not play it, so pair it with a brighter hit.

## HITS

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **hit_big** | sfx/hit_big.wav | 0.8 s | 0.01 | 0.02 | 41-163 | LAYERED punch (jaw crack + rib + low weight) | the one decisive blow of a fight: Ep 3 the punch 49864a79 8.3; Ep 8 duels | -7 |
| **punch_jaw** | sfx/punch_jaw.wav | 0.94 s | 0.02 | 0.02 | 43-6167 | sharp crack, 80 ms | face punches, Eps 3, 8 | -9 |
| **punch_jaw_2** | sfx/punch_jaw_2.wav | 0.97 s | 0.02 | 0.02 | 61-5714 | drier, brighter crack | second punch, never the same twice | -10 |
| **punch_rib** | sfx/punch_rib.wav | 0.95 s | 0.02 | 0.03 | 45-2094 | dull chest thump | kicks and body blows, Eps 3, 4, 8 | -10 |
| **punch_rib_2** | sfx/punch_rib_2.wav | 1.02 s | 0.02 | 0.03 | 42-1257 | deeper rib thump | same | -10 |
| **slam_big** | sfx/slam_big.wav | 2.4 s | 0.01 | 0.09 | 43-118 | LAYERED body slam + sub | Ep 8 the lift and fall c01b8465 15.95; Ep 3 Cutter falls | -6 |
| **body_slam_earth** | sfx/body_slam_earth.wav | 1.86 s | 0.01 | 0.09 | 41-192 | big body on dry ground | any fall on earth, Ep 4 the drop | -8 |
| **body_slam_earth_2** | sfx/body_slam_earth_2.wav | 1.71 s | 0.01 | 0.14 | 36-128 | two-part fall (hit, then rest at 0.14 s) | heavier man falling | -8 |
| **tackle_grass** | sfx/tackle_grass.wav | 0.98 s | 0.04 | 0.06 | 115-10413 | impact, then grass rustle | Ep 3 the sprint/bounce 9a022e30 | -9 |
| **tackle_grass_2** | sfx/tackle_grass_2.wav | 1.02 s | 0.02 | 0.04 | 45-11678 | lower impact, more grass | Ep 4 leap from the saddle | -8 |
| **plank_slam** | sfx/plank_slam.wav | 2.02 s | 0.02 | 0.05 | 78-679 | back into boards, rattle to 1.0 s | Ep 8 duel at the boards | -9 |
| **plank_slam_2** | sfx/plank_slam_2.wav | 1.56 s | 0.01 | 0.03 | 98-727 | sharper bang + second rattle at 0.35 s | same | -9 |
| **pew_break** | sfx/pew_break.wav | 2.32 s | 0.01 | 0.04 | 250-7099 | planks crack, pieces fall for 1 s | Ep 9 fight in the church | -8 |
| **pew_break_2** | sfx/pew_break_2.wav | 2.1 s | 0.01 | 0.04 | 137-5868 | lower crack, shorter | second pew | -9 |
| **trough_burst** | sfx/trough_burst.wav | 2.5 s | 0.02 | 0.03 | 532-7726 | crack + wall of water | Ep 8 c01b8465 0.25 | -8 |
| **trough_burst_2** | sfx/trough_burst_2.wav | 2.5 s | 0.02 | 0.10 | 592-7055 | same, wetter tail | spare | -9 |
| **splash_heavy** | sfx/splash_heavy.wav | 3.02 s | 0.02 | 0.20 | 414-6052 | full plunge, second wave at 0.2 s | Ep 8 into the water | -8 |
| **splash_heavy_2** | sfx/splash_heavy_2.wav | 3.02 s | 0.02 | 0.17 | 323-7546 | one plunge, shorter | smaller fall in water | -10 |
| **wrist_slap_grip** | sfx/wrist_slap_grip.wav | 0.57 s | 0.01 | 0.02 | 418-8179 | bright skin slap, 0.1 s, thin low end | Ep 4/5 THE HAND THAT HOLDS 9c1910cb 21.75; layer drum_low at -16 below it | -7 |
| **landing_wood_roof** | sfx/landing_wood_roof.wav | 1.35 s | 0.02 | 0.02 | 73-291 | hollow wooden boom | Ep 10 landing on the roof after the black | -6 |
| **landing_wood_roof_2** | sfx/landing_wood_roof_2.wav | 1.17 s | 0.02 | 0.09 | 62-296 | deeper, two parts (0.02 / 0.09) | spare or second man | -7 |

## GUNS, METAL, SMALL THINGS

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **gunshot_canyon** | sfx/gunshot_canyon.wav | 5.02 s | 0.02 | 0.03 | 343-1042 | dry crack, thin early echoes, 5 s tail | Ep 4 BANG; take music out 0.3 s before | -3 |
| **gunshot_canyon_2** | sfx/gunshot_canyon_2.wav | 5.02 s | 0.02 | 0.16 | 264-1048 | bigger, fuller echo; loudest point 0.16 s | same, my first choice | -3 |
| **revolver_cock** | sfx/revolver_cock.wav | 0.6 s | 0.02 | 0.08 | 2991-12831 | clicks at 0.02 and 0.08 | Ep 4 whisper/count; Ep 6 muzzle | -14 |
| **revolver_drop_dirt** | sfx/revolver_drop_dirt.wav | 0.9 s | 0.01 | 0.03 | 80-280 | dull thud, small rattle | Ep 4; any gun surrendered | -12 |
| **boots_skid_rock** | sfx/boots_skid_rock.wav | 2.39 s | 0.02 | 0.03 | 889-10612 | sharp scrape at 0.02, stones fall for 1.5 s | Ep 4 cliff, feet and fingers slip | -14 |
| **boots_skid_rock_long** | sfx/boots_skid_rock_long.wav | 2.35 s | 0.02 | 0.32 | 366-3506 | rougher, five scrapes in 1.1 s | Ep 4 the last slip, cut dead | -10 |
| **handcuffs_lock** | sfx/handcuffs_lock.wav | 0.58 s | 0.01 | 0.21 | 3258-10982 | ratchet at 0.02, locks at 0.21 and 0.33 | Ep 9 the cuffs, in silence | -12 |
| **pebble_tin_cup** | sfx/pebble_tin_cup.wav | 1.99 s | 0.02 | 0.02 | 2446-2490 | one pure ring near 2480 Hz, gone in 0.8 s | Ep 4 cup rings fc13f85a 21.8, repeat identical on the rock | -15 |
| **tin_cups_set_down** | sfx/tin_cups_set_down.wav | 2.4 s | 0.02 | 1.71 | 340-1344 | two taps, at 0.02 and 1.71 | Ep 9 two cups; Ep 10 five cups (re-use, move offsets) | -16 |
| **pluck_string** | sfx/pluck_string.wav | 2.02 s | 0.02 | 0.03 | 284-288 | one dry note, about D4 (287 Hz, 40 cents flat of D4), 2 s | Eps 5, 6: ektara, one note into silence | -14 |
| **book_shut** | sfx/book_shut.wav | 0.89 s | 0.01 | 0.02 | 54-2027 | one soft clap | Ep 3 "close the book"; Ep 10 "Last entry." | -12 |
| **letter_unfold** | sfx/letter_unfold.wav | 1.03 s | 0.01 | 0.73 | 1009-6667 | creases, loudest 0.74 s | Ep 5 page; Ep 9 letters | -18 |
| **leather_creak** | sfx/leather_creak.wav | 2.27 s | 0.02 | 1.47 | 91-4928 | quiet, slow creaks | stand-offs, Eps 3, 9 | -24 |
| **shovel_earth** | sfx/shovel_earth.wav | 2.94 s | 0.01 | 0.03 | 69-7467 | iron bite, soft fall | Ep 7 the grave | -12 |
| **shovel_earth_2** | sfx/shovel_earth_2.wav | 2.97 s | 0.02 | 0.03 | 1028-10669 | drier bite, earth lands at 1.4 s | second shovel, Ep 7 | -12 |

## FIRE, Ep 6

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **torch_whoosh** | sfx/torch_whoosh.wav | 0.95 s | 0.02 | 0.30 | 55-490 | low flutter, peak 0.3 s | torch wipe ad0e6ec9 4.5; start it 0.3 s before the wipe | -9 |
| **torch_whoosh_2** | sfx/torch_whoosh_2.wav | 1.29 s | 0.03 | 0.26 | 62-577 | shorter swell, peak 0.26 s | second torch | -10 |
| **torch_lands_hay** | sfx/torch_lands_hay.wav | 3.95 s | 0.02 | 0.10 | 140-9943 | thump, then flames from 1.2 s | Cutter throws / masked rider | -9 |
| **barn_fire_near** | sfx/barn_fire_near.wav | 15.0 s | 0.20 | 14.05 | 91-429 | level bed, low roar + cracks | wide barn; Ep 6 cold open | -13 |
| **barn_fire_inside** | sfx/barn_fire_inside.wav | 15.0 s | 0.01 | 3.24 | 69-270 | level bed, muffled, 70-270 Hz | with Rakib in the smoke; cross-fade from near | -13 |
| **barn_fire_far** | sfx/barn_fire_far.wav | 12.0 s | 0.03 | 10.03 | 74-646 | level bed, faint | grass scene, far ears | -22 |
| **beam_crack_fall** | sfx/beam_crack_fall.wav | 2.93 s | 0.02 | 0.47 | 143-4449 | crack 0.02, crash 0.48 | the beam f1399b0b 2.4: put the CRASH on the picture hit (offset = hit - 0.48) | -6 |
| **beam_crack_fall_2** | sfx/beam_crack_fall_2.wav | 2.82 s | 0.02 | 0.24 | 162-7008 | crack and crash 0.24, debris 1.4 | falling timber later | -9 |
| **barn_front_hit** | sfx/barn_front_hit.wav | 4.5 s | 0.01 | 0.02 | 126-1292 | LAYERED: the crash itself on 0.02 + sub | 9cdaac2c 22.8 when the gable lands; then cut dead to grass | -4 |
| **barn_front_collapse** | sfx/barn_front_collapse.wav | 5.41 s | 0.15 | 0.84 | 145-3610 | groan first, crash 0.85 s | the whole fall, offset = hit - 0.85 | -5 |
| **barn_front_collapse_2** | sfx/barn_front_collapse_2.wav | 5.42 s | 0.35 | 1.83 | 236-5612 | groan, long crash 0.5-2.4 s, debris 3.3 | longer version, peak 1.84 | -5 |
| **horses_panic_barn** | sfx/horses_panic_barn.wav | 5.53 s | 0.03 | 1.64 | 124-1130 | kicks and screams, worst at 1.6 | inside the corral, before the doors open; never after the death | -12 |

## HORSES

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **gallop_one** | sfx/gallop_one.wav | 9.94 s | 0.03 | 6.04 | 132-640 | level bed, one horse | riders, Eps 3, 6, 8 | -15 |
| **gallop_many** | sfx/gallop_many.wav | 10.0 s | 0.04 | 8.64 | 114-562 | level bed, thunder of hooves | the dozen riders, chase Ep 8 | -13 |
| **gallop_many_passby** | sfx/gallop_many_passby.wav | 10.0 s | 2.40 | 5.24 | 176-8460 | comes, passes at 5.2 s, goes | riders cross the lens | -10 |
| **gallop_water** | sfx/gallop_water.wav | 5.01 s | 0.01 | 0.82 | 307-5485 | two waves of splashing, best 0.4-2.0 s | ford, Ep 8 | -11 |
| **horse_skid_gallop** | sfx/horse_skid_gallop.wav | 3.1 s | 0.02 | 1.01 | 81-1554 | skid, peak 1.0 s, then off | Ep 6 44198f26 15.3 turns and runs to the fire | -9 |
| **horse_whinny_far** | sfx/horse_whinny_far.wav | 3.85 s | 0.10 | 1.25 | 167-2650 | one call, 0.1-2.2 s, fades | Ep 6 the answer from the dark | -14 |
| **horse_breath_close** | sfx/horse_breath_close.wav | 4.75 s | 0.02 | 2.54 | 144-1787 | breath, snort 2.5 s, breath | Ep 6 muzzle on the face; Ep 7 | -14 |
| **horse_breath_close_2** | sfx/horse_breath_close_2.wav | 4.84 s | 0.06 | 3.56 | 141-2006 | breath, snorts 1.6 and 3.55 s | same | -14 |
| **horse_heart_slowing** | sfx/horse_heart_slowing.wav | 14.9 s | 0.01 | 0.04 | 26-67 | BUILT: beats at 0, 1.7, 3.5, 5.5, 7.7, 10.3, 13.5 s, 26-67 Hz | Ep 7 ear on the ribs; let the last gap be real silence. Too low for phone speakers: add no music over it | -4 |
| **human_heartbeat** | sfx/human_heartbeat.wav | 9.0 s | 0.02 | 2.77 | 33-89 | about 60 a minute, 33-89 Hz | Ep 4 count; Ep 9 raised fist | -10 |
| **man_breath_hard** | sfx/man_breath_hard.wav | 7.78 s | 0.01 | 4.44 | 403-3319 | breath only, steady | Ep 4 fingers, Ep 5 on the knees, Ep 8 foreheads | -14 |

## THE WHISTLE

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **whistle_two_near** | sfx/whistle_two_near.wav | 1.47 s | 0.05 | 0.56 | 1747-1770 | E6 0.02-0.36, A6 0.45-1.4. A clean rising fourth | Ep 6 44198f26 8.0-9.4 in the silence; Eps 7, 10 | -9 |
| **whistle_two_near_2** | sfx/whistle_two_near_2.wav | 1.07 s | 0.04 | 0.90 | 1737-1766 | E6 then A6, 1.07 s, quicker | 2nd call; Ep 5/6 camp 2359a3e1 25.0 (the clip has its own falling whistle: mute it or leave it, not both) | -10 |
| **whistle_two_near_AD** | sfx/whistle_two_near_AD.wav | 1.65 s | 0.07 | 0.65 | 1167-1181 | A5 0.02-0.55, D6 0.65-1.6, lower and slower | to match a score in D; softer, sadder: Ep 10 last call | -9 |
| **whistle_two_far** | sfx/whistle_two_far.wav | 3.14 s | 0.03 | 0.78 | 1734-1770 | E6-A6 with valley echo, 3.1 s | Ep 6 cold open over the wall of fire; Ep 7 dawn; Ep 10 | -13 |

## CHURCH, APPLE

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **church_doors_blown** | sfx/church_doors_blown.wav | 4.02 s | 0.02 | 0.02 | 80-618 | bang 0.02, second door 1.18-1.5 | Ep 9 first frame | -5 |
| **church_doors_blown_2** | sfx/church_doors_blown_2.wav | 2.05 s | 0.02 | 0.10 | 74-819 | one bang + gust, 2 s | spare | -6 |
| **paper_storm** | sfx/paper_storm.wav | 5.7 s | 0.07 | 4.76 | 782-9941 | level crisp rustle, grows | Ep 9 letters in the air | -13 |
| **paper_storm_2** | sfx/paper_storm_2.wav | 2.3 s | 0.07 | 1.17 | 750-3636 | flaps, peak 1.17 | one gust | -13 |
| **apple_peel** | sfx/apple_peel.wav | 4.51 s | 0.01 | 2.60 | 2938-10377 | slow strokes, loudest 2.6 s | Ep 9 under the threat | -15 |
| **apple_bite_huge** | sfx/apple_bite_huge.wav | 2.08 s | 0.01 | 0.02 | 710-5947 | bite 0.02, second crack 0.42, chews | Ep 9 CRUNCH. Loudest thing in the episode: silence 0.5 s before | -1 |
| **apple_bite_huge_2** | sfx/apple_bite_huge_2.wav | 2.14 s | 0.01 | 0.41 | 421-5140 | softer start, crack at 0.41 | next bites | -9 |

## TRAIN, Eps 9-10

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **train_pass** | sfx/train_pass.wav | 12.0 s | 1.54 | 7.17 | 165-2276 | loudest 7.17 s | offset = pass - 7.17 | -8 |
| **train_wheels_roof** | sfx/train_wheels_roof.wav | 15.0 s | 0.01 | 3.46 | 198-1452 | level bed, rail clack | all roof scenes; drop to zero for the jump | -14 |
| **coupling_pin** | sfx/coupling_pin.wav | 2.66 s | 0.20 | 1.88 | 3098-12622 | scrape, clank 1.88 s | 5447646b 12.55, offset = pin - 1.88 | -7 |
| **coupling_pin_2** | sfx/coupling_pin_2.wav | 3.89 s | 0.02 | 2.91 | 4064-10024 | brighter, chain, clank 2.91 | spare | -9 |
| **jump_whoosh** | sfx/jump_whoosh.wav | 1.35 s | 0.02 | 0.07 | 55-981 | short airy rush, peak 0.08 | Ep 10 the jump 5447646b 21.35; Ep 4 leap | -11 |
| **coat_whip** | sfx/coat_whip.wav | 0.6 s | 0.01 | 0.10 | 48-3231 | coat snap, 0.3 s | turns, mounts, hat goes on | -13 |
| **train_brake_stop** | sfx/train_brake_stop.wav | 7.37 s | 0.36 | 0.81 | 741-1500 | scream near 750 Hz to 3 s, then steam | the train stops | -11 |
| **door_slam_final** | sfx/door_slam_final.wav | 3.0 s | 0.01 | 0.07 | 53-137 | LAYERED: slam on 0.02 + wood + sub, 3 s tail | Ep 9 LAST SOUND, the green car | -2 |
| **freight_door_slam** | sfx/freight_door_slam.wav | 2.66 s | 0.18 | 1.04 | 80-1383 | rolls, slam 1.05 s | with the visible roll, offset = slam - 1.05 | -6 |
| **freight_door_slam_2** | sfx/freight_door_slam_2.wav | 2.86 s | 1.68 | 1.75 | 85-1256 | longer roll, slam 1.75 s | same | -6 |
| **night_train_rain** | sfx/night_train_rain.wav | 15.0 s | 0.33 | 2.19 | 420-699 | whistle 1.2-3.7 s, then quiet rain and train | 1887 memories, Eps 3, 5 | -12 |

## AIR AND WEIGHT

| name | file | length | attack | peak | band Hz | what it is, by numbers | best use | db |
|---|---|---|---|---|---|---|---|---|
| **drum_low** | sfx/drum_low.wav | 3.0 s | 0.02 | 0.03 | 57-141 | frame drum, 58 Hz, 3 s | Ep 3 the first head over the hill; one hit, no rhythm | -6 |
| **drum_low_2** | sfx/drum_low_2.wav | 3.02 s | 0.02 | 0.03 | 61-165 | 62 Hz, a little drier | second hit | -7 |
| **sub_impact** | sfx/sub_impact.wav | 3.02 s | 0.02 | 0.03 | 53-101 | 62 Hz boom | under a picture hit, never alone | -10 |
| **sub_impact_2** | sfx/sub_impact_2.wav | 3.02 s | 0.02 | 0.02 | 52-100 | 56 Hz boom, longest | title, black | -9 |
| **air_suck_out** | sfx/air_suck_out.wav | 1.46 s | 0.43 | 1.13 | 429-6382 | swell that stops dead at 1.44 s | into black, before the bite, the jump, the shot: offset = cut - 1.44 | -12 |
| **air_suck_out_2** | sfx/air_suck_out_2.wav | 1.48 s | 0.24 | 1.23 | 393-6428 | same, brighter hiss, stops 1.46 s | same | -15 |
| **wind_silence** | sfx/wind_silence.wav | 20.0 s | 0.01 | 4.19 | 94-4115 | level bed, thin air | under every "silence" so it is not digital zero | -28 |
| **rain_night** | sfx/rain_night.wav | 20.0 s | 0.01 | 10.24 | 126-4895 | level bed | 1887, Eps 3, 5 | -14 |
| **thunder_low** | sfx/thunder_low.wav | 6.29 s | 0.10 | 0.13 | 87-400 | roll, strongest 0.1-1 s | 1887; far danger | -14 |

## Honest notes

- The whistle: the generator always whistled high-then-low. The kit files are its real human whistled notes put in the right order and tuned by a few per cent (AD version: by a third, so it is slower and rounder). No instrument in it.
- horse_heart_slowing is one heartbeat, lowered and spaced by hand; the generated horse heart was unusable.
- hit_big, slam_big, door_slam_final, barn_front_hit are layers of the other files.
- Weakest, use low or replace with clip sound: apple_peel, jump_whoosh, letter_unfold, horse_skid_gallop.
