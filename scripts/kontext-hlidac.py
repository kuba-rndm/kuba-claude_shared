#!/usr/bin/env python3
"""UserPromptSubmit hook: when a session's context grows big, remind Claude to log and, later, to move on.

Context is the main token cost (every step re-reads the whole conversation, measured 2. 12. 2026).
From THRESHOLD tokens on, and again every STEP tokens more, the hook prints one instruction.
Below MOVE: keep the LOG current. From MOVE on (Kuba, 10. 12. 2026: a big session of about 500 to
800 thousand moves to a new one): finish a meaningful step or leave the work cleanly logged, then
continue in a fresh session with a handover brief. Reads the last main-chain usage from the transcript.
State: ~/ja/git/.claude/kontext-hlidac/<session>.json

Usage: kontext-hlidac.py --hook prompt   (JSON on stdin)
       kontext-hlidac.py <transcript.jsonl>   print current context size
"""
import json
import sys
from pathlib import Path

THRESHOLD = 350_000
MOVE = 500_000
STEP = 150_000
STATE = Path.home() / "ja" / "git" / ".claude" / "kontext-hlidac"


def context_size(path):
    size = 0
    try:
        with open(path, errors="ignore") as f:
            for line in f:
                if '"usage"' not in line:
                    continue
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("isSidechain"):
                    continue
                u = (e.get("message") or {}).get("usage")
                if u:
                    size = u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
    except OSError:
        return 0
    return size


def hook(data):
    tp = data.get("transcript_path")
    if not tp:
        return
    size = context_size(tp)
    if size < THRESHOLD:
        return
    sid = str(data.get("session_id") or "nosession")
    STATE.mkdir(parents=True, exist_ok=True)
    sf = STATE / f"{sid}.json"
    try:
        last = json.loads(sf.read_text()).get("warned_at", 0)
    except (OSError, ValueError):
        last = 0
    if last and size < last + STEP:
        return
    sf.write_text(json.dumps({"warned_at": size}))
    if size < MOVE:
        print(
            f"KONTEXT: tahle session má asi {size // 1000} tisíc tokenů kontextu. Odpověz na Kubovu zprávu normálně "
            "a mimochodem zapiš LOG.md projektu (Stav teď a záznam), ať se nic neztratí."
        )
    else:
        print(
            f"KONTEXT: tahle session má asi {size // 1000} tisíc tokenů, je velká. Dodělej smysluplný krok "
            "(nebo aspoň nech práci v čistém, zapsaném stavu), zapiš LOG.md a pokračuj v nové session s předávacím "
            "briefem: novou session založ a spusť sám (start_session nebo hand_off_to_session) a Kubovi to jen oznam; kopírovatelný prompt "
            "dostane jen hlavní session dne, kterou založit neumíš. Úkol nemusí doběhnout celý."
        )


def main():
    a = sys.argv[1:]
    if a[:2] == ["--hook", "prompt"]:
        try:
            data = json.load(sys.stdin)
        except ValueError:
            data = {}
        hook(data)
    elif len(a) == 1:
        print(context_size(a[0]))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
