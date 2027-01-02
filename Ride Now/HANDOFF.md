# HANDOFF: where Ride Now stands (20 Dec 2026)

**Episode 1 is locked: v16B** (1080p, 3:48, `RideNow_S1E1_1080p_v16B_MASTER.mp4`, md5 4d8e9edea8f837d671a805284e2752c8). It replaces v15. Build order from v7, in `edit/`: `ep01_v7_twelve_years_closeup.py`, `ep01_v9_sugar_fishing.py` (same-voice output), `ep01_v10_deer_niloy.py` (v12), `ep01_v13_no_fishing.py`, `ep01_v15_pot_before_amma.py`, `ep01_v16_round_glasses.py --cu`. Do not change it unless Fahim asks. Media is not in the repo.

**Toofan (1 Jan 2027):** the user asked about White as Lime for Toofan. Advice given: after his death, not during. Test of the Ep 7 grave scene with the first chorus sent (`desert_duets/grave.py`; 57.1 to 77.5 s, harmonica cue out); Ep 7 itself unchanged, waiting for the user. Toofan's own music video to the same song is number 8 in `desert_duets/` (uses `cat8.json`); version 2 has no ghost (the user's wish: no ghost Toofan, no fading in and out).

**Desert duets music videos (1 Jan 2027):** Widow's Well (5), White as Lime (6), A Little Way Behind (7), Ride Now Seedance clips only, each directed by its own agent and then reviewed by a critic. Scripts, cut lists and directors' notes: `edit/music_videos/desert_duets/` (`mvx.py N check|still|test|render`, cuts follow the song's tracked bars). Render one video at a time: two at once runs out of memory.

**Episode 2: locked cut is still v15; v17 (31 Dec 2026) is waiting for Fahim's word.** v17 = v16 with the history card moved from the start to between the dust and the river (1:06), hooves growing under it. v16 = the season cut after Fahim's notes: no fishing, no "Bhoy peli na", longer Rakib and Toofan scene at the cliff, "Says who?", the quarrel and the ride out taken from the locked v15, horses drink and food is shared after the quarrel, dark score after "No. That's family.", a wordless scene after the RIDE NOW card (men find a gap in the rubble, hoofprints, the horses' heads turn). Built by `edit/season1/ep02_v3.py`, then `season.py`.

**Music videos:** four, one per song, cut on the beat. **Fahim's rule (31 Dec 2026): only Seedance clips from the Higgsfield project Ride Now; no bloopers, behind-the-scenes or funny scenes.** `music_videos.py` refuses any other clip (`allowed_clips.json`). No credits spent. 1 work song = train heist, labour, brothers; 2 outlaw ballad = black and white, only fire keeps colour; 3 dark banjo = cold steel look, the photo of the young men, then the chase; 4 Bangla = home, ship, river, prayer, with Bangla + English subtitles. They show story from later episodes (barn fire, a grave), so release after those episodes. No media in the repo.

**Theme song (choosing a singer):** AI singers only, no clones (the music model refuses cloned voices). Five 30 s clips made in ElevenLabs flow "Song voice tests": English older man, young man, woman; Bangla folk man, woman. `edit/song_show_themes.py` opens a song with Amma's harmonica and closes it with Rakib's whistle in the song's key. Fahim found the English ones too modern and happy; replaced by the dark work-song lyric "Dig Her Deep" in three heavy styles (flow "Dig Her Deep": work song, outlaw ballad, dark banjo), themes added with `4.6 5.85` and a shift of 0, 0 and -2. All three then made as full 2.5 min songs in E minor (themes: work song `5.5 0 0`, ballad `4.6 5.85 0`, banjo `3.2 0 0`); lyrics in `THEME_SONG.md`. The work song seems to stop before its last chorus is complete. Waiting for Fahim's pick. Check ElevenLabs' film/TV music terms before using a song in the show.

Read this first in a new session, then `.claude/skills/film-director/SKILL.md` (it loads automatically) and the files named below.

## The project
"Ride Now", Season 1 "Two Flags": a Western web series, 1899, about six Bengali Muslim immigrant brothers (the user's real friends: Fahim, Udoy, Rakib, Mizan, Sumit, Apurbo) plus a supporting cast. Season plan: `Ride Now/SEASON_1.md`. Cast: `Ride Now/CAST_SUPPORTING.md`. Claude is director, writer, DOP and editor; the user generates in Higgsfield.

## Rules that matter most (all in the skill)
- Episodes about 2:00 as a guide, not a limit; one life scene per episode.
- Final clips up to 30 s in Seedance 2.6 (1080p, 16:9, Unlimited until **Dec 27**); no music in generated clips (score in DaVinci); no text in frame except story props; held shots at both ends.
- English with a slight 1890s American frontier accent; Bangla standard only, no dialects. **Bangla spoken by a video model is written phonetically in English letters** (e.g. "BAH-roh BAW-chhor, bhy"; Rakib's "bhai" = "bh-eye"). Bengali script only for text on screen and lines the cast records.
- All six brothers Muslim (also Kalu, Abdul Chacha, Nasreen, Imran); Tara and Rupa Hindu; Bina Catholic.
- Udoy: small round steel wire-rimmed spectacles, thick black wavy hair (never bald).
- Use the user's exact Element tags: characters `@char_<name>_v1` (Bengali characters without `_v1`: `@char_nasreen`, `@char_kalu`, `@char_tara`, ...); props `@prop_fahim-s-horse`, `@prop_udoy-s-horse`, `@prop_rakib-s-horse`, `@prop_udoy-s-journal`, `@prop_udoy-s-letter`, `@prop_wanted-poster`, `@prop_torn-page`; locations `@loc_river-camp`, `@loc_granite-canyon`, `@loc_railcar-1887`, `@loc_misson-dawn` (sic).
- Before big decisions, the user likes four critics (screenwriter, director/DP, Bengali historian, editor) plus a storyboard/continuity supervisor; bar 8.5/10.

## Episode 1: status
- Script: `Ride Now/EP01_FINAL_CLIPS.md` (version 4.1 + patch clips), page https://claude.ai/artifact/4XyQbqTPDgKurRQezZzBPJ . Storyboard prompts: `Ride Now/EP01_STORYBOARD_V3.md`, page https://claude.ai/artifact/PJHhu7CajKK3HACdnE4ezu .
- **All clips generated** (A, B0, B, C1, C2, D1, D2, E, F) in Seedance 2.6 on 20 Dec; pull them with `higgsfield generate list --video`.
- **To do before the edit:**
  1. Fix the letter Element (`@prop_udoy-s-letter`): remove the ink spatters over the words (prompt in the last chat message), keep the handwriting.
  2. Update Udoy's Element with a round-spectacles portrait (Nano Banana edit of his portrait).
  3. Generate the patches: B0-P (spectacles on the rock), E-P1 (Udoy's hair), E-P2 (Rakib's "bh-eye"); regenerate F with the letter Element.
  4. Recordings: Udoy's letter voice-over (Bangla, in the file), Mizan's stinger ("আম্মা…" / "Still sweet."), optional re-voice of Udoy's two Bangla lines and Rakib's "bhai".
- **Then the edit (Claude):** pull all clips, cut to the plan in the file (flash-forward poster still with fire overlay → A → B0 cross-cut … → F), score, mix, grade; deliver an MP4 and a DaVinci timeline (FCPXML) with stems and LUT.

## After Episode 1
Scene 5 "The Kid", Scene 6 "Rosa", Scene 7 "Dawn" prompts exist in `Ride Now/PRODUCTION.md` (written as 15-second clips for the older shoot). Episodes 2–9 need the Episode 1 treatment: final clips at up to 30 s, critics, storyboard, then shoot. The unlimited Seedance window ends Dec 27, so prioritise generating.

## Other projects
- Tin Goyenda (তিন গোয়েন্দা) motion comic with Bangla voices: made; storyboard prompts in `Projects/Tin Goyenda/STORYBOARD.md`. Kling motion prompts for six panels were given; not yet generated.
- The Firm 16:9 Soul Cinema look test: `Projects/The Firm/SOUL_CINEMA_16x9.md`.
- DaVinci: user has free Resolve. Claude delivers timelines (FCPXML), LUTs, Fusion templates and audio stems; cannot drive Resolve directly.

## Practical
- Higgsfield CLI is logged in; CLI generation always costs credits (the user's unlimited/free gens work only on the website). Ask before spending.
- Repo `fahimworksfm/higgsfield` is public; never commit voice recordings. Commits to main are made with a temporary index + commit-tree + push (see earlier sessions); give the user 3-step push commands.

## Parked decisions (21 Dec 2026)
- **Fahim's voice: settled 21 Dec 2026.** Fahim keeps his Higgsfield/Seedance voice in every episode; do not clone him. **Changed 24 Dec 2026:** the user approved a clone for one line of his in Episode 2 v14, "I left him alive". "Says who?" and "Ride!" stay Seedance: through the clone they lost their words or their shout.
- **Niloy** (clones Niloy EN `WPgudTbQHa0LYxsVvMyZ`, Niloy BN `hZP1qbxXZ5XN39Nr6lIW`): not in the cast yet. Discuss his role **when work starts on Episode 3**. Ignore until then.
- Clones now: Fahim, Udoy, Mizan, Sumit, Rakib (EN `bOGBUX3lkvpT4madHoNf`, BN `GhydCbWqpTH0VdcmfZ6k`). Apurbo has none. Rule: one clone per character for every language.

- **Voices, settled 22 Dec 2026:** only Udoy is re-voiced (voice changer, Udoy EN clone, from the Higgsfield take or his own recording). Fahim and Rakib keep their Seedance voices. No text-to-speech for Udoy's lines. Udoy's "আল্লাহরে" stays the cut's own audio (lip sync).

## ElevenLabs delivery settings (decided 23 Dec 2026)
- **Rakib:** his EN clone `bOGBUX3lkvpT4madHoNf`, on `eleven_v3` with **stability 0.5 ("Natural")**. Emotion goes in audio tags, e.g. `[cold, quiet, accusing]`. Fahim compared four settings (v3 Creative, v3 Natural, multilingual v2 at style 0.60 and at 0.85) and picked Natural.
- **Clones stay:** Fahim keeps the clones over designed voices. A designed "Rakib frontier" voice exists (`SxaGVhcEsF2ugBOS5zCn`) but isn't used.
- **A more expressive clone** needs a better recording: 2–3 minutes of expressive, in-character English from the actor. The MCP tools can't remix an existing clone.
