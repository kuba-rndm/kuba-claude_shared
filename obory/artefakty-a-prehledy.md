# Artifacts and overviews

Entry page for Kuba's own dashboards and tools: Headquarters, fronta ke schválení, Úkoly, Peníze, přehled úkolů a odměn, přehled systému.

## Principles
- **Design system.** Every artifact for Kuba himself follows the current design system Kuba × Claude ((soukromý artefakt)): read its `project/README.md` before building or changing one; no new layouts, no pills, badges or coloured text. The dashboards link to each other.
- **fronta ke schválení** ((soukromý artefakt), collection `queue/items`): anything Kuba must see, confirm or approve that can wait (a mail text, meeting note, decision, hours, a yes or no question with your recommendation, a know-how candidate, a document to check) goes as one card; in chat one line and the link. Card fields, states and the přehled úkolů a odměn count: `memory/projekty/fronta ke schválení.md`. Read the result back before acting: `schvaleno` go on, `upravit` work in `komentar`, `zamitnuto` do not; then set `stav: zpracovano`. Approving a card is never a yes to send anything outside. Every choice shows what is chosen (image, full sentence, outline) and one line of difference.
- **Headquarters** ((soukromý artefakt), source `osobni/`) lists what is current, so Kuba finds every link. When a session creates or materially updates something he opens (artifact, doc, canvas, Slides, live page), upsert one row in `vystupy/items`, doc id = artifact id or a stable slug: `{projekt, nazev, url, stav, den, poradi, oblast: prace|osobni|system, faze: priprava|odeslano, verze: [{nazev, url, den}]}`; delete rows that stopped being current. Also there: Top 10 (`top/items`, `{oblast, poradi 1 to 5, text, due, pozn, url}`), project next steps (`projekty/items`, doc id = project in lowercase, `{projekt, dalsi: [..], den}`, refreshed by the daily main session and by any session that changes a next step), shopping (`nakup/items`, `{skupina, text, poradi, pozn, hotovo}`) and gifts (`darky/items`), written right away by any session.
- **Data paths:** ArtifactData takes `data artefaktu`; the db tools need Kuba's id from `db_whoami` (`data/users/<id>/<collection>`).
- **Older dokument ke kontrole doc** ((soukromý artefakt)): items stay `neschváleno` until the morning přehled úkolů a odměn run moves them into fronta ke schválení; new items go to the app.
- End a message about a new or updated artifact with the clickable link; when he asks for a document, open it and give the link.

## Key documents
| Document | Summary |
|---|---|
| design system Kuba × Claude, `project/README.md` | the look of every artifact for Kuba |

## Further sources
| Source | When | Recommendation |
|---|---|---|
| `knowledge/claude-workflow/Artefakty a nástroje, technické poznatky.md` | technical limits of artifacts | building or debugging an artifact |
| `obory/design.md` | visual craft | redesigns |
