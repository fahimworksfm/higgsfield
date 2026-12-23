#!/usr/bin/env python3
"""Ears for the crew: send a clip to Gemini with a question, get what it hears.

    python3 listen.py "question" FILE[@start-end] [FILE[@start-end] ...] [--model gemini-3.6-flash] [--json]

Times are seconds in the file; video works too (only its sound is sent). Several clips are sent as A, B, C...
The key is added by the network proxy: nothing to set. Every call's cost is logged in $LISTEN_LOG (default ~/.listen_log.tsv).
Rules: ask open questions ("write exactly what you hear"), never hint at the answer; ask twice before acting on a surprise;
it hears a mono, reduced copy, so trust it on words, emotion and obvious faults, not on fine tone or lip sync.
"""
import argparse, base64, json, os, re, subprocess, sys, time, urllib.error, urllib.request

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
# $ per million tokens in / out until 31 Dec 2026 (3.6 Flash doubles on 1 Jan 2027). The others are cautious guesses: no price page found.
PRICE = {"gemini-3.6-flash": (0.75, 3.75), "gemini-4-hydrogen": (1.5, 7.5), "gemini-4-neon": (2.5, 12.0), "gemini-pro-latest": (2.5, 15.0)}
# Blind test, 23 Dec 2026, on four known words (amar / Ammar, Run / Ride): hydrogen and neon 4 of 4 by sound, pro 3 of 4
# and best on Bangla, 3.6 Flash 2 of 4 (fine for faults and choosing between takes).


def clip(spec):
    m = re.match(r"(.+)@([\d.]+)-([\d.]+)$", spec)
    path, cut = (m[1], ["-ss", m[2], "-t", str(float(m[3]) - float(m[2]))]) if m else (spec, [])
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *cut, "-i", path, "-vn", "-ac", "1", "-ar", "24000", "-b:a", "96k",
                        "-f", "mp3", "-"], capture_output=True)
    if r.returncode or not r.stdout:
        sys.exit(f"can't read {spec}: {r.stderr.decode()[-300:]}")
    return base64.b64encode(r.stdout).decode()


def ask(question, clips, model="gemini-3.6-flash", as_json=False, temperature=0.2):
    content = [{"type": "text", "text": question}]
    for i, c in enumerate(clips):
        if len(clips) > 1:
            content.append({"type": "text", "text": f"Clip {chr(65 + i)}:"})
        content.append({"type": "input_audio", "input_audio": {"data": clip(c), "format": "mp3"}})
    body = {"model": model, "messages": [{"role": "user", "content": content}], "temperature": temperature}
    if as_json:
        body["response_format"] = {"type": "json_object"}
    for n in range(4):
        try:
            req = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(req, timeout=75))
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:500]
            if e.code not in (402, 429, 500, 503) or n == 3:  # 402 can be brief just after a top-up
                sys.exit(f"HTTP {e.code}: {msg}")
            time.sleep(6 * (n + 1))
        except (TimeoutError, urllib.error.URLError) as e:
            if n >= 1:
                sys.exit(f"no answer from {model}: {e}")
    u = d["usage"]
    tin, tout = u["prompt_tokens"], u["total_tokens"] - u["prompt_tokens"]  # out includes its thinking
    x = PRICE.get(model)
    cost = (tin * x[0] + tout * x[1]) / 1e6 if x else None
    with open(os.path.expanduser(os.environ.get("LISTEN_LOG", "~/.listen_log.tsv")), "a") as f:
        f.write(f"{time.strftime('%F %T')}\t{model}\t{tin}\t{tout}\t{cost if cost is not None else '?'}\t{question[:60]!r}\n")
    return d["choices"][0]["message"]["content"], cost, tin, tout


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("question")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--model", default="gemini-3.6-flash")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text, cost, tin, tout = ask(a.question, a.files, a.model, a.json)
    print(text)
    print(f"\n[{a.model}: {tin} in, {tout} out" + (f", ${cost:.4f}]" if cost is not None else ", price unknown]"), file=sys.stderr)
