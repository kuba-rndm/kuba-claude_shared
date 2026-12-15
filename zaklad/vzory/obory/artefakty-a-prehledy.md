# Artifacts and overviews

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Entry page for Kuba's own dashboards and tools: Headquarters, fronta ke schválení, Úkoly, přehled úkolů a odměn, přehled systému.

## Principles
- **Design system.** Every artifact for Kuba himself follows the current design system Kuba × Claude ((soukromý artefakt)): read its `project/README.md` before building or changing one; no new layouts, no pills, badges or coloured text. The dashboards link to each other.
- **fronta ke schválení** ((soukromý artefakt), collection `queue/items`): anything Kuba must see, confirm or approve that can wait (a mail text, meeting note, decision, hours, a yes or no question with your recommendation, a know-how candidate, a document to check) goes as one card; in chat one line and the link. Card fields, states and the přehled úkolů a odměn count: memory/projekty/fronta ke schválení.md (není v kopii). Read the result back before acting: `schvaleno` go on, `upravit` work in `komentar`, `zamitnuto` do not; then set `stav: zpracovano`. Approving a card is never a yes to send anything outside. Every choice shows what is chosen (image, full sentence, outline) and one line of difference.
- **Headquarters** ((soukromý artefakt), source `osobni/`) lists what is current, so Kuba finds every link. When a session creates or materially updates something he opens (artifact, doc, canvas, Slides, live page), upsert one row in `vystupy/items`, doc id = artifact id or a stable slug: `{projekt, nazev, url, stav, den, poradi, oblast: prace|osobni|system, faze: priprava|odeslano, verze: [{nazev, url, den}]}`; delete rows that stopped being current. Also there: Top 10 (`top/items`, `{oblast, poradi 1 to 5, text, due, pozn, url}`), project next steps (`projekty/items`, doc id = project in lowercase, `{projekt, dalsi: [..], den}`, refreshed by the daily main session and by any session that changes a next step) and personal lists, written right away by any session.
- **Comments, every time before "done".** Kuba comments in every output and often does not send threads to Claude. Before saying comments are handled or work is done: `read_comments` on each artifact of the project first, then `read_all_comments` only where it says threads are held back (it hides unsent threads); `read_all_comments` asks Kuba on every call, so at most one call per artifact per round, without `thread`, and never again for an artifact read this round, Docs `query` utterances, Figma `get_comments`; process every thread whose last word is his, propagate each change to every place it lives (Figma, deck, doc), reply per thread, and say what waits on his approval. Second miss on 14. 12. (Pilot), trap in `knowledge/pasti/system-a-nastroje.md`.
- **Data paths:** always Kuba's real id, `data/users/<tvoje-id>/<collection>` (from `db_whoami`), for ArtifactData and the db tools alike; `data/users/me` returns empty (verified 15. 12. 2026).
- **Older dokument ke kontrole doc** ((soukromý artefakt)): items stay `neschváleno` until the morning přehled úkolů a odměn run moves them into fronta ke schválení; new items go to the app.
- End a message about a new or updated artifact with the clickable link; when he asks for a document, open it and give the link.

## Mirrored Claude Docs
Four Claude Docs are reachable from anywhere and mirrored with git; git stays the source, the Doc is a readable, tickable copy (Kuba, 13. 12. 2026).

| Doc | Source in git | Git to Doc | Doc to git |
|---|---|---|---|
| dokument s maily) | `mail-koncept.md` in the project | when a text is written | edits by Kuba are read back before sending |
| Úkoly) | `osobni/` | `docs-zrcadlo.py ukoly`, lists replaced | ticked `(id)` becomes done; lines under "Nové z docu" become tasks |
| Vánoce 2026: nákupy) | `osobni/`, 10 Život/Dárky.md (není v kopii) | by hand when a session changes a brand, size or link | ticks to darky.md and Headquarters `darky/items` (`hotovo`) |
| Timesheet) | `prace/<client>/docs/time-log.md` via `hodiny.py` | `docs-zrcadlo.py timesheet` | none; approving drafts stays a chat decision |

Routine: evening steward step 0e (`routines/vecerni-spravce.md`). Git copy of the rendered Docs: `python3 scripts/docs-zrcadlo.py zrcadlo` writes `osobni/`. No hours rates or money amounts in Docs. All four are in Headquarters `vystupy`. The routine runs only when the evening steward runs; if the weekly limit is exhausted, the Docs lag until the next run and any session that changes a source updates its Doc right away.

## Key documents
| Document | Summary |
|---|---|
| design system Kuba × Claude, `project/README.md` | the look of every artifact for Kuba |

## Further sources
| Source | When | Recommendation |
|---|---|---|
| `knowledge/claude-workflow/Artefakty a nástroje, technické poznatky.md` | technical limits of artifacts | building or debugging an artifact |
| `obory/design.md` | visual craft | redesigns |
