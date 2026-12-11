---
tema: Git repo jako knowledgebase pro Claude
zdroj: Claude Code docs (memory, skills, projects, plugin marketplaces), Thoughtworks Radar 4/2026, Karpathy LLM Wiki gist, praktici (Claudesidian, odakin/claude-config, dev.to); rešerše claude/18 (23. 11. 2026)
jistota: vysoká (oficiální docs), střední (praxe komunity), nízká až střední (doporučené délky CLAUDE.md)
aktualizovano: 2026-11-24
---

# Git jako knowledgebase

## Vzory
1. **Vault = repo = pracovní složka**: markdown, git jako záloha, sync a "zpět".
2. **LLM Wiki (Karpathy)**: `raw/` zdroje (neměnné), `wiki/` udržuje LLM, `CLAUDE.md` schéma. Operace ingest, query, lint.
3. **Hub repo + repa klientů**: tohle repo. Konvence a metodika centrálně, specifika v repu klienta.
4. **Skilly a pluginy přes git marketplace**: `.claude-plugin/marketplace.json`. Kubovy skilly zatím zůstávají v účtu (Claude Code je stahuje do `~/.claude/skills/synced/`).
5. **Život jako repo**: osobní, sem nepatří.

## Pravidla, která drží
- Tenký `CLAUDE.md` jako rozcestník, znalost v tematických souborech čtených na vyžádání.
- `@importy` nešetří kontext: importované soubory se načtou celé (oficiální docs).
- Praktici: CLAUDE.md pod 150 řádků, někteří 60. Není to oficiální limit.
- Chyba dvakrát = pravidlo do CLAUDE.md.
- Prořezávat: staré poznámky Claude čte jako aktuální.

## Pasti
- Bloat a protichůdná pravidla.
- Auto memory Claude Code je per stroj, neverzovaná. Co má přežít, patří do repa.
- Knowledge z chatových Claude projektů se do Claude Code nenačte. Přenos ručně (`templates/prenos-z-konverzace.md`).
- Osobní data a klientské obchodní podmínky do repa ne.

- Jedno osobní privátní repo `claude-workspace`, bez kódu, bez submodulů. Firemní repa vede tabulka `docs/repos.md` (repo, cesta, účet, stack, kde začít, kde jsou secrets, stav) a skript `repos-sync.sh` je podle ní klonuje do `projects/` (celé v .gitignore, kolem 11 GB).
- Uvnitř: `CLAUDE.md` jako hot cache, `.claude/rules/` (hlas psaní, coaching, content engine), 3 skilly, 3 agenti, `memory/` (lidé, projekty, glossary, kolem 124 souborů), `clients/` s kondenzovanými poznámkami (zdroj pravdy ClickUp a Drive, transcripty se neukládají).
- Týmové skilly a šablony v samostatném kit repu (kreativní agentura), MCP konektory z claude.ai účtu, ne v souborech.
- **Zápis automaticky:** SessionEnd hook na desktopu volá `autosync.sh`: hledá tokeny v diffu, dožene remote, pushne tokenem správného účtu, výsledek do status souboru, při chybě notifikace a hlášení v další session. Pauza = soubor `.claude/sync-paused`.
- **Aktuálnost:** `projects-index.py` generuje tabulku projektů do CLAUDE.md z frontmatteru, `staleness.py` hlásí soubory po lhůtě.
- **Bezpečnost:** .gitignore + deny pravidla v `.claude/settings.json` (nečíst ani needitovat .env, klíče, credentials; blok `push --force`, `reset --hard`, `clean -fdx`).
- **Co zlobí:** závislost na jednom desktopu (cloud vidí jen pushnuté), sync jen při čistém konci session, doplňování zastaralého obsahu zůstává na člověku, čas na údržbu nezměřený ("organický proces").

## Náš autosync (od 24. 11. 2026, jistota vysoká pro test, střední pro provoz)
- `.claude/settings.json`: deny pravidla (secrets, `push --force`, `reset --hard`, `clean`) a SessionEnd hook na `scripts/autosync.sh` s timeoutem 60 s (výchozí rozpočet SessionEnd je 1,5 s).
- Skript: kontrola tokenů v diffu (blokuje commit), commit. Běžné zápisy rovnou do main (předtím pull --rebase, při konfliktu odloží práci na větev `auto/<datum>-conflict`). Změny pravidel (CLAUDE.md, `.claude/`, `standards/`, `scripts/`) na větev `auto/<datum>` s PR. Kubovo rozhodnutí 24. 11.: běžné zápisy neschvaluje. Pauza `.claude/sync-paused`, stav `.claude/sync-status`.
- Kde hook neběží (Claude Code docs): cloud session s víc repy načte z `.claude/settings.json` jen pluginy, ne hooky ani permissions; vlákna v Claude Code projektech je neberou vůbec. Tam Claude spouští skript sám podle CLAUDE.md. Lokálně (Mac, desktop app) a v cloudu s jedním repem běží.
