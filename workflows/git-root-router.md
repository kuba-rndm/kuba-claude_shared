# Router for the git workspace root (`<workspace>`)

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Imported by git/CLAUDE.md (není v kopii) when a Claude Code session opens the whole `git` folder. Kuba dumps anything here; your job is to find where it belongs, work there, and keep the repos consistent. Instructions in English, talk to Kuba in Czech (rules in `CLAUDE.md`).

## At session start
1. Read `CLAUDE.md` and `memory/projekty.md` (which project lives where, status, next step).
2. Read the SessionStart output of scripts/check-registry.sh (není v kopii) (also in `<workspace>/.claude/registry-status`). Any line there is fixed first, following `workflows/zmena-struktury.md`. For anything on claude.ai (artifacts, docs, routines) look in prace/claude-inventar.md (není v kopii) first. Then `ls` the root: every folder with `.git` is a repo. A repo missing in `projekty.md` → add a row. A row pointing to a repo that is not cloned here → tell Kuba the clone command (`git clone https://github.com/<github-ucet>/<repo>`).
3. In each repo you are going to touch: `git pull --rebase` first (other sessions and the cloud push too). If `.claude/sync-status` says FAILED or BLOCKED, tell Kuba before anything else.
4. As soon as you know the project, before changing anything: the project's `LOG.md` in its folder (template `templates/project/LOG.md`) gives that project's `LOG.md` (creates it from the template if missing); read "Stav teď" and write the first entry. Update it at every decision, before compaction and at the end (rule: `CLAUDE.md`, How to work 5). The SessionStart, UserPromptSubmit and Stop hooks remind you; do it even where hooks do not run.

## Routing every request
- Work first: if the request is system or knowledge work and another session is doing client or project work in the same repo, keep off its files, let its changes win any conflict, and tell Kuba in one line (`CLAUDE.md`, Autonomy and quality, point 0).
- To find where something lives, read the hub map first: _mapa/Kuba × Claude.md (není v kopii) → the project hub (`<repo>/_mapa/<Project>.md`) → its topic hub. Each line has a one-line description. List folders only when the map does not answer it.
- Decide which project the request is about: client name, alias, topic, files. If two fit and the cost of a wrong guess is real, ask one short question.
- Before working, read that repo's `CLAUDE.md` and `docs/decisions/`. Work from inside that repo, not from the root.
- A mixed dump (notes from a call, a list of to-dos, links) → split by destination, then say in two or three lines what went where.

## Where things go
- Only this client → that client repo (`brief.md`, `brand-context.md`, `docs/decisions/`, `docs/schuzky/`, `open-questions.md`, `LINKS.md`).
- Helps on another client too → `kuba-claude` (`knowledge/`, `workflows/`, `templates/`); traps → `knowledge/pasti.md`.
- Changing state of a project → `memory/projekty.md` and the client repo's `CLAUDE.md` (Current phase, Next step) or the status file it points to (client-fve-klient: `docs/stav.md`). Keep the two in sync.
- A client repo that is shared or prepared for sharing (its `CLAUDE.md` says so) → Kuba's hours, billing, scope negotiation, meeting prep and private notes go to the private repo `<github-ucet>/prace`, folder `<client>/`, never to the shared repo. `git pull --rebase` there first; commit and push with autosync.
- An email or message text for Kuba to send → the Claude Doc s maily (rule in `obory/maily-a-zpravy.md`).
- A task, reminder or waiting-on for Kuba → `osobni/` and the úkolník artifact together (rule in `obory/ukoly-kalendar-pripominky.md`).
- Personal and private → `osobni` (the old Obsidian vault is a read-only backup), never `kuba-claude` or a client repo.
- Never copy one client's material into another client's repo or into `kuba-claude`. Some clients are under NDA.
- Money in projects (`standards/penize-v-projektech.md`): Kuba's prices, rates, hours, estimates and internal budgets → `prace/<client>/docs/ceny.md` (with date and source), never into a client repo or `kuba-claude`. The client's own price lists (or Claude's working estimate list built from their examples, marked non-binding), approved budgets for Kuba's work and work reports → the client repo. Never mix the two. Client contracts, sensitive ones too → `prace/<client>/smlouvy/`; personal and family contracts → `osobni/`; Kuba's ID scans and signature → `osobni/` (all private repos, nothing local only, Kuba 1. 12. 2026). Either way add the record to `prace/<client>/smlouvy/README.md` (date, place, two sentences incl. amount). Details: prace/CLAUDE.md (není v kopii). Passwords and access data → no repo, no file in this workspace.

- Every write is processed, not dumped: cleaned up, placed on purpose, linked, and checked for meta know-how, traps, skill fixes, reminders or tasks (rule in `CLAUDE.md`, How to work 8).

## Cross-checks (cheap, do them when you touch a project)
- `projekty.md` row vs the repo's `CLAUDE.md` engagement section: same phase, same next step, same date.
- New decision mentioned in chat but missing in `docs/decisions/` → write it.
- Deadlines in `brief.md` vs what Kuba just said → flag a conflict, do not silently overwrite.

## New project
No repo yet → follow `workflows/novy-klient.md` (Kuba creates the empty GitHub repo, you fill it from `templates/client-repo/`).
Which entry point when:
- claude.ai project package with pricing → skill `zakladani-projektu`
- git repo setup → `workflows/novy-klient.md`
- first meeting → `workflows/kickoff.md` (outputs go to `prace/<client>/` until the client repo exists)
- meeting notes, log, next steps → skill `running-projects`

## Structure changes
New repo, renamed path, new skill, scheduled task or dashboard → `workflows/zmena-struktury.md`, in the same session. Repos created elsewhere (another session, the cloud) are caught by the SessionStart check.

## Keep this router current
When the way repos are organized changes (new repo type, new folder, renamed path), update this file in `kuba-claude` and commit. Do not edit git/CLAUDE.md (není v kopii) for that, it only imports this file.

## At session end
For every repo with changes: run `bash ../kuba-claude/scripts/autosync.sh` from inside that repo (the root SessionEnd hook does this when it fires; check `.claude/sync-status` in each repo and report failures). The root `git` folder is not a repo: never `git init` it.
