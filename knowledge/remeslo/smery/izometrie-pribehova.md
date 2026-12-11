---
tema: Izometrie (dobře udělaná vs clip art), kurátorovaný směr s ověřeným promptem
zdroj: katalog `../ilustrace-styly.md` (styl 19), vlastní generování Gemini 3.1 Flash Image přes Figmu 28. a 29. 11. 2026
jistota: střední (prompt ověřený jedním generováním na testovacím námětu, na zakázce nevyzkoušeno)
aktualizovano: 2026-11-30
---

# Izometrie (dobře udělaná vs clip art)

**Look v jedné větě:** rovnoběžná projekce bez úběžníku, mřížka 30°, stejné měřítko všude; dobrá izometrie má hustý vlastní obsah (město klienta, skutečné procesy), drobné příběhy a humor, clip art má šedomodré servery a lidi u notebooků.
**Co komunikuje:** přehled, systém, „celý svět na jedné ploše“.
**Kdy ano / kdy ne:** mapa, infografika, wimmelbild, explainer, kampaň s detailem; ne jako generický obrázek k SaaS (zákaz v `designing-visuals`).
**Ukázka (vygenerovaná):** (soukromý Figma soubor) autorů:** Rod Hunt, izometrické město pro reklamní kampaň (https://rodhunt.com/expansive-cityscape-advertising-campaign-illustration) [ověřeno ve vyhledávání]; DKNG, kurz izometrie (https://www.skillshare.com/en/classes/3D-Illustration-Creating-Isometric-Designs-in-Adobe-Illustrator/413873071) [ověřeno ve vyhledávání]; Folio, izometrické ilustrace (https://folioart.co.uk/illustration/style/isometric/) [ověřeno ve vyhledávání].

## Prompt (ověřený)
```
isometric illustration on a 30 degree grid, no vanishing point, dense scene of [CLIENT'S REAL PLACES AND PROCESSES], many small story moments, flat colours with one consistent light direction, no floating icons. Subject: [SUBJECT AND ACTION]. Square composition. No text, no letters, no logos, no watermark.
```
Model: Gemini 3.1 Flash Image (Nano Banana rodina), 1:1. Pravidla promptu: `.claude/skills/nano-banana-prompting/SKILL.md`. Když je v námětu obchod nebo kavárna, dopsat „the sign is blank“.

## Úpravy na značku
Scéna vždy ze skutečných míst a procesů klienta, malé příběhy uvnitř. Nikdy servery, notebooky a plovoucí ikony. Technická obrysová varianta: `../../../templates/prompts/izometricky-vykres.md`.

## Výroba bez AI looku
Illustrator s izometrickou mřížkou (DKNG kurz), Blender s ortografickou kamerou. Obsah inventarizovat ze skutečného světa klienta dřív, než se kreslí.

## Známé chyby a pojistky
porušená projekce (část v perspektivě), budovy se slévají, generické tech předměty.

## Historie
- 28. až 29. 11. 2026: ukázka v sadě 50 stylů, vybráno Claudem mezi nejlepší (Kuba: „ulož ty nejlepší“). Na zakázce zatím nepoužito.
