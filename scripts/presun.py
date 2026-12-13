#!/usr/bin/env python3
"""Move or rename a file or folder in this repo and rewrite every reference to it.

Usage: python3 scripts/presun.py <old path> <new path> [--dry]
Paths are relative to the repo root (e.g. knowledge/branding/x.md). Uses `git mv` when the file is tracked.
Rewrites the repo path (`knowledge/x.md`) and markdown links relative to each file, in text files only
(md, json, py, sh, mjs, html, yml, txt). Then runs scripts/kontrola-odkazu.py.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # this repo only
TEXT = (".md", ".json", ".py", ".sh", ".mjs", ".html", ".yml", ".yaml", ".txt", ".canvas")
SKIP = {".git", "node_modules", "public"}

args = [a for a in sys.argv[1:] if not a.startswith("--")]
dry = "--dry" in sys.argv
if len(args) != 2:
    sys.exit(__doc__)
old, new = (a.strip("/") for a in args)
src, dst = os.path.join(ROOT, old), os.path.join(ROOT, new)
if not os.path.exists(src):
    sys.exit(f"neexistuje: {old}")
if os.path.exists(dst):
    sys.exit(f"cíl už existuje: {new}")

changed = []
for r, ds, fs in os.walk(ROOT):
    ds[:] = [d for d in ds if d not in SKIP and not (d.startswith(".") and d != ".claude")]
    fdir = os.path.relpath(r, ROOT)
    for f in fs:
        if not f.endswith(TEXT):
            continue
        p = os.path.join(r, f)
        try:
            t = open(p, encoding="utf-8").read()
        except Exception:
            continue
        n = t.replace(f"`{old}", f"`{new}").replace(f"({old}", f"({new}")
        ro, rn = os.path.relpath(old, fdir), os.path.relpath(new, fdir)  # links relative to this file
        if ro != old:
            n = n.replace(f"]({ro}", f"]({rn}").replace(f"`{ro}`", f"`{rn}`")
        if n != t:
            changed.append(os.path.relpath(p, ROOT))
            if not dry:
                open(p, "w", encoding="utf-8").write(n)

if not dry:
    os.makedirs(os.path.dirname(dst) or ROOT, exist_ok=True)
    known = subprocess.run(["git", "-C", ROOT, "ls-files", "--error-unmatch", old], capture_output=True).returncode == 0
    if known:
        subprocess.run(["git", "-C", ROOT, "mv", old, new], check=True)
    else:
        os.rename(src, dst)
print(("[zkouška] " if dry else "") + f"{old} → {new}; odkazy přepsané v {len(changed)} souborech:")
for c in changed:
    print("  " + c)
if not dry:
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "kontrola-odkazu.py"), "--quiet"])
