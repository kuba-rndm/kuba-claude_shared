#!/usr/bin/env bash
# Checks that the registry ("rozcestník") matches reality. Run from anywhere.
# Registry = the "## Repozitáře" table in kuba-claude/memory/projekty.md,
# skills index = .claude/skills/README.md, routines index = routines/README.md.
# Prints one line per problem (Czech, for the session context) and writes the
# same to <git root>/.claude/registry-status. Never fails: exit 0.
# Used by the SessionStart hook in ~/ja/git/.claude/settings.json.

KC="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$(dirname "$KC")"
REG="$KC/memory/projekty.md"
OUT=()

reg_repos=$(sed -n '/^## Repozitáře/,/^## /p' "$REG" 2>/dev/null | grep -o '<github-ucet>/[A-Za-z0-9._-]*' | sed 's#<github-ucet>/##' | sort -u)
[ -z "$reg_repos" ] && OUT+=("Rozcestník: v memory/projekty.md chybí tabulka '## Repozitáře'.")

local_repos=$(cd "$ROOT" && for d in */; do [ -d "$d.git" ] && echo "${d%/}"; done | sort -u)

gh_repos=""
if command -v gh >/dev/null 2>&1; then
  gh_repos=$(perl -e 'alarm 8; exec @ARGV' gh repo list <github-ucet> --limit 200 --json name -q '.[].name' 2>/dev/null | sort -u)
fi

for r in $gh_repos; do
  echo "$reg_repos" | grep -qx "$r" || OUT+=("Repo <github-ucet>/$r je na GitHubu, ale chybí v rozcestníku (memory/projekty.md, Repozitáře). Doplň řádek podle workflows/zmena-struktury.md.")
done
for r in $local_repos; do
  if ! echo "$reg_repos" | grep -qx "$r" && ! echo "$gh_repos" | grep -qx "$r"; then OUT+=("Repo $r je naklonované, ale chybí v rozcestníku (memory/projekty.md, Repozitáře)."); fi
  if [ ! -f "$ROOT/$r/CLAUDE.md" ] && ! grep -q "<github-ucet>/$r\` .*bez CLAUDE.md" "$REG"; then OUT+=("Repo $r nemá CLAUDE.md: nový Claude v něm neví pravidla."); fi
  st="$ROOT/$r/.claude/sync-status"
  if [ -f "$st" ] && grep -qE 'FAILED|BLOCKED' "$st"; then OUT+=("Repo $r: autosync hlásí $(head -1 "$st").") ; fi
done
for r in $reg_repos; do
  echo "$local_repos" | grep -qx "$r" || OUT+=("Repo $r je v rozcestníku, ale není naklonované: git clone https://github.com/<github-ucet>/$r")
done

if [ -d "$KC/.claude/skills" ]; then
  for s in "$KC"/.claude/skills/*/; do
    n=$(basename "$s"); grep -q "$n" "$KC/.claude/skills/README.md" 2>/dev/null || OUT+=("Skill $n chybí v indexu .claude/skills/README.md.")
  done
fi
if [ -d "$HOME/.claude/scheduled-tasks" ]; then
  for t in "$HOME"/.claude/scheduled-tasks/*/; do
    n=$(basename "$t"); grep -q "$n" "$KC/routines/README.md" 2>/dev/null || OUT+=("Plánovaná úloha $n chybí v routines/README.md.")
    # Drift: the master in routines/ changed after the installed prompt was last written.
    sk="$t/SKILL.md"; m="$KC/routines/$n.md"; [ -f "$m" ] || m=$(grep -l -- "$n" "$KC"/routines/*.md 2>/dev/null | grep -v '/README.md$' | head -1)
    # A prompt that only points to its master (no rules of its own that override it) cannot drift.
    if [ -f "$sk" ] && [ -n "$m" ] && grep -qiE 'always hold|even if (that|the) file changed|regardless of the file' "$sk"; then
      mt=$(git -C "$KC" log -1 --format=%ct -- "$m" 2>/dev/null); st=$(stat -f %m "$sk" 2>/dev/null || stat -c %Y "$sk")
      [ -n "$mt" ] && [ "$mt" -gt "$((st + 300))" ] && OUT+=("Plánovaná úloha $n: master ${m#$KC/} se změnil po poslední úpravě nainstalovaného promptu. Porovnej ~/.claude/scheduled-tasks/$n/SKILL.md s masterem a sjednoť (update_scheduled_task).")
    fi
  done
fi

INV="$ROOT/prace/claude-inventar.md"
if [ ! -f "$INV" ]; then OUT+=("Chybí inventář Claude věcí prace/claude-inventar.md (scripts/claude-inventar.py).")
elif [ -n "$(find "$INV" -mtime +2 2>/dev/null)" ]; then OUT+=("Inventář Claude věcí (prace/claude-inventar.md) je starší než 2 dny: večerní správce asi neběží. Obnov ho podle routines/vecerni-spravce.md krok 0.") ; fi

python3 "$KC/scripts/kontrola-odkazu.py" --quiet >/dev/null 2>&1
BL="$ROOT/.claude/broken-links.txt"
if [ -s "$BL" ]; then OUT+=("Rozbité odkazy: $(wc -l < "$BL" | tr -d ' ') (seznam .claude/broken-links.txt). Oprav je, kromě souborů rozběhnuté práce (CLAUDE.md bod 0)."); fi

RS="$ROOT/.claude/routine-status"
if [ -d "$RS" ]; then
  for f in "$RS"/*; do
    [ -f "$f" ] || continue; n=$(basename "$f")
    grep -qE 'FAILED|BLOCKED' "$f" && OUT+=("Rutina $n hlásí: $(head -1 "$f"). Projdi to a oprav příčinu.")
  done
fi
VS="$RS/vecerni-spravce"
if [ -d "$HOME/.claude/scheduled-tasks/vecerni-spravce" ] && { [ ! -f "$VS" ] || [ -n "$(find "$VS" -mtime +2 2>/dev/null)" ]; }; then
  OUT+=("Večerní správce nezapsal lísteček 2 dny (.claude/routine-status/vecerni-spravce): asi neběží nebo spadl. Ověř běhy úlohy.")
fi

mkdir -p "$ROOT/.claude"
{
  echo "$(date '+%Y-%m-%d %H:%M') kontrola rozcestníku"
  if [ ${#OUT[@]} -eq 0 ]; then echo "OK"; else printf '%s\n' "${OUT[@]}"; fi
} > "$ROOT/.claude/registry-status"

if [ ${#OUT[@]} -gt 0 ]; then
  echo "Kontrola rozcestníku našla nesoulad. Oprav ho po rozdělané práci (CLAUDE.md, Work beats the system; postup workflows/zmena-struktury.md) a řekni to Kubovi jednou větou:"
  printf -- '- %s\n' "${OUT[@]}"
fi
exit 0
