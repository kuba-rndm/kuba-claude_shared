---
nazev: Vault inbox → kuba-claude
kdy: neděle 19:37, Europe/Prague (před pondělním review)
kde: Claude Code cloud session s repem <github-ucet>/kuba-claude (jen jedno repo, aby běžel hook)
vstup: Claude Doc Vault inbox ((soukromý artefakt))
vystup: commity do kuba-claude main (běžné), PR pro změny pravidel
stav: aktivní (scheduled task "Vault inbox do kuba-claude", první běh 29. 11. 2026)
zpracovano_do: 2026-12-01 (Tab 1: všechny záznamy s datem do 1. 12. 2026 včetně jsou v gitu; záložky projektů viz inbox-zpracovano.md)
---

Goal: move new entries from Kuba's Vault inbox doc into this repo, so every project can read them from git.

1. Read `CLAUDE.md`, `knowledge/branding/README.md`, `knowledge/pasti.md` and `routines/inbox-do-gitu.md` (the `zpracovano_do` date).
2. Read the Vault inbox doc, all tabs (each project harvests into its own tab). In "Tab 1" take only entries dated after `zpracovano_do`. In project tabs the date is when the thing happened, not when it was written, so ignore the date there: take every entry whose heading is not listed in `routines/inbox-zpracovano.md`. Skip working records with target "nevím". Skip the tab **Zákulisí** completely: it holds Kuba's prices and offers and is processed by the evening steward on the Mac into prace, never into this repo. In all tabs skip any whose heading already says "→ git". Harvest skill entries already follow the format in `.claude/skills/harvesting-know-how/references/format.md`.
3. For each entry decide the target, using the entry's "Cíl v gitu" as a hint: `knowledge/pasti.md` (format "co se pokazilo → pravidlo"), `knowledge/branding/<topic>.md`, `knowledge/claude-workflow/`, `knowledge/napady.md`, `workflows/`, `templates/prompts/`, `standards/` or `.claude/skills/` (these two only as a proposal in a PR). Merge duplicates, update existing notes instead of adding contradicting ones, keep frontmatter zdroj, jistota, aktualizovano.
4. No client data: replace client names with a type ("FVE klient"), drop prices, contracts, people.
5. Update `zpracovano_do` in this file to the newest processed date. Add the processed project tab headings to `routines/inbox-zpracovano.md` (create it, one heading per line under the tab name). Do not edit the doc itself.
6. Run `scripts/autosync.sh` before you finish (routine writes go to main, rule changes to a PR).
7. Report in Czech, max 5 lines: how many entries, where they went, what you skipped and why, link to any PR.
