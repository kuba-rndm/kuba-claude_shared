---
tema: Nezávislá kontrola výstupů agenty (kontrola s kanárkem, Creator/Critic smyčka)
zdroj: Vault inbox (FVE klient 5. a 20. 11., Branding 3. 11. 2026), [minulý projekt] noční běh s kritiky (9. 11.)
jistota: vysoká (kontrola s kanárkem), střední (Creator/Critic)
aktualizovano: 2026-11-25
---

# Kontrola agenty

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Kandidát na subagenta v `.claude/agents/` (má reálné případy: našlo veřejné poznámky v decku, vlastníka objektu, statiku).

## A) Závěrečná kontrola s kanárkem (výstup jde ke klientovi)
- Recenzenti jsou čerství agenti (general-purpose, nikdy fork), práci neviděli. Každý má roli a personu:
  - **Technik**: čísla, fyzika, návody.
  - **Majitel nebo zákazník**: rozumí tomu? Předloží to? Co mu chybí k rozhodnutí?
  - **Řemeslo**: design a copy.
- Rychlý režim (úvodní výstup): Technik + Majitel. Plný (jde ke klientovi, nový segment): všichni tři.
- **Kanárek**: v kopii pro recenzenty změň jedno klíčové číslo. Kdo ho nenajde, jede znovu s ostřejším briefem.
- Recenzent dostane: roli, objekt v jedné větě, cesty k renderu (PNG pro všechny, zdroj a data jen Technik a Řemeslo), povinné otázky, jednotný výstup (tabulka: priorita, kde, nález).
- Kolo 1 paralelně (2 až 3 minuty). Hned opravit vše, co není obchodní rozhodnutí člověka. Kolo 2: autor sám ověří opravy proti tabulce z kola 1. Třetí kolo ne.
- Jednou na verzi, nikdy na draft. Report: "Kontrola: N nálezů, opraveno X, zamítnuto Y (proč), na tobě Z" a seznam Z po řádku.

## B) Creator/Critic smyčka (tvorba po kusech, např. pravidlové slidy manuálu)
- Creator navrhne obsah a specifikaci. Na každý výstup a kolo jeden čerstvý Critic, jen čte, vidí kritéria, existující pravidla, screenshot a metadata, nikdy uvažování Creatora. Brief: `templates/prompts/critic-brief.md`.
- Opravují se jen námitky, max 2 kola, pak Kuba. Všechno jako kopie, originál zůstává.
- Loop log vedle výstupu: čtenáři, námitky, co se aplikovalo, co zůstává, metrika (vzneseno, aplikováno, otevřeno). Čísla bez zdroje [PROPOSAL].
- Případ: 23 námitek, 17 aplikováno, Kuba chtěl totéž na dalších 13 slidů.
- Past: kritik vymýšlí taky (`knowledge/pasti.md`). Jeho opravy kontroluj proti pravidlům a nalezený vzorec hledej ve všech výstupech.

## C) Kritici nad textovým dumpem decku (vysoká, sestavu šesti kritiků určil Kuba)
- Skript vytáhne všechny texty po rámech s node id do jednoho souboru. Šest read-only subagentů (copy a strategie, design, content, odborník na obor, brand systémy, adresát), nevidí se navzájem.
- Výstup: skóre, max 8 oprav s node id a doslovnou copy, nejlepší a nejhorší slide, verdikt. Sloučit podle hlasů a dopadu, rozhodovat proti pravidlům a Kubovým rozhodnutím, ne hlasováním. Skóre mezi koly srovnávat jen při stejném panelu.

## D) Druhý model jako oponent textů (vysoká, Kuba schválil)
- PDF druhému modelu ve třech dotazech: celek, řádek po řádku, sloučené opravy kritiků. Odpovědi celé uložit.
- ACCEPT: chyba, rozpor, nejasný pokyn, nemotorná angličtina. REJECT: vkus, hype, vymyšlená fakta, věci proti rozhodnutému, artefakty PDF. OPEN: může rozhodnout jen Kuba. Případ: 27 přijato, 30 zamítnuto.
- Z PDF se špatně čtou glyfy (÷, ®, ligatury): každý „překlep“ ověřit ve zdroji.

## Doplněk 28. 11. 2026
- Vedle kanárka (podstrčená chyba, kterou musí najít) dej i **čistý vzorek**: schválený výstup, který má projít. Kdo ho shodí, je přísný bez důvodu.
- Šum kritika měř podle toho, co Kuba s nálezy udělal (přijal, zamítl). Anthropic dává přednost jednomu vyladěnému recenzentovi ve více kolech před velkým panelem; panel šesti kritiků (C) jen tam, kde opravdu jde o různé pohledy, a nálezy nechat odhlasovat.
