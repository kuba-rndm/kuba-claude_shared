---
tema: Fáze brand projektu, role, brány
zdroj: claude/05 sekce 6 (syntéza oficiálních zdrojů Claude Design, brand-studio skillu a Kubova zadání)
jistota: střední (fáze a brány jsou syntéza, start hypotézami místo workshopu Kuba použil u dvou klientů; tabulku přepsat po prvním dokončeném brand projektu)
aktualizovano: 2026-12-15
---

# Fáze brand projektu

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Princip: Kuba je kurátor, autor big idea a finálního craftu. Claude dodává šíři, rešerši, systematizaci a aplikaci.

| # | Fáze | Kuba | Claude | Kde | Výstup v repu klienta |
|---|---|---|---|---|---|
| 0 | Založení (do 30 min) | zadání, podklady | `workflows/novy-klient.md`, skill `zakladani-projektu` | Claude Code | `brief.md`, `brand-context.md` (kostra) |
| 1 | Ponoření | rozhovor s klientem (první schůzka: `kickoff.md`), hledá "proč" | čte vše, inventura, audit stávající značky (`.claude/skills/brand-studio/references/brand-audit.md`), hlas zákazníka (`knowledge/branding/hlas-zakaznika.md`), rozpory, rešerše, kandidáti insightu ([web], [od Kuby], [hypotéza]) | Claude Code / chat | `brand-context.md`, `open-questions.md` |
| 2 | Ideace (big idea) | nejdřív 3 až 5 vlastních semínek offline, pak kurátoruje. Finální věta je jeho. | 15 až 20 hrubých směrů po jedné větě, aspoň 3 odvážné, oponuje | chat / Claude Code | 2 až 3 teritoria jako `proposed` v `docs/decisions/` |
| 3 | Vizuální explorace | skici na papír, moodboard, výběr | 10 variant jednoho klíčového kusu, wireframy, remix | Claude Design, image modely | odkazy v `LINKS.md` |
| 4 | Cizelování | značka, logotyp, typografie, poslední míle | kritika po pokusu, diakritika, zátěžový test | Figma, papír | rozhodnutí v `docs/decisions/` |
| 5 | Systematizace | diktuje 5 až 10 měkkých pravidel, schvaluje | `DESIGN.md`, manuál, design systém v Claude Design, audit | Claude Code + Claude Design | `DESIGN.md` |
| 6 | Předání | finální kontrola, case do portfolia | balík, case study (vstup, výstup, metrika, jedno selhání) | Docs, Slides | `LINKS.md`, obecná poučení a pasti do `kuba-claude` |

Na začátku projektu i nového problému projdi `knowledge/napady.md`: nápad, který sedí, nabídni jednou větou. Dlouhá práce bez Kuby (přes noc, „jeď dokud to není dobré“) v kterékoli fázi: `workflows/smycka-na-projektu.md`. V každé fázi platí `standards/kvalita-prace.md`: cíl fáze pochopit dřív než vyrábět, odevzdávat hotové a sám zkontrolované.

## Brány
- Z 2 do 3 jen se zapsanou větou big idea (od Kuby).
- Z 3 do 5 jen s jedním vybraným směrem. DESIGN.md ani design systém dřív nevznikají.
- Strategie podepsaná klientem (shrnutí do 48 h po hypotézové schůzce, `start-spoluprace.md`, Start bez workshopu) dřív, než začne vizuál.

## Na konci každé session
1. Nová rozhodnutí jako soubory v `docs/decisions/`, aktualizuj `open-questions.md` a `LINKS.md`.
2. Obecné poučení (bez klientských dat) navrhni do `knowledge/`, past do `knowledge/pasti.md`.
3. Commit a push (autosync, běžné zápisy bez schvalování).
