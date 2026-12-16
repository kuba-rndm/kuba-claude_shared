#!/bin/bash
# RUN THIS instead of calling any browser binary for renders, screenshots, PDFs or --dump-dom:
#   bash ~/ja/git/kuba-claude/scripts/headless.sh [chrome flags...] <url>
# It uses Playwright's chrome-headless-shell (never Kuba's Brave, Chrome or Safari), a throwaway
# profile deleted at exit, and flags that keep it away from the macOS keychain, so no password or
# Safe Storage dialog and no Dock icon appears. Batch many shots in one Playwright browser instead
# of calling this in a loop when there are more than a few.
set -euo pipefail
BIN=$(ls -d "$HOME"/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell 2>/dev/null | sort -V | tail -1 || true)
if [ -z "$BIN" ]; then
  echo "headless.sh: chrome-headless-shell missing, run: npx playwright install chromium-headless-shell" >&2
  exit 2
fi
PROF=$(mktemp -d -t headless-prof)
trap 'rm -rf "$PROF"' EXIT
# --use-mock-keychain and --password-store=basic: never ask the keychain; own profile: no Safe Storage key
"$BIN" --headless --use-mock-keychain --password-store=basic --user-data-dir="$PROF" \
  --no-first-run --no-default-browser-check --disable-gpu "$@"
