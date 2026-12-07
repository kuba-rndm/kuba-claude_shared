---
tema: Podklady projektů: co se ukládá do gitu, co jen odkazem a jak se eviduje
zdroj: Kuba, 26. 11. 2026 ("git co nejvíce nezávislý, texťák v md chci mít i v gitu"); zkušenost z e-shop s výživou (bývalý zaměstnavatel) (kotlík a log jen na claude.ai, originály v Downloads)
jistota: vysoká (pravidlo), střední (kolik toho stačí brát)
aktualizovano: 2026-11-26
---

# Podklady projektů

Cíl: git musí fungovat sám. Nová session bez claude.ai, Drivu a Downloads má z repa poznat, z čeho projekt vychází, a hlavní texty přečíst.

## Tři druhy podkladů

| Druh | Příklad | Do gitu |
|---|---|---|
| Text (md, txt, text dokumentu nebo artefaktu) | pracovní kontext, kotlík, log, syntéza, research, soubory z knowledgebase claude.ai projektu, zadání | **ano, celý snímek** (když je hlavní a stále relevantní) |
| Interaktivní věci | interaktivní artefakty, Claude Docs, Figma, prototypy | jen odkaz v soupisu, plus krátký výtah, když nese rozhodnutí |
| Binární a velké originály | loga .ai, zip, prezentace, videa, fotky | ne, jen odkaz a kde leží; výjimky: hotová PDF manuálu (`manual/`), malá finální loga v SVG |

## Výběr: ne všechno
Projdi všechny zdroje (soupis) a s každým udělej jedno ze tří:
- **Hlavní a stále relevantní** (rozhodnutí, kontext značky, strategie, research, kotlík, log, pracovní postup): celý snímek.
- **Zastaralé, iterativní, překonané** (starší verze, drafty, plány, evaluace): nezahazovat. Projít a vytáhnout do jednoho souboru `podklady/vytah-ze-starsich-podkladu.md` tři sekce: `## Stále platí` (co ještě není v gitu), `## Výslovně zamítnuto nebo zakázáno` (zamítnuté směry, výslovná ne, kdo a kdy), `## Zajímavé detaily` (nuance, zdůvodnění, čísla se zdrojem). Každý řádek končí zdrojem v závorce. Zamítnuté je stejně cenné jako platné: brání tomu, aby se nápad vrátil.
- **Čisté vizuální výstupy** (explainery, storyboardy, galerie, výkresy, nabídky): jen odkaz.

## Snímek
- Soubor `podklady/RRRR-MM-DD <název>.md`. Nahoře frontmatter:
  ```
  zdroj: <odkaz nebo cesta k originálu>
  typ: kotlík | log | kontext | research | syntéza | zadání | knowledgebase | jiné
  snimek: RRRR-MM-DD
  jistota: vysoká | střední | nízká
  ```
- Obsah doslova, bez úprav (jen převod do markdownu). Vlastní komentář nepatří do snímku, patří do výtahů (`brand-context.md`, `facts.md`, decisions).
- **Kotlíky, brainstormy, research od AI:** pod frontmatter řádek `> Kotlík: zdroj inspirace, ne pravdy. Fakta a rozhodnutí platí jen z decisions, brand-context a od klienta.` a `jistota: nízká`.
- Originál se změnil: nový snímek s novým datem, starý zůstává (historie).
- **Snímek není zpracování.** Když podklad obsahuje zápis ze schůzky, rozhodnutí, úkoly nebo nový termín, zpracuj ho hned při ukládání: zápis do `docs/schuzky/` (sdílené repo: čistá verze bez interních věcí), rozhodnutí do `docs/decisions/`, otevřené body, úkoly do Kubova seznamu, „Next step“ v CLAUDE.md projektu, `LOG.md` a `memory/projekty.md`. (Případ: zápis z studio interiérů 25. 11. ležel dva dny jen jako snímek.)

## Kam
- Smí to vidět klient (jeho vlastní podklady, veřejné texty): `client-<x>/podklady/`.
- Interní (kotlíky, logy, research, pracovní kontext, cokoli s interními čísly, lidmi, cenami): `prace/<x>/podklady/`. Ve sporu sem.
- Projekt bez repa: `osobni/`.
- Nikdy do `kuba-claude` (obecné poučení z podkladů ano, bez jmen a čísel).

## Soupis
`podklady/README.md` ve stejném repu: jedna tabulka, všechny zdroje včetně těch, co se neukládají.

| Zdroj | Typ | Datum | Kde leží | Stav |
|---|---|---|---|---|

Stav: `snímek <soubor>` · `výtah v <soubor>` (i `vytah-ze-starsich-podkladu.md`) · `jen odkaz` · `přeskočeno: <proč>` · `nečteno`. Sdílené repo má v soupisu jen to, co smí klient vidět; zbytek je v soupisu v `prace`.

## Kdo to drží
- Nový projekt a každý přenos (skill `harvesting-know-how`, `templates/prenos-z-konverzace.md`): soupis a snímky hned.
- Večerní správce porovná artefakty projektu v `prace/claude-inventar.md` se soupisem a chybějící doplní jako `nečteno`.
- Soubory z knowledgebase claude.ai projektu nejsou z Claude Code vidět: přenáší se promptem `templates/prompts/export-podkladu.md` spuštěným v tom projektu.
