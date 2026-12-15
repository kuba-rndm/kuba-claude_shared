# Projects and clients

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Entry page for brand projects, new clients and leads, meetings, project sources and decisions. For a larger job run the skill `brief-z-podkladu` and save its brief in the project.

## Principles
- **Where things live.** Only this client → its repo (`brief.md`, `brand-context.md`, `docs/decisions/`, `docs/schuzky/`, `open-questions.md`, `LINKS.md`). Helps another client too → `kuba-claude` (`knowledge/`, `standards/`, `workflows/`). Kuba's internal notes about a client (hours, scope negotiation, meeting prep, pre-clean versions) → the private repo `prace/<client>/`, so client repos can be shared. Never copy one client's material into another client's repo; NDA clients stay generic outside their repo.
- **Before proposing:** read the client repo's `CLAUDE.md` and `docs/decisions/`; what was decided is not proposed again. Check the current version of an artifact (read the live one) before building on it.
- **Facts about the client** only from the client or real sources; anything else is marked as an example, unknowns as XY with how to verify (usually a question at the next meeting).
- **Sources** follow `standards/podklady.md`: main text sources saved verbatim as dated snapshots in `podklady/`; interactive artifacts, Docs, Figma and binaries only linked. Kotlíky and AI research are inspiration, not truth.
- **Meetings:** when a meeting comes up, even in passing, set up prep and the follow-up reminder (`obory/ukoly-kalendar-pripominky.md`); the session that gets the notes processes decisions, tasks, waiting-ons and the next step.
- **State stays in sync:** the project's row in `memory/projekty.md` and the repo's `CLAUDE.md` (phase, next step, date) say the same.
- **A questionnaire for a client saves answers online before its link exists for Kuba.** Answers go to a table automatically and continuously (each answered step saved, one row per respondent updated in place, no send button needed; Apps Script and a sheet, results view with a key), one test run end to end, test row deleted; a questionnaire that keeps answers only in the browser is not deliverable.
- **Approved stays locked.** What Kuba approved or praised is locked in briefs for critics; they fix inside it.

## Key documents
| Document | Summary |
|---|---|
| skill `running-projects` | notes, meetings, log, roadmap, which document when |
| `workflows/brand-projekt-faze.md` | phases of a brand project |
| `workflows/kickoff.md` | first meeting with a new client: prep, questions, what to record |
| `standards/podklady.md` | how project sources are saved so git works alone |
| `standards/decisions.md` | how decisions are written |

## Further sources
| Source | When | Recommendation |
|---|---|---|
| `workflows/novy-klient.md`, skill `zakladani-projektu` | new client repo, claude.ai project package | at setup |
| `workflows/novy-lead.md`, `workflows/start-spoluprace.md` | new lead, start of a collaboration | early phase |
| `workflows/prace-na-zakazce.md` | work on a client job | during a job |
| `workflows/smycka-na-projektu.md` | long loops of creator and critic | long or looping project work |
| `standards/vystupy-ke-klientovi.md` | client deliverables | before delivery |
| `memory/projekty.md` | registry of projects and repos | to find a project |
| `workflows/git-root-router.md` | routing a dump from `<workspace>` | sessions opened at the root |
| `workflows/dilna-napady.md`, `workflows/je-to-hodne-casu.md` | Kuba's own ideas and products (apps, side projects) | sparring an idea; before starting a product, the six questions go / park / stop |
