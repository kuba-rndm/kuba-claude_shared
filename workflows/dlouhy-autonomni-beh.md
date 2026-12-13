---
tema: Paměťový soubor pro dlouhý (noční) běh
zdroj: Vault inbox, sběr 25. 11. 2026 (Branding, noční běh 9. až 10. 11. 2026)
jistota: vysoká (o podrobné průběžné poznámky si Kuba řekl)
aktualizovano: 2026-11-25
---

# Dlouhý autonomní běh

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Tvorba a kritika na projektu ve smyčce (brand, claim, deck, manuál): `workflows/smycka-na-projektu.md`. Tady jsou pravidla stavového souboru, která platí pro každý dlouhý běh.

Na začátku pracovní soubor s hlavičkou „If context was compressed: READ THIS FIRST, then continue at NEXT STEPS“ a sekcemi:
0 STATUS (po každém kroku, čas, NEXT STEPS) · 1 nástroje a ID (soubor, session, styly, subagenti) · 2 mapa stránky s ID · 3 zdroje, na které se nesahá · 4 rozhodnuté předem · 5 rozhodnutí běhu (co, proč, alternativa) · 6 až 9 kritiči, rizika, k ověření, skóre.
- Rozpočet: kritiči max 300 slov, editace dávkovat, max 5 screenshotů na volání.
- **Ověřený stav místo tvrzení:** do STATUS jde jen krok ověřený čtením souboru, renderem, výstupem skriptu nebo `git diff`. Co neprošlo, jde do „Důkazy selhání“ a hotové není. Kostra: `templates/stav-behu.md`.
- **Povinný poslední řádek** `Další: pokračuj | hotovo | blokováno | otázka`. Hotovo jen s odkazem na ověření.
- **Strop opakování:** stejný krok selže dvakrát, dál se nezkouší. Zapíše se jako `### Na zítra` v logu nebo úkol s důkazem, otázkou a doporučením.
- **Velké dávky** (tisíce fotek, souborů, řádků): seznam položek se stavem `čeká | hotovo | neprošlo`, pokračuje se od první čekající. Každé kolo malé a ohraničené.
- **Plánovaná úloha** na konci zapíše lísteček `<workspace>/.claude/routine-status/<název>`: `RRRR-MM-DD HH:MM OK|FAILED|BLOCKED <jedna věta>`. Hlídač při startu ohlásí selhání nebo rutinu, která neběžela.
- Konec: „co má udělat další běh, v pořadí“. Rozhodnutí číslovat, u novějšího souboru napsat „kde se liší, platí tohle“.
