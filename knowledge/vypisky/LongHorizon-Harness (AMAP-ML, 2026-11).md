---
zdroj: https://github.com/AMAP-ML/LongHorizon-Harness (README a src/lh_harness/manager.py, čteno 27. 11. 2026; arXiv 2608.01964); Anthropic, Effective harnesses for long-running agents (anthropic.com/engineering), kód anthropics/claude-quickstarts/autonomous-coding
jistota: střední (čtené zdroje, nespouštěno; benchmarky jsou autorů)
aktualizovano: 2026-11-27
---

# LongHorizon-Harness

Open-source harness pro agenty, kteří pracují hodiny. Jako backend umí Claude Code. Kuba o něm slyšel, že je dobrý.

## Jak funguje
- **Kola o třech rolích:** Manager, Executor, Auditor. Manager každé kolo znovu naplánuje práci z cíle, ověřeného stavu a důkazů selhání. Executor udělá jeden ohraničený krok v čistém kontextu. Auditor ho nezávisle zkontroluje.
- **Ověřený stav:** do stavu se zapíše jen to, co Auditor přijal. Zamítnuté zůstává jako důkaz selhání.
- **Kompakce kontextu:** neřeší ji, obchází ji. Každá role začíná s prázdnou hlavou a čte jen stavové soubory (cíl, požadavky, ověřený postup, co zbývá).
- **Rozhodnutí o dalším kroku:** plán musí skončit volbou `Next: gui/cli/ask/done/blocked`. Má strop kol a člověk vstoupí při blokaci, otázce nebo opakovaném selhání.

## Co jsme převzali (27. 11. 2026)
- **Ověřený stav místo tvrzení, povinný řádek „Další:“, strop dvou pokusů a seznam položek pro velké dávky:** `templates/stav-behu.md`, `workflows/dlouhy-autonomni-beh.md`, CLAUDE.md bod 6.
- **Lísteček stavu u plánovaných úloh:** `.claude/routine-status/<id>`, hlídí ho scripts/check-registry.sh (není v kopii).
- **Auditor v čistém kontextu u večerního správce:** krok 22.

## Co ne
Nástroj sám neinstalujeme: je to Python s FastAPI a dashboardem a běhy se spouští ručně. Nepřebíráme ani ovládání počítače (computer use), míchání modelů podle rolí ani tři agenty na každou zprávu. Pro jednoho člověka je to zbytečně těžké.
