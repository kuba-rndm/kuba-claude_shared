# Knowledge: rozcestník

| Složka | Co | Původ |
|---|---|---|
| `branding/` | značka, identita, claimy, nabídky, rešerše, zdroje (PDF) | git + vault 20 Práce/Branding |
| `prace/` | workflow zakázky, nabídky a decky, pasti z AI práce, reference kampaní | vault 20 Práce |
| `uceni/` | AI education playbook, hra a odměny, principy rozvoje, lessons learned, plán 30 dní, radar | vault 30 Učení |
| `nastroje/` | backlog nástrojů, AI prompty, design, motion, Obsidian | vault 40 Nástroje |
| `claude-workflow/` | report /insights 29. 11. 2026 a co z něj plyne, výpisky z Anthropicu 11/2026 (`Claude Code dokumentace, výpisky`, `Anthropic blog a engineering, výpisky`, `claude.ai nápověda a novinky, výpisky`), cíl systému a mezery (`Cíl systému.md`), popis celého nastavení ke sdílení (`Jak funguje naše nastavení.md`), git, designové studio konvence, prostředí, Claude setup, modely, lekce power userů (studie Anthropic), paměť agentů, skilly (přehled, poučení), doména, pošta a hosting webů (`domeny-a-hosting.md`) | git + vault 40 Nástroje/Claude |
| `remeslo/` | knihovna řemesla: best practices po médiích (motion, 3D, malba a tradiční média) a kurátorované art directions v `smery/` | git (28. 11. 2026) |
| `vypisky/` | výpisky z rešerší, profilů a záložek (knihovna příkladů a návodů, ne Vault inbox); každou neděli se ověřené třídí do stálých složek; rejstřík `vypisky/README.md` (řádek na soubor a kdy se hodí) | vault 00 Inbox, rešerše 11/2026 |
| `reference/` | knihovna referencí z Kubových záložek a lajků: portfolia a profily, AI design nástroje a postupy, inspirace a zajímavosti, obecné poznatky; krabice s nářadím, ne default, plní ji Strýček | X, IG, Threads, YouTube (7. 12. 2026) |
| `z-praxe-apple-notes/` | výběr nejlepšího know-how z Kubových Apple Notes 2015 až 2026 (vedení týmu, brief, nabídky, strategie, produkce, gastro); zatím neschválené návrhy, ne standardy | Apple Notes (4. 12. 2026) |
| `pasti.md`, `napady.md` | pasti, nevyzkoušené nápady | git |

**V koncích, nebo hledáš něco niche?** Celý pelmel ze starých poznámek: `osobni/` (7 souborů, rozcestník v README) a `index-poznamek.csv` (soukromé repo).

Kopie skillů z vaultu (40 Nástroje/Claude/Skilly/<skill>/) se nepřenášely: master je `.claude/skills/`.

## K sloučení (překryvy po přenosu z vaultu 25. 11. 2026)
Stejné téma ve dvou souborech. Při sloučení nechat jeden, druhý smazat, odkazy opravit.
| Vault | Git |
|---|---|
| `prace/Pasti z AI práce na zakázkách.md` | `pasti.md` |
| `prace/Workflow zakázky s AI, postupy a checklisty.md` | `../workflows/prace-na-zakazce.md`, `../workflows/kontrola-agenty.md` |
| `prace/Nabídky a decky, pravidla a struktury.md` | `branding/nabidky-a-prezentace.md`, `../standards/vystupy-ke-klientovi.md` |
| `claude-workflow/Artefakty a nástroje, technické poznatky.md` | `claude-workflow/nastroje-a-prostredi.md` |
| `claude-workflow/Skilly/Stavba a testování skillů, poučení.md` | `../standards/skilly.md` |
| `nastroje/AI prompty/Prompt *.md` (5 promptů) | `../templates/prompts/` |
| `vypisky/Spolupráce s Kubou, vzorce z projektů (k potvrzení).md` | `../standards/spoluprace-s-kubou.md` |
| `uceni/Plán 30 dní a 8 agentů.md` | `../.claude/agents/README.md` |
| `branding/Rešerše branding design marketing 2026-10.md`, `claude-workflow/Claude pro brand design.md` | zdroj destilátů v `branding/` (nechat jako zdroj) |
