# Which Higgsfield model for what

Checked December 22, 2026: this repo's Higgsfield model catalog, `credits.md`, and web sources below. **Sources disagree**, and several are Higgsfield's own or affiliate pages, so step one is a test, not a purchase.

## The answer
| Job | Use | Why |
|---|---|---|
| **Swinging, web spraying, snowman, the catch** (tier S) | **Seedance 2.5**, 720p | Higgsfield's catalog names it the default for serious motion. Takes many references, keeps identity, 4–30 s clips |
| **Faces, hugs, held emotion** (tier A) | **Kling 4.0**, 720p | Strong human movement, about half Seedance's price |
| **B-roll, inserts, simple dialogue** (tier B) | **Happy Wan**, 720p | Cheapest listed here; may be free usage |
| **Drafts** | **Seedance 2.5 Draft**, 480p | Shows if the motion works |
| **Character sheets, start frames** | **Nano Banana 3** (free in Gemini) or **Nano Banana 2** (`nano_banana_flash`) | The catalog's pick for cartoon characters |
| **Fixing a start frame** | Nano Banana 3 | Edit one thing, don't re-roll |
| **Long floating shots** (06A-08, 23A-07) | **Cinema Studio 4.0** | Camera and lens controls. Reported at about the same price as Seedance 2.5 |
| **Extending a clip** | Seedance 2.5, video extension | Keeps one swing continuous |

**Not for this film:** Soul 2.0 / Soul Cinema (built for a photographic look, and would fight the painted style), Higgsfield audio (costs credits; you have ElevenLabs and Suno).

## Anime Studio, Isekai and Genjutsu
Added December 22, 2026. Anime Studio is days old, so treat its details as provisional.

| Tool | Verdict | Why |
|---|---|---|
| **Anime Studio** | **Test it. It could make most of the film** | 1 credit/s at 480p, 2.5 at 1080p. 3–45 s scenes, start and end frames, script upload, characters and places kept in one project, 31 styles |
| **Genjutsu** | **Useful for scene 16** | Video to video: act the confession on a phone and it becomes animation. Price not checked |
| **Isekai** | **Skip** | Puts photos of real people into cartoon scenes, for personal gifts. 27.5 credits for 10 s, slightly dearer than Anime Studio at 1080p, and it would need Ozil's real photo for every clip |

**Whole film (1678 s) in Anime Studio:** 1,678 credits at 480p; 4,195 at 1080p, about 5,900 with 40% retakes. The mixed plan is about 8,900, at 720p.

**Decision: the film is hand-painted 3D.** Anime Studio is now the front-runner, because it accepts a custom style. It wins if that style holds in the two test shots.

**Not confirmed in Higgsfield's guides:**
- **Answered:** you can build a custom style from up to 10 images (seen in the app). See `13_STYLE_PACK.md`. How faithfully it holds in **motion** is still untested.
- Which video model runs underneath, and how well it handles fast swinging.
- Lip-sync quality. Audio can't be turned off (mute it in the edit). Languages listed: Auto, English, Japanese. Bangla isn't named, so keep recording voices in ElevenLabs.

**Don't mix looks.** If Anime Studio wins, use it for every shot, and change the style line in `build/bible.py` so all the start frames match.

## Test before you spend
Make the start frame for **06A-07** (he flies at camera, fear into joy). Run the same frame and prompt on **Seedance 2.5, Kling 4.0 and MAGI-2**, 5 seconds each: about 66 credits at the recorded prices.

Score each out of 5: does he have **weight**, does the **mask** stay the same, does the **web** stay one clean thread, are there **five fingers**. The winner takes tier S. On one blind-vote leaderboard the three are close: MAGI-2 1163, Seedance 2.5 1158, Kling 4.0 1139.

**Then run Anime Studio** on the same frame, plus **16-10** (Fahim: "That's my half"): 16 seconds at 1080p, 40 credits. Flying and a quiet face are the two things this film can't fake. Check that it keeps **our** designs instead of redrawing them.

## Settings
- Reference mode, start frame = approved still. Add the character sheet, the location and `P05_web`.
- 16:9, 24 fps, 720p. Finish at 1080p only for shots that make the final cut: a 5 s Seedance clip is 35 credits at 720p and 80 at 1080p.
- Audio **off**, prompt enhancement **off**.

## Getting good swings
1. **Put the web in the start frame.** Don't ask the model to invent it.
2. For a full arc, give a **start and an end frame**: he's high left, then high right. Seedance 2.5 accepts both.
3. One verb per clip. "He swings left to right." Not "swings, flips and lands."
4. Say the **weight**: "slow at the top, fast at the bottom, cloth pulled back by the wind."
5. For web spray, shoot **toward the camera** in 5 seconds, then cut to it stuck. The join hides everything.
6. Bad take? Change the **start frame** first, the model second, the prompt last.

## Sources
- [Higgsfield: 7 most realistic AI video generators](https://higgsfield.ai/blog/most-realistic-ai-video-generators)
- [Higgsfield: best AI video models 2026](https://higgsfield.ai/blog/5-Best-AI-Video-Models-2026-Tested-Compared)
- [AI Stack: Higgsfield video models, Dec 2026](https://ai-stack.org/guides/higgsfield-ai-video-models/)
- [Aliteq: Cinema Studio 4.0 cost](https://aliteq.com/higgsfield-cinema-studio)
- [Higgsfield: how to make anime videos (Anime Studio)](https://higgsfield.ai/blog/how-to-make-anime-videos)
- [Higgsfield: Isekai](https://higgsfield.ai/blog/meet-higgsfield-isekai)
- [Higgsfield: anime series guide (Genjutsu)](https://higgsfield.ai/blog/how-to-make-anime-series-with-ai)
- This repo: `.agents/skills/higgsfield-generate/references/model-catalog.md`, `.claude/skills/film-director/references/credits.md`
