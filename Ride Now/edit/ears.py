#!/usr/bin/env python3
"""A full listen to an episode: every line, blind, by several models; then the whole mix.

    python3 ears.py MIX.wav speech.json OUT.md [--picture-notes notes.txt]

speech.json: [start, end, ...] per line. The models are never told what the line should be. Read the table against the script.
"""
import argparse, json
from concurrent.futures import ThreadPoolExecutor
from listen import ask

LINE = ("A short piece of film sound with speech in English or Bangla (Bengali), perhaps with music and effects. Write exactly the words "
        "you hear, in the language's own script; spell any name or doubtful word by its sound in Latin letters too. Don't correct mistakes "
        "or guess from context. Then: CLEAR 0-100 (would a first-time viewer catch every word?), FEELING (two or three words), and FAULT "
        "(anything wrong with the voice or its sound: buried, clipped, cut off, pasted in, synthetic, wrong room, odd accent; or none). "
        "Reply in one line: words | clear | feeling | fault")
MIX = [
    ("Mixer", "This is the complete sound of one western episode set in 1899: dialogue, effects and music. Listen as a film re-recording mixer. "
     "List only real faults with exact times (m:ss): lines buried or hard to follow, volume jumps, clicks, music or background that starts or "
     "stops awkwardly, hum, noises that could not exist in 1899, a sound that audibly repeats like a loop, voices that sound pasted in or "
     "synthetic, silences that feel like mistakes. For each give severity 1-3 and the simplest fix. Say 'none' if a stretch is clean. At most 12."),
    ("Audience", "This is the complete sound of one western episode set in 1899, without its picture. Listen as someone who loves film music and "
     "good sound. With exact times (m:ss): where does the music help most; where is it missing, wrong, or badly joined; where is the sound tiring "
     "or empty; the best and the worst moment. Honest and specific, at most 180 words."),
]
LM = ["gemini-4-hydrogen", "gemini-4-neon", "gemini-3.6-flash"]
MM = ["gemini-4-hydrogen", "gemini-4-neon"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mix")
    ap.add_argument("speech")
    ap.add_argument("out")
    ap.add_argument("--mix-only", action="store_true")
    a = ap.parse_args()
    L = []
    for s, e, *r in json.load(open(a.speech)):
        name = r[-1] if r else ""
        if L and s - L[-1][1] < 1.6 and L[-1][2] == name and name:
            L[-1][1] = e
        else:
            L.append([s, e, name])

    if a.mix_only:
        L = []

    def safe(q, c, m):
        try:
            return ask(q, [c], m)
        except SystemExit as x:
            return str(x)[:120], 0, 0, 0
    with ThreadPoolExecutor(12) as ex:
        jl = {(i, m): ex.submit(safe, LINE, f"{a.mix}@{max(0, s - .45):.2f}-{e + .55:.2f}", m) for i, (s, e, _) in enumerate(L) for m in LM}
        jm = {(n, m): ex.submit(safe, q, a.mix, m) for n, q in MIX for m in MM}
        cost, out = 0, ["# Full listen", "", "## Lines"]
        for i, (s, e, n) in enumerate(L):
            out.append(f"\n**{int(s // 60)}:{s % 60:04.1f} {n}**")
            for m in LM:
                t, c, *_ = jl[i, m].result()
                cost += c or 0
                out.append(f"- {m[7:]}: " + " ".join(t.replace("**", "").split())[:260])
        for (n, m), f in jm.items():
            t, c, *_ = f.result()
            cost += c or 0
            out.append(f"\n## {n} · {m}\n{t}")
    out.append(f"\n[estimated cost ${cost:.2f}]")
    open(a.out, "w").write("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
