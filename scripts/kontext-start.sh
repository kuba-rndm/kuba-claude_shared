#!/usr/bin/env bash
# SessionStart (and post-compact) hook: names the must-read and the domain entry pages.
here="$(cd "$(dirname "$0")/.." && pwd)"
echo "MUST-READ: CLAUDE.md with its core zaklad/jadro.md, memory/ja.md and the pattern table memory/kalibrace.md, whole, before the first real work and again after compaction. Many sources at once: skill brief-z-podkladu."
echo "BEFORE THE FIRST ACTION IN A DOMAIN open its entry page in obory/ (domain rules live only there):"
ls "$here/obory" 2>/dev/null | grep -v README | sed "s/^/- obory\//"
