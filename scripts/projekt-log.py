#!/usr/bin/env python3
"""Find or create a project's LOG.md in ~/ja/git, and run the log hooks.

CLI (run from anywhere):
  projekt-log.py <projekt|repo|cesta>            print the LOG.md path and whether it exists
  projekt-log.py <projekt|repo|cesta> --zaloz    create it from templates/project/LOG.md if missing
  projekt-log.py <nazev> --zaloz --novy vlastni  new project not yet in memory/projekty.md
                                                 (vlastni -> osobni/50 Projekty/<slug>/, klient -> prace/<slug>/)
  projekt-log.py --hook start|prompt|stop        Claude Code hooks (JSON on stdin)
  projekt-log.py --prehled                       all LOG.md files with size, last entry and flags (Sunday pruning)
  projekt-log.py --nadpisy                       give every LOG.md the heading "# Log: <projekt>" (Obsidian shows it)
  projekt-log.py --instaluj-globalne             add the hooks to ~/.claude/settings.json (sessions opened in any repo)

Where logs live (rule in obory/system-a-sessions.md, "Logs"):
  client repo shared or prepared for sharing, or with a prace folder -> prace/<client>/LOG.md
  other client repo -> <repo>/LOG.md; own repo with CLAUDE.md -> <repo>/LOG.md
  public repo without CLAUDE.md -> prace/<client>/ or osobni/50 Projekty/<repo>/ (never inside it)
  own project without repo -> osobni/50 Projekty/<projekt>/LOG.md; system -> kuba-claude/LOG.md

Hooks never fail a session: any error exits 0 silently. Stdlib only.
"""
import json
import os
import re
import sys
import time
import unicodedata
from pathlib import Path

KC = Path(__file__).resolve().parents[1]
ROOT = Path(os.environ.get("PROJEKT_LOG_ROOT") or KC.parent).resolve()
SCRIPT = Path(__file__).resolve()
TEMPLATE = KC / "templates" / "project" / "LOG.md"
REGISTRY = KC / "memory" / "projekty.md"
STATE_DIR = ROOT / ".claude" / "log-hlidac"
OWN_NOREPO = ROOT / "osobni" / "50 Projekty"
PUBLIC_TO = {"firma-web": "prace/firma"}  # public repos keep their log elsewhere
SYSTEM_DIRS = {"_skill-balicky": "kuba-claude"}  # non-repo folders that belong to a project
PRUNE = {".git", "node_modules", ".obsidian", ".claude", "__pycache__", "dist", "build",
         ".venv", "venv", ".next", "_mapa", ".first-reader",
         "kuba-claude_shared"}  # generated public copy (export-sdileni.py): its changes are never a session's work
REMIND_EVERY = 30 * 60  # Stop hook: at most one block per 30 minutes
SCAN_BUDGET = 4.0  # seconds; past this the Stop hook gives up silently


def slug(text):
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def is_repo(d):
    return (d / ".git").exists()


def shared(repo_dir):
    try:
        return "shared" in (repo_dir / "CLAUDE.md").read_text(encoding="utf-8").lower()
    except OSError:
        return False


def from_path(p):
    """LOG.md for a path inside ROOT, or None when the path names no project (root, unknown)."""
    try:
        rel = Path(p).expanduser().resolve().relative_to(ROOT)
    except (ValueError, OSError):
        return None
    parts = rel.parts
    if not parts:
        return None
    top = parts[0]
    if top in SYSTEM_DIRS:
        return ROOT / SYSTEM_DIRS[top] / "LOG.md"
    if top == "prace":
        if len(parts) > 1 and (ROOT / top / parts[1]).is_dir():
            return ROOT / top / parts[1] / "LOG.md"
        return None
    if top == "osobni":
        if len(parts) > 2 and parts[1] == "50 Projekty" and (OWN_NOREPO / parts[2]).is_dir():
            return OWN_NOREPO / parts[2] / "LOG.md"
        return ROOT / top / "LOG.md"
    d = ROOT / top
    if not d.is_dir() or not is_repo(d):
        return None
    if top in PUBLIC_TO:
        return ROOT / PUBLIC_TO[top] / "LOG.md"
    if top.startswith("client-"):
        name = top[len("client-"):]
        if shared(d) or (ROOT / "prace" / name).is_dir():
            return ROOT / "prace" / name / "LOG.md"
        return d / "LOG.md"
    if not (d / "CLAUDE.md").exists():  # public repo (GitHub Pages): never a log inside
        if len(parts) > 1:
            client = parts[1].split("-")[0]
            if client and (ROOT / "prace" / client).is_dir():
                return ROOT / "prace" / client / "LOG.md"
        return OWN_NOREPO / top / "LOG.md"
    return d / "LOG.md"


def registry_rows():
    try:
        text = REGISTRY.read_text(encoding="utf-8")
    except OSError:
        return []
    section = text.split("## Repozitáře")[0]
    rows = []
    for line in section.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0] != "Projekt":
            rows.append(cells)
    return rows


def from_registry(name):
    n = name.lower()
    for cells in registry_rows():
        proj = cells[0].lower()
        if not (n in proj or (len(proj) >= 3 and proj.split(" (")[0] in n)):
            continue
        blob = " ".join(cells[1:])
        m = re.search(r"`([^`]*LOG\.md)`", blob)
        if m:
            return ROOT / m.group(1)
        m = re.search(r"<github-ucet>/([A-Za-z0-9._-]+)", blob)
        if m and (ROOT / m.group(1)).is_dir():
            return from_path(ROOT / m.group(1))
        base = "prace" if cells[1].lower().startswith("klient") else "osobni/50 Projekty"
        return ROOT / base / slug(cells[0].split(" (")[0]) / "LOG.md"
    return None


def resolve(arg):
    for cand in (Path(arg).expanduser(), ROOT / arg):
        if cand.exists():
            hit = from_path(cand)
            if hit:
                return hit
    s = slug(arg)
    for cand in (ROOT / f"client-{s}", ROOT / "prace" / s, OWN_NOREPO / s):
        if cand.is_dir():
            return from_path(cand)
    return from_registry(arg)


def display_name(log):
    """Project name for the log heading: registry row whose log this is, else the folder name."""
    for cells in registry_rows():
        name = cells[0].split(" (")[0].strip()
        if from_registry(name) == log:
            return name
    return log.parent.name


def set_heading(log, name=None):
    """Turn a bare '# Log' first line into '# Log: <project>'. True if changed."""
    text = log.read_text(encoding="utf-8")
    first, _, rest = text.partition("\n")
    if first.strip() != "# Log":
        return False
    log.write_text(f"# Log: {name or display_name(log)}\n{rest}", encoding="utf-8")
    return True


def all_logs():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in PRUNE and d not in ("_archiv", "templates")]
        if "LOG.md" in filenames:
            yield Path(dirpath) / "LOG.md"


def headings():
    """Sunday steward and one-off: add project headings, skip logs edited in the last hour (running work)."""
    for p in sorted(all_logs()):
        if p.read_text(encoding="utf-8").partition("\n")[0].strip() != "# Log":
            continue
        if time.time() - p.stat().st_mtime < 3600:
            print(f"přeskočeno (právě se edituje): {p.relative_to(ROOT)}")
        elif set_heading(p):
            print(f"nadpis doplněn: {p.relative_to(ROOT)}")
    return 0


def create(log, name=None):
    if log.exists():
        return "existuje"
    top = ROOT / log.relative_to(ROOT).parts[0]
    if is_repo(top) and not (top / "CLAUDE.md").exists() and top.name not in ("prace", "osobni"):
        raise SystemExit(f"Odmítnuto: {top.name} je veřejné repo, log tam nepatří.")
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_text(TEMPLATE.read_text(encoding="utf-8"), encoding="utf-8")
    set_heading(log, name)
    return "založeno"


def overview():
    """All LOG.md files with size, last entry and flags, for the Sunday log pruning (routines/vecerni-spravce.md 5e)."""
    now = time.time()
    rows = []
    for p in all_logs():
        text = p.read_text(encoding="utf-8", errors="ignore")
        entries = re.findall(r"^### (\d{4}-\d{2}-\d{2})", text, re.M)
        last = max(entries) if entries else "-"
        days = int((now - p.stat().st_mtime) // 86400)
        flags = []
        if not entries:
            flags.append("PRAZDNY")
        if text.count("\n") > 300:
            flags.append("VELKY")
        if days > 60:
            flags.append("STARY")
        if from_path(p.parent) != p:
            flags.append("MIMO-PRAVIDLO")
        rows.append((str(p.relative_to(ROOT)), text.count("\n"), len(entries), last, days, " ".join(flags)))
    print("log | řádků | záznamů | poslední záznam | dní od změny | příznaky")
    for r in sorted(rows):
        print(" | ".join(str(x) for x in r))
    return 0


def cli(argv):
    if "--prehled" in argv:
        return overview()
    if "--nadpisy" in argv:
        return headings()
    args = [a for a in argv if not a.startswith("--")]
    novy = None
    if "--novy" in argv:
        i = argv.index("--novy")
        novy = argv[i + 1] if i + 1 < len(argv) else "vlastni"
        args = [a for a in args if a != novy]
    if not args:
        print(__doc__)
        return 1
    name = " ".join(args)
    log = resolve(name)
    new_name = None
    if log is None and novy:
        base = ROOT / "prace" if novy.startswith("klient") else OWN_NOREPO
        log = base / slug(name) / "LOG.md"
        new_name = name
    if log is None and Path(name).expanduser().resolve() == ROOT:
        print("Kořen ~/ja/git není projekt: zadej název z memory/projekty.md nebo složku projektu.")
        return 2
    if log is None:
        print(f"Projekt „{name}“ nenajdu v ~/ja/git ani v memory/projekty.md. "
              "Nový projekt: přidej řádek podle workflows/zmena-struktury.md, "
              "nebo spusť znovu s --zaloz --novy vlastni|klient.")
        return 2
    state = create(log, new_name) if "--zaloz" in argv else ("existuje" if log.exists() else "chybí, založ s --zaloz")
    print(f"{log} ({state})")
    return 0


# ---------- hooks ----------

def under_root(cwd):
    try:
        Path(cwd).resolve().relative_to(ROOT)
        return True
    except (ValueError, OSError):
        return False


def once(sid, mode):
    """True for the first of duplicate hook runs (project and global settings both installed)."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    lock = STATE_DIR / f"{sid}.{mode}.{int(time.time() // 5)}.lock"
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        return True
    except FileExistsError:
        return False


def load(sid):
    try:
        return json.loads((STATE_DIR / f"{sid}.json").read_text())
    except (OSError, ValueError):
        return None


def save(sid, st):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    (STATE_DIR / f"{sid}.json").write_text(json.dumps(st))


def cleanup():
    cutoff = time.time() - 3 * 86400
    for f in STATE_DIR.glob("*"):
        try:
            if f.stat().st_mtime < cutoff or (f.suffix == ".lock" and f.stat().st_mtime < time.time() - 3600):
                f.unlink()
        except OSError:
            pass


def hook_start(data, sid):
    st = load(sid) or {"start": time.time(), "prompted": False, "last_block": 0}
    save(sid, st)
    cleanup()
    log = from_path(data.get("cwd") or os.getcwd())
    where = f"podle složky `{log}`" if log else "projekt urči podle práce a routeru"
    if data.get("source") == "compact":
        print("Kontext se právě zkrátil. Než budeš pokračovat: 1) přečti celý LOG.md projektu, na kterém jsi byl "
              f"({where}; cestu vypíše `python3 \"{SCRIPT}\" <projekt>`), u dlouhého běhu i jeho stav.md nebo PRUBEH.md; "
              "2) znovu sekci Autonomy and quality v kuba-claude/CLAUDE.md a router; "
              "3) pokračuj podle posledního zapsaného kroku, nic nezačínej znovu. "
              "Když log nekončí aktuálním stavem, doplň ho hned.")
    else:
        print(f"LOG PROJEKTU: než začneš na projektu něco měnit, spusť `python3 \"{SCRIPT}\" <projekt|cesta> --zaloz` "
              "(najde nebo založí LOG.md podle memory/projekty.md) a zapiš první záznam. Pak po každém rozhodnutí, "
              "před zkrácením kontextu a na konci přepiš „Stav teď“ (max 15 řádků), záznamy nejnovější nahoře "
              f"(skill running-projects). Dotazy bez změn log nepotřebují. Tady: {where}.")


def hook_prompt(data, sid):
    st = load(sid) or {"start": time.time(), "prompted": False, "last_block": 0}
    if st.get("prompted"):
        return
    st["prompted"] = True
    save(sid, st)
    print(f"Log: první krok práce je `python3 \"{SCRIPT}\" <projekt> --zaloz` a první záznam do toho LOG.md.")


def scan(since, deadline):
    """Latest LOG.md write after `since`, and non-log files changed after `since`."""
    last_log, changed = 0.0, []
    stack = [ROOT]
    while stack:
        if time.time() > deadline:
            return None, None
        d = stack.pop()
        try:
            entries = list(os.scandir(d))
        except OSError:
            continue
        for e in entries:
            try:
                if e.is_dir(follow_symlinks=False):
                    if e.name not in PRUNE and e.name != "04 Log":
                        stack.append(e.path)
                    continue
                if not e.is_file(follow_symlinks=False) or e.name in (".DS_Store",) or e.name.endswith(".lock"):
                    continue
                m = e.stat(follow_symlinks=False).st_mtime
            except OSError:
                continue
            if m <= since:
                continue
            if e.name == "LOG.md":
                last_log = max(last_log, m)
            changed.append((m, e.path))
    return last_log, changed


def own_touches(transcript):
    """Files this session wrote with edit tools, and the text of its shell commands (to catch shell edits)."""
    files, cmds = set(), []
    try:
        with open(transcript, errors="ignore") as f:
            for line in f:
                if '"tool_use"' not in line:
                    continue
                try:
                    e = json.loads(line)
                except ValueError:
                    continue
                if e.get("isSidechain"):
                    continue
                for c in (e.get("message") or {}).get("content") or []:
                    if not isinstance(c, dict) or c.get("type") != "tool_use":
                        continue
                    inp = c.get("input") or {}
                    if c.get("name") in ("Write", "Edit", "MultiEdit", "NotebookEdit") and inp.get("file_path"):
                        files.add(str(Path(inp["file_path"]).expanduser().resolve()))
                    elif c.get("name") == "Bash" and inp.get("command"):
                        cmds.append(inp["command"])
    except OSError:
        pass
    return files, "\n\x00".join(cmds)


WRITE_MARK = re.compile(r"\.write\(|\.write_text\(|>>?\s*\S|sed -i|\btee\b|\bcp\b|\bmv\b|\brm\b|presun\.py|cat\s*>")
RUN_ONLY = ("python3", "python", "bash", "sh", "cat", "head", "tail", "grep", "wc", "less", "-f", "-e")


def mine(path, files, cmds):
    """True when this session changed the file: an edit tool named it, or a shell command that writes
    names its path. Running or reading a file does not count (10. 12. 2026)."""
    if path in files:
        return True
    rel = Path(path).relative_to(ROOT)
    tail = str(Path(*rel.parts[1:])) if len(rel.parts) > 1 else str(rel)
    names = [str(rel)] + ([tail] if len(rel.parts) > 2 else [])
    for cmd in cmds.split("\n\x00"):
        if not WRITE_MARK.search(cmd):
            continue
        for n in names:
            k = cmd.find(n)
            while k != -1:
                start = k
                while start > 0 and cmd[start - 1] not in " \t\n\"'=(<>|;&":
                    start -= 1
                before = cmd[max(0, start - 12):start].rstrip("\"' ")
                if not any(before.endswith(r) for r in RUN_ONLY):
                    return True
                k = cmd.find(n, k + 1)
    return False


def hook_stop(data, sid):
    """Block once per REMIND_EVERY when THIS session changed files after its last LOG.md write.
    Changes by other sessions in the same folders do not count (Kuba, 10. 12. 2026)."""
    if data.get("stop_hook_active"):
        return
    st = load(sid)
    if st is None:  # hooks installed mid-session: start counting now
        save(sid, {"start": time.time(), "prompted": True, "last_block": 0})
        return
    now = time.time()
    if now - st.get("last_block", 0) < REMIND_EVERY:
        return
    last_log, changed = scan(st["start"], now + SCAN_BUDGET)
    if changed is None:
        return
    files, cmds = own_touches(data.get("transcript_path") or "")
    # The session's LOG writes count whether made by an edit tool or a shell command; any LOG.md
    # written after the start that this session names counts, else the latest LOG write anywhere.
    own_logs = [p for p in files if p.endswith("/LOG.md")] + [p for m, p in changed if p.endswith("/LOG.md") and mine(p, files, cmds)]
    log_m = max([Path(p).stat().st_mtime for p in own_logs if Path(p).exists()] or [last_log or 0])
    ref = max(st["start"], log_m) + 1
    late = sorted((c for c in changed if c[0] > ref and not c[1].endswith("/LOG.md") and mine(c[1], files, cmds)), reverse=True)
    if not late:
        return
    st["last_block"] = now
    save(sid, st)
    sample = ", ".join(str(Path(p).relative_to(ROOT)) for _, p in late[:3])
    print(json.dumps({"decision": "block", "reason": (
        f"Tahle session změnila soubory ({sample}) a od té doby nezapsala do LOG.md. Než skončíš: "
        f"`python3 \"{SCRIPT}\" <projekt nebo cesta> --zaloz`, zapiš do LOG.md záznam (co, rozhodnutí a proč, "
        "co je ověřené) a přepiš „Stav teď“. Práce na systému jde do kuba-claude/LOG.md.")}, ensure_ascii=False))


def hook(mode):
    try:
        raw = sys.stdin.read() if not sys.stdin.isatty() else ""
        data = json.loads(raw) if raw.strip() else {}
        if not under_root(data.get("cwd") or os.getcwd()):
            return 0
        sid = re.sub(r"[^A-Za-z0-9_-]", "", str(data.get("session_id") or "manual"))[:80] or "manual"
        if not once(sid, mode):
            return 0
        {"start": hook_start, "prompt": hook_prompt, "stop": hook_stop}[mode](data, sid)
    except Exception:  # a hook must never break the session
        pass
    return 0


def hook_entries(script):
    cmd = lambda m: f'f="{script}"; [ -f "$f" ] && python3 "$f" --hook {m}; true'
    return {
        "SessionStart": [{"hooks": [{"type": "command", "command": cmd("start"), "timeout": 10}]}],
        "UserPromptSubmit": [{"hooks": [{"type": "command", "command": cmd("prompt"), "timeout": 5}]}],
        "Stop": [{"hooks": [{"type": "command", "command": cmd("stop"), "timeout": 15}]}],
    }


def install_global():
    path = Path.home() / ".claude" / "settings.json"
    cfg = json.loads(path.read_text()) if path.exists() else {}
    if path.exists():
        path.with_suffix(".json.bak").write_text(path.read_text())
    hooks = cfg.setdefault("hooks", {})
    added = 0
    for event, groups in hook_entries(SCRIPT).items():
        cur = hooks.setdefault(event, [])
        if any("projekt-log.py" in h.get("command", "") for g in cur for h in g.get("hooks", [])):
            continue
        cur.extend(groups)
        added += 1
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    print(f"{path}: přidáno {added} hooků (záloha .json.bak). Platí pro session spuštěné v ~/ja/git i v podsložkách.")
    return 0


if __name__ == "__main__":
    argv = sys.argv[1:]
    if argv[:1] == ["--hook"] and len(argv) > 1:
        sys.exit(hook(argv[1]))
    if argv[:1] == ["--instaluj-globalne"]:
        sys.exit(install_global())
    sys.exit(cli(argv))
