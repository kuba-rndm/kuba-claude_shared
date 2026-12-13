# System and sessions

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Entry page for repos, logs, sessions, models, hooks, routines, skills and sync.

## Principles
- **Sessions and context.** One task per session; context is the main token cost, since every step re-reads the conversation. Start side sessions `fresh` with a complete brief (decisions, open reminders and tasks, Kuba's recent comments on the topic, so he never repeats himself); `fork` only while the conversation is short. Big reading, research and critics go to subagents. Around 500 to 800 thousand tokens, finish a meaningful step or leave the work cleanly logged, write the LOG and continue in a fresh session with a handover brief that you start yourself and only announce; Kuba gets a copyable prompt only for the daily main session (the hook `kontext-hlidac.py` reminds you). Auto-compact stays at 1M (`autoCompactWindow: 1000000` in `~/.claude/settings.json`; never lower it, set it back if it shows less).
- **Models.** The main steering session runs on the top default model (now Opus 5.5) and decides the model for what it delegates: first-layer side sessions get Opus unless the work is purely reading or mechanical; reading, search and mechanical subagents and deeper sessions get Sonnet or Haiku. Fable has its own weekly limit: use it when the work needs it, freely in the last day before the reset, sparingly right after it.
- **Top output first, saving second.** Saving cuts waste (re-read history, needless forks, duplicate work), never the context, checks, variants or reminders the output needs. If a budget would make the output worse, say so and do the work.
- **Daily rhythm.** One main steering session per day, each topic deep in its own fresh side session. New work goes only to today's sessions; yesterday's work continues in a fresh session briefed with the LOG, never in a session nested under an earlier day. The morning main session may still reach into yesterday's sessions to check what is done, where the sources are and that everything is up to date, and to finish a task the laptop closing interrupted; it starts no new task or work there. The next main session is never started from a main or nested session: give Kuba a copyable prompt.
- **Logs.** The project `LOG.md` from the first step (the project's `LOG.md` in its folder (template `templates/project/LOG.md`) prints or creates it: shared client repo → `prace/<client>/LOG.md`, other repo → `<repo>/LOG.md`, own project without a repo → `osobni/`, the system → `LOG.md`, never inside a public repo). Everything Kuba deals with also gets one line in `osobni/` with ⏱ his own time. Hooks remind at start and block at Stop when this session changed files after its last LOG write.
- **Sync.** A SessionEnd hook runs `scripts/autosync.sh` (secret scan, commit, routine writes to main, rule changes to a PR). In cloud sessions with several repos and in project threads hooks do not run: run autosync yourself right after every change. If `.claude/sync-status` says FAILED or BLOCKED, tell Kuba first.
- **Phone and cloud.** Kuba steers from his phone through the standing cloud session `Mobil`. Any cloud session that changes something sends today's main session on the Mac one line: what changed and where.
- **Masters and installs.** This repo is the master for skills, agents and routines; Claude Code reads skills from the repo (installed as symlinks in `~/.claude/skills`), no `.skill` packages. An installed scheduled task points to its master in `routines/`; the registry check reports drift. A changed claude.ai routine prompt still has to be updated there: tell Kuba.
- **Rule lifecycle.** Sessions log a rule's visible use and outcome in `memory/pravidla-pouziti.md`; the evening steward reviews it on Mondays and Thursdays and moves rules up or down by cost of breaking, generality and evidence, aiming for a short top of the truly crucial (`workflows/zivotni-cyklus-pravidel.md`). A whole-git audit on Fable (end of week or the last day before the Fable reset, a fresh session) complements it: it checks structure, duplicates and the shared copy, not single rules; findings feed the next review.
- **The shared copy.** Friends read `<github-ucet>/kuba-claude_shared` (public), rebuilt by scripts/export-sdileni.py (není v kopii) every Friday; never edit the copy by hand, and keep writing here as if it could be shared.

## Key documents
| Document | Summary |
|---|---|
| `workflows/zmena-struktury.md` | what to register when the structure changes |
| `workflows/zivotni-cyklus-pravidel.md` | how rules, traps and patterns go up and down: usage log, review twice a week, three marks |
| `routines/README.md` | all scheduled tasks and routines with their masters |
| `knowledge/pasti/system-a-nastroje.md` | traps in autosync, git, scheduled tasks, canvases, browser, agents |
| `knowledge/claude-workflow/Modely, effort, prompty a kontext.md` | models, effort, prompts and context costs |

## Further sources
| Source | When | Recommendation |
|---|---|---|
| `standards/skilly.md`, skill `making-skills` | building or fixing a skill | before touching a skill |
| `workflows/dlouhy-autonomni-beh.md`, `templates/stav-behu.md` | long autonomous runs | long runs |
| `workflows/git-root-router.md` | sessions opened at `<workspace>` | routing |
| knowledge/claude-workflow/Jak funguje naše nastavení.md (není v kopii) | how the whole setup works | onboarding a new idea |
