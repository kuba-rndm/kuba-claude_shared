#!/usr/bin/env bash
# Autosync at the end of a Claude Code session.
# Routine writes (notes, knowledge, client files) go straight to main.
# Changes to how Claude works (CLAUDE.md, .claude/, standards/, scripts/) go to a branch auto/<date> with a PR: Kuba approves those.
# Pause: create .claude/sync-paused. Status: .claude/sync-status (gitignored).
set -u
ROOT="$(git rev-parse --show-toplevel 2>/dev/null || echo "${CLAUDE_PROJECT_DIR:-.}")"
cd "$ROOT" || exit 0
# Generated repos are never synced: the shared copy is built and pushed only by export-sdileni.py.
# (8. 12. 2026: the root SessionEnd loop committed a half-built export there and opened PR #1 in the public repo.)
case "$(git remote get-url origin 2>/dev/null)" in *kuba-claude_shared*) exit 0 ;; esac
STATUS="$ROOT/.claude/sync-status"
WARN=""
log() { mkdir -p "$ROOT/.claude"; echo "$(date '+%Y-%m-%d %H:%M') $1$WARN" > "$STATUS"; echo "$1$WARN" >&2; }
PROTECTED='^(CLAUDE\.md|\.claude/|standards/|scripts/)'

[ -f "$ROOT/.claude/sync-paused" ] && { log "paused"; exit 0; }
git rev-parse --git-dir >/dev/null 2>&1 || exit 0
# The status file must never be tracked: a tracked, modified status file blocked the switch back to main
# after a rule PR and left a repo on a merged auto/ branch (app-brand_exploration, 30. 11. 2026).
EXCL="$(git rev-parse --git-path info/exclude)"
grep -qxF '.claude/sync-status' "$EXCL" 2>/dev/null || { mkdir -p "$(dirname "$EXCL")"; echo '.claude/sync-status' >> "$EXCL"; }
# A new local-only repo (no origin yet) is left alone: no commits, no branches.
git remote get-url origin >/dev/null 2>&1 || { log "no remote yet, autosync skipped (local only)"; exit 0; }
# A session preparing a PR switched this shared checkout to its own feature branch: leave it alone.
# Committing there put that session's unfinished work into "session notes" commits and parked it on
# auto/*-conflict branches (kuba-claude, 18. 12. 2026, twice). The session commits and merges its PR itself.
CUR="$(git rev-parse --abbrev-ref HEAD)"
case "$CUR" in
  main|master|auto/*|HEAD) ;;
  *) log "SKIPPED: on feature branch $CUR (a session's PR in progress), nothing committed"; exit 0 ;;
esac

if [ -z "$(git status --porcelain)" ]; then
  AHEAD="$(git rev-list --count '@{u}..HEAD' 2>/dev/null || echo 0)"
  [ "$AHEAD" -eq 0 ] && { log "nothing to sync"; exit 0; }
  # Commits another session made by hand (e.g. "Log ...") and had not pushed yet: push them too, do not
  # only report. Reporting without trying gave "FAILED: 1 local commit(s) not pushed" while a manual push
  # worked (osobni, 13. 12. 2026).
  BRANCH="$(git rev-parse --abbrev-ref HEAD)"
  if git pull -q --rebase 2>/dev/null && git push -q 2>/dev/null; then log "pushed $AHEAD earlier local commit(s) to $BRANCH"; exit 0; fi
  git rebase --abort 2>/dev/null
  log "FAILED: $AHEAD local commit(s) not pushed (pull or push failed)"; exit 2
fi

git add -A
if git diff --cached | grep -E -q '(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|(^|[^A-Za-z0-9])sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|xox[baprs]-[A-Za-z0-9-]{10,})'; then
  git reset -q
  log "BLOCKED: possible secret in diff, nothing committed"
  exit 2
fi
# NDA client name in kuba-claude knowledge or memory (audit 15. 12. 2026): only the one line in
# memory/projekty.md may name it; paths like prace/klient B/ stay allowed.
if [ "$(basename "$(git rev-parse --show-toplevel)")" = "kuba-claude" ] && \
   git diff --cached -U0 -- memory knowledge ':!memory/projekty.md' | grep '^+' | grep -v '^+++' \
   | grep -i -E -q '(^|[^/a-z_-])klient B([^/a-z_-]|$)'; then
  git reset -q
  log "BLOCKED: NDA client name in memory/ or knowledge/ (write 'klient B'), nothing committed"
  exit 2
fi

BRANCH="$(git rev-parse --abbrev-ref HEAD)"
STAMP="$(date '+%Y-%m-%d-%H%M')"
REPO_URL="$(git remote get-url origin | sed -E 's#\.git$##; s#^git@github.com:#https://github.com/#')"

# Switch branch even when other sessions left files modified in the meantime: park them in a stash,
# switch, and put them back (Kuba 15. 12. 2026: twice stuck on auto/ branches, client-klient B and kuba-claude).
switch_back() {
  if git switch -q "$1" 2>/dev/null; then return 0; fi
  git stash push -q -u -m "autosync $STAMP: other sessions' edits" 2>/dev/null || return 1
  if ! git switch -q "$1"; then git stash pop -q 2>/dev/null; return 1; fi
  if ! git stash pop -q 2>/dev/null; then
    git reset -q --hard  # never leave conflict markers in another session's files; its edits stay in the stash
    WARN=" (WARN: other sessions' edits left in git stash, pop conflicted: git stash pop)"
  fi
  return 0
}

# Rule changes on main go through a PR
if [ "$BRANCH" = "main" ] && git diff --cached --name-only | grep -E -q "$PROTECTED"; then
  TARGET="auto/$STAMP"
  git switch -q -c "$TARGET"
  git commit -q -m "Autosync $STAMP: rule changes for review" || { log "FAILED: commit"; exit 2; }
  git push -q -u origin "$TARGET" 2>/dev/null || { log "FAILED: push $TARGET, commit is local only"; exit 2; }
  URL=""
  command -v gh >/dev/null 2>&1 && URL="$(gh pr create --head "$TARGET" --base main --title "Autosync $STAMP: rule changes" --body "Changes to CLAUDE.md, .claude, standards or scripts. Merge = approve." 2>/dev/null)"
  # Kuba 26. 11. 2026: Claude merges its own rule PRs right away. Exception: anything touching a safeguard
  # (settings with deny rules or hooks, this script with the secret scan) stays open for Kuba.
  MERGED=""
  if [ -n "$URL" ] && ! git diff --name-only main "$TARGET" | grep -qE '(^|/)\.claude/settings[^/]*\.json$|(^|/)scripts/autosync\.sh$'; then
    gh pr merge "$URL" --squash --delete-branch >/dev/null 2>&1 && MERGED=1
  fi
  # Merged: move local main to the merged commit first, so its tree already matches and edits carry over.
  if [ -n "$MERGED" ] && git fetch -q origin main 2>/dev/null && git merge-base --is-ancestor main origin/main 2>/dev/null; then
    git update-ref refs/heads/main origin/main
  fi
  switch_back main || { log "FAILED: stuck on $TARGET, could not switch back to main (${URL:-no PR})"; exit 2; }
  if [ -n "$MERGED" ]; then git pull -q --rebase 2>/dev/null; log "rule changes merged: $URL"; exit 0; fi
  log "rule changes on $TARGET for review: ${URL:-$REPO_URL/compare/main...$TARGET}"
  exit 0
fi

git commit -q -m "Autosync $STAMP: session notes" || { log "FAILED: commit"; exit 2; }
# Catch up with remote before pushing; on conflict, park the work on a branch
if ! git pull -q --rebase origin "$BRANCH" 2>/dev/null; then
  git rebase --abort 2>/dev/null
  TARGET="auto/$STAMP-conflict"
  git switch -q -c "$TARGET" && git push -q -u origin "$TARGET" 2>/dev/null
  PUSHED=$?
  switch_back "$BRANCH" || { log "FAILED: stuck on $TARGET, could not switch back to $BRANCH"; exit 2; }
  [ "$PUSHED" -ne 0 ] && { log "FAILED: conflict with remote, work only local on $TARGET"; exit 2; }
  log "FAILED: conflict with remote, work parked on $TARGET: $REPO_URL/compare/$BRANCH...$TARGET"
  exit 2
fi
git push -q origin "$BRANCH" 2>/dev/null || { log "FAILED: push $BRANCH, commit is local only"; exit 2; }
log "pushed to $BRANCH"
exit 0
