---
tema: Tiskové techniky, papíry a fyzická výroba (ofset, digitál, sítotisk, riso, knihtisk, velkoformát, laser, CNC frézování, plotr a polepy, kašírování, 3D tisk, merch)
zdroj: rešerše 10. 12. 2026, dvě kola (výrobci a datasheety HP, Avery Dennison, Formlabs, Holmen, FSC, Umweltbundesamt; průvodci tiskových dílen a univerzitních labů; český grafický manuál BVV; seznam na konci)
jistota: vysoká (Formlabs, Avery datasheety, FSC a Modrý anděl, tabulka rozlišení HP a BVV), střední (riso, knihtisk, laser a sítotisk z průvodců dílen, liší se stroj od stroje), nízká (bod zvratu ofset vs digitál, CNC minima písma, gramáže prémiových papírů: jen výtahy nebo nenalezeno)
aktualizovano: 2026-12-10
---

# Tiskové techniky, materiály a fyzická výroba

## Rychlá cesta podle úkolu
| Úkol | Čti |
|---|---|
| Vybírám, čím tisknout (náklad, efekt, rozpočet) | §0 Volba, §1 Techniky |
| Riso, knihtisk, sítotisk jako výraz | §1, pak řádek techniky v §1 a otázky v §9 |
| Papír a gramáž, ekologické značky | §2 |
| Cedule, písmena, plexi, dřevo (laser, CNC) | §3, §4 |
| Polep výlohy, auta, zdi; řezaná písmena z fólie | §5 |
| Kašírování, desky, banner, lemování, oka | §6 Velkoformát |
| 3D tisk (maketa, písmena, rekvizita) | §7 |
| Trička, výšivka, hrnky, tampoprint | §8 |
| Co se zeptat dodavatele | §9 |

Navazuje: tisková data a zušlechtění `tisk-a-predtisk.md`; obaly, flexo, hlubotisk, vlnitá lepenka, efekty a kdy dávají smysl `obalove-materialy.md` §2 až §4; riso a linoryt jako výtvarný look `malba-a-tradicni-media.md`; techniky tisku jako jazyk značky `.claude/skills/brand-studio/references/craft.md`; minima písma `typografie.md` §10.

Pravidlo: **čísla níže jsou výchozí bod z konkrétních strojů a dílen; platí specifikace dodavatele.** U každé techniky se ptej podle §9.

## 0. Volba techniky: rozhodovací tahák
| Potřebuju | Volba | Proč |
|---|---|---|
| 1 až zhruba stovky kusů, personalizace, rychle | digitál (toner, HP Indigo) | bez desek; ofset se vyplatí až od stovek až tisíců kusů |
| Tisíce kusů, přesná přímá barva, speciální papír, lak inline | archový ofset | stabilní barva podle ISO 12647-2, Pantone |
| Řemeslný výraz, sytá neonová barva, málo barev, nenatíraný papír | risografie | levné malé náklady, posuny soutisku jsou součást looku |
| Hmatový otisk do silného bavlněného papíru (vizitky, svatební tiskoviny) | knihtisk (letterpress) | hloubka otisku, malé náklady |
| Silná krycí vrstva, textil, sklo, plast, merch | sítotisk | málo barev, ne jemné rastry |
| Banner, plachta, kašírovaná deska, polep | velkoformát (solvent, latex, UV) | rozměr, odolnost venku |
| Cedule, prostorová písmena, výřezy | laser, CNC frézování, plotr | §3 až §5 |
| Maketa, prototyp obalu, rekvizita, malá série tvarů | 3D tisk | §7 |

- [praxe] **Ofset vs digitál:** jedno číslo neexistuje. Zdroje uvádějí bod zvratu od zhruba 250 kusů (prezentace Heidelberg, sporná) přes 500 až 1 000 (blogy), kolem 1 500 (PIWorld) až po 1 000 až 2 000 kusů (SoloPress); Canon říká, že záleží na konkrétní tiskárně a vytížení strojů. Pro stovky kusů je skoro vždy levnější digitál; ofset vyhrává u přímých barev, speciálních papírů, laků a nákladů nad zhruba 1 500 kusů. **Chtít obě nabídky.**

## 1. Tiskové techniky
| Technika | Silné | Omezení pro grafiku | Výchozí čísla |
|---|---|---|---|
| Archový ofset | jemný detail, fotky, Pantone, laky, jakýkoli papír | desky per barva, příprava, tisíce kusů | profil podle papíru, 300 ppi (`tisk-a-predtisk.md`) |
| Digitál toner | rychlost, personalizace | jiný povrch a gamut než ofset, velké plné plochy mohou být nerovnoměrné [obecná znalost, nedoloženo] | max formát a gramáž podle stroje |
| HP Indigo (tekutý ElectroInk) | blízko ofsetu, až 7 barev, míchané přímé barvy (IndiChrome), krycí bílá (Premium White) | bílá a speciální barvy jen u některých tiskáren | HP 12000: arch 750 × 530 mm, 70 až 400 g/m² [výrobce, z výtahu datasheetu]; „až 97 % Pantone“ je marketingové tvrzení HP |
| Sítotisk | silná krycí vrstva, textil, sklo, plast | málo barev (každá síto a příprava), hrubý rastr | síto = 4 až 5 × lpi rastru (45 lpi potřebuje síto 180 až 225) [praxe]; min. linka 0,15 mm (textil) až 1 pt pozitiv / 2 pt negativ (český DTP manuál), rozptyl 2×; textil od 12 až 24 kusů [praxe] |
| Risografie | sytá a neonová barva, levné malé náklady, textura | jen nenatíraný papír, soutisk ujíždí (číslo v mm nikde neověřené), barvy podle bubnů dílny, velké plné plochy zasekávají | tisková plocha na A3 zhruba 260 × 412 až 281 × 404 mm podle stroje; papír 60 až 300 g/m² v nejlepším případě, některé dílny max 80 g/m²; každá barva samostatný šedotónový soubor, 300 dpi; plochy nad 40 % archu ve 100 % zasekávají, tmavé dát na 85 %, velké plochy na 70 až 90 % [praxe, průvodci univerzitních riso labů] |
| Knihtisk (letterpress) | hloubka otisku, hmat | velké plné plochy tiskne nerovnoměrně (nedoloženo), jen vektor | linka min. 0,25 pt (Radix) až 0,75 pt (Minted); bod 1 pt; text min. 8 pt, doporučeno 9 až 10, inverzní 12 pt+; okraj textu 0,25 in; silný bavlněný papír 300 až 700 g/m² (Colorplan 700 g duplex) [praxe, dílny] |
| Velkoformát | rozměr, venku | rozlišení podle vzdálenosti, ne 300 ppi | §6 |

- [praxe] **Riso jako look:** malý vícebarevný text nedělat (posun soutisku ho rozostří); malý text jen jednou barvou. Barvy se překrývají a míchají (průhledné inky), překrytí je výrazový prostředek. Paletu určuje, jaké bubny dílna má (jedna škola má 15 barev, RISO nabízí 21 standardních a 50 na zakázku, výtah). Při více než 2 barvách nechat mezi průchody zaschnout aspoň 24 h.
- [praxe] **Riso a ComColor nezaměňovat:** RISO ComColor je inkjet, ne bubnová risografie.
- [praxe] **Knihtisk** je výraz hmatu a malého písma v otisku, ne plných ploch; jedna barva 100 K, více barev jako Pantone U.

## 2. Papíry a lepenky
- **Gramáž podle použití** [praxe, hrubé rozsahy z průvodců tiskáren]: hlavičkový papír 90 až 100 g/m²; leták 140 až 280; plakát 120 až 170; obálka brožury a karty 160 až 350; vizitka 300 až 400 (typicky 350), prémiová duplex 2 × 350 = 700 g/m², triplex kolem 810 g/m².
- [důkaz, Holmen] **Tloušťka ≠ gramáž.** Objemnost (bulk) = tloušťka v µm / gramáž; 60 g/m² s objemností 1,5 má 90 µm, s 2,0 už 120 µm. Objemné papíry (Munken Print White 2,0) jsou při stejné gramáži o třetinu tlustší. Do zadání psát gramáž i papír (konkrétní značku), ne jen „350 g“.
- [důkaz] **Natíraný vs nenatíraný** mění barvu: jiný profil (PSO Coated v3 vs PSO Uncoated v3), na nenatíraném tmavší a tlumenější, větší nárůst bodu (`tisk-a-predtisk.md` §1).
- [praxe] **Big a směr vlákna:** Heidelberg uvádí bigování nožem od 170 g/m² (výtah, podobně Feldmühle), Lexmark u tisku doporučuje od 135 g/m² vlákno po délce. Silné obálky lámat po vlákně; proti vláknu big a zkouška. Pevné „od X gramů vždy big“ jsem nenašel, zeptat se knihárny.
- [praxe] Colorplan (G. F Smith) se vyrábí zhruba ve 120 až 350 g/m², těžké 540 a 700 g/m², ne každá barva v každé gramáži. Gmund a Fedrigoni gramáže neověřeny: vzorník od dodavatele (Antalis, Igepa, Papyrus).
- **Ekologické značky** [důkaz, FSC a Umweltbundesamt]:
  | Značka | Znamená |
  |---|---|
  | FSC 100 % | všechna vlákna z FSC certifikovaných lesů (panenská) |
  | FSC Mix | aspoň 70 % FSC nebo recyklát, zbytek kontrolované dřevo |
  | FSC Recycled | 100 % recyklovaná vlákna (může jít i o čisté průmyslové odřezky) |
  | Modrý anděl (Blauer Engel, recyklovaný papír) | 100 % sběrový papír, z toho aspoň 65 % nižších a středních tříd, bez chlorového bělení a optických zjasňovačů |
  | EU Ecolabel (tiskový papír) | kritéria v rozhodnutí (EU) 2020/1803 (vlákna, emise, chemie); prahy neověřeny |
  Na tiskovinu jde logo FSC jen s licenčním číslem tiskárny (tiskárna musí mít certifikát řetězce); ekologická tvrzení `../branding/claimy-a-regulace.md`.
- [praxe] Prémiové a strukturované papíry pro identitu: ražba a fólie na struktuře vypadají jinak (fólie se nemusí dotisknout do vláken); vzorek ražby na konkrétním papíru.

## 3. Laserové řezání a gravírování
- [praxe, univerzitní lab TMU] **Soubor:** vektor, řez = čára RGB červená (255, 0, 0), gravura linkou = RGB modrá (0, 0, 255), obě vlasová linka (0,01 pt), bez výplně; rastrová gravura = černá výplň. **Barevné mapování si určuje každá dílna** (Harvard má jiné): chtít jejich šablonu. Text převést do křivek, žádné zdvojené čáry přes sebe.
- [výrobci a labi, výtahy] Prořez (kerf) 0,1 až 0,2 mm u 3 mm akrylu, obecně 0,1 až 1 mm podle materiálu; vzdálenost dvou řezů aspoň tloušťka materiálu; text min. kolem 2 mm; detaily pod 1 mm křehké; malé díly pod 12,7 × 12,7 mm propadnou roštem.
- [praxe] **Neřezat:** PVC a vinyl (toxické výpary; Forex je PVC pěna), ABS, polykarbonát, polystyren a pěnové desky (kapa). MDF některé dílny odmítají. Řeže se akryl (plexi), překližka, dřevo, karton, kůže, papír.
- [praxe, neověřeno zdrojem] CO₂ laser na nekovy (akryl, dřevo, papír, kůže), vláknový na značení kovů.
- [obecná znalost, nedoloženo] Laser na akrylu dá leštěnou hranu, na dřevě opálenou hnědou hranu (je vidět, počítat s ní v designu, nebo brousit).

## 4. CNC frézování
- [výrobce, Xometry] **Vnitřní roh nikdy ostrý:** poloměr vnitřního rohu ≥ poloměr frézy (doporučeno asi 130 % poloměru nástroje). Ostré vnitřní rohy písmen a log se zaoblí, ostré se dají jen laserem, vodním paprskem, nebo dořezem.
- [výrobce, Xometry] Minimální stěna: kov 0,8 mm, plast 1,5 mm; hloubka kapsy max 3 × průměr nástroje.
- [praxe, výtahy] Fréza nevyřízne tah užší, než je její průměr. Malé písmo: pod zhruba 4 až 5 mm výšky se gravíruje V-frézou, nad tím obrysové frézování. Minimální tah a výška prostorových písmen v plexi, dibondu a dřevě: z ověřeného zdroje nemám, určí dílna podle frézy (zeptat se na průměr nástroje).
- [obecná znalost] Materiály: dibond (ACM), plexi, MDF, dřevo, PVC pěna (Forex), hliník, Corian. Hrany plexi se po frézování brousí a leští (leštění hran, diamantem nebo leštičkou), na zakázku říct, jestli hrana má být matná, nebo čirá.
- Soubor: vektor (DXF, AI, PDF) 1:1, uzavřené křivky, text v křivkách.

## 5. Plotr, fólie a polepy
- [praxe, myfolie] **Řezaná písmena z fólie:** text min. 6 pt, linka tmavé na světlém 0,5 pt, světlé na tmavém 1 pt; odchylka řezu asi ±2 mm na běžný metr. Pro výlohy a cedule počítat s vyšším minimem (vyškrabávání, životnost malých detailů); jemné patky a vlasové tahy se odlupují.
- [praxe] Print and cut (potisk a ořez kontury): kontura jako přímá barva „CutContour“ (`tisk-a-predtisk.md` §6), registrační značky podle plotru.
- **Litá (cast) vs kalandrovaná fólie** [výrobce, Avery datasheety]:
  | Fólie | Typ | Životnost (nepotištěná, svisle, střední Evropa) | Na co |
  |---|---|---|---|
  | Avery MPI 1105 | litá, 50 µm | 10 let | polep aut, zakřivené plochy, nýty |
  | Avery MPI 2003 | kalandrovaná, 75 µm | 7 let | rovné plochy, cedule, výlohy |
  | 3M IJ180 | litá | 10 let svisle, 5 let nesvisle (výtah, „ne záruka“) | celopolepy |
  Potištěná fólie vydrží méně, záleží na laminaci; výrobci uvádějí nepotištěnou. Obecně: litá 7+ let, kalandrovaná 1 až 7 let.
- [výrobce, výtahy] **Perforovaná fólie na okna (one way vision):** 50/50 = půl potisk, půl díry (díry kolem 1,5 mm); zvenku obraz, zevnitř průhled. Obraz je díky dírám světlejší a méně kontrastní: silné tvary, žádné drobné texty. 80/20 jeden výrobce neschvaluje na okna aut. Životnost 1 až 3+ roky.
- [praxe] Polep výlohy: velikost písma podle vzdálenosti (`velikost-a-mnozstvi-informaci.md` §1), kontrast proti tomu, co je za sklem (interiér je často tmavý), a zrcadlení skla ve dne.

## 6. Velkoformát, kašírování, bannery
- **Rozlišení podle vzdálenosti (v měřítku 1:1)** [praxe, grafický manuál BVV; výrobce, HP]:
  | Formát | Vzdálenost | ppi 1:1 |
  |---|---|---|
  | Plakát do A2 | asi 70 cm | 100 až 200 |
  | Citylight (do 2 m²) | asi 1,5 m | 100 až 150 |
  | Veletrh, roll-up | 1 až 1,5 m | 150 až 200 (HP; jiná tabulka HP: 1,5 až 3 m = 100 až 150) |
  | Venkovní tabule 2 až 8 m² | asi 5 m | 70 až 100 |
  | Billboard 8 až 20 m² (510 × 240 cm) | asi 10 m | 30 až 50 |
  | Bigboard 20 až 40 m² | | 15 až 30 |
  | Banner venku | 6 m a víc | 50 až 100 (HP) |
- [praxe, BVV] Velké formáty se připravují v měřítku (1:10) a rozlišení obrázků se zvyšuje ve stejném poměru (billboard v 1:10 = 300 až 500 ppi); **měřítko vždy napsat do názvu souboru i předávky**. Billboardové šablony mají vlastní bezpečnou zónu (výtahy z polských specifikací: 470 × 220 cm z 500 × 250 cm; jinde 20 cm vpravo a 10 cm dole, TAC 240 %): šablonu chtít od provozovatele plochy.
- [specifikace tiskáren] Spadávka velkoformátu bývá větší (banner 20 mm u eprinting.cz, bezpečná zóna 10 mm u PrintPortal).
- **Banner** [praxe, tiskárny]: PVC frontlit (nasvícení zepředu), backlit (zezadu), mesh (síťovina, propouští vítr, na lešení a ploty); standard kolem 440 g/m², billboardový frontlit 510 g/m² [výtahy]. Lemování (zesílený okraj, svařený nebo šitý) proti trhání; oka po 50 cm dokola (u velkých plachet), tunel na tyč, kedr. Dokola oka zhruba do 5 × 5 m, jen v rozích zhruba do 2 × 2 m (jeden výrobce). Do míst ok a lemu nic důležitého.
- **Kašírování (nalepení tisku na desku)** [praxe, výrobci desek]:
  | Deska | Vlastnosti | Kdy |
  |---|---|---|
  | Kapa (pěnová deska s papírovým povrchem, typicky 5 mm) | lehká, levná, láme se a bortí ve vlhku | interiér, krátkodobě (výstava, POS, prezentace) |
  | Forex (PVC pěna, 2 až 5 mm, typicky 3) | lehká, odolnější, pružná | interiér i venek krátko až středně dlouho |
  | Dibond (ACM: 2 hliníkové plechy a jádro, 3, 4, 6 mm) | tuhý, rovný, odolný | venkovní cedule, dlouhodobě, fasády |
  | Plexi (akryl) | lesk a hloubka, tisk z rubu s bílým podtiskem | prémiové cedule, interiér |
  | Lepenka, karton | levné, recyklovatelné | displeje, krátkodobé POS |
- [praxe] Laminace (lesk, mat, anti-graffiti) chrání tisk venku i v interiéru; lesk odráží světlo a hůř se čte (u textu a cedulí mat). Hrany desek se dají zabrousit, zakulatit nebo začistit (obrušování, frézování hran); u plexi leštění hran.

## 7. 3D tisk
| Technologie | Na co | Min. stěna | Min. detail | Zdroj |
|---|---|---|---|---|
| FDM (tavené vlákno) | rychlé makety, velké tvary, levně | 1 mm (násobek trysky, např. 1,2 mm); obecně asi 4 × výška vrstvy | gravura 0,6 mm široká a 2 mm hluboká; plastický detail 0,6 mm | [výrobce, Formlabs; Stratasys] |
| SLA (pryskyřice) | jemný detail, hladký povrch, prototypy obalů, rekvizity | 0,2 mm | gravura 0,15 mm, plastický detail 0,1 mm | [výrobce, Formlabs] |
| SLS (prášek, nylon) | funkční díly, bez podpor, malé série | 0,6 mm svisle, 0,3 mm vodorovně | plastický text výška 4,5 mm / hloubka 0,3 mm; gravírovaný text 3,0 / 0,3 mm; vůle sestavy 0,2 až 0,4 mm; díra min. 1 mm | [výrobce, Formlabs Fuse] |
- [praxe] Soubor: 3MF nebo STEP, když to dodavatel bere (STL ztrácí jednotky a barvy); jednotky v mm zkontrolovat.
- [praxe] Povrch: FDM má viditelné vrstvy (broušení, tmel, primer, lak); pro fotografii nebo klientský vzorek SLA nebo dobře dokončené FDM. Písmena na cedule z 3D tisku jen interiér a krátkodobě, venku UV a teplota (ověřit materiál).

## 8. Merch a předměty
- [praxe, dílny] **Výšivka:** text min. asi 5 až 6 mm (verzálky 3,8 mm, PIWorld), satén min. asi 1,3 mm; běžně do 15 000 stehů (cena podle stehů); jemné detaily, přechody a tenké látky nejdou. Logo se digitalizuje (DST).
- [praxe, prodejci] **Textil:** sítotisk od 12 až 24 kusů, nejlevnější ve velkém; DTG (přímý digitál) na bavlnu, bez minima; DTF na jakoukoli látku, bez minima, trochu gumový omak; sublimace jen na polyester (minimum 65 % až 100 % podle zdroje) a světlý podklad.
- [výrobci, výtahy] **Tampoprint** (malé předměty, propisky): písmo min. asi 1,5 mm, linka 0,25 mm, mezery aspoň 0,5 mm, plocha do zhruba 100 × 100 mm, vektor. **UV tisk na předměty:** plochý stroj bere předmět vysoký do zhruba 200 až 240 mm (Roland), zakřivení jen pár mm; hladké plasty a kov někdy potřebují primer.

## 9. Co se zeptat dodavatele
- **Ofset a digitál:** jaký stroj a max formát archu; profil a typ nátisku; papír (značka, gramáž, natíraný); převádějí RGB a přímé barvy?; náklad, tolerance nákladu (±%); laky a laminace, čas schnutí; big od jaké gramáže; směr vlákna; cena přípravy vs cena za kus.
- **Sítotisk:** síto a max lpi; min. linka; počet barev a příprava za barvu; tolerance soutisku; typ barvy (plastisol, vodou ředitelná) a materiál.
- **Riso:** stroj a tisková plocha, okraje; seznam barev bubnů; rozsah papírů; tolerance soutisku; limit krytí; zkušební tisk.
- **Knihtisk:** typ štočku; min. linka a text; hloubka otisku; papír (gramáž, bavlna); plné plochy ano/ne; míchání Pantone.
- **Velkoformát:** technologie (solvent, latex, UV); ppi 1:1 a měřítko souboru; profil; spadávka a bezpečná zóna; lem, oka, tunel; gramáž a třída hořlavosti materiálu (veletrhy, interiéry veřejných budov); životnost venku; laminace.
- **Laser a CNC:** materiály a tloušťky; kompenzace prořezu; barvy a linky v souboru; min. detail; průměr frézy a poloměr vnitřních rohů; úprava hran (broušení, leštění); formát souboru.
- **Fólie a polepy:** litá nebo kalandrovaná, značka a řada; laminace; životnost; příprava podkladu; montáž a záruka; min. velikost písma; přenosová páska.
- **Kašírování:** deska a tloušťka; laminace; interiér nebo venek; max rozměr bez spoje; úprava hran; způsob zavěšení (distanční držáky, lišty, oka).
- **3D tisk:** technologie a materiál; výška vrstvy; tolerance; min. stěna; dokončení povrchu; formát souboru; max rozměr bez dělení.
- **Merch:** technika; složení látky; počet barev; max plocha potisku; min. výška textu; počet stehů; vzorek; pokyny k praní.

## Jak čtu Kubovo „obrůstání“
Termín v oboru jsem nenašel (ani v českých zdrojích). Čtu ho jako přeřek pro **obrušování** (dokončení hran desek a plexi: broušení, leštění, zaoblení) nebo **olepování a kašírování**; obojí je pokryté v §4 až §6, spolu s lemováním bannerů. Pokud myslel něco jiného (třeba přerůstání tisku přes hranu, tedy spadávku a obtisk hran, `tisk-a-predtisk.md` §3), doplnit.

## Neověřeno a otevřené
- Tolerance soutisku riso v mm, oficiální seznam barev RISO; HP Indigo 12000 datasheet (stránka vracela chybu, čísla z výtahu); inline lak a Pantone u Heidelbergu; billboardové šablony Clear Channel a JCDecaux; CNC minima prostorových písmen; CO₂ vs vláknový laser; gramáže Gmund a Fedrigoni; prahy EU Ecolabel; seznamy materiálů českých výrobců reklamy.
- Bod zvratu ofset vs digitál: jen praxe a výtahy, žádné nezávislé číslo.

## Zdroje
- Čteno: HP velkoformát https://www.hp.com/us-en/tech-takes/printing/how-to/large-format-printing-best-practices.html; HP ElectroInk https://www.hp.com/us-en/industrial-printers/indigo-digital-presses/electroink.html; BVV grafický manuál https://www.bvv.cz/vystavovatele/vystavba-expozice/sluzby/graficky-manual/download/; Radix letterpress https://printing.radix.coop/page/letterpress-file-guidelines; Good Press riso https://goodpress.co.uk/pages/file-preparation; riso průvodci SAIC https://sites.saic.edu/servicebureau/wp-content/uploads/sites/20/2025/03/EverythingRiso_2024.pdf, Illinois https://web.faa.illinois.edu/app/uploads/sites/6/2021/05/riso_print_guide.pdf, TTU https://www.depts.ttu.edu/art/documents/resources/current-students/facilities-technology-risostudio-printguide_ac26.pdf; Formlabs stěny https://formlabs.com/blog/minimum-wall-thickness-3d-printing/ a SLS průvodce https://formlabs.com/white-papers/fuse-series-sls-design-guide/; myfolie https://www.myfolie.com/en/faq/what-font-size-is-required/; laser TMU https://www.torontomu.ca/content/dam/design-technology-lab/services/laser-cutting/LaserCuttingBasics_F25.pdf; Avery MPI 1105 https://graphics.averydennison.com/content/dam/averydennison/graphics/eu/en/Data-Sheets/DIM/ds-Avery-Dennison-MPI-1105-wrapping-series-EN.pdf.pdf a MPI 2003 https://graphics.averydennison.com/content/dam/averydennison/graphics/eu/en/Data-Sheets/mpi_2003_tds_en.pdf; PIA cast vs calendered https://www.printing.org/detail/resource/Ask-the-Expert-Cast-vs-Calendered-Vinyl; Holmen bulk https://www.holmen.com/en/paper/insights/paper-academy/bulk-explained/; FSC https://uk.fsc.org/what-is-fsc/fsc-labels; Umweltbundesamt Blauer Engel https://www.umweltbundesamt.de/themen/blauer-engel-das-anspruchsvollste-umweltzeichen-bei; Printpioneer bannery https://www.printpioneer.com/uk/wood.
- Jen výtahy z vyhledávání (nižší jistota): PIWorld bod zvratu https://www.piworld.com/article/printers-discuss-crossover-points-deciding-whether-use-sheetfed-offset-cutsheet-digital-presses/, WhatTheyThink https://whattheythink.com/articles/115968-digital-vs-offset-debunking-definitive-crossover-claims/, Canon white paper https://pps.csa.canon.com/sites/default/files/2024-05/Digital-and-Offset-Crossover-Point-Considerations-WP.pdf; HP Indigo 12000 datasheet https://digitalprinting.hp.com/content/dam/sites/possibility-city/indigo-printers/12000/why/12000DataSheet.pdf; Xometry CNC https://www.xometry.com/resources/machining/10-tips-improve-cad-cnc-design/; laser kerf Sculpteo, Ponoko, Xometry; 3M IJ180 bulletin https://multimedia.3m.com/mws/media/1879697O/3m-product-bulletin-ij180c-en.pdf; Contra Vision https://www.contravision.com/wp-content/uploads/2021/11/Contra-Vision-Product-Guide-2021-USA.pdf; 3A Composites Forex https://www.display.3acomposites.com/forex/; Heidelberg bigování (tips 279); Colorplan Ball & Doggett; výšivka Melco, PIWorld; textil Custom Ink, Printful; tampoprint OKW, AA Print Supply; UV Roland; český DTP manuál inetprint.cz.
