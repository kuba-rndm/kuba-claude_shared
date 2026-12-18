# Tasks, calendar, reminders

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Entry page for anything Kuba has to do, attend or be reminded of. Record these without being asked.

## Principles
- **One task list:** `osobni/` (source of truth, Obsidian Tasks syntax), mirrored in the artifact úkolník (soukromý artefakt). When work produces a task, waiting-on or decision, write it to both at once: the markdown line, then save the artifact items as one file (`db_list` of `data/users/<tvoje-id>/board/items`, limit 1000, the output as returned or the persisted tool-result file), run `python3 osobni/scripts/ukoly.py sync <file>` (when the result came back inline, run `ukoly.py sync --z-transcriptu` right after the db_list: it reads it from the session's transcript) and send the printed writes in one batch. Where git is out of reach, write to the artifact only; the next sync brings it to git.
- **Úkoly Doc:** a second mirror, the Claude Doc Úkoly (soukromý artefakt) by category (rules in `obory/artefakty-a-prehledy.md`, Mirrored Claude Docs); when you add a task, refresh its category list too.
- **Artifact data from any session:** path rule in `obory/artefakty-a-prehledy.md` (Data paths); write right away, never leave it for the evening sync.
- **Calendar** (Google Calendar connector, primary calendar): meetings, hard deadlines and important reminders Kuba wants, at most one event per thing, never a repeating series. A deadline is an all-day event, a meeting a timed one; one-line description with the repo path or link; always `notificationLevel: NONE`. Confidential meetings get `visibility: private`; shared plans stay default. Search first, never duplicate. Never delete, invite or edit others' events (core Safeguards).
- **Important reminder test:** it belongs in the calendar when missing the fixed date has a money, legal, client or job consequence (e.g. an insurance or tax payment due, a contract or offer deadline a client waits for, a job application closing); a self-set or soft task date stays a task.
- **Hard deadlines also nag:** events notify nothing (`notificationLevel: NONE`), so every hard deadline in the calendar also gets a `pripominky.py pridej` reminder for the morning of the day before.
- **Nagging lives in the sessions:** a timed reminder ("ask me at 9:10 whether I sent X") goes to `python3 scripts/pripominky.py pridej` (sessions ask, at most every 30 minutes) and, if there is one, a message to the running main session. A scheduled-task push alone never reaches him while his terminal is active. What can be verified (a questionnaire filled, a mail sent), verify and report with the next step instead of asking.
- **Meetings:** when one comes up, even in passing, ask once when and with whom if unclear, add a prep task for the day before, and a reminder about an hour after it ends ("Jak dopadla schůzka s X? Máš zápis?").
- **Planning:** read the primary; other people's shared calendars only when he asks.
- Open idea (Kuba, 10. 12. 2026): Apple Reminders with two-way sync to the task list; not built, there is no Reminders connector yet.

## Key documents
| Document | Summary |
|---|---|
| `workflows/sber-a-pripominani.md` | how things are collected and how reminding works |
| `osobni/` | the task list itself |
| scripts/pripominky.py (není v kopii) | timed reminders (`pridej`, `hotovo`) |

## Further sources
| Source | When | Recommendation |
|---|---|---|
| `obory/artefakty-a-prehledy.md` | Top 10, project next steps, shopping and gifts cards | when a task belongs on Headquarters |
| `osobni/` | the month log with Kuba's time | when something is decided or solved |
