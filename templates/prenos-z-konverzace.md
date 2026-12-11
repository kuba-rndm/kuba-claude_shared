# Prompt: přenos konverzace nebo projektu do klientského repa

Vlož do konverzace (nebo projektu), ze které se má knowledge přenést. Výstup zkopíruj do Claude Code session s `kuba-claude` a repem klienta a napiš "rozděl do souborů a commitni".

```
Goal: move everything durable from this conversation (and this project's files, if you can read them) into a set of markdown files for a private git repo `client-<name>`. A fresh Claude session with no access to this chat must be able to continue the work from these files alone.

Read the whole conversation and all project files first. Then output ONE markdown block containing these files, each starting with a line `=== FILE: <path> ===`:

1. `CLAUDE.md`: only the "Engagement" section: client (one line), scope, decider (role only), current phase (0 to 6: founding, immersion, ideation, visual exploration, refinement, systematization, handoff), next step as "when X, then Y", and client-specific rules or constraints. English.
2. `brief.md`: the assignment in the client's words, why now, goals and how success is recognized, scope in and out, deadlines, approvals. Czech.
3. `brand-context.md`: company and offer, category and its codes, customer (segments, situations, the customer's own words), competitors, existing assets (keep / invest / drop guess), positioning, working brand core, tone. Czech.
4. `docs/decisions/nnnn-kebab-title.md`: one file per decision, numbered by date from 0001. Frontmatter `status` (proposed | accepted | superseded), `category` (brand | design | communication | project), `date` (YYYY-MM-DD), `source` (this chat and the date it was said). Body `## Context`, `## Decision`, `## Consequences`, short. Where someone's exact words carry the decision, quote them in Czech with who and when. Plus `docs/decisions/README.md` with an index table (#, decision, date, status, category).
5. `open-questions.md`: table: question, why it matters, who answers, by when, status.
6. `LINKS.md`: frontmatter `project: <slug>`, `audience: internal`; tables "Podklady od klienta" (what, link, note), "Výstupy" (artifacts, docs, Figma, Claude Design: what, link, phase, status), "Komunikace a řízení". Links only, no file contents, no passwords.
7. `hub-lessons.md`: general lessons usable for any client, with all client specifics removed (no names, numbers, products). Format each as "what went wrong → the rule". These go to the hub repo, not the client repo.

Rules:
- Provenance on every claim: [od klienta], [od Kuby], [web], [hypotéza]. Your own past suggestions are NOT decisions. A decision is "accepted" only if Kuba or the client explicitly agreed in this chat; everything else is "proposed", and the file says nobody confirmed it.
- Keep exact wording for claims, names and quotes the client or Kuba approved.
- Leave out: prices, fees, contract terms, invoices, personal details of people (phone, email, private life). Write "[vynecháno: obchodní podmínky]" where they would go.
- No em or en dashes. Ranges in words ("20 až 30").
- If something is unclear or contradictory in the chat, do not resolve it yourself: put it in open-questions.md.
- Do not invent anything to fill a section. An empty section gets "zatím nic".

Before you output, check: (a) every "accepted" decision has a quote or a clear agreement in the chat, (b) nothing from the leave-out list slipped in, (c) next step is concrete. Then end with one Czech line: what you were unsure about, or "bez nejasností".
```
