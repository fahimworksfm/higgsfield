# Plan and budget

## Length: just under 18 minutes
16:46 of picture, plus title, five chapter cards and credits.

| Option | Verdict |
|---|---|
| 1–3 min | A clip. No room for the mistake to hurt |
| 6–8 min | Classic studio-short length. Fits one idea; this story has five |
| **15–18 min** | **This film.** Three real acts, one set piece, 90 seconds of quiet for the confession |
| 25–40 min | Needs subplots. The Academy's short-film limit is 40 minutes |
| 80+ min | About five times the work and cost |

The craft panel would prefer 14–15 minutes. I kept the longer version because the extra time is in the silences, and a voiced animatic is the honest way to decide. **If it drags, cut these 17 shots first (saves 1:19, giving about 16½ minutes with titles):** 06-06, 07-03, 09-07, 10-02, 11-03, 12-01, 13-02, 14-01, 14-06, 16-02, 16-14, 18-05, 19-07, 21-01, 21-02, 21-08, 22-02.

## The production line
Each gate must pass before the next stage starts.

| # | Stage | Make | Gate |
|---|---|---|---|
| 1 | **Sketches** | 31 storyboard pages (`07_STORYBOARDS.md`) | Story reads with no words |
| 2 | **Voices** | 66 lines (`08_SOUND.md`) | Scene 16 works with eyes closed |
| 3 | **Animatic** | Sketches + voices + rough music in DaVinci Resolve | Watch with a child. Lock the length |
| 4 | **Kit** | 19 character, 23 location, 9 prop images (`05_REFERENCE_KIT.md`) | Ozil looks like Ozil in every one |
| 5 | **Pilot** | All of scene 16 + 19-04, 19-08, 19-10, 19-13, 19-14 (19 shots) | It moves you, and the web holds. **If not, change the method, not the story** |
| 6 | **Stills** | 182 start frames, chapter by chapter | The five rhyme pairs match |
| 7 | **Draft video** | Everything on the cheapest model | Cut it in. Only shots that survive get finals |
| 8 | **Final video** | 46 hero shots on the best model, 136 on the standard one | Hands, eyes, cast on the left arm |
| 9 | **Lip-sync** | 56 shots | |
| 10 | **Finish** | Edit, titles, signs, grade, mix, subtitles in English and Bangla | Watch once muted, once blind |

Stages 1–3 cost little or nothing and settle most of the risk.

## Credits
From `credits.md` in the film-director skill (Dec 17–18, 2026). **Re-check every price before spending.** Units are 5-second blocks: 77 for hero shots, 178 for the rest.

| Plan | One pass | With 40% retakes |
|---|---|---|
| All Happy Wan 720p (10 per 5 s) | 2,550 | 3,570 |
| **Recommended: heroes on Kling 4.0 (18.75), rest on Happy Wan** | **3,224** | **about 4,500** |
| All Kling 4.0 | 4,781 | 6,690 |
| Pilot only (19 shots) | 413 | 580 |

- The last recorded balance was **714 credits** (Dec 18). That covers the pilot, not the film.
- `credits.md` lists Happy Wan and Seedance Draft as free usage in the **web app** during the trial. Whether that survives on the paid plan is not recorded. **If it does, 136 of the 182 shots could cost nothing.** Check this first.
- Stills: free in Gemini, or about 275 credits on Higgsfield at three tries each.
- Clips come in 5 or 10 second blocks, so 6-second shots are paid as 10. When editing the animatic, trimming 6s to 5s is the easiest saving.

## Track it
`build/edit_list.csv` has every shot with its start time, model tier and tick-boxes for still, video and approval. Open it in any spreadsheet. To change a shot, edit `build/shots.py` and run `python3 build/generate.py`: all prompts update and the checks re-run. (It rewrites the CSV, so keep your ticked copy elsewhere.)

## Risks
| Risk | Plan |
|---|---|
| Ozil's face drifts | Model sheet on every shot; the mask hides him in the hardest ones |
| The catch looks fake | 23 short shots, one action each; cab and full web never move together |
| A tool refuses a shot | Neutral wording is already in the prompts; danger lives in the sound |
| Marvel's rights | Own name, own suit, own story. Still a clear homage: get advice before selling it |
| Bangla sounds wrong | Native speaker records and checks |
