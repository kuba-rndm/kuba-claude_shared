#!/usr/bin/env python3
"""PreToolUse hook on Bash: stop automation from launching Kuba's own browsers.

Why (16. 12. 2026): sessions rendered screenshots with the installed Brave or Chrome, which flashed
windows in the Dock and once asked for the keychain. The rule in obory/system-a-sessions.md was not
enough, because sessions started before it never read it.

Blocks (exit 2, the message goes back to Claude) a Bash command that
  - runs the binary inside Brave Browser.app, Google Chrome.app, Safari.app, Firefox.app or Arc.app,
  - runs `open -a <one of those browsers>`,
  - sets Playwright or Puppeteer `executablePath` / `channel` to one of them,
and the same inside a script file the command runs (bash x.sh, sh x.sh, ./x.sh, python x.py,
node x.mjs / x.js), read up to SCRIPT_MAX bytes. Not covered: scripts that call other scripts,
code built at run time. Read-only commands (grep, ps, cat ...) are never blocked.
Escape hatch, only after Kuba's explicit yes in chat: put `# kuba-ano-prohlizec` in the command.
Installed globally from templates/global/settings.json.
"""
import json, os, re, shlex, sys

BROWSERS = r"(?:Brave Browser|Google Chrome|Google Chrome Canary|Safari|Firefox|Arc)"
PATTERNS = [
    re.compile(BROWSERS + r"\.app/Contents/MacOS", re.I),
    re.compile(r"\bopen\s+(?:-\w+\s+)*-a\s+[\"']?" + BROWSERS, re.I),
    re.compile(r"executablePath\s*[:=].{0,80}" + BROWSERS, re.I),
    re.compile(r"channel\s*[:=]\s*[\"'](?:chrome|msedge|chrome-beta)[\"']", re.I),
]
READ_ONLY = {"grep", "rg", "egrep", "pgrep", "ps", "cat", "sed", "awk", "head", "tail", "less", "wc", "git", "ls", "find", "echo", "kill", "pkill"}
SCRIPT_EXT = (".sh", ".py", ".mjs", ".js", ".cjs", ".ts", ".zsh", ".bash")
SCRIPT_MAX = 200_000   # bytes read per script file
ESCAPE = "# kuba-ano-prohlizec"
MESSAGE = ("Blocked: this would launch Kuba's own browser (Brave, Chrome, Safari...) for automation; it flashes "
           "windows in the Dock and can ask for the keychain. Render with `bash ~/ja/git/kuba-claude/scripts/headless.sh "
           "<flags> <url>` (Playwright chrome-headless-shell, throwaway profile, mock keychain) or one Playwright "
           "browser per batch: `chromium.launch(headless=True, args=['--use-mock-keychain','--password-store=basic'])`. "
           "Rule: kuba-claude/obory/system-a-sessions.md, Using Kuba's computer. Only if Kuba said yes in chat: add "
           f"`{ESCAPE}` to the command.")


def hits(text):
    return any(p.search(text) for p in PATTERNS)


def scripts_in(cmd, cwd):
    try:
        words = shlex.split(cmd, comments=False, posix=True)
    except ValueError:
        words = cmd.split()
    for w in words:
        if w.endswith(SCRIPT_EXT):
            p = os.path.expanduser(w)
            if not os.path.isabs(p):
                p = os.path.join(cwd, p)
            if os.path.isfile(p):
                yield p


def check(cmd, cwd):
    if ESCAPE in cmd:
        return False
    segments = re.split(r"&&|\|\||;|\||\n", cmd)
    for seg in segments:
        first = seg.strip().split(" ", 1)[0] if seg.strip() else ""
        if os.path.basename(first) in READ_ONLY:
            continue
        if hits(seg):
            return True
    for path in scripts_in(cmd, cwd):
        try:
            with open(path, encoding="utf-8", errors="ignore") as f:
                if hits(f.read(SCRIPT_MAX)):
                    return True
        except OSError:
            pass
    return False


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    if data.get("tool_name") != "Bash":
        return 0
    cmd = (data.get("tool_input") or {}).get("command") or ""
    if check(cmd, data.get("cwd") or os.getcwd()):
        print(MESSAGE, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
