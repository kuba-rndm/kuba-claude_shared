#!/usr/bin/env python3
"""Reader side of the shared system: first-run onboarding and update checks.

SessionStart hook (in .claude/settings.json):  python3 scripts/start-ctenare.py --hook
  - memory/ja.md still the template -> tells Claude to run ONBOARDING.md first
  - an update check is due (weekly or monthly, your choice) and the shared
    repo has new commits -> tells Claude to offer the update and show CHANGELOG.md

By hand:
  python3 scripts/start-ctenare.py stav               # rhythm, last check, what is new
  python3 scripts/start-ctenare.py nastav tydne       # tydne | mesicne | vypnout (default vypnout)
  python3 scripts/start-ctenare.py stahni             # pull the update (merge)

The original is exported every Friday; a weekly rhythm picks it up on Monday.
Updates come from the remote `upstream` if you added it (your own fork or copy),
otherwise from `origin` (a plain clone). Your own files are never overwritten
silently: on a conflict the merge is aborted and the files are listed.

Only exports are trusted: a new commit counts as an export when its subject is
"Export YYYY-MM-DD" and its author is the same as the last export you already
have (first-parent history: an export that overwrote foreign commits merges them away).
Anything else (someone with write access pushed by mistake) is flagged
and `stahni` refuses it unless you add `--i-cizi` after looking at it.
"""
import datetime as dt
import re
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / ".claude" / "aktualizace.json"
DAYS = {"tydne": 7, "mesicne": 30}
TEMPLATE_MARK = "Vyplň sám"


def git(*args, timeout=20):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def load():
    try:
        return json.loads(CFG.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"rytmus": "vypnout", "posledni_kontrola": None}  # off by default (Kuba, 9. 12. 2026: no pushing)


def save(c):
    CFG.parent.mkdir(exist_ok=True)
    CFG.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def remote():
    _, out, _ = git("remote")
    names = out.split()
    return "upstream" if "upstream" in names else ("origin" if "origin" in names else None)


EXPORT_RE = re.compile(r"^Export \d{4}-\d{2}-\d{2}$")


def export_author():
    """Author email of the newest export already in HEAD (trust on first use)."""
    _, out, _ = git("log", "--format=%ae%x09%s", "-200", "HEAD")
    for line in out.splitlines():
        email, _, subj = line.partition("\t")
        if EXPORT_RE.match(subj):
            return email
    return None


def foreign(rem, branch):
    """New commits on the remote that are not exports: list of 'hash author: subject'."""
    trusted = export_author()
    _, out, _ = git("log", "--first-parent", "--format=%h%x09%ae%x09%s", f"HEAD..{rem}/{branch}")
    bad = []
    for line in out.splitlines():
        h, email, subj = (line.split("\t") + ["", ""])[:3]
        if not (EXPORT_RE.match(subj) and (trusted is None or email == trusted)):
            bad.append(f"{h} {email}: {subj}")
    return bad


def new_commits():
    """Fetch quietly; return (remote, branch, list of new commit subjects) or None."""
    rem = remote()
    if not rem:
        return None
    code, _, _ = git("fetch", "-q", rem, timeout=15)
    if code:
        return None
    branch = "main"
    code, out, _ = git("log", "--first-parent", "--format=%s", f"HEAD..{rem}/{branch}")
    if code:
        return None
    return rem, branch, [l for l in out.splitlines() if l]


def whats_new_msg(old):
    """Instruction for Claude after an update: top 5 to 10 changes since commit `old`."""
    return ("CO JE NOVEHO: the shared system was updated (onboarding stays done, do not rerun it). "
            "Give the user a short log of the top 5 to 10 changes, most useful for their work first "
            "(memory/ja.md), one line each with what it gives them and the file; source: "
            f"`git diff {old} HEAD -- CHANGELOG.md` and `git diff --stat {old} HEAD`. Skip pure housekeeping. "
            "Ask nothing unless a change needs their decision.")


def onboarding_needed():
    ja = ROOT / "memory" / "ja.md"
    return ja.exists() and TEMPLATE_MARK in ja.read_text(encoding="utf-8")


def hook():
    msgs = []
    if onboarding_needed():
        msgs.append("ONBOARDING: this is the user's first session in this system (memory/ja.md is still "
                    "the template). Before anything else, greet them in one line and run ONBOARDING.md "
                    "with them (security and sharing, about 5 things it will be good for, then scope and preferences "
                    "together, and the roadmap document). Do not wait to be asked.")
    c = load()
    if not onboarding_needed():
        _, head, _ = git("rev-parse", "HEAD")
        seen = c.get("videno")
        if head and seen and seen != head and git("merge-base", "--is-ancestor", seen, head)[0] == 0:
            msgs.append(whats_new_msg(seen))
        if head and seen != head:
            c["videno"] = head
            save(c)
        today = dt.date.today()
        if not c.get("zacatek"):
            c["zacatek"] = today.isoformat()
            save(c)
        elif (not c.get("zpetna_vazba") and "Úroveň: pokročilý" not in (ROOT / "memory" / "ja.md").read_text(encoding="utf-8")
              and (today - dt.date.fromisoformat(c["zacatek"])).days >= 7):
            c["zpetna_vazba"] = "vyzva " + today.isoformat()
            save(c)
            msgs.append("ZPETNA VAZBA: the user started with this system a week ago. At a natural pause "
                        "(not mid-task) ask them for feedback as ZPETNA-VAZBA.md part A says. Once; "
                        "if they say later, ask again in a few days.")
    every = DAYS.get(c.get("rytmus"))
    last = c.get("posledni_kontrola")
    due = every and (not last or (dt.date.today() - dt.date.fromisoformat(last)).days >= every)
    if due:
        res = new_commits()
        c["posledni_kontrola"] = dt.date.today().isoformat()
        save(c)
        bad = foreign(res[0], res[1]) if res and res[2] else []
        if bad:
            msgs.append(f"POZOR, AKTUALIZACE: {len(bad)} new commit(s) on {res[0]} are not exports of the shared "
                        "system (someone with write access pushed them, maybe by mistake): " + "; ".join(bad[:5]) +
                        ". Tell the user in one line, show what changed (`git log -p HEAD.." + f"{res[0]}/{res[1]}`" +
                        "), and do not pull them; `stahni` refuses them unless the user explicitly wants them.")
        elif res and res[2]:
            msgs.append(f"AKTUALIZACE: the shared system has {len(res[2])} new export(s) on {res[0]}. "
                        "Tell the user in one line, show the newest section of CHANGELOG.md from "
                        f"`git show {res[0]}/{res[1]}:CHANGELOG.md`, and offer to run "
                        "`python3 scripts/start-ctenare.py stahni`. Do not pull without their yes.")
    if msgs:
        print("\n".join(msgs))


def stav():
    c = load()
    print(f"Rytmus: {c.get('rytmus')}, poslední kontrola: {c.get('posledni_kontrola') or 'nikdy'}")
    res = new_commits()
    if res is None:
        print("Vzdálené repo nedostupné (chybí origin/upstream nebo síť).")
    else:
        print(f"Nové exporty na {res[0]}: {len(res[2])}" + "".join(f"\n  - {s}" for s in res[2]))
        for b in foreign(res[0], res[1]):
            print(f"  POZOR, není export: {b}")


def nastav(v):
    if v not in ("tydne", "mesicne", "vypnout"):
        sys.exit("Použij: tydne | mesicne | vypnout")
    c = load()
    c["rytmus"] = v
    save(c)
    print(f"Rytmus aktualizací: {v}")


def stahni(allow_foreign=False):
    res = new_commits()
    if not res:
        sys.exit("Nelze zjistit nové verze (chybí origin/upstream nebo síť).")
    rem, branch, commits = res
    if not commits:
        print("Máš aktuální verzi.")
        return
    bad = foreign(rem, branch)
    if bad and not allow_foreign:
        sys.exit("Nestahuju: tyhle nové commity nejsou exporty sdíleného systému:\n  " + "\n  ".join(bad) +
                 f"\nPodívej se na ně (git log -p HEAD..{rem}/{branch}). Chceš je i tak: stahni --i-cizi.")
    _, before, _ = git("rev-parse", "HEAD")
    code, out, err = git("merge", "--no-edit", f"{rem}/{branch}", timeout=60)
    if code:
        _, conflicts, _ = git("diff", "--name-only", "--diff-filter=U")
        git("merge", "--abort")
        sys.exit("Aktualizace narazila na tvoje úpravy, nic se nezměnilo. Soubory v konfliktu:\n  "
                 + "\n  ".join(conflicts.splitlines() or [err]) +
                 "\nŘekni Claudovi: „slouč aktualizaci a zachovej moje úpravy“.")
    print(f"Staženo {len(commits)} exportů. Novinky: CHANGELOG.md")
    if not onboarding_needed():
        print(whats_new_msg(before))
        c = load()
        _, c["videno"], _ = git("rev-parse", "HEAD")
        save(c)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--hook"]:
        try:
            hook()
        except Exception:
            pass  # a hook must never block the session
    elif a[:1] == ["stav"]:
        stav()
    elif a[:1] == ["nastav"] and len(a) == 2:
        nastav(a[1])
    elif a[:1] == ["stahni"]:
        stahni("--i-cizi" in a)
    else:
        print(__doc__)
