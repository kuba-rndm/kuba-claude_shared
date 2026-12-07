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
- Stránka začíná větou, která říká, co z obsahu plyne („Rezerva vydrží 4,2 měsíce“), ne nadpisem typu „Přehled financí“.
- Stránky pro klienty jsou v brandu klienta, ne v kitu.

## Vlastní vzhled
**Teď v chatu (asi 3 minuty):** zeptej se klikacími otázkami na náladu (klidná, hravá, technická, redakční), písmo (ukaž 3 dvojice jako ukázku textu), barvu (3 palety jako proužky) a jednu referenci (web nebo značku, která se mu líbí: napiš, co z ní brát a co ne). Pak napiš `vzhled/vlastni.css` ve stejné struktuře jako ostatní kity a ukaž ukázkovou stránku ve všech čtyřech blocích (titulek, dlaždice, graf, karta).

**10minutový dotazník:** postav stránku na jednu obrazovku ve stejné mechanice jako `dotaznik.html` (každá volba ukazuje, jak vypadá; velký náhled; vše jde změnit):
1. Nálada: 6 hotových ukázkových stránek v různém duchu, hodnocení × ♥ 🤷 přímo pod každou.
2. Písmo: 6 dvojic titulek + text na stejném obsahu.
3. Barva: 6 palet jako proužky a jako dlaždice s číslem.
4. Detaily: rohy (ostré, jemné, kulaté), linky vs karty, zvýraznění (podtržení, zvýrazňovač, rámeček, barva textu).
5. Hustota: vzdušné, střední, husté na stejném dashboardu.
6. Reference: pole na odkaz nebo screenshot a co se mu na něm líbí.
Z odpovědí slož 2 až 3 kandidáty na kit, ukaž je vedle sebe na stejném obsahu a vítěze ulož jako `vzhled/vlastni.css`. Vybrané je jen výchozí bod: uživatel může cokoli komentovat normálně v chatu.
