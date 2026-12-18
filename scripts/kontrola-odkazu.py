#!/usr/bin/env python3
"""Find broken internal references in this repo.

Checks in every .md file: markdown links [x](path), wikilinks [[path]], and backtick paths that point into the
workspace (`client-x/...`, `kuba-claude/...`, `docs/...`, `../...`, anything ending in .md/.json/.py/.sh that
contains a slash). A reference is fine if it resolves relative to the file, or to the repo root.
Skips refs into repos not cloned here (check-registry.sh reports those), URLs, placeholders (<...>, RRRR, XY, *), generated _mapa files and templates' example paths.
Usage: python3 kuba-claude/scripts/kontrola-odkazu.py [--quiet]   (exit 0 always; prints one line per broken ref)
Writes the result to .claude/broken-links.txt for the evening steward.
"""
import os, re, sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # this repo only
SKIP_DIRS = {".git", "node_modules", "_mapa", ".obsidian", "public", "Kuba von Git", "puvodni", "99 Archiv"}
SKIP_FILES = ("templates/", "claude-inventar.md", "/podklady/", "LOG.md", "04 Log/", "/log/20", "reviews/20")  # templates use placeholders; snapshots, dated reviews and logs are history
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
WIKI = re.compile(r"\[\[([^\]|#]+)")
TICK = re.compile(r"`([^`\s][^`]*?)`")
PLACEHOLDER = re.compile(r"[<>*{}$]|RRRR|YYYY|XY|\.\.\.|…|<|\bnnnn\b|<id>|^~|^/|^-")
EXT = (".md", ".json", ".py", ".sh", ".mjs", ".html", ".csv", ".pdf", ".png", ".jpg", ".canvas")
REPOS = [d for d in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT, d, ".git"))]


def candidates(ref, fdir, repo):
    ref = ref.split("#")[0].split("?")[0]
    ref = re.sub(r":\d+(-\d+)?$", "", ref).rstrip("/.,:;")  # file.md:24 or file.md:10-20 is a line pointer
    if not ref: return []
    out = [os.path.normpath(os.path.join(ROOT, ref))]
    d = fdir
    while d.startswith(ROOT) and d != ROOT:  # relative to the file or any parent folder up to the repo (skills, projects)
        out.append(os.path.normpath(os.path.join(d, ref))); d = os.path.dirname(d)
    out += [os.path.normpath(os.path.join(ROOT, x, ref)) for x in REPOS]  # generic paths like docs/decisions/ exist in some repo
    if ref.startswith("prace/") or ref.startswith("osobni/"): pass
    return out + [c + ".md" for c in out]


def looks_like_path(t):
    if PLACEHOLDER.search(t) or (" " in t.strip() and not re.search(r"\.(md|pdf|png|jpg)$", t)) or t.startswith(("npx ", "git ", "python")): return False
    if t.startswith(("http", "mailto:", "www.")): return False
    if "|" in t: return False  # shorthand for alternatives (`img/pytliky-a|b|c.jpg`), not one path
    first = t.split("/")[0]
    if first in REPOS or first in ("..", "docs", "knowledge", "standards", "workflows", "templates", "routines", "scripts", "memory", "skills", "podklady"):
        return "/" in t
    return "/" in t and t.lower().endswith(EXT)


_exc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "odkazy-vyjimky.txt")
EXC = [l.strip() for l in open(_exc, encoding="utf-8") if l.strip() and not l.startswith("#")] if os.path.exists(_exc) else []
SKIP_WHOLE = [e[len("soubor:"):].strip() for e in EXC if e.startswith("soubor:")]
broken = []
for r, ds, fs in os.walk(ROOT):
    ds[:] = [d for d in ds if d not in SKIP_DIRS and not (d.startswith(".") and d != ".claude")]
    rel_r = os.path.relpath(r, ROOT)
    repo = rel_r.split(os.sep)[0]
    for f in fs:
        if not f.endswith(".md"): continue
        p = os.path.join(r, f); rp = os.path.relpath(p, ROOT)
        if any(s in rp for s in SKIP_FILES) or rp in SKIP_WHOLE: continue
        try: text = open(p, encoding="utf-8").read()
        except Exception: continue
        text = re.sub(r"```.*?```", "", text, flags=re.S)  # code blocks are examples
        refs = [(m, "odkaz") for m in MD_LINK.findall(text) if not m.startswith(("http", "mailto:", "#"))]
        refs += [(m.strip(), "wiki") for m in WIKI.findall(text)]
        refs += [(m, "cesta") for m in TICK.findall(text) if looks_like_path(m)]
        for ref, kind in refs:
            if kind == "wiki" and "/" not in ref:
                continue  # bare note names: Obsidian resolves by name anywhere
            if any(ref.startswith(e) or ref == e for e in EXC): continue
            first = ref.split("/")[0]
            if first.startswith(("client-", "kuba-", "studio-", "private-")) and not os.path.isdir(os.path.join(ROOT, first)):
                continue  # repo not cloned on this machine: check-registry.sh reports missing clones, links into it can't be judged here
            if not any(os.path.exists(c) for c in candidates(unquote(ref), r, repo)):
                broken.append(f"{rp}: {kind} `{ref}`")

out = os.path.join(ROOT, ".claude", "broken-links.txt")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write("\n".join(broken) + ("\n" if broken else ""))
if "--quiet" not in sys.argv:
    print("\n".join(broken))
print(f"rozbitých odkazů: {len(broken)} (seznam v .claude/broken-links.txt)")
