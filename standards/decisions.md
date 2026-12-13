# Standard: rozhodnutí (decisions)

Převzato ze designové studio standardu (designove-studio-ai `docs/decisions/README.md`, odkazuje na designove-studio-internal/services/decisions-structure.md (není v kopii)), upraveno pro sólo praxi.

## Kde
`docs/decisions/` v repu klienta (i v `kuba-claude` pro rozhodnutí o vlastní praxi). V README té složky index.

## Soubor
- Jedno rozhodnutí = jeden soubor `nnnn-kebab-nazev.md`, číslo podle data. Čísla se nikdy znovu nepoužívají ani nepřečíslují.
- Frontmatter:
  ```
  ---
  status: proposed | accepted | superseded | deprecated
  category: brand | design | communication | project
  date: RRRR-MM-DD
  source: <odkud: schůzka a datum, e-mail, Claude session a datum>
  ---
  ```
- Tělo: `## Context`, `## Decision`, `## Consequences`. Krátce.

## Pravidla
- Zrušené rozhodnutí soubor nemaže: status `superseded` a odkaz na rozhodnutí, které ho nahradilo.
- Když rozhodnutí nesou něčí přesná slova, cituj je v původním jazyce, s kým a kdy.
- Co nikdo nepotvrdil, zůstává `proposed` a soubor to říká. Návrh od Clauda není rozhodnutí.
- Rozhodnutí z Claude session: zdroj = session a datum, Kubova slova citovaná.
- Postup, úkoly a termíny do repa nepatří (ty jsou v ClickUp nebo jinde). Repo drží trvalá rozhodnutí; soubory v `docs/schuzky/` jsou jen záznam toho dne.

## Kategorie
**brand** positioning, strategie, jméno · **design** identita, vizuál, typografie, layout · **communication** copy, slova, tón, claimy · **project** rozsah a proces.

## Proč
Rozhodnutí dohledatelné k okamžiku, kdy vzniklo, je hlavní obrana proti designu komisí a proti Claudovi, který by jinak navrhoval znovu, co už je uzavřené.
