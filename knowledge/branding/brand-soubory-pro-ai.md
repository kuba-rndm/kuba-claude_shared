---
tema: Jak předat značku AI (machine-readable brand guidelines) a struktura klientského repa
zdroj: předávka manuálu food klienta z Figmy do repa (25. 11. 2026); Frontify (brand guidelines for AI), brand.md (thebrand.md, MIT), VOICE.md (efeoncepro), DESIGN.md (Google Labs), MindStudio (brand context folder), Claude Code docs (memory, skills), UX Planet (design project structure)
jistota: střední (formáty jsou mladé, malé komunity, standard zatím nevyhrál)
aktualizovano: 2026-12-07
---

# Brand soubory pro AI

## Proč
Klasický manuál je PDF pro lidi. AI potřebuje stejná pravidla jako strukturovaný text: jednoznačně, s hodnotami a s důvodem. Analogie: AGENTS.md / CLAUDE.md říká agentovi, jak stavět, brand soubory říkají, jak značka vypadá a mluví.

## Formáty (stav 11/2026)
| Formát | Co pokrývá | Stav | Pro Kubu |
|---|---|---|---|
| DESIGN.md (Google Labs) | vizuál: YAML tokeny + próza, lint | nejrozšířenější, ekosystém (awesome-design-md, Refero) | ano, po schválení identity |
| brand.md | strategie, positioning, osobnost, voice, vizuál v jednom souboru | malý open standard (MIT), plugin pro Claude Code | jako inspirace struktury, ne závazně |
| VOICE.md | copy a tón: lexikon, přesvědčení, publika, omezení podle povrchu, linter | velmi mladé | sledovat, ToV zatím přes plugin brand-voice |
| brand context folder | několik souborů (voice, visual tokens, positioning, ICP) | praxe, bez standardu | ano, jako `brand-context.md` + odkazy |

Jistota: vysoká, že formáty existují. Nízká, že některý vyhraje. Neuzamykat se: obsah psát tak, aby šel převést.

## Pravidla psaní (shoda zdrojů)
- Strukturovaně: nadpisy, pojmenovaná pole, seznamy. Ne odstavce, které schovají pravidlo.
- Hodnoty + důvod. Tokeny dávají přesné hodnoty, próza říká proč a jak.
- Explicitně: AI se drží explicitních pokynů mnohem líp než vágních.
- Názvy souborů, které řeknou obsah dřív, než se otevřou.
- Do's and don'ts s příklady, nejpravděpodobnější chyby.

## Struktura klientského repa (Kubův standard)
```
client-<název>/
  CLAUDE.md            jak pracovat na tomhle klientovi (EN), odkaz na kuba-claude
  brief.md             zadání, cíle, rozsah, termíny, decider
  brand-context.md     co víme o značce: kategorie, zákazník, konkurence, aktiva, positioning
  docs/decisions/      jedno rozhodnutí = jeden soubor (standards/decisions.md)
  open-questions.md    co nevíme, kdo odpoví, do kdy
  DESIGN.md            až po schválení identity
  LINKS.md             kde co je: podklady, výstupy, komunikace (jen odkazy)
```
- Parent-child: obecná metodika v `kuba-claude`, klientská specifika v `client-<název>`. Claude Code skládá CLAUDE.md po stromu složek, ve webové verzi se připojí obě repa do jedné session.
- Velké binární soubory (PDF, fonty, fotky) do gitu jen výjimečně (Git LFS), jinak odkaz na Drive nebo Figmu.
- Ceny, smlouvy a osobní údaje do repa nedávat. Zůstávají u Kuby.

## Z manuálu ve Figmě do repa (praxe, případ: e-shop s výživou (bývalý zaměstnavatel))
Když hotový manuál žije ve Figmě a AI s ním má dál pracovat:
- Figma zůstává master pro vizuál, do repa jde text. Texty slidů číst skriptem z konkrétní pracovní stránky a sekce, s datem a verzí; obrázky a ukázky se nepřevádí, jen PDF exporty do `manual/`.
- Rozpad podle použití: `brand-context.md` (jádro, strategie, nabídka, publikum, role), `copy.md` (hlas, zakázaná slova, přepisy, kanály, prodej), `design.md` (kódy, logo, písmo, barva, grid s tabulkou formátů, layouty, obraz a AI), `facts.md` (registr faktů se zdrojem a datem čtení).
- Věty z manuálu nechat v původním jazyce, shrnutí česky. Lidi jen rolí. Interní čísla, plány a nepublikovaný výzkum nepřevádět, zůstávají v soukromých artefaktech.
- Rozpory nalezené při čtení (verze na coveru, poznámky, které už neplatí, AI obrázek proti pravidlu) nepřepisovat potichu: do `open-questions.md` s vlastníkem.
- Rozhodnutí z historie stavby zapsat do `docs/decisions/` i s tím, co čím bylo nahrazeno („osm bloků, nahrazeno čtyřmi kódy“).

## V praxi jiných studií (reference, 12/2026)
- Baked dává ke každé značce `DESIGN.md`, `BRAND.md` a jeden Claude skill vedle log a fontů („píšu guidelines dvakrát: pro lidi a pro AI“); AmirMušić staví z brandbooku paměť agenta a plánované rešerše obsahu. Položky a co z nich brát: `../reference/ai-design-nastroje-a-postupy.md`, vzorec 3 v `../reference/poznatky.md`.
