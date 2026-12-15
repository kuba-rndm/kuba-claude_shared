#!/usr/bin/env python3
"""Reader side of the shared system: first-run onboarding and safe updates.

SessionStart hook (in .claude/settings.json):  python3 scripts/start-ctenare.py --hook
  - memory/ja.md still the template -> tells Claude to run ONBOARDING.md first
  - an update check is due (weekly or monthly, your choice) and the shared
    repo has new exports -> tells Claude to offer the update

By hand:
  python3 scripts/start-ctenare.py stav                       # rhythm, last check, what is new
  python3 scripts/start-ctenare.py nastav tydne               # tydne | mesicne | vypnout (default vypnout)
  python3 scripts/start-ctenare.py stahni                     # check, show what changes in .claude/ and scripts/
  python3 scripts/start-ctenare.py stahni --potvrzeno <hash>  # pull exactly that export after the user's yes

Updates come from the remote `upstream` if you added it, otherwise from `origin`.

Your files: CLAUDE.md, memory/ and obory/ are yours. Updates never change them: they are
saved before the merge (copy in .git/zaloha-aktualizace/), kept on any conflict and
written back afterwards. Updated examples arrive in zaklad/vzory/.

Trust: every new commit on the first-parent line must be an export ("Export YYYY-MM-DD")
signed with the SSH key pinned in zaklad/podpis-exportu of the version you already have
(checked with `git verify-commit`). A clone without a pinned key yet falls back to the
old rule (same author as your last export). Anything else is refused unless you add
--i-cizi after looking at it. Changes to .claude/ and scripts/ (hooks run code at every
session start) are shown first and pulled only with --potvrzeno.

Migrating an older clone (one CLAUDE.md holding the whole core): run the newest script
straight from the remote, so the migration logic runs before the merge:
  git fetch origin && git show origin/main:scripts/start-ctenare.py | python3 - stahni
"""
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def _root():
    f = Path(__file__)
    if f.suffix == ".py" and f.exists():
        return f.resolve().parent.parent
    # run from stdin (`git show ...:scripts/start-ctenare.py | python3 - stahni`): the repo we stand in
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if r.returncode:
        sys.exit("Spusť to ve složce sdíleného systému.")
    return Path(r.stdout.strip()).resolve()


ROOT = _root()
FROM_STDIN = not (Path(__file__).suffix == ".py" and Path(__file__).exists())
CFG = ROOT / ".claude" / "aktualizace.json"
DAYS = {"tydne": 7, "mesicne": 30}
TEMPLATE_MARK = "Vyplň sám"
READER_OWNED = ("CLAUDE.md", "memory", "obory")
PIN = "zaklad/podpis-exportu"  # ssh allowed_signers line(s) of the export key
CORE_IMPORT = "@zaklad/jadro.md"
OLD_CLAUDE = "memory/puvodni-CLAUDE.md"
SENSITIVE = (".claude", "scripts")
EXPORT_RE = re.compile(r"^Export \d{4}-\d{2}-\d{2}$")


def git(*args, timeout=20, check=False):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=timeout)
    if check and r.returncode:
        sys.exit(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def load():
    try:
        return json.loads(CFG.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"rytmus": "vypnout", "posledni_kontrola": None}  # off by default: no pushing updates on anyone


def save(c):
    CFG.parent.mkdir(exist_ok=True)
    CFG.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def remote():
    _, out, _ = git("remote")
    names = out.split()
    return "upstream" if "upstream" in names else ("origin" if "origin" in names else None)


def last_export(rev="HEAD"):
    """(hash, author email) of the newest export reachable from rev."""
    _, out, _ = git("log", "--format=%H%x09%ae%x09%s", "-300", rev)  # all parents: after a merge the export is parent 2
    for line in out.splitlines():
        h, email, subj = (line.split("\t") + ["", ""])[:3]
        if EXPORT_RE.match(subj):
            return h, email
    return None, None


def verify_signed(commits, pin_text):
    """Hashes in commits that are not signed by a key in pin_text."""
    if not shutil.which("ssh-keygen"):
        return list(commits)  # cannot verify = do not trust
    with tempfile.NamedTemporaryFile("w", suffix=".allowed", delete=False) as f:
        f.write(pin_text)
        allowed = f.name
    try:
        return [h for h in commits
                if git("-c", f"gpg.ssh.allowedSignersFile={allowed}", "verify-commit", h)[0] != 0]
    finally:
        Path(allowed).unlink(missing_ok=True)


def untrusted(target):
    """New first-parent commits up to target that are not trusted exports: ['hash author: subject (why)']."""
    _, out, _ = git("log", "--first-parent", "--format=%H%x09%ae%x09%s", f"HEAD..{target}")
    rows = [(l.split("\t") + ["", ""])[:3] for l in out.splitlines() if l]
    code, pin, _ = git("show", f"HEAD:{PIN}")
    bad = []
    if code == 0 and pin.strip():
        unsigned = set(verify_signed([h for h, _, _ in rows], pin + "\n"))
        for h, email, subj in rows:
            if h in unsigned:
                bad.append(f"{h[:7]} {email}: {subj} (bez platného podpisu exportu)")
            elif not EXPORT_RE.match(subj):
                bad.append(f"{h[:7]} {email}: {subj} (není export)")
    else:  # older clone, no pinned key yet: trust on first use by author
        _, trusted = last_export()
        for h, email, subj in rows:
            if not (EXPORT_RE.match(subj) and (trusted is None or email == trusted)):
                bad.append(f"{h[:7]} {email}: {subj} (není export)")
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
    return ("CO JE NOVEHO: the shared system was updated (onboarding stays done, do not rerun it). "
            "Give the user a short log of the top 5 to 10 changes, most useful for their work first "
            "(memory/ja.md), one line each with what it gives them and the file; source: "
            f"`git diff {old} HEAD -- CHANGELOG.md` and `git diff --stat {old} HEAD`. Skip pure housekeeping. "
            "New versions of the domain pages and memory templates are in zaklad/vzory/; offer to carry over "
            "only what fits their work. Ask nothing unless a change needs their decision.")


MIGRATION_MSG = ("MIGRACE CLAUDE.md: the update split the old core. The user's previous CLAUDE.md is saved in "
                 f"{OLD_CLAUDE}; their sections 'Who you work with' and 'Talking to me' were carried over. "
                 "Compare the saved file with zaklad/jadro.md, move every rule the user added or changed into "
                 "CLAUDE.md, section 'My own rules', show them the result in a few lines, then ask before deleting "
                 "the saved file.")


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
    if (ROOT / OLD_CLAUDE).exists():
        msgs.append(MIGRATION_MSG)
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
        ja = (ROOT / "memory" / "ja.md")
        if not c.get("zacatek"):
            c["zacatek"] = today.isoformat()
            save(c)
        elif (not c.get("zpetna_vazba") and ja.exists() and "Úroveň: pokročilý" not in ja.read_text(encoding="utf-8")
              and (today - dt.date.fromisoformat(c["zacatek"])).days >= 4):
            c["zpetna_vazba"] = "vyzva " + today.isoformat()
            save(c)
            msgs.append("ZPETNA VAZBA: the user started with this system a few days ago. At a natural pause "
                        "(not mid-task) ask them for feedback as ZPETNA-VAZBA.md part A says. Once; "
                        "if they say later, ask again in a few days.")
    every = DAYS.get(c.get("rytmus"))
    last = c.get("posledni_kontrola")
    due = every and (not last or (dt.date.today() - dt.date.fromisoformat(last)).days >= every)
    if due:
        res = new_commits()
        c["posledni_kontrola"] = dt.date.today().isoformat()
        save(c)
        bad = untrusted(f"{res[0]}/{res[1]}") if res and res[2] else []
        if bad:
            msgs.append(f"POZOR, AKTUALIZACE: {len(bad)} new commit(s) on {res[0]} are not signed exports of the shared "
                        "system: " + "; ".join(bad[:5]) + ". Tell the user in one line and do not pull them; "
                        "`stahni` refuses them unless the user explicitly wants them after seeing "
                        f"`git log -p HEAD..{res[0]}/{res[1]}`.")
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
        return
    print(f"Nové exporty na {res[0]}: {len(res[2])}" + "".join(f"\n  - {s}" for s in res[2]))
    for b in untrusted(f"{res[0]}/{res[1]}"):
        print(f"  POZOR: {b}")


def nastav(v):
    if v not in ("tydne", "mesicne", "vypnout"):
        sys.exit("Použij: tydne | mesicne | vypnout")
    c = load()
    c["rytmus"] = v
    save(c)
    print(f"Rytmus aktualizací: {v}")


# --- reader files: snapshot before the merge, written back after it ---

def reader_files():
    files = {}
    for r in READER_OWNED:
        p = ROOT / r
        if p.is_file():
            files[r] = p.read_bytes()
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and f.name != ".DS_Store":
                    files[f.relative_to(ROOT).as_posix()] = f.read_bytes()
    return files


def tracked(rev, roots=READER_OWNED):
    _, out, _ = git("ls-tree", "-r", "--name-only", rev, "--", *roots)
    return set(out.splitlines())


def write_files(files):
    for rel, data in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)


def backup(files):
    """Inside .git: never committed, pushed or scanned by the link check."""
    _, gd, _ = git("rev-parse", "--absolute-git-dir")
    d = Path(gd) / "zaloha-aktualizace" / dt.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    for rel, data in files.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    return d


def section(text, title):
    m = re.search(rf"^## {re.escape(title)}\n.*?(?=^## |\Z)", text, re.S | re.M)
    return m.group(0) if m else None


def migrate_claude(old, new_text, last_export_text):
    """Older clone: CLAUDE.md held the whole core. Keep the new short file, carry over the user's
    two personal sections, save the whole old file for Claude to sort. Returns the text to write."""
    if old.replace("\r\n", "\n").strip() == (last_export_text or "").replace("\r\n", "\n").strip():
        return new_text, False  # never personalised: the new file as it is
    (ROOT / OLD_CLAUDE).parent.mkdir(exist_ok=True)
    (ROOT / OLD_CLAUDE).write_text(old, encoding="utf-8")
    out = new_text
    for title in ("Who you work with", "Talking to me"):
        mine, theirs = section(old, title), section(new_text, title)
        if mine and theirs:
            out = out.replace(theirs, mine.rstrip("\n") + "\n\n")
    return out, True


def blob(rev, rel):
    r = subprocess.run(["git", "show", f"{rev}:{rel}"], cwd=ROOT, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def restore_reader(snap, before, target, last_claude):
    """After the merge: whatever the user changed (committed or not) wins; files they never touched take the
    update. Returns True when CLAUDE.md was migrated."""
    migrated = False
    before_tree = tracked(before)
    keep = {rel: data for rel, data in snap.items() if blob(before, rel) != data or blob(target, rel) is None}
    for rel in before_tree & set(snap):  # committed edits: the merge kept them unless upstream changed the file too
        if rel not in keep and blob(before, rel) != blob(last_export(before)[0] or before, rel):
            keep[rel] = snap[rel]
    new_claude = (blob(target, "CLAUDE.md") or b"").decode("utf-8", "replace")
    old_claude = snap.get("CLAUDE.md", b"").decode("utf-8", "replace")
    if CORE_IMPORT in new_claude and old_claude and CORE_IMPORT not in old_claude:
        text, migrated = migrate_claude(old_claude, new_claude, last_claude)
        keep["CLAUDE.md"] = text.encode("utf-8")
    write_files(keep)
    # files the user had deleted stay deleted; files new in this update stay
    for rel in before_tree - set(snap):
        (ROOT / rel).unlink(missing_ok=True)
    return migrated


def stahni(allow_foreign=False, confirmed=None):
    res = new_commits()
    if not res:
        sys.exit("Nelze zjistit nové verze (chybí origin/upstream nebo síť).")
    rem, branch, commits = res
    if not commits:
        print("Máš aktuální verzi.")
        return
    _, target, _ = git("rev-parse", f"{rem}/{branch}")
    bad = untrusted(target)
    if bad and not allow_foreign:
        sys.exit("Nestahuju: tyhle nové commity nejsou podepsané exporty sdíleného systému:\n  " + "\n  ".join(bad) +
                 f"\nPodívej se na ně (git log -p HEAD..{rem}/{branch}). Chceš je i tak: stahni --i-cizi.")
    _, stat, _ = git("diff", "--stat", "HEAD", target, "--", *SENSITIVE)
    ok = bool(confirmed) and len(confirmed) >= 7 and target.startswith(confirmed)
    if stat and not ok:
        _, diff, _ = git("diff", "HEAD", target, "--", *SENSITIVE, timeout=60)
        lines = diff.splitlines()
        print("Aktualizace mění kód, který běží při startu session nebo z příkazů (.claude/, scripts/):\n" + stat +
              "\n\n" + "\n".join(lines[:400]) + (f"\n... a dalších {len(lines) - 400} řádků" if len(lines) > 400 else ""))
        run = (f"git show {target[:12]}:scripts/start-ctenare.py | python3 - stahni" if FROM_STDIN
               else "python3 scripts/start-ctenare.py stahni")
        print(f"\nPRO CLAUDA: řekni uživateli v pár řádcích, co se v .claude/ a scripts/ mění a jestli to dělá něco "
              f"mimo tuhle složku (síť, mazání, odesílání). Po jeho ano spusť: {run} --potvrzeno {target[:12]}")
        sys.exit(2)

    snap = reader_files()
    saved = backup(snap)
    before_tree = tracked("HEAD")
    last_hash, _ = last_export()
    last_claude = git("show", f"{last_hash}:CLAUDE.md")[1] if last_hash else ""
    _, before, _ = git("rev-parse", "HEAD")
    # Clear the user's files out of the way (they are in snap and the backup) so the merge never trips on them.
    git("reset", "-q", "--", *READER_OWNED)
    present = [r for r in READER_OWNED if before_tree & tracked("HEAD", (r,))]
    if present:
        git("checkout", "-q", "HEAD", "--", *present)
    _, untracked_files, _ = git("ls-files", "--others", "--exclude-standard", "--", *READER_OWNED)
    for rel in untracked_files.splitlines():
        (ROOT / rel).unlink(missing_ok=True)

    code, out, err = git("merge", "--no-edit", target, timeout=60)
    if code:
        _, conflicts, _ = git("diff", "--name-only", "--diff-filter=U")
        conflicts = conflicts.splitlines()
        mine = [f for f in conflicts if f == "CLAUDE.md" or f.split("/")[0] in READER_OWNED]
        if conflicts and len(mine) == len(conflicts):
            for f in conflicts:  # the user's own files: keep their side, written back below anyway
                git("checkout", "--ours", "--", f)
                git("add", "--", f)
            code, _, err = git("commit", "--no-edit")
        if code:
            if (ROOT / ".git" / "MERGE_HEAD").exists():
                git("merge", "--abort")
            write_files(snap)
            sys.exit("Aktualizace narazila na tvoje úpravy mimo CLAUDE.md, memory/ a obory/, nic se nezměnilo:\n  "
                     + "\n  ".join([f for f in conflicts if f not in mine] or [err or out]) +
                     f"\nZáloha tvých souborů: {saved}\nŘekni Claudovi: „slouč aktualizaci a zachovej moje úpravy“.")
    migrated = restore_reader(snap, before, target, last_claude)
    print(f"Staženo {len(commits)} exportů. Tvoje CLAUDE.md, memory/ a obory/ zůstaly beze změny "
          f"(záloha: {saved}). Novinky: CHANGELOG.md, nové vzory: zaklad/vzory/")
    if migrated:
        print(MIGRATION_MSG)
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
        conf = a[a.index("--potvrzeno") + 1] if "--potvrzeno" in a and a.index("--potvrzeno") + 1 < len(a) else None
        stahni("--i-cizi" in a, conf)
    else:
        print(__doc__)
