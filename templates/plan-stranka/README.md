# Plán jako stránka

Šablona `plan.html`: plán nebo zadání jako jedna interaktivní stránka. Čtenář (Kuba, klient) otevírá tvrzení, u rozhodnutí nechá doporučení nebo zvolí jinak, připíše poznámku a tlačítkem Odpovědět zkopíruje jednu odpověď v markdownu. Neotevřené tvrzení se nebere jako souhlas. Inspirace: skill html-plan (Thariq Shihipar, `knowledge/vypisky/X trq212, výpisky (2026-11-30).md`), přepsané pro brand a projekty česky.

## Kdy
Plán, který má někdo schválit: brand plán, zadání webu, rozsah zakázky, plán kampaně, větší změna systému. Ne na krátké otázky (na ty klikací otázka v chatu).

## Jak vyplnit
Zkopíruj `plan.html` (nikdy nepřepisuj šablonu) a uprav jen JSON v `<script id="plan">`:
- `nazev`, `cil` (jedna věta, co má plán dosáhnout), `autor`, `datum`.
- `tvrzeni`: strom, max 3 úrovně a max 5 dětí. Úrovně podle html-plan: **Proč** (citace klienta nebo Kuby se zdrojem v `proc`) › **Co uvidí** (ukázka) › **Jak** (schéma, postup) › **Kde** (soubor, místo, `kde`).
- Každé tvrzení je jedna věta, která může být pravda nebo nepravda, do 12 slov. Dělit podle toho, co se stane nebo co člověk uvidí, ne podle souborů.
- `ukazka`: jedna na tvrzení, `typ` je `obrazek` (URL), `html` (malý mockup) nebo `text`.
- `rozhodnuti`: 2 až 5 možností, `doporuceni` je předvybrané, `proc` jednou větou. Rozhodnutí sedí u tvrzení, které mění.
- `sdilene` (platí napříč plánem) a `nemeni_se` (co zůstává, ať se nikdo nebojí).
- Bez úvodního shrnutí: zavřený strom je shrnutí.

## Jak poslat
- Kubovi: publikovat jako artefakt (soukromý odkaz) nebo otevřít v panelu.
- Klientovi: jen s Kubovým ano. Vizuál šablony je neutrální; pro klienta stačí změnit barvy a písmo v `:root`.
- Odpověď, která se vrátí, zpracovat do `docs/decisions/`, `open-questions.md` a `LOG.md` projektu.
