---
typ: know-how
zdroj: "Vault inbox, sber z projektu (zobecneno, bez klientskych dat)"
jistota: "u kazde polozky zvlast"
datum: 2026-11-25
tags: [know-how, sber]
aktualizovano: 2026-11-25
---
# Pasti z AI práce na zakázkách

Co se pokazilo a jaké pravidlo z toho plyne. Zobecněno z klientských projektů, bez klientských dat. Plné znění záznamů je ve Vault inboxu). Jistota je u každé položky.

## Formát klientského dokumentu hledaný čtyřikrát
Co se pokazilo: dokument pro klienta vznikl ve čtyřech formátech, než sedl (Docs, omylem slidy 16:9, A4 v Design canvasu, nakonec A4 na výšku jako pptx pro Google Slides plus bílá Docs verze s textem 1:1 na úpravy a tisk). Staré verze zůstaly viset v seznamu artefaktů.

Pravidlo:
- Před první verzí se zeptat: kde klient dokument otevře a bude upravovat, v jakém poměru stran, jestli se tiskne.
- Typ Slides v Claude umí jen na šířku; A4 na výšku = pptx s vlastní velikostí stránky.
- Staré verze hned označit v logu zakázky (role: starý, omyl, ke smazání).

*past · jistota: vysoká · záznam z 2026-11-20*

## Řešení vybrané podle snadno počitatelné metriky, ne podle odborného pravidla
Co se pokazilo: skript vybral uspořádání podle toho, které dá víc kusů, a výsledek porušil odborné pravidlo (o orientaci rozhoduje světová strana, ne počet). Chytil to technik klienta.

Pravidlo:
- Když o volbě rozhoduje fyzikální nebo odborné pravidlo, nemaximalizovat metriku, která se snadno počítá.
- Pravidlo od odborníka zapsat do skillu jako „pravidlo, ne odhad“, i s chybou, kterou opravuje.
- Klíčový vstup (např. sever) číst z každého výkresu zvlášť, každý list může být otočený jinak.
- Bez klíčového vstupu výstup řekne „neznámý“ a volí člověk.

*past · jistota: vysoká · záznam z 2026-11-05*

## Sběr projektu do vaultu: co se pokazilo a pravidla do příště
Sebereflexe Clauda po prvním sběru jednoho projektu (na Kubův pokyn).

Fungovalo: průběžný zápis po dávkách; čtení změn v dokumentu před zápisem (paralelní sessiony nic nepřepsaly); šablona záznamu (Co, Kontext, Jistota, Cíl v gitu) nutí rozlišit schválené od návrhu; skill a jeho reference jako nejbohatší zdroj.

Pokazilo se:
- První kolo jelo hlavně ze shrnutí konverzací.
- Claude převzal cizí závěr „obrázky v canvasu nejdou přečíst“, aniž to zkusil.
- Jednou dokončil useknutou citaci po svém.
- Překlepy při dlouhých zápisech.
- Cílové cesty v gitu odhadoval bez znalosti struktury repa.

Pravidla: zdroje v pořadí skill, artefakty, komentáře, knowledgebase, až potom chaty; než řeknu „neumím“, zkusit to; shrnutí je stopa, ne důkaz; useknutý text nedoplňovat.

Dodat na začátku: strom cílového repa s větou ke každé složce, seznam toho, co už v něm je, pravidlo pro odkazy na klientské artefakty, rozpočet a kde přestat, jeden ideální záznam od Kuby.

*past · jistota: vysoká · záznam z 2026-11-25*

## Komentář k odrážce není pokyn rozepsat ji
Co se pokazilo: na Kubův komentář k jedné odrážce ji Claude rozepsal do dlouhého principu. Kuba: „tys to jenom hloupě přepsal, za mě je tohle spíš něco, co si obecně zapsat a zapracovat k brandu, ne to tady pitvat u odrážky“. Podobně jinde: „tohle má být jedna odrážka jako příležitost, ne že se v tom budeš takhle patlat“.

Pravidlo:
- Rozsah úpravy odpovídá místu v dokumentu.
- Když komentář nese obecný princip, zapsat ho do kontextu značky (brand-context) a v dokumentu nechat jednu krátkou větu.
- Slabá slova a stavby (např. „není X, je Y“) dostanou od Kuby jen „meh“: řešit napřímo, bez obratu.

*past · jistota: vysoká · záznam z 2026-10-18*

## Směr označený za „basic“ nesl pozdějšího vítěze
Co se pokazilo: v prvním kole art direction dostal technický směr od Kuby „hrozně basic“, pochválen byl jen jeden jeho prvek. Klient si později vybral technicky konzervativní řešení, přímého potomka toho směru. Claudem doporučený lidský směr prohrál a zůstal jako kampaňová vrstva.

Pravidlo:
- Z každého kola zapsat prvek, který Kuba pochválil, a nestáhnout ho spolu se zamítnutým směrem.
- U technického kupce (komise, jednatel) nebrat „lidský a teplý“ jako výchozí doporučení; nechat proti němu stoupnout přesný směr.

*past · jistota: střední · záznam z 2026-10-22*

## Deck odešel s kresbou jiného objektu
Co se pokazilo: ve slepém testu měl deck na titulce jiný objekt, protože kresbu nikdo neporovnal s fotkou; poznámka ve slidu to dokonce přiznávala.

Pravidlo:
- Žádný výstup s kresbou skutečného objektu neodejde bez porovnání s fotkou: počet podlaží, samostatně nebo mezi sousedy, strana ulice a sever, druh fasády, klíčové prvky.
- Nesoulad opravit ve vstupu, nikdy překreslením PNG.
- Ve skillu vedeno jako samostatný krok kontroly.

*past · jistota: vysoká · záznam z 2026-11-05*

## Nedorovnávat výsledek na cizí výstup laděním čísel
Co se pokazilo: Claude ladil parametry modelu (odstupy, náklon), dokud počty neseděly se screenshotem z cizího nástroje, a z toho screenshotu navíc špatně vyčetl jedno nastavení. Verze šla do koše.

Pravidlo:
- Rozdíl proti cizímu výstupu vysvětluj pravidly ze zdroje (návod výrobce, norma), ne laděním čísel.
- Technické hodnoty (např. odstupy) brát přímo z návodu systému.
- Když rozdíl zůstává, zeptej se na nastavení toho nástroje a přestaň hádat.

Opravil Kuba.

*past · jistota: vysoká · záznam z 2026-11-20*

## Interní poznámky ve veřejných poznámkách řečníka
Co se pokazilo: poznámky řečníka ve sdíleném decku jsou veřejně čitelné a obsahovaly jména z týmu, pochybnosti o vlastních tvrzeních a pokyny typu „ještě ne ven“. Našli to až nezávislí recenzenti. Opakovalo se na další zakázce; stejný problém u poznámek „pro Kubu“ a hodin v klientském dokumentu.

Pravidlo, dvě vrstvy:
- Poznámky v decku jen pro prezentujícího.
- Interní věci (k ověření, zdroje, pochybnosti) mimo deck, jen v seznamu „K ověření“.
- Před odesláním čistá verze. Zákaznická verze řádky se zástupkou XY vypustí, XY nikdy k zákazníkovi.

*past · jistota: vysoká · záznam z 2026-11-05*

## Hodnoty z pilotu natvrdo v šabloně prosakují do jiných zakázek
Co se pokazilo: šablona slidů měla natvrdo hodnoty z pilotní zakázky (technický parametr, příkladové údaje, text o situaci jiného zákazníka) a ty se objevily ve výstupu pro úplně jiný případ, včetně špatného souhrnného čísla na titulním slidu. Potvrzeno ve dvou projektech.

Pravidlo:
- V šabloně jen sloty {{SLOT}}, žádné konkrétní hodnoty z minulého případu.
- Hodnoty vždy z potvrzených dat aktuální zakázky.
- Před publikací lint: vypíše nevyplněné sloty a každou hodnotu, která nesedí s potvrzenými daty. Řádek KONTROLA blokuje publikaci.

Schváleno Kubou.

*past · jistota: vysoká · záznam z 2026-11-05*

## Skill se skripty se pořád ptá na povolení příkazů
Co se pokazilo: SKILL.md říkal „spouštěj ze složky skillu“, takže Claude dělal cd do složky mimo pracovní adresář a řetězil příkazy. Aplikace se pak na každý ptala.

Pravidlo do každého skillu se skripty:
- volat skript celou cestou, jeden obyčejný příkaz na volání,
- soubory zakázky držet v pracovní složce,
- nikdy cd do složky skillu, nikdy do ní nezapisovat,
- pip install jen když skript hlásí chybějící knihovnu.

Ptát se dál budou jen nové domény, publikace a spouštění agentů. Zmírnilo, úplně neodstranilo.

*past · jistota: střední · záznam z 2026-11-05*

## Přeškálování celého modelu kvůli jednomu rozměru
Co se pokazilo: jeden ručně změřený rozměr neseděl a Claude kvůli němu zmenšil celý model, i když ostatní reference seděly. Ten rozměr ve skutečnosti měřil jiný bod.

Pravidlo:
- Sporný rozměr nejdřív ověř proti ostatním hranám (musí se sečíst).
- Vypiš tabulku rozdílů s hypotézou, co se měřilo špatně.
- Nikdy neškáluj celý model kvůli jedné hodnotě.
- Ruční poznámky, kterým nerozumíš, vypiš a zeptej se.

Opravil Kuba, pravidlo je ve skillu.

*past · jistota: vysoká · záznam z 2026-11-04*

## Všechny AI varianty identity vypadaly stejně
Co se pokazilo: čtyři směry identity vyšly jako jeden vzorec (barevná plocha, obří symbol, bílý grotesk). Kuba: „vypadají furt stejně“.

Pravidlo:
- Před generováním vizuálů inventura 8 až 12 věcí, které má jen tahle značka (nejlépe čin, ne slogan), a jedna věta nápadu.
- První dvě kola dělat s renderem a kontrolou před ukázáním.

*past · jistota: vysoká · záznam z 2026-10-17*

## Konkrétní kotva v prvním kole a důvod u každého schválení
Co se pokazilo: konkrétní reference (fotky, příspěvek, estetika jiné značky) přišly až ve třetím kole po dvou abstraktních, dvě kola art direction byla nazmar. Schválení navíc bývá stručné a bez důvodu, takže se úspěch těžko opakuje.

Pravidlo:
- U vizuálů chtít konkrétní kotvu hned v prvním kole.
- U každého schválení se zeptat, který prvek rozhodl, a zapsat ho (decisions log má sloupec „Proč: prvek, který fungoval“).

Vzorce jsou odvozené Claudem z mála dat. Kuba profil přijal a sloupec v logu používá.

*past · jistota: střední · záznam z 2026-10-16*

## Než postavíš nástroj nebo mockup, projdi repo a jeho pravidla
Co se pokazilo: několik kol mockupů produktových stránek vzniklo podle živého webu, než se otevřelo repo. V repu už existoval skill, který dělal přesně zadanou věc z pevné šablony, a mockupy porušovaly jeho pravidla (stíny, jména klientů, sekce navíc, jazyk).

Pravidlo:
- U klienta s kódem nebo design systémem nejdřív požádat o repo a přečíst DESIGN-SYSTEM, decisions a .claude/skills. Teprve pak navrhovat.
- Nové sekce mimo šablonu jen jako návrh do handoffu.

Jen návrh Clauda, Kuba ho jako pravidlo nepotvrdil.

*past · jistota: střední · záznam z 2026-11-19*

## Grafy jako náhodné čáry v explainer videu
Co se pokazilo: animovaný explainer měl pěknou motion grafiku, ale grafy nic neukazovaly a tempo bylo moc rychlé. Kuba: „ty grafy reálně nic neukazujou, přijde mi to jako random visual z čar“, „musí mít třeba 2x tolik času“.

Pravidlo:
- Každý graf ve videu stavět z reálných dat se zdrojem. Ilustrační křivky vyhodit.
- Délku určuje hustota informací, ne pevná stopáž (video se po předělání s ověřenými daty prodloužilo ze 44 na 80 s).

Schváleno Kubou.

*past · jistota: vysoká · záznam z 2026-11-16*

## Obrázky z typovaných artefaktů: žádné obchvaty přes screenshoty
Co se pokazilo: Claude potřeboval vizuály z decku a canvasu, artefaktové nástroje vracely jen text slidů (obrázky readable false, copy_asset odmítl), tak je ořezával ze screenshotů v prohlížeči. Kuba: „šel jsem na to složitě a plýtvali jsme drahým modelem“.

Pravidlo:
- Když obrázky z typovaných artefaktů (Slides, Design) nejdou vzít, hned to říct a požádat o export nebo vzít, co je. Žádné složité obchvaty.
- Odkaz na artefakt vždy vede na nejnovější verzi, starší stav nejde zpětně otevřít.

Stav nástrojů k polovině listopadu 2026, Kuba potvrdil. Pozdější oprava (25. 11.) uvádí, že u artefaktů vlastněných Kubou jdou obrázky číst přes list_assets a read_asset: nejdřív zkusit to.

*past · jistota: vysoká · záznam z 2026-11-12*

## Šablonová ilustrace z jiného projektu na titulním slidu
Co se pokazilo: skill kreslil objekt na titulní slide vždy stejnou šablonou z předchozí zakázky (včetně jejích detailů), a to u tří různých objektů. Kuba: „je špatně, chápu, že je složitá, ale takhle nevypadá“.

Pravidlo:
- Každý vygenerovaný vizuál reálné věci před publikací porovnat se zdrojovými fotkami.
- Když šablona nesedí, říct to a kreslit na míru. Nepoužít šablonu tiše.

Schváleno Kubou.

*past · jistota: vysoká · záznam z 2026-11-05*

## „Opraveno“ bez ověření u vizuální chyby

Pravidlo:
- Při nahlášené vizuální chybě izolovat díl, ověřit čísly nebo souřadnicemi a teprve pak říct „opraveno“.
- U kreseb mít sdílený otestovaný helper na viditelnost stěn a regresní test.

Kuba výslovně: „zapiš feedback, ať se to neděje“. Schváleno.

*past · jistota: vysoká · záznam z 2026-11-05*

## Kritik v Creator/Critic smyčce vymýšlí taky
- Co se pokazilo: v Creator/Critic smyčce Critic dvakrát navrhl opravu, která by porušila pravidla značky (vymyslel nový produktový claim a chtěl smazat logo). Creator zároveň spároval claimy se špatným produktem a stejná chyba zůstala na jiném boardu, protože se opravovalo jen nahlášené.
- Pravidlo: skeptický kritik potřebuje stejnou kontrolu jako tvůrce; každou jeho opravu prověřit proti pravidlům značky.

*past · jistota: střední · záznam z 2026-11-03*

## Krémová s terakotou je AI default
- Co se pokazilo: ve skillu bylo pravidlo „teplé plátno místo bílé“ (opsané z rozboru DESIGN.md velkých značek), jenže krémová s terakotou je dnes nejrozpoznatelnější AI look.
- Pravidlo: barvu podkladu a akcentu odvodit z materiálu klienta nebo z reálné fotky. „Zahřát to“ není oprava generické práce.
- Kuba potvrdil, pravidlo přepsalo starší.

*past · jistota: vysoká · záznam z 2026-10-17*

## Screenshoty z map nesmí do výstupu
- Co se pokazilo: skill nikde neříkal, že fotky z map (snímky Google, fotky uživatelů) nejdou do decku kvůli autorským právům.
- Pravidlo: screenshoty z map a Street View jsou jen podklad pro měření a kreslení. Na slide jde vlastní kresba, vlastní fotka nebo dodaný materiál.
- Právní výklad podmínek map není ověřený. Zapracováno do skillu.

*past · jistota: střední · záznam z 2026-11-06*

## Manuál sázený defaultním písmem působí jako čistá Figma
Co se pokazilo: celý brand manuál byl sázený v Inter s defaultním prostrkáním místo písma značky, včetně slidu, který písmo značky představuje. Audit to označil za největší brzdu high-end dojmu: Inter ExtraBold je nejčastější „Figma look“.

Pravidlo: u manuálu nebo decku je první kontrola, jestli je sázený skutečným písmem značky a s optikou pro velké stupně. Náhradní písmo jen dočasně a označené.

Poznámka: zjištění Clauda z auditu. Známá příčina: API vlastní písma nenačte (Inter jen při editaci), přepnutí na písmo značky se dělá ručně.

*past · jistota: střední · záznam z 2026-10-19*

## Jedna šablona na většině slidů zabije rytmus decku
Co se pokazilo: většina slidů manuálu stála na jedné šabloně „velký nadpis nahoře, řada sloupců dole“, tedy dvě layout rodiny slepené do jedné a dvě ohniska. Deck neměl rytmus. K tomu sloupce mimo grid (pět nebo sedm na 12sloupcové mřížce) a sousední velikosti písma o jeden stupeň.

Pravidlo:
- každý slide přiřadit jedné layout rodině a jedné myšlence
- sloupcovou řadu jen pro skutečně paralelní položky a jen v dělitelných počtech (12 = 4 × 3, 6 × 2, 3 × 4)
- sousední velikosti písma aspoň o dva stupně od sebe
- jedno hero číslo na slide, ostatní jako index

Zjištění Clauda nad Kubovou rubrikou, přijetí oprav Kubou není doložené.

*past · jistota: střední · záznam z 2026-10-19*

## Kotvy přišly až po zamítnutí, dvě kola art direction nazmar
Co se pokazilo: první zadání vizuálů bylo abstraktní (škála „od striktní po hravou“), Claude stavěl naslepo a bez kontroly renderu. Kuba: „hodně slabé“, „chybí tomu craft“. Žánry přišly ve druhém kole, konkrétní kotvy (reálné fotky, referenční značka, odkaz) až ve třetím, a teprve pak „dost slušné“.

Pravidlo: před prvním vizuálem vyžádat 3 kotvy (reference, co z ní vzít, čeho se vyvarovat) a reálnou surovinu klienta. Bez nich raději říct, že to bude naslepo, než generovat.

Analýza Clauda; pravidlo už je v testech skillu brand-studio („ask for 3 anchors before any visuals“), takže nepřímo schválené.

*past · jistota: vysoká · záznam z 2026-10-13*
