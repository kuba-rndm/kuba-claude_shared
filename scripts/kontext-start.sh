#!/usr/bin/env bash
# SessionStart (and post-compact) hook: tells the session which files it must read whole before real work.
# Run from kuba-claude or from ~/ja/git; prints paths relative to the session's project dir.
here="$(cd "$(dirname "$0")/.." && pwd)"
base="${CLAUDE_PROJECT_DIR:-$PWD}"
case "$here" in "$base") pre="" ;; *) pre="${here#$base/}/" ;; esac
files="memory/ja.md standards/spoluprace-s-kubou.md standards/fakta-a-cisla.md standards/kvalita-prace.md memory/kalibrace.md knowledge/pasti.md"
echo "POVINNÉ ČTENÍ: než uděláš první skutečnou práci, přečti tyhle soubory celé nástrojem Read (bez offset a limit, ne head, grep ani výtah). Po zkrácení kontextu znovu."
for f in $files; do
  [ -f "$here/$f" ] && echo "- ${pre}$f ($(wc -w < "$here/$f" | tr -d ' ') slov)"
done
navrhy="$(python3 "$here/scripts/hodiny.py" navrhy 2>/dev/null)"
if [ -n "$navrhy" ]; then
  echo "NÁVRHY HODIN ke schválení (večerní správce z logu): ukaž je Kubovi jako první věc, jednou otázkou s tlačítky (schválit vše / upravit). Pak ${pre}scripts/hodiny.py schval|zamitni <klient> <datum> [hodiny]:"
  echo "$navrhy" | sed 's/^/- /'
fi
