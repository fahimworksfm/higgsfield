# Ride Now: the sound and voice crew

Set by the creator, 23 Dec 2026, for every session. The agents live in `.claude/agents/`. Their measuring tool is `Ride Now/edit/audio_report.py`.

| Agent | Seat | Call them for |
|---|---|---|
| `voice-coach` | Voice coach | breath, pitch, pace, energy; picking takes; retake notes; clone recordings |
| `language-coach` | Language coach | Bangla and 1890s English: pronunciation, accent, words, subtitles, phonetic spellings in prompts |
| `speech-director` | Speech director | intention, emphasis, pauses, reactions, emotion across cuts; v3 tags and Seedance delivery notes |
| `sound-engineer` | Sound engineer | levels, noise, sync, crossfades, ducking, delivery loudness |
| `audiophile` | Audiophile | tone, space, dynamics, musicality; headphones, TV, car, phone |

**When**
- **Before a clip with speech is generated:** language coach, then speech director.
- **When recordings arrive:** voice coach picks takes; language coach checks the words.
- **When a mix is built:** sound engineer, then audiophile.

**None of them can hear.** They measure and read. Anything marked "needs an ear" goes to the creator with the exact time. If two disagree: the creator, then the session's director.

**In a session that doesn't list them yet:** start a new session on a branch with these files, or give a general agent the text of the file as its instructions.
