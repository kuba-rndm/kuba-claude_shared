---
typ: know-how
zdroj: "Vault inbox, sber z projektu (zobecneno, bez klientskych dat)"
jistota: "u kazde polozky zvlast"
datum: 2026-11-25
tags: [know-how, sber]
aktualizovano: 2026-11-25
---
# Stavba a testování skillů: poučení

Jak stavět, testovat, balit a zlepšovat Claude skilly. Plné znění záznamů je ve Vault inboxu). Jistota je u každé položky.

## Skill rozvíjet moduly, ne přepisy kolem jedné zakázky
- Skill musí fungovat z minima vstupů (např. jeden screenshot) a s každým dalším podkladem (fotky, výkresy, veřejné registry, data klienta, návod výrobce) se sám zpřesnit.
- Nové schopnosti přidávat jako modul spouštěný typem vstupu.
- Ladit na zhruba pěti reálných zakázkách, ne na jedné.
- Balíček pravidelně měřit (slova, řádky), ať nenabobtná.
- Slepé testy z minimálních vstupů najdou chyby, které by plná data schovala (ověřeno čtyřmi slepými testy).

Pravidlo opakovaně zadal Kuba.

*best practice · jistota: vysoká · záznam z 2026-11-20*

## Aktualizace skillu: soubor .skill, skripty přes kartu nejdou
- Okno pro novou verzi skillu bere jen .skill nebo samotný SKILL.md, zip už ne.
- .skill je obyčejný zip s jinou příponou, stačí přejmenovat.
- Úprava přes kartu návrhu skillu umí jen SKILL.md. Změněný skript se musí dodat jako soubor (nebo celý .skill).
- Velké PDF v balíčku (asi 29 MB) se nahrát dalo. Pro jistotu držet i verzi bez PDF.

Stav k listopadu 2026, chování aplikace se může změnit.

*poznatek · jistota: střední · záznam z 2026-11-06*

## Životní cyklus klientského skillu
Vzor, jak skill pro klienta vznikal:
1. Ruční postup v chatu, z něj malý skill na jednu věc.
2. Pilotní zakázka a prompt na stavbu skillu s poučeními.
3. První verze, hned druhá zakázka jiného typu a čtyři slepé testy z minima vstupů.
4. Triáž nálezů z testů a recenzentů do backlogu s prioritou a stavem.
5. Další reálné zakázky přinášejí moduly, ne přepisy.
6. Plán zmrazit po zhruba pěti zakázkách.

- Verze „RRRR-MM-DD.n“ s CHANGELOGem, co přineslo kterou změnu. Menší skill se sloučil do většího.
- Dva balíčky: s PDF návody (velký) a bez nich. U každé verze ověřit, že balíček nenabobtnal (počet slov a řádků).
- Kuba vývoj vedl, skill používá klientův tým. Pilot skillu je zároveň brána k dlouhodobé spolupráci.

*skill · jistota: vysoká · záznam z 2026-11-20*

## Tři testovací případy pro každý skill
Skill testovat třemi případy spuštěnými „jako cizí“ (čerstvý chat nebo subagent jen se skillem):
1. Jednovětný dotaz bez podkladů.
2. Typická zakázka (pilot se známým správným výsledkem).
3. Chaotický vstup: chybí ideální podklad, dva zdroje si odporují, nejasná ruční poznámka.

- Ke každému „Must contain“ (např. zastavit na rozporu, zeptat se na poznámku, uvést úroveň přesnosti) a „Must avoid“ (zprůměrovat rozpor, hádat význam, cena, čísla z paměti, dlouhé pomlčky).
- Regresní skript, který musí vydávat výsledek pilotu, pouštět před každou změnou.
- Slepé testy na známých objektech z minima vstupů našly nejvíc chyb.
- Testy zadal Kuba.

*workflow · jistota: vysoká · záznam z 2026-11-05*

## Recenzní agenti: role, povinné otázky a pravidla proti kývání
Role (zobecněné):
- Technik (15 let praxe v oboru): čte vše včetně poznámek a dat, smí hledat na webu. Povinně: 1) odpovídá kresba skutečnému objektu, se zdrojem; 2) dává řešení na tomhle objektu smysl; 3) jsou čísla všude stejná; 4) které riziko by odborník zvedl první; 5) je každé tvrzení o pravidlech a dotacích podložené.
- Zákazník (persona podle segmentu, zná objekt, ne obor): čte jen slidy jako PNG, bez poznámek. Povinně: 1) čemu nerozumím; 2) co mě znepokojuje; 3) co mi chybí k rozhodnutí nebo k předložení ostatním; 4) poznávám svůj objekt; 5) co po přečtení udělám a je to to, co chce dodavatel.
- Řemeslo (design a copy): typografie, rytmus češtiny, konzistence čísel a jednotek, čitelnost kreseb v měřítku slidu, reklamní fráze, veřejné poznámky. Povinně: tři nejslabší slidy, věty znějící jako reklama, nekonzistence, kresby, interní poznámky.

Výstup každého: tabulka nejvýš 10 nálezů (# | Priorita | Kde | Co vidím (citace) | Problém | Oprava (konkrétní text) | Jistota: ověřeno jak / domněnka), pak odpovědi na pět otázek s důkazem.

Proti kývání:
- čerství agenti bez chatu a bez autorova názoru; brief říká, že autor není od toho, aby se mu lichotilo;
- žádná chvála ani „zvažte“, žádný nález bez citace;
- aspoň pět nálezů, nebo ke každému chybějícímu kontrola, která vyšla čistá;
- každá role dostane otázku „je obrázek všude, kde ho slide potřebuje“.

Složka pro recenzenty obsahuje jen kontrolní kopii a vstupy, nikdy originál (jinak podstrčenou chybu najdou porovnáním s živou kopií). Poznámka, která přiznává známou chybu, je sama nález: chybu opravit, ne popsat.

Z testu se čtyřmi agenty: podstrčenou chybu našli všichni a navíc další věcné chyby. Čtvrtá role (behaviorální psycholog) se ze dvou třetin kryla se zákazníkem, proto sloučena. Agent stojí 1 až 2 minuty a zhruba 110 tisíc tokenů. Kuba schválil.

*skill · jistota: vysoká · záznam z 2026-11-05*

## Kostra SKILL.md, která unese velký skill
Anatomie velkého skillu (zhruba 3 000 slov SKILL.md, 12 referencí, 30 skriptů):
1. House rules: 5 až 7 tvrdých pravidel nahoře.
2. Tabulka „Co přišlo → co to odemkne“ (od minima vstupů po plná data).
3. Moduly nahoře se spouštěcím vstupem; každý řekne jednou větou, že běží a proč.
4. Tři režimy: rychlá otázka (jen čísla v chatu), rychlý náhled (bez brány, označený na titulce), plná zakázka.
5. Kontrolní seznam do task listu se dvěma fázemi a tvrdou bránou mezi nimi.
6. Číslované kroky s exit kódy skriptů (exit 2 = stop a ukaž tabulku).
7. Tabulka „Load only what you need“ (úkol → reference).
8. Jak spouštět skripty bez povolování.
9. Don't.
10. Gotchas z reálných zakázek.

K tomu CHANGELOG po verzích (datum.číslo, z jaké zakázky změna vzešla) a regresní test, který musí projít před předáním změny. Struktura vznikala postupně z oprav; klientský skill patří klientovi, přenáší se jen kostra.

*skill · jistota: vysoká · záznam z 2026-11-05*

## Rychlý režim skillu s viditelným označením
- Když Kuba řekne „bez detailů, rovnou deck“, skill nesmí potvrzovací bránu tiše obejít.
- Řešení je režim náhled: brána se přeskočí, ale každý výstup je na titulu označený jako nepotvrzený interní náhled a kontrola obrázků proti fotkám zůstává.
- Obecně: zkratka je v pořádku, když je vidět.
- Zapracováno do skillu.

*workflow · jistota: vysoká · záznam z 2026-11-06*

## Skill testovat napříč segmenty, okrajové případy nechat ručně
- Testovací sada skillu má pokrýt různé typy vstupů (v původním případě rodinný dům, bytový dům, sportoviště, památka, složitý tvar), jinak šablony tajně předpokládají jeden segment. Tahle půlka je zobecnění Clauda, jen návrh.
- Zároveň nepřenášet do skillu každý okrajový případ: dva zbytky zůstaly ruční, protože by skill zbytečně nafoukly. Rozhodnutí zapsal Claude, Kuba ho nerozporoval.

*best practice · jistota: střední · záznam z 2026-11-06*

## Nezávislá kontrola agenty s podstrčenou chybou (kanárek)
Závěrečná kontrola výstupu, který jde ke klientovi. Schváleno Kubou, v praxi našla věci, které žádný test neodhalil.

- Recenzenti jsou čerství agenti (general-purpose, nikdy fork), práci neviděli. Každý má roli a personu: Technik (čísla, fyzika, návody), Majitel nebo zákazník (rozumí tomu, předloží to, co mu chybí k rozhodnutí), Řemeslo (design a copy).
- Rychlý režim (úvodní výstup): Technik a Majitel. Plný režim (jde ke klientovi, nový segment): všichni tři.
- Kanárek: v kopii pro recenzenty změnit jedno klíčové číslo. Kdo ho nenajde, jede znovu s ostřejším briefem.
- Recenzent dostane: roli, objekt v jedné větě, cesty k renderu (PNG pro všechny, zdroj a data jen pro Technika a Řemeslo), povinné otázky a jednotný tvar výstupu (tabulka: priorita, kde, nález).
- Kolo 1 paralelně (2 až 3 minuty). Hned opravit vše, co není obchodní rozhodnutí člověka. Kolo 2: opravy ověří už jen jeden agent (Marketér) proti tabulce z kola 1. Třetí kolo ne.
- Jednou na verzi výstupu, nikdy na draft.
- Report: „Kontrola: N nálezů, opraveno X, zamítnuto Y (proč), na tobě Z“, pod tím seznam Z po jednom řádku.
- Související pravidlo: jedna hodnota pro jednu veličinu napříč celým výstupem.

*skill · jistota: vysoká · záznam z 2026-11-05*

## Vzor skillu: z jakýchkoli podkladů k nabídce
Architektura klientského skillu, kterou jde zopakovat jinde:
- SKILL.md jako kontrolní seznam kroků
- references/ po tématech, jedna tabulka „na co → který soubor“
- skripty na výpočet, render a kontrolu, šablony se sloty
- krok 1 vypíše, jaké vstupy přišly a co chybějící dělá s přesností
- potvrzovací brána před výstupy
- závěrečný krok kontrola: čísla proti datovému souboru, seznam otevřených bodů, otevřít každý výstup, nezávislá kontrola agenty
- design systém se do nových artefaktů kopíruje jako tokens.json (copy_file), ne přepisem

Skill sám patří klientovi, do vlastního gitu jen vzor. Kuba skill vedl a používá na více zakázkách.

*skill · jistota: střední · záznam z 2026-11-05*

## Skills feedback dokument jako smyčka zlepšování skillů
- Každý test skillu = sekce s tabulkou (problém nebo návrh, priorita, stav). Sekce Hotovo s datem a verzí skillu.
- Spouštěč v chatu: „hoď to do skills feedback“.
- Po sérii testů triáž: sloučit duplicity, přiřadit soubor ve skillu a typ, prioritu Vysoká opravit hned, zbytek po Kubově OK.
- Testovací objekty se stávají regresní sadou.
- Triáž v praxi: ID podle oblasti (I ilustrace, D data a deck, A nálezy kontroly agenty), sloupce bod, testy, soubor ve skillu, typ, priorita, stav. Verze skillu datem (2026-11-05.2).

Založil Kuba a uložil jako pravidlo projektu, používá se. Výsledek: 37 bodů ze čtyř testů zapracováno během dvou dní, na Kubovi zůstala jen rozhodnutí.

*workflow · jistota: vysoká · záznam z 2026-11-05*

## Surová v1 jako duplikát před ruční úpravou výstupu skillu
Když se výstup skillu bude ručně dotahovat, nejdřív uložit jeho surovou verzi jako samostatný artefakt (v1).

Proč:
- odkaz na artefakt vždy vede na nejnovější verzi a starší stav už Claude neotevře
- rozdíl mezi v1 a upravenou verzí je nejlepší důkaz, co skill neumí

Schváleno Kubou. Při testech skillu se v1 duplikáty musely vytvářet zpětně ručně, proto je dělat předem.

*workflow · jistota: vysoká · záznam z 2026-11-05*

## Creator/Critic smyčka na pravidlové slidy
- Creator navrhne obsah a specifikaci.
- Na každý výstup a kolo jeden čerstvý Critic subagent. Jen čte: vidí kritéria, existující pravidla, screenshot a metadata, nikdy uvažování Creatora.
- Opravují se jen námitky, max 2 kola, pak přijde Kuba.
- Všechno se dělá jako kopie, originál zůstává.
- Loop log vedle výstupu: čtenáři, námitky, co se aplikovalo, co zůstává otevřené, metrika (vzneseno, aplikováno, otevřeno).
- Čísla bez zdroje označit [PROPOSAL].

Schváleno Kubou: po prvním běhu (23 námitek, 17 plně aplikováno) chtěl stejné zpracování na další slidy. Pozor: kritik si taky může vymýšlet.

*workflow · jistota: střední · záznam z 2026-11-03*

## Skill brand-studio: co v něm je klíčové
Kubův brandingový partner pro strategii, positioning, naming, claimy, copy, kampaně, identitu, art direction, obaly, manuály, craft a AI produkci. Od jednovětného nápadu po projekt s historií.

Klíčové stavební prvky:
- house view: acts not ads; všechno je zajímavé, když víš dost; minimální, ale ne prázdné
- inventář klienta: 8 až 12 věcí, které má jen on
- věta nápadu „[věc klienta] se stane [prvkem]“ s testem konkurenta
- Brand Lock: každý vstup řídí jen něco
- kanon (canon.md), tests.md se třemi zadáními, Gotchas z Kubových oprav

Plný text je v účtovém skillu, úpravy přes návrh SKILL.md. Kuba ho uložil a používá, schváleno.

*skill · jistota: vysoká · záznam z 2026-10-17*

## Skill designing-visuals: řemeslo provedení
Řemeslo provedení pro cokoli vizuálního (plakát, obal, post, deck, web):
- sbírat skutečné podklady, nejdřív slova
- systém jako pojmenované role, jeden dominantní prvek
- render a kritika max ve třech kolech
- nikdy neukazovat vizuál, který Claude sám neviděl

Pravidla z dat 247 award webů (zdroj: taste-skill):
- málo velikostí daleko od sebe
- akcent pod 5 %
- nápad dojde až do posledního pixelu (patička, ceník, zadní strana obalu)
- substance před zdrženlivostí

Pravidla klienta mají přednost. Oddělen z brand-studio na Kubův podnět, schváleno. Data jsou z webů, na print převedená úsudkem (jistota přenosu střední).

*skill · jistota: vysoká · záznam z 2026-10-17*

## Skill making-skills: jak stavět a udržovat skilly
Návrh, psaní, test a údržba skillů pro Kubu:
- než začne, chce 2 až 3 reálné příklady, co se bez skillu kazí a jaká slova ho spustí
- bez opakování a chyby doporučí uložený prompt místo skillu
- tři testovací zadání předem: jednovětné, typické, chaotické
- popis je spoušť; přídavná jména překládat na pravidla
- SKILL.md pod 300 řádků, reference jen jednu úroveň hluboko, sekce Gotchas
- každá Kubova stížnost se změní na pravidlo, gotcha nebo test
- úpravy přes návrh SKILL.md, ne nahráváním archivu

Postaven z oficiálních best practices Anthropicu (Skill authoring best practices) a zkušeností jiných autorů. Kuba ho používá, schváleno.

*skill · jistota: vysoká · záznam z 2026-10-17*
