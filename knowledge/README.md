# Knowledge: rozcestník

Každá složka má `README.md` s řádkem na poznámku (soubor a `tema`).

| Složka | Co | Původ |
|---|---|---|
| `branding/` | značka, identita, claimy, nabídky, rešerše, zdroje (PDF) | git + vault 20 Práce/Branding |
| `prace/` | agentní běh s kritiky, reference kampaní | vault 20 Práce |
| `uceni/` | AI education playbook, hra a odměny, principy rozvoje, lessons learned, radar | vault 30 Učení |
| `nastroje/` | backlog nástrojů, AI prompty, design, motion, Obsidian, třídění fotek | vault 40 Nástroje |
| `remeslo/` | knihovna řemesla: best practices po médiích (motion, 3D, malba a tradiční média) a kurátorované art directions v `smery/` | git (28. 11. 2026) |
| `vypisky/` | výpisky z rešerší, profilů a záložek (knihovna příkladů a návodů, ne Vault inbox); každou neděli se ověřené třídí do stálých složek; rejstřík `vypisky/README.md` (řádek na soubor a kdy se hodí) | vault 00 Inbox, rešerše 11/2026 |
| `reference/` | knihovna referencí z Kubových záložek a lajků: portfolia a profily, AI design nástroje a postupy, inspirace a zajímavosti, obecné poznatky; krabice s nářadím, ne default, plní ji Strýček | X, IG, Threads, YouTube (7. 12. 2026) |
| `z-praxe-apple-notes/` | výběr nejlepšího know-how z Kubových Apple Notes 2015 až 2026 (vedení týmu, brief, nabídky, strategie, produkce, gastro); zatím neschválené návrhy, ne standardy | Apple Notes (4. 12. 2026) |
| `pasti.md`, `pasti/`, `napady.md` | obecné pasti, oborové pasti, nevyzkoušené nápady | git |
| `_archiv/` | sloučené vaultové kopie (15. 12. 2026), nečte se | vault |


Kopie skillů z vaultu (40 Nástroje/Claude/Skilly/<skill>/) se nepřenášely: master je `.claude/skills/`.

## K sloučení
Vaultové překryvy z 25. 11. 2026 jsou sloučené (15. 12. 2026): unikátní obsah je v gitové poznámce, původní kopie v `_archiv/`; 5 promptů z `nastroje/AI prompty/` je jen v `../templates/prompts/`. Zbývá:
| Vault | Git |
|---|---|
| vypisky/Spolupráce s Kubou, vzorce z projektů (k potvrzení).md (není v kopii) | `../standards/spoluprace-s-kubou.md` (chybějící vzorce čekají na Kubovo ano) |
| `branding/Rešerše branding design marketing 2026-10.md`, `claude-workflow/Claude pro brand design.md` | zdroj destilátů v `branding/` (nechat jako zdroj) |
