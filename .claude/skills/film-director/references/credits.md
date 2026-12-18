# Higgsfield trial rules and credit prices

Last checked 17 Dec 2026, from the user's Higgsfield free-trial page and `higgsfield generate cost`. Rules and prices change: re-check before quoting a budget.

## How the trial works
- **Free usage:** certain models generate without credits, within a usage limit that **refills every 5 hours**. When it runs out you can switch to the **daily session** (usage goes faster there), or wait.
- **50 credits** on top, for the credit-only models (Kling, MAGI, Wan and others).
- Some models need a paid Plus plan and are not available in the trial.

| Model | In the trial | Max quality |
|---|---|---|
| Seedance 2.5 Draft | Free usage | 480p |
| Happy Wan | Free usage | 720p |
| Seedream 5.5, Soul 2.0, Nano Banana 3 | Free usage | 2K |
| Nano Banana Pro | Credits | 2K |
| Kling 4.0, Kling 3.0, MAGI-2, Wan 3.0 | Credits | 720p |
| Higgsfield Genjutsu, Isekai | A few free generations, then credits | 720p |
| Seedance 2.5 (full), Nano Banana 2.1, Nano Banana 2 | Plus plan only | — |

`higgsfield generate cost` shows list prices and does not reflect free usage. It's not confirmed whether free usage applies to CLI jobs or only to the web app, so check the balance before and after the first CLI job.

## Credit prices (list, per clip)

| Model (job type) | Clip | Credits | Use |
|---|---|---|---|
| Kling 3.0 Omni (`kling_o3_image_reference`) | 5 s | 6.25 | Character references in the video model |
| Kling 4.0 Flash (`kling_4_0_flash`) | 5 s | 7.5 | Cheap credit option |
| Wan 3.0 (`wan3_0`) | 5 s | 7.5 | Credit option |
| Kling 3.0 (`kling3_0`) | 5 s | 8.75 | Start/end frame animation |
| Happy Wan (`happy_wan`), 720p | 5 s | 10 list, **free usage in trial** | Drafts and most shots |
| MiniMax H3 (`minimax_h3`) | 6 s | 12 | Alternative |
| MAGI-2 (`magi_2`) | 5 s | 12.5 | Hero option |
| Seedance 2.5 (`seedance_2_5`), 480p draft | 5 s | 15 list, **free usage in trial** | Drafts |
| Kling 4.0 (`kling4_0`) | 5 s | 18.75 | Silent hero shots |
| Seedance 2.5 (`seedance_2_5`), 720p / 1080p | 5 s | 35 / 80 | Plus plan only |
| Nano Banana 3 (`nano_banana_3`) | image | 0.5 list, **free usage in trial** | Stills |
| Seedream 5.5 (`seedream_5_5`) | image | 1.5 list, **free usage in trial** | Stills |
| Soul 2.0 (`text2image_soul_v2`) | image | 0.12 list, **free usage in trial** | Stills |
| Nano Banana Pro (`nano_banana_pro`) | image | 2 | Stills |

Veo is excluded: the user dislikes its output and it blocks crime themes.

## Trial plan for a 12-shot film
- Storyboard and all stills: Nano Banana 3 in Gemini or on Higgsfield (free).
- 9 shots: Happy Wan 720p (free), drafted first on Seedance 2.5 Draft 480p (free).
- 3 silent hero shots within the 50 credits: for example 2 × Kling 4.0 (37.5) + 1 × Kling 4.0 Flash (7.5) = 45 credits, leaving 5 for a retake. Three Kling 4.0 shots (56) would exceed it.
- Failed generations still cost credits; test one shot before batching.


## Update, 18 Dec 2026: paid plan
The user upgraded (the CLI reports 714 credits). This unlocks **Cinema Studio** (`cinematic_studio_video_4_0` and earlier versions): camera body, lens and aperture choices, era, genre, colour palette, light presets and pacing; reference mode with up to 30 images; start and end frames; and **video extension** (continue an existing clip forward or backward), which is the best tool for keeping a scene continuous across short clips. Full Seedance 2.5 at 720p/1080p is also unlocked. Re-check prices in the app before quoting them.

## Lessons from the CLI (18 Dec 2026)
- **Free allowances apply in the web app only.** Jobs run from the CLI are charged credits even for models with free usage (a Soul 2.0 test cost 0.12 credits). When the user wants to use only free allowances, write the prompts and let the user run them in the web app. Never generate from the CLI unless the user accepts the credit cost.
- **Soul 2.0 with one image reference (CLI)**: its prompt enhancer rewrote the prompt from the reference photo (a studio portrait) and the face didn't match. Nano Banana 3 with the same reference and prompt followed the prompt and kept the face. In the web app, turn prompt enhancement off when using a reference. Use Soul for faceless images; use Nano Banana for people.
- Project uploads are free: upload with `higgsfield upload create`, then attach with `higgsfield project assets add <project> --type media_input --source <id>`. Removing needs `--confirm <placement-id>`.
- Ride Now project ID: `348ddb46-f753-45b1-a933-fdd45982e110`; folders: "Reference kit", "Character Refer…" (the user's own character references), "Voices".
