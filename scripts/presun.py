#!/usr/bin/env python3
"""Move or rename a file or folder in ~/ja/git and rewrite every reference to it in all repos.

Usage: python3 kuba-claude/scripts/presun.py <old path> <new path> [--dry]
Paths are relative to ~/ja/git (e.g. client-fve-klient/docs/zakazky/x.md). Inside one repo it uses `git mv`.
It rewrites the workspace path (`client-fve-klient/docs/x.md`), the repo-relative path (`docs/x.md`, only inside
that repo) and markdown links relative to each file. Text files only (md, json, py, sh, mjs, html, yml, txt).
Then it runs scripts/kontrola-odkazu.py. Never moves files a work session is editing (check `git status` first:
CLAUDE.md, Autonomy and quality, point 0). Generated _mapa files are refreshed by scripts/mapa.py.
"""
import os, sys, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEXT = (".md", ".json", ".py", ".sh", ".mjs", ".html", ".yml", ".yaml", ".txt", ".canvas")
SKIP = {".git", "node_modules", "_mapa", "public"}

args = [a for a in sys.argv[1:] if not a.startswith("--")]
dry = "--dry" in sys.argv
if len(args) != 2:
    sys.exit(__doc__)
old, new = (a.strip("/") for a in args)
src, dst = os.path.join(ROOT, old), os.path.join(ROOT, new)
if not os.path.exists(src): sys.exit(f"neexistuje: {old}")
if os.path.exists(dst): sys.exit(f"cíl už existuje: {new}")
repo_old, repo_new = old.split("/")[0], new.split("/")[0]
rel_old, rel_new = old.split("/", 1)[1], new.split("/", 1)[1]

pairs = [(old, new)]  # workspace paths everywhere
changed = []
for r, ds, fs in os.walk(ROOT):
    ds[:] = [d for d in ds if d not in SKIP and not (d.startswith(".") and d != ".claude")]
    repo = os.path.relpath(r, ROOT).split(os.sep)[0]
    for f in fs:
        if not f.endswith(TEXT): continue
        p = os.path.join(r, f)
        try: t = open(p, encoding="utf-8").read()
        except Exception: continue
        n = t
        for a, b in pairs:
            n = n.replace(a, b)
        if repo == repo_old and repo_old == repo_new:  # repo-relative path inside the same repo
            n = n.replace(f"`{rel_old}", f"`{rel_new}").replace(f"({rel_old}", f"({rel_new}")
        fdir = os.path.relpath(r, ROOT)
        ro = os.path.relpath(old, fdir); rn = os.path.relpath(new, fdir)  # links relative to this file
        if not ro.startswith(old):
            n = n.replace(f"]({ro}", f"]({rn}").replace(f"`{ro}`", f"`{rn}`")
        if n != t:
            changed.append(os.path.relpath(p, ROOT))
            if not dry: open(p, "w", encoding="utf-8").write(n)

if not dry:
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if repo_old == repo_new and os.path.isdir(os.path.join(ROOT, repo_old, ".git")):
        subprocess.run(["git", "-C", os.path.join(ROOT, repo_old), "mv", rel_old, rel_new], check=True)
    else:
        os.rename(src, dst)
print(("[zkouška] " if dry else "") + f"{old} → {new}; odkazy přepsané v {len(changed)} souborech:")
for c in changed: print("  " + c)
if not dry:
    subprocess.run([sys.executable, os.path.join(ROOT, "kuba-claude", "scripts", "kontrola-odkazu.py"), "--quiet"])
