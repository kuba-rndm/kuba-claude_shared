#!/usr/bin/env bash
# SessionStart (and post-compact) hook: names the must-read and the domain entry pages, then hours to approve.
# Runs from any folder under ~/ja/git; prints paths relative to the session's project dir when possible.
here="$(cd "$(dirname "$0")/.." && pwd)"
base="${CLAUDE_PROJECT_DIR:-$PWD}"
case "$here" in "$base") pre="" ;; "$base"/*) pre="${here#$base/}/" ;; *) pre="$here/" ;; esac
echo "POVINNÉ ČTENÍ: jádro kuba-claude/CLAUDE.md (když není načtené, přečti ho) a tabulka vzorců ${pre}memory/kalibrace.md ($(wc -w < "$here/memory/kalibrace.md" | tr -d ' ') slov), celé, před první prací a znovu po zkrácení kontextu. Hodně podkladů z gitu = skill brief-z-podkladu."
