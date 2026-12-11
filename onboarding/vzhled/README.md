# Vzhled stránek: kity

Čtyři hotové vzhledy pro stránky, které ti Claude dělá (dashboardy, přehledy, nástroje, dokumenty). Vybíráš je v onboardingu (`onboarding/dotaznik.html`, otázka 7), kdykoli později stačí napsat „přepni vzhled na Výkres“.

| Kit | Soubor | Jak vypadá | Kdy sedí |
|---|---|---|---|
| Zvýrazňovač | `zvyraznovac.css` | krémový papír, serif titulky, žlutý zvýrazňovač pod fakty, jedna barevná dlaždice se stínem | osobní nástroje, přehledy, kde smí být trochu hravosti |
| Čistý | `cisty.css` | bílá, jedno tučné písmo (Inter), vlasové linky, šedé zvýraznění, tečka za titulkem | práce, dokumenty, cokoli střídmého; zjednodušený vzhled původního systému |
| Výkres | `vykres.css` | mřížkový papír, navy inkoust, kóty u čísel, mono popisky, jedna signální oranžová | technické a projektové věci, plány, rozpočty |
| Výchozí | `vychozi.css` | systémové písmo, šedé karty, kulaté rohy, modrý akcent | když ti na vzhledu zatím nezáleží |

## Pro Clauda: jak kit použít
- Volba je v `memory/ja.md` (řádek „Vzhled“). Každá stránka pro uživatele: vlož obsah kitu do `<style>` (nebo přilož soubor), na `<body>` dej `data-kit="<id>"` a stav ze tříd `k-title`, `k-mark` (zvýrazněné slovo titulku), `k-dot`, `k-lead`, `k-section`, `k-tiles`, `k-tile` (`main` pro hlavní číslo), `k-num`, `k-label`, `k-hl`, `k-card`. Barvy grafů z `--c2` až `--c5` a `--accent`.
- Pravidla každého kitu jsou v komentáři na začátku souboru; drž je (jedno natočení, jeden stín, max tři zvýraznění na stránku, jen pod faktem).
- Stránka začíná větou, která říká, co z obsahu plyne („Web spustíme v pátek“), ne nadpisem typu „Stav projektu“.
- Stránky pro klienty jsou v brandu klienta, ne v kitu.

## Vlastní vzhled
**Nejdřív vlastní kit:** má-li uživatel svůj brand kit nebo design systém (claude.ai Design System, Figma knihovna, `brandkit/` nebo manuál v repu), nabídni ho a výběr vzhledu přeskoč (postup v `ONBOARDING.md`, krok 3). Kity tady jsou pro ty, kdo žádný nemají.

**Teď v chatu (asi 3 minuty):** zeptej se klikacími otázkami na náladu (klidná, hravá, technická, redakční), písmo (ukaž 3 dvojice jako ukázku textu), barvu (3 palety jako proužky) a jednu referenci (web nebo značku, která se mu líbí: napiš, co z ní brát a co ne). Pak napiš `vzhled/vlastni.css` ve stejné struktuře jako ostatní kity a ukaž ukázkovou stránku ve všech čtyřech blocích (titulek, dlaždice, graf, karta).

**10minutový dotazník:** `onboarding/vlastni-vzhled.html`, stejná mechanika jako `dotaznik.html` (karta po kartě, každá volba ukazuje, jak vypadá, velký náhled). Hodnotí se × ♥ 🤷 šest nálad, šest dvojic písma a šest palet na stejném obsahu, pak rohy, oddělování obsahu, zvýraznění, hustota a jedna reference. Odpovědi přijdou Claudovi stejně jako u prvního dotazníku (`onboarding-vlastni-vzhled`). Hned po odeslání napiš jednou větou „Díky, mám to, generuju, jak by tvůj vizuál mohl vypadat“ a z ♥ udělej 3 explorace na design plátně (Claude Design; jinde jedna stránka se třemi sloupci). Obsah všech tří je stejný a je o uživateli: profil z kroku 1 a odpovědí prvního dotazníku (kdo je, co dělá, jak spolu pracujete), co z repa využije hned (skilly, postupy, rutiny s jednou větou proč) a první tři kroky. Každá explorace kombinuje jinou náladu, písmo a paletu a ukazuje k tomu: barvy s hex kódy, písmo (titulky, text, popisky), layout na stejném obsahu jako v dotazníku, styl ilustrace a 4 pravidla použití; rohy, oddělování, zvýraznění a hustota podle voleb platí pro všechny tři. Vítěze ulož jako `vzhled/vlastni.css` ve struktuře ostatních kitů. Vybrané je jen výchozí bod: uživatel může cokoli komentovat normálně v chatu.
