# Pasti, které už stály čas

Každý řádek: co se pokazilo → pravidlo (zdroj, datum). Bez klientských údajů. Tenhle soubor jsou **obecné pasti, čtou se vždy celé** (povinné čtení). Pasti z oborů jsou ve složce `pasti/` a čtou se, jen když úkol do oboru spadá. Nová past: obecná sem, oborová do svého souboru (na konec).

## Pasti podle oboru (otevřít, když úkol sedí)

| Soubor | Kdy |
|---|---|
| `pasti/vizual-a-znacka.md` | vizuály, identita, manuál, deck, AI obraz, UI appky, typografie |
| `pasti/cisla-skilly-a-sablony.md` | výpočty, rozměry, skill strecha-fve, šablony se sloty |
| `pasti/system-a-nastroje.md` | autosync a git, plánované úlohy, Claude Design plátno, prohlížeč a agenti, přepisy session |

## Obecné (čti vždy)
- Claude navrhoval znovu, co už bylo rozhodnuté → před návrhem číst `docs/decisions/` klienta.
- Kontext se ztrácel mezi chatovými projekty a vaultem (trojitý sync) → jeden zdroj pravdy v gitu, chat jen na rozhovor.
- Dvě sekce vypadaly jako hlavní deck, Claude upravil starou → před úpravou ověřit aktuální podle ID a data, při dvou kandidátkách se zeptat. Nová verze je pojmenovaná sekce. (Branding, 23. 11. 2026)
- Kuba chtěl sloučit, Claude stavěl další varianty (pět za odpoledne) → sloučit = jeden výsledek; po dvou kolech si říct o Kubův seznam a pořadí. (Branding, 20. 11. 2026)
- Na požadavek pár nových fotek Claude vyměnil i slidy, které nikdo nekritizoval → měnit jen tam, kam Kuba ukázal, jeden nový produkt na slide, slabý packshot nikdy hero. (Branding, 25. 11. 2026)
- "Opraveno" bez ověření: Claude opravil jinou věc podle dojmu z obrázku (skutečná příčina obrácené znaménko normály) → při nahlášené vizuální chybě izolovat díl, ověřit čísly a teprve pak hlásit hotovo. U kreseb sdílený otestovaný helper a regresní test. (Branding, 5. 11. 2026)
- Kritik v Creator/Critic smyčce dvakrát navrhl opravu, která porušila pravidla značky (vymyšlený claim, smazat logo); chyba zůstala jinde, protože se opravovalo jen nahlášené → kritikovy opravy kontrolovat jako tvorbu; nalezený vzorec hledat ve všech výstupech. (Branding, 3. 11. 2026; druhá půlka jen návrh Clauda)
- Claude dával do konceptů vymyšlená fakta o klientovi (názvy zón, historie budovy) jako pravdu, Kuba je opakovaně opravoval → u vizuálů a textů oddělit "co víme" od "ukázka", neznámé jako [DOPLNIT], dispozici a názvy brát jen ze studie architekta nebo od klienta. (klient z fitness pod NDA, listopad 2026)
- Claude dal do instrukcí projektu limity slov jako best practice, Kuba se zeptal, odkud jsou, a byly vymyšlené → u pravidel pro instrukce oddělit doložené od vlastního nápadu; místo počtu slov platí "každá věta musí měnit chování". (Second brain, 16. 11. 2026)
- 2026-11-29 · Web B po načtení ukazoval jen jméno (úvod měl 6 kroků šipkou) a Kubův komentář se screenshotem k tomu jsem přehlédl → úvod se teď po načtení poskládá sám; komentáře od Kuby ve všech kanálech (doc, artefakty, chat) projít před každým kolem úprav.
- Claude dával volby „A) B) C)“ do textu, Kuba chtěl rovnou klikací výběr, a v jiném chatu se to opakovalo → každá otázka s volbami jde přes widget (AskUserQuestion), A/B/C v textu jen tam, kde widget není. (Dílna, 20. 10. a 23. 11. 2026, Kubův pokyn, vysoká)
- V konceptech pro nového klienta si Claude domýšlel fakta (názvy zón, rozdělení místností, historii budovy) a Kuba to opakovaně opravoval → v každém podkladu pro klienta u faktu zdroj (od klienta, katastr, web, hypotéza), neověřené jako XY nebo „pro ukázku“, k tomu seznam „jak ověřit“ (obvykle otázka na první schůzce); rizikový příběh držet obecně, dokud ho klient nepotvrdí; vizuály jen ze skutečných podkladů. (Freelance kickoff, klient z fitness pod NDA, 7. 11. 2026, vysoká)
- 2026-12-02 · studio interiérů web 1.5: po „basic“ jsem navrhl 3 nové směry, Kuba: projekt je už ve fázi ladění jedné verze přes jeho a klientovy komentáře → 3 směry jen při hledání; když existuje schválený směr (tady v7 ze schůzky), komentář zapracovat do té verze a nové směry nevymýšlet.
- 2026-12-02 · studio interiérů web 1.5: postavil jsem prototyp na `web-v7/` z gitu, ale živý artefakt v7 (verze ze schůzky, kterou Kuba myslel) byl novější; upravovala ho session mimo `~/ja/git` a zdroj nikdy necommitla → před stavbou na existujícím artefaktu ho přečíst (Artifact read) a porovnat se zdrojem v repu; nesedí-li, základem je živý artefakt. Každá práce na klientovi patří do jeho repa, i když session běží jinde.
- Kubovy Pinterest nástěnky jsem posoudil z první obrazovky a napsal z toho profil, Kuba: „není škoda že v tom pinterestu nescroluješ?“ → u seznamů, nástěnek, vláken a carouselů dojet na konec (virtualizované mřížky sbírat postupně), vlákno číst celé, repa otevřít; když vzorek stačí záměrně, říct to předem, ne až v mezích. (systém, 4. 12. 2026)
- Dotazník vkusu jsem postavil s vlastní mechanikou (klik na obrázek, pak hodnotit, škála moje / obdivuju / ne), Kuba: „proč mě necháváš kliknout a hodnotit … když už to máme docela vychytaný pro studio interiérů a výrobce snacků (3 stupně + shrug)“. Druhý výskyt po Purpuře 3. 12. → každý nový dotazník (pro klienta i pro Kubu) začíná zkopírováním mechaniky z `prace/vyrobce-snacku/dotaznik-v1/` (hodnocení přímo pod obrázkem × + ♥ 🤷, velký náhled s klávesami a skokem na další, vše na jednu obrazovku); odchylku jen s důvodem. (systém, 4. 12. 2026) Třetí výskyt 5. 12. (dotazník v Ke schválení: „když píšeš že mám rozhodovat mezi koncepte a a b tak já v tu chvíli pravděpodobně nevim jak vypadá ani jeden“) → každá volba ukazuje, co se volí (obrázek, celé znění věty, osnova), plus jeden řádek rozdílu; samotné jméno konceptu nestačí. V Ke schválení na to má appka pole `ukazka`, `img`, `popis` a `rozdil` (`memory/projekty/Ke schválení.md`, oddíl Dotazník); otázka bez nich se nezakládá (7. 12. 2026).

