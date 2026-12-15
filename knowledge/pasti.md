---
tema: Obecné pasti, které už stály čas, a rozcestník oborových pastí v pasti/
zdroj: projekty a sessions (zdroj a datum u každého řádku)
jistota: střední až vysoká (každá past se stala)
aktualizovano: 2026-12-15
---

# Pasti, které už stály čas

Každý řádek: co se pokazilo → pravidlo (zdroj, datum). Bez klientských údajů. Tenhle soubor jsou **obecné pasti**; čtou se, když na ně ukáže vstupní stránka oboru (`obory/`) nebo brief z podkladů. Pasti z oborů jsou ve složce `pasti/` a čtou se, jen když úkol do oboru spadá. Nová past: obecná sem, oborová do svého souboru (na konec).

## Pasti podle oboru (otevřít, když úkol sedí)

| Soubor | Kdy |
|---|---|
| `pasti/vizual-a-znacka.md` | vizuály, identita, manuál, deck, AI obraz, UI appky, typografie |
| `pasti/cisla-skilly-a-sablony.md` | výpočty, rozměry, skilly na měření, slunce a rozmístění (i klientský strecha-fve), šablony se sloty |
| `pasti/system-a-nastroje.md` | autosync a git, plánované úlohy, Claude Design plátno, prohlížeč a agenti, přepisy session |

## Obecné (čti vždy)
- Claude navrhoval znovu, co už bylo rozhodnuté → před návrhem číst `docs/decisions/` klienta.
- Kontext se ztrácel mezi chatovými projekty a vaultem (trojitý sync) → jeden zdroj pravdy v gitu, chat jen na rozhovor.
- Dvě sekce vypadaly jako hlavní deck, Claude upravil starou → před úpravou ověřit aktuální podle ID a data, při dvou kandidátkách se zeptat. Nová verze je pojmenovaná sekce. (Branding, 23. 11. 2026)
- Kuba chtěl sloučit, Claude stavěl další varianty (pět za odpoledne) → sloučit = jeden výsledek; po dvou kolech si říct o Kubův seznam a pořadí. (Branding, 20. 11. 2026)
- Na požadavek pár nových fotek Claude vyměnil i slidy, které nikdo nekritizoval → měnit jen tam, kam Kuba ukázal, jeden nový produkt na slide, slabý packshot nikdy hero. (Branding, 25. 11. 2026)
- "Opraveno" bez ověření: Claude opravil jinou věc podle dojmu z obrázku (skutečná příčina obrácené znaménko normály) → při nahlášené vizuální chybě izolovat díl, ověřit čísly a teprve pak hlásit hotovo. U kreseb sdílený otestovaný helper a regresní test. (Branding, 5. 11. 2026)
- Kritik v Creator/Critic smyčce dvakrát navrhl opravu, která porušila pravidla značky (vymyšlený claim, smazat logo); chyba zůstala jinde, protože se opravovalo jen nahlášené → kritikovy opravy kontrolovat jako tvorbu; nalezený vzorec hledat ve všech výstupech. (Branding, 3. 11. 2026; druhá půlka jen návrh Clauda)
- Při sběru projektu Claude převzal cizí závěr „obrázky nejdou přečíst“ bez vyzkoušení, useknutou citaci dokončil po svém a jel hlavně ze shrnutí konverzací → než řeknu „neumím“, zkusit to; shrnutí je stopa, ne důkaz; useknutý text nedoplňovat. (sběr do vaultu, 25. 11. 2026, vysoká)
- Na komentář k jedné odrážce Claude odrážku rozepsal do dlouhého principu, Kuba: „tys to jenom hloupě přepsal, za mě je tohle spíš něco, co si obecně zapsat a zapracovat k brandu“ → rozsah úpravy odpovídá místu v dokumentu: obecný princip do `brand-context.md`, v dokumentu jedna krátká věta. (Branding, 18. 10. 2026, vysoká)
- Claude dal do instrukcí projektu limity slov jako best practice, Kuba se zeptal, odkud jsou, a byly vymyšlené → u pravidel pro instrukce oddělit doložené od vlastního nápadu; místo počtu slov platí "každá věta musí měnit chování". (Second brain, 16. 11. 2026)
- 2026-11-29 · Web B po načtení ukazoval jen jméno (úvod měl 6 kroků šipkou) a Kubův komentář se screenshotem k tomu jsem přehlédl → úvod se teď po načtení poskládá sám; komentáře od Kuby ve všech kanálech (doc, artefakty, chat) projít před každým kolem úprav.
- Claude dával volby „A) B) C)“ do textu, Kuba chtěl rovnou klikací výběr, a v jiném chatu se to opakovalo → každá otázka s volbami jde přes widget (AskUserQuestion), A/B/C v textu jen tam, kde widget není. (Dílna, 20. 10. a 23. 11. 2026, Kubův pokyn, vysoká)
- V konceptech pro nového klienta Claude dával domyšlená fakta (názvy zón, rozdělení místností, historie budovy) jako pravdu a Kuba je opakovaně opravoval → v každém podkladu pro klienta u faktu zdroj (od klienta, katastr, web, hypotéza), neověřené jako XY, [DOPLNIT] nebo „pro ukázku“, k tomu seznam „jak ověřit“ (obvykle otázka na první schůzce); dispozici a názvy brát jen ze studie architekta nebo od klienta, rizikový příběh držet obecně, dokud ho klient nepotvrdí; vizuály jen ze skutečných podkladů. (Freelance kickoff, klient B, 7. 11. 2026, vysoká)
- 2026-12-02 · klient A web 1.5: po „basic“ jsem navrhl 3 nové směry, Kuba: projekt je už ve fázi ladění jedné verze přes jeho a klientovy komentáře → 3 směry jen při hledání; když existuje schválený směr (tady v7 ze schůzky), komentář zapracovat do té verze a nové směry nevymýšlet.
- 2026-12-02 · klient A web 1.5: postavil jsem prototyp na `web-v7/` z gitu, ale živý artefakt v7 (verze ze schůzky, kterou Kuba myslel) byl novější; upravovala ho session mimo `<workspace>` a zdroj nikdy necommitla → před stavbou na existujícím artefaktu ho přečíst (Artifact read) a porovnat se zdrojem v repu; nesedí-li, základem je živý artefakt. Každá práce na klientovi patří do jeho repa, i když session běží jinde.
- Kubovy Pinterest nástěnky jsem posoudil z první obrazovky a napsal z toho profil, Kuba: „není škoda že v tom pinterestu nescroluješ?“ → u seznamů, nástěnek, vláken a carouselů dojet na konec (virtualizované mřížky sbírat postupně), vlákno číst celé, repa otevřít; když vzorek stačí záměrně, říct to předem, ne až v mezích. (systém, 4. 12. 2026)
- Dotazník vkusu jsem postavil s vlastní mechanikou (klik na obrázek, pak hodnotit, škála moje / obdivuju / ne), Kuba: „proč mě necháváš kliknout a hodnotit … když už to máme docela vychytaný pro klient A a klient C (3 stupně + shrug)“. Druhý výskyt po Purpuře 3. 12. → každý nový dotazník (pro klienta i pro Kubu) začíná zkopírováním mechaniky z `prace/klient-c/dotaznik-v1/` (hodnocení přímo pod obrázkem × + ♥ 🤷, velký náhled s klávesami a skokem na další, vše na jednu obrazovku); odchylku jen s důvodem. (systém, 4. 12. 2026) Třetí výskyt 5. 12. (dotazník v fronta ke schválení: „když píšeš že mám rozhodovat mezi koncepte a a b tak já v tu chvíli pravděpodobně nevim jak vypadá ani jeden“) → každá volba ukazuje, co se volí (obrázek, celé znění věty, osnova), plus jeden řádek rozdílu; samotné jméno konceptu nestačí. V fronta ke schválení na to má appka pole `ukazka`, `img`, `popis` a `rozdil` (memory/projekty/fronta ke schválení.md (není v kopii), oddíl Dotazník); otázka bez nich se nezakládá (7. 12. 2026). Čtvrtý výskyt 7. 12.: jiná session založila vizuální kartu do fronty (kolo 5 pohádky) bez náhledů, protože fronta je neuměla; appka teď ukazuje `obrazky` a poznámku i na kartách a pravidlo platí pro karty taky.

- Do zadání rutiny jsem dal strop „3 až 6 novinek“ a Kuba: „proč to zase omezuješ“ → stručnost platí pro zprávy Kubovi, ne pro obsah výstupu, zadání rutin a dokumentů; počet položek určuje „stojí to za to“, ne číslo; strop jen tam, kde ho chce formát (Top 5) nebo Kuba. (systém, 7. 12. 2026)
- Hub předal task session vizuál (rozcestník skritek /novy/) k rovnou stavbě bez 3 verzí na plátně, neověřil Kubovo „už sem psal někde“ a výsledek „zkontroloval“ jen technicky (render, přetečení) se slovy „vypadá v pořádku“; Kuba: „co to je, to vypadá hrozně“ → session, která briefuje nebo kontroluje cizí vizuál, ho posuzuje proti zadání a kalibraci (vkus, laťka „jak Apple“), ne jen že se vykreslí; vizuální zadání v briefu vždy začíná 3 verzemi na plátně (spolupráce bod 1), i když rozsah od nadřízené session říká „postav“; „už jsem to psal“ = najít to (search_session_transcripts, Mobil, LOG) dřív, než se staví. (systém, 9. 12. 2026)
