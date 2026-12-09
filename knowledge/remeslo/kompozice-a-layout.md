---
tema: Kompozice, layout a spacing
zdroj: viz Zdroje na konci
jistota: >
  střední celkem. Vysoká: Gestalt seskupování a figura a pozadí (review), slabý důkaz pro zlatý řez a třetiny, √2 formáty, Material 4 a 8. Střední: pohyb oka (web ano, tisk málo dat), rovnováha (Arnheim doslova neplatí). Nízká až střední: konkrétní poměry mezer, optický střed, safe zóny (praxe a sekundární zdroje). Žádnou knihu jsem v této rešerši nečetl celou, plné texty studií nešly stáhnout (síť blokovaná), čerpáno z abstraktů a výtahů.
aktualizovano: 2026-12-08
---

# Kompozice, layout a spacing

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Plakát nebo key visual | §3 Hierarchie, §4 Rovnováha, §8 Okraje, §9 Pohyb oka, §13 Kontrolní seznam |
| Šablony postů a bannerů v jednom systému | §6 Mřížky, §7 Spacing, §12 Adaptace na formáty; formáty v `socialni-site.md` |
| Manuál, katalog, víc stran | §6 Mřížky, §7 Spacing systém, §10 Rytmus |
| Pitch deck nebo prezentace | §3 Hierarchie, §6 Mřížky, §8 Negativní prostor |
| Logo a značka v ploše, optické korekce | §11 Optické zarovnání, §5 Proporce (bez mýtů) |
| Revize cizího layoutu, co nesedí | §2 Gestalt, §3 Hierarchie, §13 Kontrolní seznam |
| Web, deck nebo UI: čísla, poměry velikostí, zarovnání a kontrola skriptem | `pomery-a-hierarchie.md` (tahák a „Jak ověřit v kódu“) |

Kdy použít: před každým plakátem, obalem, prezentací, postem nebo webem, když se rozhoduje mřížka, mezery, okraje, hierarchie a umístění. Cíl: kompozice postavená na ověřených principech, ne na pocitu ani na mýtech.

Navazuje na, neopakuje: `designing-visuals` sekce Layout, Typography a Critique (data z 247 oceněných webů: těsné okraje, kotevní linie, mimo střed, jedna dominanta, squint, rozbití systému jednou); `.claude/skills/designing-visuals/references/impeccable.md` (seskupení blízkostí před kontejnery, failure patterns); `typografie.md` (škála písma, baseline v editorialu); `fotografie.md` (ořezy pro formáty). Kde to tam je, tady jen odkaz. Při rozporu platí skill, rozpory jsou na konci.

## 1. Proč pevná pravidla a kdy je porušit
- **Pravidla šetří rozhodnutí.** Jednotka, škála, mřížka a okraje se volí jednou na začátku; pak se každá mezera vybírá ze seznamu, ne vymýšlí. Müller-Brockmann i Gerstner (program místo jednoho řešení) to staví jako ekonomii i etiku řemesla. [praxe, autorita]
- **Systém je to, co dělá porušení čitelným.** Jedna výjimka (obraz přes okraj, jeden centrovaný řádek) působí jako rozhodnutí jen tehdy, když zbytek drží. Viz skill „Break the system once“. [praxe]
- **Porušit, když:** obsah nesedí do žádného pole (fotka, kterou nejde ořezat), značka má vlastní pevné pravidlo, nebo optika říká něco jiného než čísla (sekce 11). Porušení zapsat jednou větou do kritiky. [praxe]
- **Nepovažovat za zákon:** zlatý řez, třetiny, F-pattern a Gutenbergův diagram mají slabší důkaz, než se tvrdí (sekce 5 a 9). Používat jako nástroje, ne jako argument klientovi. [důkaz]

## 2. Gestalt principy prakticky
Review Wagemans a kol. 2012 shrnuje sto let výzkumu: klasické principy (blízkost, podobnost, dobré pokračování) platí, přibyly nové (společná oblast, spojitost, synchronie), a principy spolu soutěží, výsledek závisí na jejich relativní síle. [důkaz]

| Princip | Co říká | Jak to použít | Typická chyba |
|---|---|---|---|
| **Blízkost** | Bližší prvky patří k sobě. Kubovy a kol. 1998: síla seskupení klesá exponenciálně s **relativní** vzdáleností, ne absolutní. [důkaz] | Řídit skupiny poměrem mezer: mezera uvnitř skupiny zřetelně menší než mezi skupinami, prakticky aspoň 1 : 2. [praxe, opřeno o relativní vzdálenost] | Popisek stejně daleko od fotky nad i pod; nadpis uprostřed mezi dvěma bloky. |
| **Podobnost** | Stejná barva, tvar, velikost, řez = jedna třída. [důkaz] | Jedna role, jeden vzhled (všechny ceny stejně). Rozlišit třídy výrazně, ne o kousek. [praxe] | Dva skoro stejné odstíny nebo velikosti: oko čte chybu, ne záměr. |
| **Společná oblast** | Prvky v jedné ohraničené ploše se seskupí (Palmer 1992). [důkaz] | Pole barvy nebo tónu místo rámečku, až když blízkost nestačí. [praxe] | Karta v kartě, rámeček kolem všeho (impeccable: ghost card). |
| **Spojitost** | Fyzicky spojené prvky (linka, sdílená plocha) se seskupí; uniform connectedness umí přebít blízkost i podobnost (Palmer a Rock 1994, podle Han a kol. 1999). [důkaz] | Linka mezi daty v tabulce, obraz spadávající do pole textu. Silný nástroj, proto střídmě. [praxe] | Dělicí linky všude: spojí, co spojené být nemá. |
| **Uzavření** | Oko doplní neúplný tvar. [důkaz] | Ořez objektu hranou formátu, logo z mezer, vynechaná část písmene. [praxe] | Ořez tak velký, že tvar už nejde poznat. |
| **Dobré pokračování** | Linie a směr pokračují tam, kam míří (integrace kontur). [důkaz] | Řádek textu, horizont, pohled postavy nebo diagonála vedou oko k dalšímu prvku. [praxe] | Pohled nebo šipka míří ven z formátu. |
| **Figura a pozadí** | Za figuru se bere spíš menší, konvexní, symetrická, obklopená a **dolní** oblast (Vecera a kol. 2002, nezávisle na kontrastu a pohybu očí). [důkaz] | Negativní prostor jako tvar; u log a ikon zkontrolovat obě čtení. [praxe] | Text na plochu, kterou oko čte jako figuru (pruh nahoře), splývá s obrazem. |
| **Společný osud** | Co se hýbe spolu, patří k sobě. [důkaz] | V motion: skupina vjíždí spolu, ne každý prvek zvlášť (viz `motion.md`). [praxe] | Stagger, který rozbije skupinu na jednotlivosti. |
| **Prägnanz** | Vnímání volí nejjednodušší výklad. Pojem je teoreticky vágní (Wagemans II). [důkaz pro jev, hypotéza pro výklad] | Méně tvarů, čistší obrysy, jasné osy; složitost dát do obsahu, ne do struktury. [praxe] | Pět velikostí, šest okrajů: nejjednodušší výklad nejde najít. |

## 3. Vizuální hierarchie a váha
- **Co přitáhne oko zdola nahoru (bottom-up):** lokální kontrast jasu, barvy a orientace; modely salience (Itti a Koch) předpovídají první fixace i na webu, ale samy slabě; lepší modely přidávají tváře, text a polohu (Shen a Zhao 2014). [důkaz] Tváře a text táhnou pohled silně. [důkaz, podle paměti, v této rešerši neověřeno zdrojem]
- **Pořadí sil v praxi:** velikost, kontrast tónu, barva (sytost proti neutrálnímu okolí), izolace (prázdno kolem), poloha (nahoře a vlevo u čtenářů zleva), tvář nebo pohled, pohyb. [praxe] Úkol diváka přebije všechno: kdo hledá cenu, najde cenu (Buscher a kol. 2009: pozornost závisí na úkolu). [důkaz]
- **Jedna dominanta, pak dva až tři stupně.** Skill: squint, dvě až tři masy jasně jiné velikosti. Každý stupeň se má od dalšího lišit aspoň ve dvou proměnných (velikost a tón, velikost a poloha). [praxe]
- **Squint test** (rozmazat, přimhouřit, zmenšit na palec) je praktická náhrada periferního vidění; Rosenholtz (MIT) ukazuje, že periferie vidí strukturu a shluky, ne detail, a že modely salience a nepořádku pomáhají při rozhodování mezi návrhy. [důkaz pro periferii, praxe pro test]
- **Izolace je nejlevnější hierarchie.** Malý prvek v prázdnu vyhraje nad velkým v davu. [praxe]
- **Soutěž principů:** blízkost, podobnost a společná oblast se sčítají i přebíjejí (Wagemans). Když se mezery a barvy hádají (blízko u sebe, ale jiná barva), vyhraje to silnější a čtenář se splete; v layoutu nechat principy táhnout jedním směrem. [důkaz pro soutěž, praxe pro pravidlo]
- **Typické selhání hierarchie:** všechno tučné; tři stejně velké fotky bez vítěze; akce stejně výrazná jako druhořadý odkaz; nejsilnější kontrast na logu místo na zprávě. [praxe]
- **Kontrola:** napsat pořadí 1, 2, 3, jak oko skutečně jde po rozmazaném renderu, a porovnat se záměrem (sekce 9).

## 4. Rovnováha a napětí
- **Arnheim:** formát má „strukturní kostru“ (střed, osy, úhlopříčky); prvek na kostře je stabilní, mimo ni napjatý; váha prvku roste se vzdáleností od středu (páka), s velikostí, sytostí, izolací a pravidelností tvaru. [praxe, autorita]
- **Doslova neplatí.** McManus a kol. 2011: fyzikální výklad (těžiště obrazu) testy nepotvrdily, u jednoduchých disků se lidé chovali proti němu; u asymetrických fotografií ale těžiště leželo blízko osy. Rovnováha je tedy skutečný jev, jen se nedá spočítat jako váha. [důkaz]
- **Střed táhne.** Palmer a kol. 2008: jeden objekt čelem k divákovi lidé nejraději vidí **ve středu**; objekt otočený do strany raději posunutý tak, aby **hleděl do formátu** (inward bias, víc místa před pohledem). [důkaz] Pro web a plakát skill dává přednost kompozici mimo střed; to se netýká jednoho objektu ve fotce, ale celé stránky (rozpor viz konec).
- **Symetrie** = klid, autorita, monument, obal na regálu. **Asymetrie** = pohyb, příběh; vyvažuje se protiváhou (velká světlá masa proti malé tmavé, prázdno proti hustotě). [praxe]
- **Diagonála** je nejsilnější napětí; ve formátu na výšku i na šířku vede oko z rohu do rohu. Jedna dominantní diagonála, ne tři křížící se. [praxe]
- **Optický střed:** jediný prvek vycentrovaný geometricky působí nízko; posunout mírně nahoru (běžná praxe zhruba o 2 až 5 % výšky formátu). [praxe, číslo neověřené studií]
- **Kontrola rovnováhy:** zrcadlit render vodorovně a svisle. Když se zrcadlená verze „překlopí“ nebo jedna čtvrtina nese všechnu hmotu bez protiváhy, upravit. [praxe]

## 5. Proporce: co z toho funguje
- **Zlatý řez (1 : 1,618).** Markowsky 1992: většina tvrzení o jeho výskytu v umění a architektuře (Parthenon, pyramidy) je nepravdivá nebo zavádějící. Fechner (1876) našel preferenci; od té doby je zhruba stejně studií pro i proti; Godkewitsch ji vysvětlil polohou obdélníku v nabízené řadě; Boselie 1992 nenašel rozdíl mezi 1,5 a 1,618; McManus 1980: „středně dobrý důkaz“, ale nejasné, zda jde o zlatý řez, nebo obecně o poměry kolem 1,5 až 1,75. [důkaz] **Závěr:** obdélníky kolem 3 : 2 až 16 : 9 se líbí, žádné magické číslo. Zlatý řez klientovi neprodávat jako důvod, že je něco krásné.
- **Pravidlo třetin.** Amirshahi a kol. 2014: v kvalitních fotografiích a malbách hraje jen malou roli; Palmer: lidé u jednoho objektu preferují střed a pohled do formátu. [důkaz] **Místo toho:** jasně ve středu (monument, produkt, portrét čelem) nebo jasně mimo (pohyb, pohled, prostor pro text); nikdy „trochu vedle“. Třetiny jsou rozumný první odhad pro horizont a pro kotevní linii.
- **Kánony stránky** (Van de Graaf, Villard, Rosarivo): okraje 1/9 a 2/9 strany, sazební obrazec ve stejném poměru jako strana, okraje vnitřní : horní : vnější : dolní = 2 : 3 : 4 : 6; Tschichold preferoval stránku 2 : 3. Historická rekonstrukce; mnoho dobrých knih žádný kánon nemá. [důkaz pro geometrii, praxe pro použití] Použít u knihy, výroční zprávy, manuálu; ne u plakátu a webu (skill: těsné okraje).
- **√2 a DIN (ISO 216).** Poměr 1 : 1,414 je jediný, který po přeložení napůl zachová proporci (Lichtenberg 1786, DIN 476, ISO 216; A0 = 1 m²). [důkaz] Praxe: layout pro A4 jde na A5, A3 nebo A2 beze změny kompozice, jen měřítko. Jinde (poster 50 × 70, obal, obrazovka) ne.
- **Modulární škála.** Bringhurst: škála jako hudební stupnice harmonických poměrů; Tim Brown 2011 ji přenesl na web (poměr plus základ, i dvojitá škála); Every Layout svazuje poměr s prokladem textu (proklad 1,5, poměr 1,5). [praxe, autorita] Recenzenti Bringhurstovu hudební analogii stránek označují za numerologii. [praxe] **Závěr:** škála je užitečná, protože omezí volbu a dá velké kroky, ne kvůli harmonii čísel. Z ní vybrat 3 až 5 velikostí (skill) a zaokrouhlit.

## 6. Mřížky
- **Typy (Samara):** rukopisná (jeden blok: kniha, esej, dopis), sloupcová (texty a obrázky různé délky, časopis, web), modulární (sloupce plus řádky, pole: tabulky, katalog, plakátové systémy, obal s mnoha údaji), hierarchická (pole podle obsahu, ne pravidelně: web, plakát s jedním výjimečným prvkem). [praxe, autorita]
- **Müller-Brockmann:** mřížky od 8 do 32 polí; výšky řádků a mezery mezi poli odvodit z účaří textu (pole = celý počet řádků, mezera = jeden nebo dva řádky); příklad plakát musica viva 4,5 pole na šířku a 4 na výšku. [praxe, autorita; přesný postup z knihy neověřen]
- **Gerstner, mobilní mřížka (Capital, 1962 až 1963):** 58 jednotek po 10 bodech, z nichž jde současně složit 1, 2, 3, 4, 5 i 6 sloupců. Myšlenka: mřížka jako program, který unese nepředvídatelný obsah. [praxe, autorita; detail čísel z výtahů]
- **Postup odvození (pracovní, z Müller-Brockmanna a praxe):**
  1. Formát a médium (sekce 12), nejmenší reálný výstup.
  2. Okraje jako pevný podíl kratší strany (skill), u knihy z kánonu.
  3. Textová velikost a proklad (z `typografie.md`), z toho základní řádek.
  4. Počet sloupců podle nejužšího obsahu, který musí fungovat: sloupec textu 45 až 75 znaků, nejmenší obrázek, cena s popiskem. Dva až tři texty vedle sebe = 6 nebo 12 sloupců (dělitelné 2 a 3).
  5. Mezisloupcová mezera = jeden řádek prokladu nebo jeden krok spacing škály.
  6. Řádky pole = celý počet řádků textu; spočítat, dorovnat okraje na zbytek.
  7. Kotevní linie (skill: dvě až tři) vybrat z hran sloupců. Mřížku nekreslit.
- **Příklady odvození** (orientační, ověřit na obsahu):
  | Formát | Okraj | Sloupce | Mezera | Řádek, pole |
  |---|---|---|---|---|
  | Plakát A2 (420 × 594 mm) | 1/14 až 1/12 kratší strany, asi 30 až 35 mm | 6 nebo 12 | 1 řádek textu (asi 8 mm u 18/24 pt) | pole = 6 až 8 řádků, celkem 6 × 8 polí |
  | Výroční zpráva A4 | kánon 2 : 3 : 4 : 6 nebo zjednodušeně 15, 20, 25, 30 mm | 6 (texty na 2 nebo 3) | 4,5 mm = proklad 10/13 pt | účaří 13 pt pro celé dílo |
  | Post 1080 × 1350 px | 64 až 80 px | 4 nebo 6 | 24 až 32 px | jen škála, baseline netřeba |
  | Web 1440 px | 24 až 32 px (skill) | 12 | 24 px | Stack mezery ze škály |
- **Web:** 12 sloupců je konvence, ne nutnost; Every Layout navrhuje vnitřní algoritmické layouty (Stack, Cluster, Sidebar, Switcher), které se přizpůsobí obsahu bez zlomů. [praxe]

## 7. Spacing systém
- **Základní jednotka 8, jemná 4.** Material: komponenty na mřížce 8 dp, ikony, písmo a drobnosti na 4 dp, proklad dělitelný 4, účaří na mřížce 4. Atlassian i další systémy stejně. [důkaz, že je to standard; praxe, že funguje]
- **Škála, ne násobky.** Refactoring UI: dvě hodnoty ve škále nikdy blíž než asi o 25 %, základ 16 px; samotné „násobky 4“ nejsou systém, protože nepomohou vybrat. [praxe, ze sekundárních výtahů] Doporučená škála (web, px): **4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192**. Tisk: stejná logika, jednotka = proklad textu nebo jeho polovina (např. 4,5 mm u textu 10/13 pt), škála 0,5, 1, 2, 3, 4, 6, 8 jednotek.
- **Tokeny podle role, ne podle čísla** (stejně jako u písma v `typografie.md`):
  | Token | px | Na co |
  |---|---|---|
  | space-3xs, 2xs | 4, 8 | ikona a text, popisek a pole, mezi řádky seznamu |
  | space-xs, s | 12, 16 | uvnitř komponenty, mezi odstavci |
  | space-m | 24 | mezi prvky skupiny, mezisloupcová mezera |
  | space-l, xl | 32, 48 | mezi skupinami v sekci, nad nadpisem |
  | space-2xl, 3xl | 64, 96 | mezi sekcemi na telefonu a desktopu |
  | space-4xl, 5xl | 128, 192 | velké pauzy, prázdno jako tvar |
  Na webu tokeny škálovat mezi telefonem a desktopem (`clamp()`), poměry mezi nimi držet.
- **Začít s příliš velkým prostorem a ubírat.** [praxe, Refactoring UI podle výtahů]
- **Vnitřní ≤ vnější.** Mezera uvnitř skupiny nebo kontejneru nikdy větší než mezera kolem něj; mezi skupinami aspoň dvojnásobek mezery uvnitř (sekce 2). Nadpis blíž textu, který uvádí, než tomu předchozímu (skill: nad nadpisem aspoň dvakrát víc než pod). [praxe, opřeno o blízkost]
- **Vertikální rytmus.** Tisk s více sloupci a delším textem: sdílené účaří, všechny svislé mezery násobky řádku. Web: Stack (Every Layout) dává mezeru mezi sourozenci z jedné proměnné, místo okrajů na každém prvku. Obsah plakátu a obalu na baseline nepotřebuje, stačí škála. [praxe]
- **Měřit od viditelného písma, ne od rámečku.** Řádkový box má nad verzálkami a pod účařím prázdno, které mezery zvětší a rozhodí; měřit od výšky verzálek a od účaří. Na webu `text-box: trim-both cap alphabetic`, kde je podpora, jinak korekce. [praxe; podpora CSS neověřena]

## 8. Okraje a negativní prostor
- **Okraje podle média** (skill): web a plakát těsně, obsah k hranám; kniha a dlouhé čtení podle kánonu nebo aspoň dolní okraj největší. Jeden pár okrajů na celou věc. [praxe]
- **Okraj ≥ mezisloupcová mezera,** jinak obsah vypadá useknutý; u spadávky (bleed) obraz přes hranu, text uvnitř bezpečné zóny (tisk: spadávka 3 mm, text aspoň 3 až 5 mm od ořezu podle tiskárny, viz `obalove-materialy.md`). [praxe]
- **Negativní prostor je tvar** (figura a pozadí): navrhovat ho jako masu ve squint testu, ne jako zbytek. Skill: „Empty space is placed“. [praxe]
- **Uvězněné prázdno:** malá díra obklopená prvky čte se jako chyba; buď ji zavřít, nebo otevřít k okraji. [praxe]
- **Makro a mikro:** velké prázdno mezi sekcemi dává rytmus, malé mezery uvnitř skupin čitelnost; nesnižovat makro kvůli „víc obsahu nad ohybem“. [praxe]

## 9. Pořadí čtení a pohyb oka
- **F-pattern (NN/g, 2006, potvrzeno na 232 uživatelích):** výchozí vzor, když stránka **nemá silné vodítko**: zeď textu bez mezititulků, tučných slov a odrážek. Je to symptom špatné struktury, ne cíl. [důkaz]
- **Lepší vzory podle NN/g:** layer-cake (oko skáče po nadpisech, nejúčinnější skenování), spotted (hledá konkrétní slova, čísla, odkazy), commitment (čte celé, když ho obsah zajímá). Navrhovat pro layer-cake: mezititulky, které nesou informaci, první slova odstavců a odrážek nosná. [důkaz]
- **Na webu první vteřiny vlevo nahoře** (Buscher a kol. 2009 podle citace). [důkaz, sekundárně]
- **Z-pattern a Gutenbergův diagram** („reading gravity“ zleva nahoře doprava dolů): kontrolované studie pro tisk a plakát jsem nenašel; u komiksů eye-tracking Z-cestu potvrdil, ale layout ji umí přebít. [hypotéza pro plakát, důkaz pro komiks] **Místo nich:** pořadí určuje salience (sekce 3) a pak konvence čtení; u řídké kompozice (plakát, obal, slide) navrhnout cestu 1, 2, 3 záměrně velikostí a polohou.
- **Kde to neplatí:** pravolevé jazyky (zrcadlí), úkolové hledání (cena, jízdní řád), mobil (jeden sloupec, svislý tok), obal na regálu (rozhoduje vzdálenost a tvar, pak značka a varianta). [praxe]
- **Kontrola pořadí:** na rozmazaném renderu očíslovat, kam jde oko; musí vyjít záměr (např. obraz, headline, akce). Dva prvky na místě 1 = oprava. [praxe]

## 10. Rytmus, opakování, kontrast měřítek, porušení
- **Opakování** (stejná mřížka, mezera, ořez) dělá ze série systém; **střídání** (hustě a prázdně, obraz a text, světle a tmavě) dělá rytmus; **progrese** (rostoucí velikost, měnící se pole) dělá směr. Skill: jedno slovo na sekci, žádné dvakrát za sebou. [praxe]
- **Kontrast měřítek:** sousední stupně hierarchie výrazně jiné (u písma skill: display aspoň 4x text, u mezer 25 % pravidlo); nejsilnější kompozice mají jeden extrém (obří slovo, malý text v prázdnu). [praxe, data skillu]
- **Rytmus v sérii:** sada postů nebo slajdů střídá dva až tři layouty z jedné mřížky (skill: série je jeden systém); v pohledu na mřížku feedu (3 sloupce) se kontroluje rytmus celé stěny, ne jen jeden post. [praxe]
- **Porušení systému jednou a viditelně:** obraz přes okraj, jeden prvek mimo mřížku, pootočení. Porušení o 3 px je chyba, porušení o půl formátu je rozhodnutí. [praxe]

## 11. Optické zarovnání a korekce
- **Přetah (overshoot):** kulaté a špičaté tvary musí přesahovat linku, jinak působí menší; u písem O zhruba 1 až 3 % výšky, Karow uvádí 3 % pro O a 5 % pro A. Stejné u ikon, piktogramů a log: kruh vedle čtverce stejné výšky zvětšit. [důkaz pro jev, čísla jako orientace]
- **Optický střed tvaru:** trojúhelník (play) v kruhu posunout ke špičce; nepravidelné logo centrovat podle hmoty, ne podle rámečku. [praxe]
- **Zarovnání k hraně:** text k obrázku zarovnat podle výšky verzálek nahoře a účaří dole; kulaté a diagonální první písmeno vystrčit (skill: o 0,05 em); interpunkci na začátku řádku vystrčit do okraje (hanging punctuation). [praxe]
- **Vodorovné vs. svislé:** vodorovné linky stejné tloušťky působí silnější než svislé, proto se v písmu dělají tenčí; geometrický střed formátu působí nízko (sekce 4). [praxe, autorita typografů]
- **Pravidlo:** čísla nastaví systém, oko ho dokončí. Optická korekce není porušení systému. [praxe]

## 12. Adaptace na formáty
- **Master kompozice jako role, ne souřadnice:** zapsat dominantu, kotevní roh, směr pohledu, prázdno a pořadí čtení; každý formát je nová kompozice ze stejných rolí (skill: telefon je druhá kompozice). Neškálovat jeden layout do všech poměrů. [praxe]
- **1:1:** nejstatičtější, sedí symetrie a jedna centrální masa nebo dělení napůl.
- **4:5:** feed na výšku; dominanta v horních dvou třetinách, text dole nebo nahoře, ne uprostřed obrazu.
- **9:16:** stories a reels; UI platformy zakrývá kraje. Často citované Meta hodnoty: nahoře 14 %, dole 35 %, po stranách 6 % bez textu a loga (u reklam s disclaimerem dole 40 %); oficiální je vizuální guardrail v Ads Manageru, čísla jen ze sekundárních zdrojů. [praxe, ověřit aktuálně]
- **16:9:** slide a video; horizontální tok, text na kotevní linii vlevo, obraz napravo nebo přes celou plochu; titulek mimo spodní pruh titulků u videa. [praxe]
- **A-formáty:** díky √2 jedna kompozice pro A5 až A0; mění se jen měřítko a minimální velikost písma podle vzdálenosti čtení. [důkaz pro geometrii]
- **Obal:** čelo na regálu jako plakát na 2 až 3 metry (tvar, barva, značka, varianta v tomto pořadí), boky a záda jako editorial na mřížce (skill: idea až do posledního pixelu); pevné zóny (čárový kód, povinné údaje) zakreslit jako první. Viz `obalove-materialy.md`. [praxe]
- **Ořezy fotek pro formáty:** `fotografie.md`.

## 13. Kontrolní seznam kompozice
**Typické AI chyby v kompozici** (vidět na renderu): mezery „od oka“ (13, 18, 22 px vedle sebe); všechno vycentrované do jedné osy; stejná mezera všude, takže nic nepatří k ničemu; karty a rámečky místo mezer; prvek posunutý o pár pixelů z mřížky; text přesně na geometrickém středu; zmenšený desktop místo kompozice pro telefon. [praxe]

- [ ] Jednotka a škála mezer zapsaná; na renderu žádná mezera mimo škálu
- [ ] Mřížka odvozená z formátu a obsahu (okraje, sloupce, mezera); dvě až tři kotevní linie, každá hrana na nich
- [ ] Blízkost: mezera mezi skupinami aspoň dvojnásobek mezery uvnitř; nadpis blíž svému textu
- [ ] Vnitřní mezera ≤ vnější; žádný kontejner tam, kde stačí mezera
- [ ] Squint: dvě až tři masy, jedna dominanta; očíslované pořadí čtení odpovídá záměru
- [ ] Zrcadlení: kompozice se nepřeklápí; asymetrie má protiváhu
- [ ] Centrovaný prvek opticky výš; objekt s pohledem hledí do formátu
- [ ] Optika: přetahy, zarovnání podle verzálek a účaří, vystrčené kulaté znaky
- [ ] Negativní prostor je tvar; žádné uvězněné díry
- [ ] Jedno záměrné porušení systému, ne víc a ne o pár pixelů
- [ ] Každý formát má vlastní kompozici; 9:16 respektuje safe zóny
- [ ] Žádný argument „podle zlatého řezu“ v prezentaci

## 14. Reference a kde hledat
- **Knihy:** Müller-Brockmann, Grid Systems in Graphic Design (postup a příklady mřížek); Gerstner, Designing Programmes (mřížka jako program); Samara, Making and Breaking the Grid (typy mřížek a jejich porušení); Tschichold, The Form of the Book (proporce stránky); Bringhurst, The Elements of Typographic Style (Shaping the Page); Arnheim, Art and Visual Perception (rovnováha, kostra formátu); Wathan a Schoger, Refactoring UI (spacing a hierarchie v UI).
- **Studie:** Wagemans a kol. 2012 (Gestalt review, zdarma v PMC); Kubovy a kol. 1998 (blízkost); Vecera a kol. 2002 (figura a pozadí); Palmer a kol. 2008 a palmerlab.berkeley.edu/spatial.html (střed a pohled); McManus a kol. 2011 (rovnováha); Markowsky 1992 a Green 1995 (zlatý řez); Amirshahi a kol. 2014 (třetiny).
- **Online:** every-layout.dev (layout pro web jako algoritmy); NN/g články o F-pattern a skenování; m3.material.io (layout a spacing); modularscale.com (Tim Brown); Wikipedia, Canons of page construction.
- **Česky jako doplněk:** typografické výtahy v `typografie.md`; žádný český zdroj k mřížkám a spacingu jsem nehledal, nebyl potřeba.

## 13b. Jednostránková stránka pro cizí lidi (praxe, Kuba 8. 12. 2026)
Z ladění git.(osobní web) (text pro cizího Clauda) v deseti kolech za jeden večer. [praxe, jeden projekt, Kubovy komentáře doslova v `LOG.md` 8. 12.]
- **Jedna akce, minimum textu.** „Moc infa na té stránce a moc dlouhý prompt.“ Počty, karty a nody navíc stránku zhoršily; „pushni design“ neznamená přidat obsah.
- **Vejde se na jednu obrazovku laptopu** (1440 × 790 s lištou prohlížeče, ověřit i 1280 × 720). Kontrolovat výšku dokumentu skriptem při každém kroku, ne až na konci.
- **Vršek zarovnaný na mřížku bloků pod ním.** Nadpis na jeden řádek přesně na šířku levého sloupce (dopočítat písmo skriptem podle šířky), doprovodný text nad pravým sloupcem.
- **Text vedle velkého nadpisu zmenšit, až „vychází harmonicky“:** zhruba 14 px u nadpisu kolem 64 px, dva až tři řádky končící u spodní linky nadpisu.
- **Tóny ve vrstvách:** pozadí stránky téměř bílé, bloky v jemném tónu značky (béžová), pole s hlavním obsahem (prompt, formulář) nejsvětlejší, bílé. Bez stínů, když bloky nesou tón.
- **Odkazy v jednom pásu,** ne čtyři samostatné dlaždice; uvnitř předěly a ikony ze stejného systému jako odrážky výš (barevné čtverečky se stejnou kresbou).
- **Jeden výrazný motiv jednou** (duhové kolečko jako velký prvek u nadpisu, interaktivní), ne tři malé kopie: malé přestanou být čitelné jako motiv.
- **Názvy pro lidi:** „Pod kapotou“ místo „technický dokument“, slovníkové heslo místo podtitulu; v technickém pohledu skutečné pojmy, ne pohádková jména.

## Neověřeno a otevřené
- Plné texty studií a knih nešly stáhnout (síť blokovaná pro pmc, nngroup, yorku, uniklinikum-jena); vše z abstraktů, výtahů a citací. Před citací klientovi ověřit.
- Přesný postup Müller-Brockmanna, čísla Gerstnerovy mřížky a formulace Refactoring UI (25 %, „start with too much white space“, vnitřní ≤ vnější) jen ze sekundárních zdrojů.
- Optický střed 2 až 5 % a poměr mezer 1 : 2 jsou praxe, ne výsledek studie.
- Meta safe zóny 14, 35 a 6 % jen sekundárně; platforma je mění.
- Tváře a text jako silné magnety pohledu: podle paměti (Cerf a kol. 2008), v této rešerši neověřeno.
- Podpora CSS `text-box` v prohlížečích neověřena.

## Zdroje

**Gestalt**

- Wagemans a kol. 2012, A century of Gestalt psychology in visual perception I, Psychological Bulletin 138(6) (https://pubmed.ncbi.nlm.nih.gov/22845751/, https://pmc.ncbi.nlm.nih.gov/articles/PMC3482144)
- Kubovy, Holcombe a Wagemans 1998, On the lawfulness of grouping by proximity, Cognitive Psychology (https://lirias.kuleuven.be/retrieve/93542)
- Palmer 1992 common region a Palmer a Rock 1994 uniform connectedness (https://en.wikipedia.org/wiki/Principles_of_grouping, https://palmerlab.berkeley.edu/pdf/Palmer.pdf)
- Vecera, Vogel a Woodman 2002, Lower region, JEP: General 131 (https://pubmed.ncbi.nlm.nih.gov/12049239).

**Rovnováha a umístění**

- Arnheim, Art and Visual Perception (kniha, čerpáno ze shrnutí)
- McManus, Stöver a Kim 2011, Arnheim's Gestalt theory of visual balance, i-Perception 2(6), doi 10.1068/i0445aap (https://doaj.org/article/e5edf36ad0474b8db3fd56c9a56cd805)
- Palmer, Gardner a Wickens 2008, Aesthetic issues in spatial composition, Spatial Vision 21 a Palmer lab, How the rule of thirds is wrong (https://palmerlab.berkeley.edu/spatial.html, https://escholarship.org/uc/item/8wf7d7r9).

**Proporce**

- Markowsky 1992, Misconceptions about the golden ratio, College Mathematics Journal 23(1) (http://www.jstor.org/stable/2686193)
- Green 1995, All that glitters, Perception 24 (https://www.yorku.ca/christo/papers/goldrev3.htm, nečteno, jen anotace)
- McManus 1980 a Boselie 1992 podle https://plus.maths.org/content/comment/reply/node/7262/comment_node_article/11403 a https://www.uv.es/revispsi/articulos2.16/5Vico.pdf
- Amirshahi a kol. 2014, Evaluating the rule of thirds in photographs and paintings, Art & Perception (https://uniklinikum-jena.de/anatomie1_media/Inhalte/AmirshahiARTP2014-font-1.pdf, nečteno, jen anotace)
- Canons of page construction (https://en.wikipedia.org/wiki/Canons_of_page_construction)
- ISO 216 a Lichtenberg (https://www.cl.cam.ac.uk/~mgk25/iso-paper.html)
- Bringhurst, The Elements of Typographic Style, kap. Shaping the Page (kniha, ze shrnutí)
- Tim Brown 2011, More Meaningful Typography (https://alistapart.com/article/more-meaningful-typography/).

**Mřížky**

- Müller-Brockmann, Grid Systems in Graphic Design (Niggli 1968, ze shrnutí https://openlab.citytech.cuny.edu/langecomd3504fa2019/files/2018/10/MullerBrockmann_Grid_Des-Phil.pdf)
- Gerstner, Designing Programmes 1964 (https://openlab.citytech.cuny.edu/langecomd3504fa2019/files/2018/10/Gerstner_DesigningProgrammes.pdf, https://ms-studio.net/notes/karl-gerstners-layout-grid/)
- Samara, Making and Breaking the Grid (https://www.quarto.com/books/9780760381939/making-and-breaking-the-grid-third-edition).

**Spacing**

- Material Design, Metrics and keylines a Spacing methods (https://m1.material.io/layout/metrics-keylines.html, https://material.io/design/layout/spacing-methods.html)
- Every Layout, Pickering a Bell (https://every-layout.dev/layouts/stack/, https://every-layout.dev/rudiments/modular-scale/)
- Wathan a Schoger, Refactoring UI (kniha, pravidla ze sekundárních výtahů https://courses.cs.taltech.ee/w/images/f/ff/ITI0209_25_09_Design_Systems_03.pdf, https://rjseymour66.github.io/webdev/refactoring-ui/)
- Atlassian spacing (https://atlassian.design/foundations/spacing).

**Pohyb oka**

- NN/g, F-shaped pattern a Text scanning patterns (https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/, https://nngroup.com/articles/text-scanning-patterns-eyetracking/)
- Buscher, Cutrell a Morris 2009, CHI (https://www.microsoft.com/en-us/research/publication/what-do-you-see-when-youre-surfing-using-eye-tracking-to-predict-salient-regions-of-web-pages/)
- Shen a Zhao 2014, Webpage saliency, ECCV (https://www-users.cse.umn.edu/~qzhao/webpage_saliency.html)
- Rosenholtz, MIT Perceptual Science Group (https://persci.mit.edu/research/uiinfovis/)
- eye-tracking komiksů, Z-path (https://pure.ul.ie/en/publications/how-readers-navigate-comic-book-pages-evidence-from-eye-movements/).

**Optika**

- Overshoot (https://en.wikipedia.org/wiki/Overshoot_(typography))
- Microsoft Character design standards (https://learn.microsoft.com/en-us/typography/develop/character-design-standards/lowercase).

**Formáty**

- Meta safe zone Reels (sekundárně https://www.sirency.com/blog/instagram-reels-safe-zone, https://admanage.ai/instagram-reels-safe-zone).
