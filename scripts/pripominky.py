#!/usr/bin/env python3
"""Timed reminders that any Claude Code session asks about before answering.

A reminder becomes due at a time (e.g. 9:10). From then on, the UserPromptSubmit
hook tells the session: before answering Kuba's message, first ask him whether the
thing is done, then answer his message. Once he confirms, the session runs `hotovo`.

Data: ~/ja/git/osobni/02 Úkoly/pripominky.json (private repo, synced by autosync).

Usage:
  pripominky.py pridej "2026-12-01 09:10" "Poslal jsi klient A kolega klienta?" [--ukol <task id>]
  pripominky.py hotovo <id>           confirmed by Kuba, stop asking
  pripominky.py odloz <id> "<when>"   move it later
  pripominky.py seznam                open reminders
  pripominky.py --hook prompt         UserPromptSubmit hook (JSON on stdin)
  pripominky.py den-start [--vikend]  mark today's (or Saturday and Sunday's) main session as started

Nagging limit: each session asks about a reminder once; across sessions at most
once per 30 minutes per reminder.

The hook only fires when Kuba writes to a session. The calendar takes meetings, hard
deadlines and important reminders, one event per thing, never a repeating series; the
sessions do the nagging (rule: kuba-claude/obory/ukoly-kalendar-pripominky.md, Calendar).
"""
import json
import os
import sys
import time
import uuid
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path.home() / "ja" / "git"
DATA = ROOT / "osobni" / "02 Úkoly" / "pripominky.json"
STATE = ROOT / ".claude" / "pripominky-stav"
SCRIPT = Path(__file__).resolve()
GAP = 30 * 60


def load():
    try:
        return json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []


def save(items):
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(items, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def parse_when(s):
    s = s.strip()
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M", "%H:%M"):
        try:
            d = datetime.strptime(s, fmt)
            if fmt == "%H:%M":
                d = datetime.now().replace(hour=d.hour, minute=d.minute, second=0, microsecond=0)
            return d.strftime("%Y-%m-%d %H:%M")
        except ValueError:
            pass
    sys.exit(f"Neznám čas „{s}“: použij RRRR-MM-DD HH:MM nebo HH:MM (dnes).")


DAILY = ROOT / ".claude" / "denni-session"


def daily_check(data):
    """First session of the day: offer the daily steering session (templates/denni-session.md)."""
    today = datetime.now()
    if today.hour < 5:
        return
    d = today.strftime("%Y-%m-%d")
    DAILY.mkdir(parents=True, exist_ok=True)
    if (DAILY / f"{d}.started").exists() or (DAILY / f"{d}.offered").exists():
        weekend_nudge(today)
        return
    (DAILY / f"{d}.offered").write_text(str(data.get("session_id") or ""))
    days = ["Pondělí", "Úterý", "Středa", "Čtvrtek", "Pátek", "Sobota", "Neděle"]
    title = f"{days[today.weekday()]} {today.strftime('%d/%m/%y')}"
    if today.weekday() >= 5:
        title = weekend_title(today)
    print(
        f"DENNÍ SESSION: dnes ({d}) ještě neběží. V odpovědi nabídni Kubovi kartu „{title}“: "
        "start_session own_initiative, context fresh, use_worktree false, brief = postupuj podle "
        "`kuba-claude/templates/denni-session.md` pro dnešní datum (vypiš v briefu dnešní úkoly z Úkoly.md). "
        "Když už karta na dnešek existuje, neduplikuj ji, jen ji připomeň jednou větou. Pak normálně odpověz."
    )


def weekend_title(day):
    """Weekend main session name, e.g. 'Víkend 05 až 06/12/26' (Kuba, 5. 12. 2026)."""
    sat = day + timedelta(days=(5 - day.weekday()) % 7) if day.weekday() < 5 else day - timedelta(days=day.weekday() - 5)
    sun = sat + timedelta(days=1)
    return f"Víkend {sat:%d} až {sun:%d/%m/%y}"


def weekend_nudge(today):
    """Friday after 17:00: once, ask the main session to hand Kuba a copyable prompt for the weekend session."""
    if today.weekday() != 4 or today.hour < 17:
        return
    sat = today + timedelta(days=1)
    if (DAILY / f"{sat:%Y-%m-%d}.started").exists() or (DAILY / f"{sat:%Y-%m-%d}.offered").exists():
        return
    (DAILY / f"{sat:%Y-%m-%d}.offered").write_text("")
    print(
        f"VÍKENDOVÁ SESSION: je pátek po 17:00. Jsi-li dnešní hlavní session nebo session pod ní, dej Kubovi jeden "
        f"kopírovatelný prompt pro „{weekend_title(today)}“ (code blok: název, fresh, Opus, auto, cwd ~/ja/git, předávka "
        "otevřených úkolů, běžících sessions a připomínek, podle `kuba-claude/templates/denni-session.md`, odstavec Weekend) "
        "a spusť `pripominky.py den-start --vikend`. Nikdy start_session ani kartu: nová session by se vnořila pod dnešek. "
        "Jinak to jen jednou větou připomeň. Pak normálně odpověz."
    )


def hook_prompt(data):
    daily_check(data)
    items = load()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    due = [r for r in items if not r.get("hotovo") and r.get("od", "9999") <= now]
    if not due:
        return
    sid = str(data.get("session_id") or "nosession")
    STATE.mkdir(parents=True, exist_ok=True)
    sf = STATE / f"{sid}.json"
    try:
        asked = json.loads(sf.read_text())
    except (OSError, ValueError):
        asked = []
    t = time.time()
    ask = [r for r in due if r["id"] not in asked and t - r.get("naposled", 0) >= GAP]
    if not ask:
        return
    for r in ask:
        r["naposled"] = t
        asked.append(r["id"])
    save(items)
    sf.write_text(json.dumps(asked))
    lines = [f"- {r['text']} (od {r['od'][11:]}, id {r['id']})" for r in ask]
    print(
        "PŘIPOMÍNKA PRO KUBU (časovaná, Kuba si ji objednal):\n" + "\n".join(lines) + "\n"
        "Nejdřív si sám ověř, co ověřit jde (tabulka odpovědí dotazníku, Gmail, kalendář, git, artefakt), "
        "a na začátku odpovědi rovnou hlas stav a co dál (např. „kolega klienta dotazník nevyplnil, urguj ho“, "
        "nebo „vyplnil, podle odpovědí uděláme X“). Ptej se jen na to, co ověřit nejde, krátce, všechno v jednom bloku "
        "(Kuba, 8. 12. 2026: „neptej se mě na ty dotazníky, když víš sám jestli jsou vyplněný“). "
        "Pak normálně odpověz na jeho zprávu. Když je hotovo (ověřené nebo potvrzené), spusť "
        f"`python3 \"{SCRIPT}\" hotovo <id>` a odškrtni navázaný úkol (pravidlo Tasks v kuba-claude/CLAUDE.md). "
        f"Když chce odložit: `python3 \"{SCRIPT}\" odloz <id> \"HH:MM\"`."
    )


def calendar_note(r, moved=False):
    print(
        "KALENDÁŘ: schůzka, tvrdý termín nebo důležitá připomínka (peníze, právo, klient, práce s pevným datem) "
        "dostane jednu událost, nikdy sérii. Jinak nic: připomínání obstarají session "
        "(obory/ukoly-kalendar-pripominky.md, Calendar)."
        + (" Pokud k ní už událost existuje, posuň ji." if moved else "")
    )


def main():
    a = sys.argv[1:]
    if a[:2] == ["--hook", "prompt"]:
        try:
            data = json.load(sys.stdin)
        except ValueError:
            data = {}
        hook_prompt(data)
        return
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return
    if a[0] == "den-start":
        DAILY.mkdir(parents=True, exist_ok=True)
        days = [datetime.now()]
        if "--vikend" in a:  # Friday evening or weekend: mark Saturday and Sunday as covered
            t = datetime.now()
            sat = t + timedelta(days=(5 - t.weekday()) % 7) if t.weekday() < 5 else t - timedelta(days=t.weekday() - 5)
            days = [sat, sat + timedelta(days=1)]
        for day in days:
            (DAILY / f"{day:%Y-%m-%d}.started").write_text("")
        print("denní session zapsaná jako spuštěná")
        return
    items = load()
    cmd = a[0]
    if cmd == "pridej" and len(a) >= 3:
        r = {"id": uuid.uuid4().hex[:6], "od": parse_when(a[1]), "text": a[2], "hotovo": False}
        if "--ukol" in a:
            r["ukol"] = a[a.index("--ukol") + 1]
        items.append(r)
        save(items)
        print(f"přidáno {r['id']}: od {r['od']}: {r['text']}")
        calendar_note(r)
    elif cmd == "hotovo" and len(a) == 2:
        for r in items:
            if r["id"] == a[1]:
                r["hotovo"] = True
                r["hotovo_kdy"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                save(items)
                print(f"hotovo: {r['text']}" + (f" (úkol {r['ukol']})" if r.get("ukol") else ""))
                return
        sys.exit(f"Připomínku {a[1]} nenajdu.")
    elif cmd == "odloz" and len(a) == 3:
        for r in items:
            if r["id"] == a[1]:
                r["od"] = parse_when(a[2])
                r.pop("naposled", None)
                save(items)
                print(f"odloženo na {r['od']}: {r['text']}")
                calendar_note(r, moved=True)
                return
        sys.exit(f"Připomínku {a[1]} nenajdu.")
    elif cmd == "seznam":
        for r in items:
            if not r.get("hotovo"):
                print(f"{r['id']} | od {r['od']} | {r['text']}")
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
