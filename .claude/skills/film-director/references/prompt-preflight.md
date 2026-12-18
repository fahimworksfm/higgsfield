# Prompt pre-flight: think like the model before sending

Image and video models fill every gap with their own guess. Anything not specified is invented, often wrong. Before delivering any still or motion prompt, read it **as the model would**, literally, and close every gap below. Added after a real fix: a wanted poster in a Seedance shot came out with a random stranger's face; the user had to regenerate it with @Udoy's face and edit it in.

## 1. Images inside the image (posters, photos, screens, paintings, IDs, newspapers)
- The model **always** puts a face on a portrait-style object unless told otherwise, and it will be a random person.
- Decide every time, and write it:
  - **Whose face** it shows: "a wanted poster with a hand-drawn ink sketch of @Udoy's face" (and include @Udoy's reference), or
  - **No face**: "a text-only wanted poster, no portrait, no drawing".
- Spell out the text exactly, in quotes, and keep it short (2–4 words). Long text comes out garbled. Example: `large bold letters "WANTED" and "$5,000 REWARD"`.
- Best practice for hero props with a face: generate the prop as its own still first (Nano Banana, with the character reference), then pass it to the video model as a reference image or start frame.

## 2. People count
- Say exactly how many people are in the shot and who they are: "only @Fahim and @Udoy, no other people". Otherwise models add extras, riders, figures in the background.
- Distant figures: say who they are ("a single rider, @Fahim") or the model may invent a stranger.

## 3. Identity across shots
- Repeat the `@Name` tag in **every shot** the person appears in, even small or distant shots.
- Repeat the full wardrobe line the first time in each shot; models forget between shots in multi-shot prompts.
- Signature features that models drop: Udoy's glasses, Mizan's long beard. Name them in every shot.
- Silhouettes and backs: say who it is ("@Fahim seen from behind").

## 4. Props and continuity
- Every prop gets the same exact description every time (colour, material, size).
- Say where props are and who holds them; models move objects between hands and shots.
- Animals: say how many and what colour ("two horses: a dark brown horse for @Fahim, a grey horse for @Udoy"), or the count and colours change.
- If something must disappear or change (paper burns, cup empties), say the start and end state.

## 5. Text, signs, logos
- Only include text that is needed; every word is a chance for gibberish.
- No real brands or logos. Say "unbranded" for cars, bottles, cans, phones.

## 6. Dialogue
- Say who speaks, in what order, and that the other person stays silent: `@Udoy says quietly: "…" Then @Fahim answers: "…"`.
- Keep lines short; one line per speaker per shot.
- If voices come from ElevenLabs, ask for "mouth moving naturally" with audio off.

## 6b. Names and unusual words in spoken lines
- Video models' voices guess pronunciation. In dialogue the model will speak, **spell names the way they sound**: "Meezaan" for Mizan, "Oo-doy" for Udoy if needed. (Lesson: "Mizan" came out as "Mizar".)
- Keep the correct spelling for subtitles and title cards; only the spoken text changes.
- For a fix without regenerating a whole clip: regenerate only that shot, and pass the character's voice from the earlier clip as an audio reference.

## 6c. Geography and eyelines
- Say **where the path leads** for any movement: "the trail runs straight ahead for a long way and opens into a valley". (Lesson: "narrow canyon" with no direction ended in a cliff face.)
- Write a **geography line** for every scene: who is where, who is higher, and that it stays that way in every shot.
- For every speaking close-up, say the **camera angle and eyeline**: "low-angle close-up, he looks down at the riders below". (Lesson: Rakib was meant to be above them but looked up while talking.)
- Avoid big vertical moves (a horse riding down a steep slope) when a static position tells the story just as well.

## 7. Time, light and weather
- State it once in the header and again where it might drift ("still bright daylight").
- Avoid words the model reads as a light change (fire glow, stars, sunset) unless intended.

## 8. Camera and framing
- One camera instruction per shot. Say the shot size and angle.
- For multi-shot prompts, give timecodes and keep each shot to one action.

## 8b. Clip length and reference load (quality control)
- **One generation = 1–3 shots, 5–10 seconds,** never long multi-shot scenes. Long prompts drop characters and drift. (Lesson: a 30 s, 8-shot, 5-character scene never showed Sumit; the model invented another man.)
- **Attach only the references of people clearly seen in that clip.** A character introduced for the first time gets a clip of their own.
- **Show a new character's face early and clearly.** Feet-first or back-first entrances let the model swap the person.
- Build the location in the first clip, then pass a clean frame of it to later clips as the location reference.
- Always crop app interface (play buttons, progress bars) out of frames before using them as references.

## 8c. Reference kit per film (what to make before shooting)
Build these once per film, then attach only what each clip shows:
1. **Character-in-costume Elements** (most important): each character in the film's costume, as front, side and back stills plus a face close-up, one face per image. Make them as stills first (Nano Banana or Higgsfield image), or from the best generated frames, and save them as a separate Element, for example "Fahim (Ride Now)". This stops costume drift.
2. **Location plates** for any location used in more than one clip: 2–4 empty angles (location-kit.md), or a Location Element for places the story returns to.
3. **Hero props** that recur or matter to the plot (the journal, the poster): one clean still each, attached only in clips where the prop is seen.
4. **Animals and vehicles** that recur (the horses): one clear side-view still each, from the best frame, so colours and markings stop changing.
Per clip, attach at most about 6 references, in this priority: characters seen, location, prop seen, animal seen.

## 9. Policy words (playbook §6)
- Scan for anything a model may refuse and swap it before sending.

## Final check (do this every time)
Read the prompt once more and ask: **"What will the model have to guess here?"** For each answer, either specify it or remove the element. Tell the user any remaining risk in one line ("the poster text may come out misspelled; fix in edit").
