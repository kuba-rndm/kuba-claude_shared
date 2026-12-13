---
tema: Velký brand manuál ve Figmě (verzování, úpravy hotového decku, předání)
zdroj: Vault inbox, sběr 25. 11. 2026 (Branding, 5. až 25. 11. 2026)
jistota: vysoká, výjimky u bodu
aktualizovano: 2026-11-25
---

# Manuál ve Figmě

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Technika skriptů: `knowledge/claude-workflow/figma-mcp.md`. Obsah manuálu: `knowledge/branding/brand-manual.md`.

## Verzování v jednom souboru
- Čtyři role stránek: oficiální (jen publikované kopie) · pracovní X+1 (nejnovější decky, imagery, rozdělané; Kubovo pravidlo) · archiv (nic se nemaže) · export (jedna sekce v pořadí čtení, jedno PDF).
- Publikace: zkopírovat decky na oficiální, přejmenovat stránky, verzi na coverech, staré do archivu. Po změně decku opravit i rámy v exportu.
- Skripty hledají stránku podle ID, ne podle názvu.
- Sekce v archivu nese v názvu stav (published, superseded, replaced, taken out), datum, čas a důvod v závorce. Historie se pak čte jen z názvů.

## Úprava hotového decku
1. Nový kus je klon nahrazovaného, mění se jen obrázek a texty. Fakta jen z fotky obalu nebo registru, co chybí, zapsat jako díru.
2. Kontrola skriptem: 0 textů bez vazby na proměnnou fontu, nic mimo rám, žádné překryvy. Screenshot každého změněného slidu.
3. Nahrazené do archivu („replaced <datum>“), u obrázků kopie dlaždice před výměnou.
4. Na konci logu seznam změněných slidů pro kopii na oficiální stránku.
- **Změna stylu:** test na jednom slidu, verdikt, kandidáti skriptem, Kuba vybere, až pak roll-out. (Kuba schválil)
- **Před předáním člověku** (střední, jen návrh Clauda): skript na překryvy, text mimo rám, hranaté placeholdery, „render“ a „[photo]“, rozdíly krátké a plné verze. Ať člověk řeší obsah.

## Předání neúplného manuálu (Kuba schválil)
- Slide k dodělání nese velký červený řádek vpravo nahoře: „To finish and check: @jméno“, „To write: @jméno“. Pod slidem červená poznámka, první věta pro vlastníka.
- Chybějící část jako TBD slide s vlastníkem a odkazem, co platí do té doby. Značky zůstávají i v PDF.
