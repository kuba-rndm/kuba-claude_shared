---
typ: know-how
zdroj: "Vault inbox, sber z projektu (zobecneno, bez klientskych dat)"
jistota: "u kazde polozky zvlast"
datum: 2026-11-25
tags: [know-how, sber]
aktualizovano: 2026-11-25
---
# Workflow zakázky s AI: postupy a checklisty

Postupy, logy, checklisty, přesnost a fakta ve výstupech. Plné znění záznamů je ve Vault inboxu). Jistota je u každé položky.

## Pozdní odborný podklad: nesoulad nahlásit, ne tiše srovnat
Když pozdě dorazí autoritativní podklad (projekční report dodavatele, statika, výpočet z odborného softwaru):
- Nepřepisovat podle něj tiše vlastní výstup, ani ho neignorovat.
- Každý nesoulad vypsat v jednom výrazném boxu (počty kusů, rozměry, typ výrobku) a nechat rozhodnout člověka.
- Do rozhodnutí zůstává zdrojem pravdy potvrzený plán.
- Na takový podklad nikdy nečekat, většinou přijde pozdě.

Schváleno Kubou jako pravidlo skillu.

*best practice · jistota: střední · záznam z 2026-11-05*

## Chybějící data: vynechat a říct, nikdy nepodvrhnout
Když chybí vstup (spotřeba, cena, report), výstup se postaví bez něj:
- Sekce, která na něm stojí, vypadne nebo dostane XY a řekne proč.
- Nikdy prázdná bilance, nula místo neznámého čísla ani „odhad“ bez označení.
- Zákazníkova vlastní srovnávací tabulka: vyplnit známé, zbytek nechat prázdný (prázdno, ne nula).
- U odhadů vždy vypsat předpoklady (zdroj výnosu, období opakované na rok, jestli cena obsahuje fixní složku).
- K zákazníkově variantě přidat variantu bez doplňku a menší variantu.

Schváleno Kubou, vzniklo na zakázkách bez dat.

*best practice · jistota: vysoká · záznam z 2026-11-05*

## Každý výstup nese svou úroveň přesnosti
Schváleno Kubou jako pravidlo skillu.
- Na začátku zakázky určit úroveň přesnosti podle vstupů a vytisknout ji na každém výstupu.
- Ke každé úrovni předem napsat, co výstup smí tvrdit (např. „jen princip a rozsah, žádný počet“ vs „počty jako podklad pro návrh“).
- Bez ideálního vstupu pokračovat s horším, označit to a říct, co přesnost zlepší.
- Nikdy nepodat odhad jako změřené.

*best practice · jistota: vysoká · záznam z 2026-11-06*

## Mapy a Street View jen jako vstup, měření z kolmého snímku
Pravidla skillu po slepých testech na známých budovách.
- Screenshoty map, Street View a fotky z map jsou jen podklad, nikdy nejdou na slide (autorská práva); slide dostane vlastní kresbu.
- Šikmé 3D pohledy z map drží měřítko pro zem, ne pro střechu vysoko nad ní: měřit z kolmého leteckého snímku s měřítkem, ze šikmého jen s rozsahem.
- Všechny reference jednoho druhu (např. tři auta) znamenají jeden druh chyby; přidat referenci jiného druhu.
- Před plánováním dronu ověřit bezletovou zónu.

*best practice · jistota: střední · záznam z 2026-11-06*

## Po pozdním potvrzení výstupy upravit na místě, ne stavět znovu
Když se pozdě změní základ (potvrzený plán, nová čísla), existující výstupy se přepočítají a upraví na místě.

Postup:
1. Zapsat potvrzení jako data (JSON).
2. Přepočítat model.
3. Přegenerovat obrázky.
4. Grep starých čísel ve všech výstupech.

V logu zakázky držet nahoře sekci „PLATÍ“ a tabulku výstupů s rolí každého (potvrzený, starý, ke smazání).

Kubovo rozhodnutí. Přepis postupu do skriptu (ne jen poznámka) je zatím v backlogu.

*best practice · jistota: střední · záznam z 2026-11-20*

## Měření z fotek dvěma nezávislými metodami
- Metoda A z dat (katastr, projekt, ruční míry), metoda B z proporcí na fotce (aspoň tři reference: tašky, dlažba, auta, sloupky plotu).
- Rozdíl do 4 %: zaokrouhli průměr. Nad to zastav a ukaž tabulku.
- Když existuje ruční měření, přidej srovnání hrana po hraně s odchylkou v %.
- Šikmé 3D satelitní snímky zkreslují měřítko o 9 až 15 % (střecha je blíž kameře než auta na zemi). Chtít kolmé ortofoto s měřítkem. Reference: auto 4,5 m, parkovací stání, šířka pruhu.
- U 3D brát menší hodnotu, hlásit ±10 % a při rozporu se zdrojem ukázat rozsah.

Pravidlo zadal Kuba. V pilotu ruční měření potvrdilo geometrii do 3 %.

*best practice · jistota: vysoká · záznam z 2026-11-04*

## Technické postupy jen z dodaných podkladů
- Montážní kroky, technické hodnoty (např. utahovací momenty) a odstupy brát jen z návodu nebo reportu, který dodal klient. Nikdy z rešerše nebo z paměti.
- Co v podkladu chybí, nepatří do postupu: dát to do otevřených bodů s konkrétním člověkem, který to doplní.
- Ve výkresu takové místo označit „orientačně“.

Důvod: jinak návod slibuje přesnost, kterou nemáme. Kuba pravidlo vzal do skillu.

*best practice · jistota: vysoká · záznam z 2026-11-04*

## Hlídat rozsah u každého nového úkolu
- U klienta s rozpadem práce porovnej každý nový úkol s balíčky a nahlas řekni, jestli sedí, nebo jde o změnu rozsahu („mimo balíček“).
- V backlogu u každého úkolu poznámka, jestli je v původním rozpadu.
- Hodiny stavby nástrojů (skilly) logovat zvlášť od kreativní práce.

Praxe: když rozsah přerostl původní zadání, díky včasnému pojmenování šel klientovi návrh rozšíření. Pravidlo zadal Kuba. Některé otázky rozsahu zůstaly bez odpovědi.

*best practice · jistota: střední · záznam z 2026-11-04*

## Neznámé číslo = XY, rozpor zdrojů = rozsah
- Kde chybí podklad (cena, záruka, technický údaj), dát do výstupu viditelný zástupný znak XY a seznam „k ověření“. Nikdy odhad vydaný za fakt.
- Když se dva zdroje liší (např. měření ze snímku vs veřejný registr o několik procent), ukázat rozsah, ne vynutit jedno číslo.
- XY nikdy k zákazníkovi: zákaznická verze větu nebo řádek s XY vypustí.
- Shodné s pravidlem [VERIFY] u claimů.

Kuba konvenci přijal a chce ji ve výstupech.

*best practice · jistota: vysoká · záznam z 2026-11-05*

## Blokery říct dřív než výstup
- Před stavbou výstupu projdi, co ho může zabít (památková ochrana, statika, chybějící data, práva), a řekni to hned.
- Když Kuba řekne „jedeme stejně“, pokračuj jako test a blokery nech ve výstupu jako otevřené body, ne jako důvod zastavit.
- Vzorec z testů skillu na památkových objektech: Kuba blokery čekal předem a pak pokračoval s tím, že jde spíš o case study. Schváleno praxí.

*best practice · jistota: střední · záznam z 2026-11-05*

## Audit dokumentů projektu po změně skillu nebo metody
Když se změní skill nebo metoda, projít existující dokumenty projektu proti ní:
1. Verdikt (fix, nebo restart) a číslovaný seznam toho, co nová metoda chytila.
2. Tabulka po dokumentech: co chytila / kde je stará verze lepší / návrh.
3. Sekce „kde je v1 lepší než v2 (upřímně)“, ať se při přechodu na šablonu neztratí argumentace.
4. Konkrétní místa k přepsání (kde / teď / návrh).
5. Otázky, které metoda otevřela.

Nejdůležitější nález bývá: stará pravidla žijí vedle nových v různých dokumentech. Kuba návrhy přijal, výsledkem byl jediný log rozhodnutí.

*workflow · jistota: střední · záznam z 2026-10-17*

## Sběr know-how z projektu: co fungovalo, co drhlo a prompt na příště
Reflexe Clauda po dvou kolech sběru z projektu.
- Fungovalo: jasné typy záznamů, pevný formát (Co, Kontext, Jistota, Cíl v gitu), seznam slov pro hledání v konverzacích, pravidlo zobecnit klientská data a označit „jen návrh Clauda“.
- Drhlo: 1) první kolo četlo hlavně shrnutí konverzací a přeskočilo nejbohatší zdroje (feedback dokumenty, audity, náhledy), takže nejdřív číst pracovní dokumenty a logy, až pak konverzace; 2) seznam artefaktů nejde filtrovat podle projektu; 3) shrnutí konverzací často neodliší, co Kuba schválil a co jen navrhl Claude, „schváleno“ je pak odhad; 4) souběžný zápis dvou sběrů do jednoho dokumentu dělal duplicity a nutil dokument znovu číst (drahé na kontext); 5) nejasná cílová sekce; 6) obrázky z typovaných artefaktů (decky, canvasy) nejdou přečíst.
- Příště: každý projekt vlastní záložka nebo dokument, jedna cílová sekce, zápis po dávkách, na začátku seznam klíčových dokumentů, duplicity povolené, na konci seznam toho, co se přečíst nepovedlo.

Prompt je návrh Clauda, Kuba ho zatím neschválil:

```
Cíl: jednorázově vytěžit z tohoto projektu vše znovupoužitelné do dokumentu [odkaz na cílový dokument], záložka [název projektu]. Později to půjde do repa [název repa]. Duplicity nevadí, řešíme je až při zpracování.

Pořadí čtení (nejbohatší zdroje první):
1. Instrukce projektu a soubory v knowledge.
2. Pracovní dokumenty a artefakty tohoto projektu: hlavně feedback dokumenty, logy a zápisy, audity, finální výstupy. Klíčové znám: [seznam odkazů]. Další najdi v seznamu artefaktů podle názvu a data a vypiš mi, co jsi zahrnul.
3. Konverzace projektu: hledej podle témat (prompt, skill, workflow, chyba, pravidlo, nápad, šablona, checklist, rozhodnutí) a u důležitých míst čti přímo text, ne jen shrnutí.

Typy: [prompt] [skill] [workflow] [best practice] [past] [poznatek] [nápad] [výstup] (definice jako minule).

Zápis:
- Vše do jedné sekce Poznámky v mé záložce, nové nahoru, nadpis „RRRR-MM-DD · projekt · krátký název [typ]“.
- Pod ním česky: Co, Kontext (odkud, kdy, schválil jsem to, nebo jen návrh Clauda), Jistota (vysoká, střední, nízká + zdroj), Cíl v gitu (knowledge/branding/, knowledge/claude-workflow/, knowledge/pasti.md, .claude/skills/<název>/, routines/, workflows/, templates/, standards/, nebo nevím).
- Zapisuj průběžně po dávkách, ať ti nedojde kontext.
- Klientská data zobecni (žádná jména lidí, ceny, smlouvy, interní čísla). Odkazy na výstupy jsou v pořádku.
- Když nevíš, jestli jsem něco schválil, napiš nevím.
- Žádné dlouhé ani střední pomlčky. Nic existujícího nemaž ani nepřepisuj.

Na konci česky: počet záznamů podle typu, 3 nejcennější, seznam toho, co se přečíst nepovedlo, a co bys potřeboval, aby to příště bylo snazší.
```

*workflow · jistota: střední · záznam z 2026-11-25*

## Mapa průchodu zákazníka jako základ automatizace
- Před automatizací nakreslit průchod zákazníka od zvažování po servis (v původním případě deset kroků) se sloupci: kde zákazníci odpadávají, co jde zjednodušit, kde může pomoct AI.
- Průchod se na konci vrací na začátek: spokojený zákazník servisu je nejlevnější další zakázka.
- Sloupec AI je jen mapa možností. Automatizovat jeden krok (tvorba nabídky), zbytek domluvit po pilotu.
- Jediný dokument pro klienta: otázky pod každou částí, odpovědi přímo pod ně nebo do komentáře heslovitě, termín doplnění.
- Strukturu Kuba schválil, klient do dokumentu doplňoval a pilot opravdu začal krokem nabídky.

*workflow · jistota: střední · záznam z 2026-10-22*

## Z návodu výrobce pravidla pro AI
Jak z technického PDF udělat pravidla, kterým jde věřit:
1. Přečíst celé PDF, zapsat verzi a datum.
2. Přepsat do strukturovaného souboru (kroky, kusovník s katalogovými čísly), u každého kroku zdroj „soubor, str. N“.
3. Tvrdé limity zvlášť jako krátký seznam se stránkou.
4. Co návod nechává na výpočtu, zůstává „orientačně“ s odkazem na výpočet.
5. Skript porovná čísla se stránkami; co nenajde, otevřít a podívat se (číslo jen ve výkresu označit).
6. Technik pravidla potvrdí před prvním použitím.
7. Rozpory mezi návody zapsat jako „nejasnosti“ k vyřešení s výrobcem.
8. Novější návod soubor nahradí se záznamem verze.

Web smí najít odkaz na oficiální PDF, nikdy nenapíše krok. Kuba schválil; postup v praxi odhalil rozpor mezi dvěma návody.

*workflow · jistota: vysoká · záznam z 2026-11-05*

## Kontrola cenové nabídky před použitím v decku
Než čísla z cizí nebo klientovy nabídky půjdou do decku:
- každý řádek: ks × cena = celkem (nesedí = k ověření: sleva, nebo překlep),
- mezisoučty a DPH sedí,
- produktová fakta proti datasheetu (zákazníkovi jde datasheet),
- výkony a počty proti potvrzenému návrhu,
- názvy bloků a míst proti výkresům,
- velikosti v titulu, názvu souboru a textu položky shodně.

Nálezy krátkým seznamem, nikdy neopravovat potichu. Interní poznámky (chyby nabídky, marže) do chatu, ne do poznámek decku. Kuba schválil; pravidlo hned na první nabídce našlo nesoulad.

*workflow · jistota: vysoká · záznam z 2026-11-05*

## Rutina pro nahlášenou chybu v generované kresbě
Když někdo nahlásí chybu v generované kresbě (chybí stěna, je vidět zevnitř, špatná strana):
1. Izolovat díl: vykreslit jen ten jeden objekt a vypsat jeho čísla (normály, viditelnost, self-check).
2. Příčinu najít v těch číslech, ne podle vzhledu, a neopravovat nic vedle.
3. Opravit u zdroje (vstup, sdílený helper, skript), pustit test a izolovanou kresbu, pak celou.
4. „Opraveno“ říct až po kontrole izolovaného dílu a napsat, co čísla ukázala.

Geometrie (normály stěn, pořadí kreslení) jen ze sdíleného otestovaného modulu, nikdy ručně v každém skriptu. Vzniklo po testech, kde se opakovaně „opravovalo“ naslepo. Kuba schválil.

*workflow · jistota: vysoká · záznam z 2026-11-05*

## Náhled postavené stránky ke schválení jako review artefakt
Když Claude postaví stránku v repu, které nemůže pushnout, vydá ji jako jednoduchý review artefakt:
- krátký úvod se 4 fakty (nadpis, hero, co zákazník dostane, cena),
- screenshoty po sekcích s přepínačem desktop a mobil a popiskem každé sekce,
- otevřené otázky žlutě jako TBD s vlastníkem,
- zvlášť kontroly a návrhy mimo šablonu (co je chyba šablony, ne stránky),
- na konci stav v repu (větev, necommitnuto).

Formát je jen návrh Clauda. Kuba si o náhled řekl, samotný formát zatím nekomentoval.

*workflow · jistota: střední · záznam z 2026-11-24*

## Klientský dokument: celek nahoře, detail dole, čas místo hodin
Při překlápění interního dokumentu pro klienta:
1. pyramida: krátká souhrnná tabulka nahoře, celý detailní rozpad na konec
2. popisovat celky, ne jednotlivé úkony
3. klient vidí dopad a čas v týdnech, ne hodiny a ceny (kalkulace je interní)
4. materiál se neškrtá, jen přesouvá níž
5. před odesláním vyhodit poznámky „pro Kubu“, hodiny a interní balíčky

Kuba: „ne hodiny, ale jak rychle se to stane v týdnech“, „na konec dej právě celý ten detailní rozpad“. Schváleno Kubou.

*best practice · jistota: vysoká · záznam z 2026-10-13*

## Potvrzovací brána v artefaktu před výstupy
Dvoufázový postup:
- Fáze 1: interaktivní artefakt (plán s editorem). Člověk v něm zvolí to, co rozhoduje on (orientace, typ, postup), ručně upraví rozmístění a potvrdí. Potvrzení se ukládá přes databázi artefaktu (declare_capabilities s db, čtení db_get).
- Fáze 2: teprve z potvrzených dat vznikají další výstupy (karta, decky, studie).
- V plánu řádek „ručně upraveno“ a fotky zdrojů u každého objektu.

Bránu zavedl a používá Kuba. Funguje, editor měl drobné chyby.

*workflow · jistota: střední · záznam z 2026-11-20*

## Log složité zakázky přes více konverzací
U zakázky na víc sessions jeden soubor v knowledgebase, nejnovější nahoře:
1. PLATÍ (co je potvrzené, čísla, kde leží data)
2. tabulka výstupů s odkazem a rolí (potvrzený, starý, omyl ke smazání)
3. rozhodnutí
4. otevřené body s vlastníkem
5. backlog nástroje
6. historie s časem

Konverzace nesdílejí kontext, log je jediný můstek. Zakládá Kuba, Claude doplňuje po každém kroku.

Doplněno:
- log založit hned v prvním kroku, ne až když kontext došel
- zrcadlit do projektu při každém milníku (potvrzení, odeslaný deck, velké rozhodnutí)
- poučení pro skill zapsat do CHANGELOGu skillu jako návrh, ne rovnou do pravidel

*workflow · jistota: vysoká · záznam z 2026-11-20*

## Checklist podkladů od klienta před nabídkou
Jeden živý dokument, použitelný opakovaně. Osvědčená osnova:
1. věta pro kolegy, k čemu dokument je
2. podklady ve dvou tabulkách: „nutné pro nabídku“ a „nice to have, zpřesní“
3. co musí udělat klient (checklist)
4. co vznikne na obhlídce a klient s tím nemá práci (každá oblast jako checklist)
5. specifické pro tuhle zakázku
6. co dodá náš tým
7. hotový text e-mailu pro klienta s číslovaným seznamem (jde poslat rozhodovacímu orgánu klienta)
8. na později

Otázky na obhlídku vést zvlášť. Oddělit „co potřebujeme od vás“ od „co zjistíme sami“ snižuje odpor k dlouhému seznamu.

*workflow · jistota: střední · záznam z 2026-11-20*

## Time log hodin s Claudem
Soubor v knowledgebase s tabulkou: datum, výstup, hodiny, stav, poznámka.
- Na konci každé session Claude navrhne řádek, Kuba potvrdí nebo opraví.
- Stav „odhad“ = zpětně nebo nepotvrzeno, „potvrzeno“ = odsouhlaseno.
- Hodiny jsou Kubův čas, ne délka chatu. Práce mimo Clauda má vlastní řádek.
- Soubor se přepisuje celý.
- Otevřené otázky dole (co rozdělit před fakturou).

Založeno na Kubův pokyn místo trackování v ClickUpu, běží.

*workflow · jistota: vysoká · záznam z 2026-11-05*

## Karta do terénu na telefon (vzor nástroje)
Vzor nástroje pro lidi v terénu jako artefakt na telefon:
- checklist před výjezdem
- kusovník k odškrtání při nakládce, u každé položky krok, kde se použije
- kroky v pořadí montáže, u každého výkres celku s aktuálním dílem zvýrazněným, detail a klíčová čísla
- velké checkboxy, stav uložený v prohlížeči
- otevřené body s vlastníkem na konci

Konkrétní výstup patří klientovi: do portfolia jen anonymizovaně a po dohodě. Vzor se později stal součástí skillu.

*výstup · jistota: střední · záznam z 2026-11-04*

## Projektová paměť: log rozhodnutí, kontext, backlog
Tři soubory s jasnými rolemi:
- decisions-log.md: jeden řádek na rozhodnutí, nejnovější nahoře, sloupce Datum, Rozhodnutí, Proč (prvek, který fungoval), Kdo. Drží historii.
- brand-context.md: živý zdroj pravdy. Staré pravidlo se smaže, když ho nahradí nové.
- backlog.md: úkoly, které ještě neběží, s poznámkou o rozsahu. Když začnou, rozhodnutí jde do logu.

Jediný domov pro rozhodnutí, žádné logy po dalších dokumentech. Na konci důležité konverzace Claude navrhne změny souborů a dá kompletní nový obsah.

Zavedl Kuba (důvod: „staré verze pravidel žily vedle nových“), funguje po celý projekt.

*workflow · jistota: vysoká · záznam z 2026-10-17*

## Průběžný pracovní zápis po každém kroku
U dlouhé práce na více kol vede Claude projektový dokument se sekcemi:
- Kontext
- Artefakty (odkazy)
- Rozhodnutí a zpětná vazba
- Stav (checklist)
- datované zápisy „Zápis D. M. HH:MM“: co se udělalo, co Kuba řekl, co je otevřené, technické pasti

Aktualizuje ho po každém kroku, aby šlo navázat po vyčerpání kontextu nebo v nové konverzaci.

Vyžádal si Kuba, schváleno: zápis nesl práci přes několik dní.

*workflow · jistota: vysoká · záznam z 2026-11-12*
