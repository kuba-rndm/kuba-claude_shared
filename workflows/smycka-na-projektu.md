---
tema: Dlouhá smyčka na projektu nebo značce (agenti pracují hodiny v kolech, tvorba, kritika, oprava)
zdroj: AMAP-ML/LongHorizon-Harness a Anthropic „Effective harnesses for long-running agents“ (27. 11. 2026), čtyři noční běhy na food klientovi (`knowledge/prace/Agentní běh s kritiky (šablona promptu).md`), `workflows/kontrola-agenty.md`; Kuba, 27. 11. 2026 („hlavně pro práci na projektech a brandech, chci, aby agenti pracovali dlouho a ve smyčkách“)
jistota: střední (kostra z ověřených běhů a harnessu; v téhle podobě dva běhy 5. 12. 2026)
aktualizovano: 2026-12-08
---

# Smyčka na projektu

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Kdy: Kuba chce, aby agenti na něčem pracovali dlouho a sami (přes noc, odpoledne bez něj, „jeď dokud to není dobré“). Brand, claim, manuál, deck, nabídka, rešerše, naming, vizuální směry. Krátký úkol smyčku nepotřebuje.

## Kostra: kola o třech rolích
Každé kolo:
1. **Plán (hlavní agent).** Znovu ze tří věcí: cíl doslova, ověřený stav, důkazy selhání. Ne z paměti konverzace. Výstup: jeden ohraničený krok na tohle kolo.
2. **Krok (tvůrce).** Subagent v čistém kontextu dostane jen zadání kroku, podklady a pravidla. Nevidí historii, takže nekopíruje staré chyby. Paralelní tvůrci, kteří se nevidí, dávají opravdu různé verze.
3. **Audit (kritik).** Čerstvý subagent, jen čte, nevidí uvažování tvůrce. Brief `templates/prompts/critic-brief.md`, panely a kanárek `workflows/kontrola-agenty.md`. Pevný výstup: skóre 1 až 10, nejvýš 8 oprav podle dopadu, verdikt PASS nebo FIX. Co Kuba už schválil nebo pochválil, dostane kritik jako zamčené: opravuje uvnitř, kostru znovu neotevírá (Kuba, 27. 11. 2026, `knowledge/pasti.md`).
4. **Zápis.** Do „Ověřený postup“ jde jen to, co prošlo auditem nebo kontrolou skriptem. Zamítnuté jde do „Důkazy selhání“ s důvodem. Řádek do `kritika.csv` (kolo, kritik, skóre, verdikt, co se změnilo). Poslední řádek stavu `Další: pokračuj | hotovo | blokováno | otázka`.

## Režim určuje, jak smyčka vypadá
Podle `standards/kvalita-prace.md` a `memory/kalibrace.md`:

| | Střílet (hledání) | Doladit (dodání) |
|---|---|---|
| Kolo | víc tvůrců paralelně, každý jiný směr | jeden výstup, opravy podle kritiky |
| Audit | jen „je to jiné a sedí to na zadání“, bez řemeslné kritiky | plný panel, registr faktů, kontrola skriptem, kanárek |
| Konec | dost široká sada směrů, každý s důvodem a rizikem | skóre čerstvých kritiků ≥ cíl, nula blokujících nálezů |
| Typicky | 1 až 3 kola | 3 až 6 kol |

## Kdy smyčka končí
- **Hotovo:** splněná laťka a ověřená posledním auditem, ne jen tvrzení.
- **Plató:** skóre se dvě kola nehne o víc než 0,5. Další kola by jen leštila, takže konec a zapsat, co by pohnulo.
- **Dva pokusy:** `CLAUDE.md`, Autonomy and quality 6; ve smyčce to platí i pro stejnou námitku kritika, zapsat jako otázku pro Kubu s doporučením.
- **Rozpočet:** strop kol (výchozí 6 v režimu Doladit, 3 v režimu Střílet) nebo čas. Před stropem uklidit a zapsat, kde pokračovat.
- **Blokace:** chybí podklad, přístup nebo rozhodnutí, které je Kubovo. Zapsat a pokračovat na jiné větvi, pokud nějaká je.

## Kuba jako poslední brána
- Na nic se během běhu neptá. Všechno, co je jeho (vkus, strategie, nic nejde ven), se sbírá do „Rozhodnutí pro Kubu“: nejvýš 3 až 6 bodů, u každého doporučení.
- Pokyn, který Kuba pošle během běhu (v konverzaci nebo jako soubor `pokyny.md` ve složce běhu), převezme nejbližší kolo a zapíše ho do rozhodnutí.
- Ranní výstup: verdikt v první větě, tabulka skóre po kolech, co výstup vynechal nebo zkreslil proti podkladům, menšinové zprávy kritiků, rozhodnutí pro Kubu, odkaz na výstup.

## Poučení z prvních dvou běhů (5. 12. 2026: Hradní hra, pohádka)
- **Doladit jen na schváleném směru.** Pohádka: 4 kola leštila styl riso, který Kuba nepotvrdil (skóre 6 → 8, plató); pak zvolil linoryt a 7. 12. odmítl i ten jako vykradenou dětskou knihu. Bez Kubova ano ke směru pusť Střílet (široké směry, polovina mimo žánr) a směr dej do „Rozhodnutí pro Kubu“, ne do smyčky.
- **Kritik hodnotí i směr, ne jen řemeslo uvnitř.** Do briefu kritika dej vzorce z `memory/kalibrace.md` (klišé oboru, „vypadá jako existující kniha nebo značka“); zamčený styl jinak nikdo nezpochybní.
- **Tři kola FIX bez pohybu = problém návrhu, ne ladění.** Hra: skóre 5 až 6,25, žádný PASS; zbylé nálezy (krátká Trója, jednostranné prosby, hromadění zlata) čísla nespraví. Od 3. kola rozdělit nálezy na ladění a návrh; návrh zapsat jako rozhodnutí s doporučením a smyčku ukončit.
- **Poslední kolo končí čerstvým kritikem.** Oprava ověřená jen skriptem (Trója v kole 4) není hotovo; bez závěrečného auditu verdikt „neověřeno“.
- **Laťka jako rubrika ANO/NE od 1. kola.** Hra měla laťku větami a kritik dával čísla, PASS tak nemohl padnout; kolo 4 se třemi body ANO/NE bylo nejjasnější.

## Soubory běhu
Složka `runs/RRRR-MM-DD-<téma>/` v repu projektu (u sdíleného klienta interní věci v `prace/<klient>/runs/`):
- `stav.md` podle `templates/stav-behu.md`. Po kompakci nebo v nové session se pokračuje odsud.
- `kritika.csv` kolo, kritik, skóre, verdikt, změna
- `rozhodnuti.md` rozhodnutí běhu (co, proč, alternativa), odmítnuté s důvodem, rozhodnutí pro Kubu
- výstupy jako kopie po kolech (`v1`, `v2`), originál se nepřepisuje
- na konci řádek do `LOG.md` projektu a do `04 Log`

## Jak ji pustit
Prompt `templates/prompts/dlouha-smycka.md`: doplní se cíl, laťka, režim, rozpočet a podklady. V Claude Code ji jde naplánovat i jako jednorázovou úlohu (`routines/README.md`). Podrobné praktiky z nočních běhů (proudy rešerše, kulaté stoly, persony, druhý model jako oponent): `knowledge/prace/Agentní běh s kritiky (šablona promptu).md`.

## Poučení z Anthropicu (28. 11. 2026, výpisky `knowledge/claude-workflow/Anthropic blog a engineering, výpisky (2026-11).md`)
- **Kritéria kritika patří i do briefu tvůrce.** Před kolem se tvůrce a kritik shodnou, co je hotovo (kontrakt kola). Hlídat přídavná jména v laťce: jedno („muzejní“) stáhne všechny verze k jedné estetice.
- **Rubrika místo jednoho čísla.** Kritik odškrtává ověřitelná tvrzení (sedí na zadání, dodržuje rozhodnutí, nic neověřeného…), skóre 1 až 10 jen doplňkově. Rozdíl 0,5 může být šum, plató proto posuzovat podle rubriky.
- **Kritik je ke Claudovi shovívavý.** Brief dostane příklady Kubových verdiktů z `memory/kalibrace-signaly.md` (co vrátil a proč). Kde to jde, oponent jiným modelem (skill `gemini-oponent`).
- **Strop 3 kola, pak přehodnotit přístup,** ne další leštění. Od 3. kola kritik čte jen změny a hlásí celou třídu chyby, ne jednotlivosti, a neopakuje už hlášené.
- **Finále naslepo:** nejlepší předchozí verze proti poslední, v náhodném pořadí. Prostřední verze bývá lepší než poslední.
- **„Nejde to“ z prvního kola nebrat.** Agenti brzy podceňují, co zvládnou; do `stav.md` psát zbývající rozpočet.
- **Modely:** čtení a rešerše na Sonnet nebo Haiku, tvůrce a kritik silný model. Při selhání v pořadí: přidat ověření, zvýšit effort, větší model.
- **Střílet: křížit.** Hodně variant, většina slabá je v pořádku, nejsilnější dvě až tři zkombinovat do nových.
- **Smyčka jen tam, kde je potřeba.** Úlohu, kterou model zvládne sám, nedávat do smyčky, kritik by byl jen režie.
- **Effort podle kroku** (Thariq Shihipar, ex Claude Code, 11/2026, vlastní běhy na Terminal Bench 3 [praxe]): skici a iterace na nízký effort, ať jsou kola rychlá; ověření, kritika a úlohy se skrytými okrajovými případy na vysoký. Smyčka: model se Kuby vyzpovídá, verzi udělá na low, kontrolu a ověření na high.
- **Implementační poznámky:** tvůrce si do `rozhodnuti.md` zapisuje i to, co zvažoval a zahodil, ne jen výsledek. Kritik i další kolo pak nevrací zamítnuté cesty. Výpisky: `knowledge/vypisky/X trq212, výpisky (2026-11-30).md`.
