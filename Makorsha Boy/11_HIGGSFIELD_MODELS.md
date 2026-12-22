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

## Test before you spend
Make the start frame for **06A-07** (he flies at camera, fear into joy). Run the same frame and prompt on **Seedance 2.5, Kling 4.0 and MAGI-2**, 5 seconds each: about 66 credits at the recorded prices.

Score each out of 5: does he have **weight**, does the **mask** stay the same, does the **web** stay one clean thread, are there **five fingers**. The winner takes tier S. On one blind-vote leaderboard the three are close: MAGI-2 1163, Seedance 2.5 1158, Kling 4.0 1139.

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
- This repo: `.agents/skills/higgsfield-generate/references/model-catalog.md`, `.claude/skills/film-director/references/credits.md`
