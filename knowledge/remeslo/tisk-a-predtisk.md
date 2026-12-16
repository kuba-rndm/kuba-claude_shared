---
aktualizovano: 2026-12-15
---

# Tisková data a předtisková příprava

## Rychlá cesta podle úkolu
| Úkol | Čti |
|---|---|
| Předávám PDF tiskárně (cokoliv plochého) | §0 Pravidlo, §9 Kontrolní seznam |
| Nevím, jaký profil a jestli RGB nebo CMYK | §1 Barva |
| Černá, přetisk, bílá | §2 |
| Spadávka, bezpečný okraj, ořezové značky, TrimBox | §3 |
| PDF/X, písma, rozlišení, minimální linky a text | §4 |
| Pantone, bílá barva, digitál | §5 |
| Parciální lak, fólie, ražba, slepotisk, výsek, big, perforace | §6 |
| Brožura, vazba V1, skládání | §7 |
| Nátisk, schválení barvy | §8 |
| Stavím tiskovinu v HTML nebo na Design plátně | §10 Vlastní pipeline |

Navazuje: obaly, výsekové tvary obalů, flexo, EAN a nátisky na materiálu v `obalove-materialy.md` (§3 až §6, §13); volba techniky a materiálu v `tiskove-techniky-a-materialy.md`; minima písma v `typografie.md` §10; velikost podle vzdálenosti a formátu v `velikost-a-mnozstvi-informaci.md`.

## 0. Pravidlo celé poznámky
- [praxe] **Šablona a technické podmínky konkrétní tiskárny mají přednost před vším níže.** Čísla se mezi tiskárnami liší (spadávka 2 až 5 mm, TAC 300 nebo 330 %, X-1a nebo X-4). Níže je výchozí bod a rozptyl, aby session věděla, na co se zeptat.
- [praxe] Před začátkem práce na tiskovině zjistit: tiskárnu, techniku (ofset, digitál, velkoformát), papír (natíraný, nenatíraný), formát a náklad, zušlechtění. Bez toho nevolit profil ani spadávku.
- [praxe] Když tiskárna ještě není známá: CMYK v PSO Coated v3 nebo ISO Coated v2 300 % podle papíru, spadávka 3 mm, bezpečný okraj 4 až 5 mm, PDF/X-4, písma vložená. To projde u většiny citovaných tiskáren.

## 1. Barva: profil, TAC, RGB vs CMYK
| Profil (charakterizace) | Na co | TAC | Stav |
|---|---|---|---|
| PSO Coated v3 (FOGRA51) | ofset, prémiový natíraný papír (lesk, mat, satin) | 300 %, max K 96 % | [důkaz, ICC registry, ECI] aktuální podle ISO 12647-2:2013, počítá s optickými zjasňovači a měřením M1 |
| PSO Uncoated v3 (FOGRA52) | ofset, bezdřevý nenatíraný bílý papír | 300 %, max K 96 % | [důkaz, ICC registry, ECI] aktuální; jeden výpis uvádí 280 %, registr a ECI 300 % |
| ISO Coated v2 300 % (ECI), FOGRA39 | natíraný papír, starší podmínka (ISO 12647-2:2004) | 300 % | [důkaz, ECI; praxe] pořád ho chce řada tiskáren (eprinting.cz, Flyeralarm, Finidr ho přijímá) |
| ISO Coated v2 (ECI), FOGRA39 | totéž, plná verze | 330 % podle tiskáren | [praxe] Grafobal přijímá 330 %; číslo v ECI neověřeno |
| PSO Uncoated ISO12647 (ECI), FOGRA47 | nenatíraný, starší | neověřeno | [praxe] eprinting.cz chce Fogra47 pro nenatíraný |
| GRACoL 2006 Coated1 v2 | USA, natíraný | 310 % | [důkaz, ICC registry]; GRACoL 2013 (CRPC6) a SWOP neověřeny |
| WAN-IFRA newspaper 26 | novinový papír (coldset) | 220 % (varianty 200, 180) | [důkaz, WAN-IFRA] |
| PSO Coated v3 matte/glossy laminate | natíraný papír s laminací | | [důkaz, ECI] laminace mění barvu, profil existuje |

- **Profil podle papíru, ne obecný CMYK.** [praxe] Natíraný papír drží barvu na povrchu (jasnější), nenatíraný ji pije (tlumenější); [důkaz, ICC] nárůst bodu PSO Coated v3 16 %, PSO Uncoated v3 22 %. Nenatíraný papír vždy soft-proofovat v nenatíraném profilu: barvy vyjdou tmavší a matnější.
- [praxe] **FOGRA39 vs FOGRA51:** když tiskárna neřekne, zeptat se. ECI dává DeviceLink pro převod mezi nimi. Finidr u CMYK s vloženým profilem profil odstraní a bere data jako FOGRA39L.
- [specifikace tiskáren; TAC profilů důkaz, ICC] **Celkové krytí (TAC):** výchozí strop 300 %; Flyeralarm ani pod 10 %. Překročení znamená rozmazávání a lepení archů; Finidr ho automaticky snižuje.
- **RGB, nebo CMYK?**
  - [praxe] Převést sám do CMYK, když: tiskárna to chce (Grafobal u obalů „RGB zcela nepřípustné“), PDF/X-1a, nebo je potřeba hlídat konkrétní barvu (brand, tmavé plochy, sytá RGB modř a zelená).
  - [praxe] RGB s vloženým profilem v PDF/X-4 (nebo X-3) jde, když tiskárna převod výslovně dělá (Finidr, PrintPortal, Flyeralarm). Finidr: RGB bez profilu bere jako sRGB, převádí perceptuálně. Sytá obrazovková RGB může v tisku vyjít bledší i při dobrém převodu (Flyeralarm).
  - [praxe] Způsob převodu (perceptuální vs relativní kolorimetrický s kompenzací černého bodu): autoritativní doporučení Adobe jsem nenašel, praxe se dělí. Fotky spíš perceptuálně, ploché brand barvy kontrolovat čísly. Zeptat se tiskárny, soft-proof obojího.
- [praxe] Brand barva na tiskovině: CMYK hodnoty pro konkrétní profil z manuálu značky, ne automatický převod z HEX. Bez manuálu je odvodit v cílovém profilu a ukázat na nátisku (§8).

## 2. Černá, přetisk, bílá
- [praxe, specifikace tiskáren] **Text a tenké linky: jen 100 K** (0/0/0/100). Sytá černá v malém textu se při posunu soutisku rozostří.
- [praxe] **Velké černé plochy: sytá černá (rich black).** Nejčastěji C60 M40 Y40 K100 (součet 240 %; eprinting.cz, Vistaprint, 4over4). Studená C40 až C60 + K100 (Flyeralarm C40 K100), teplá C40 M60 Y40 K100. Recepty se mezi zdroji liší (Wikipedie uvádí 50/50/50/100); vzít ten od tiskárny. Obecně nad 240 % nechodit (praxe pro běžný papír).
- [praxe, výtah] **Registrační černá (100/100/100/100 = 400 %) jen pro ořezové značky**, nikdy pro text nebo plochu. V Illustratoru a InDesignu je to vzorník „Registration“, snadno se splete.
- [praxe, specifikace tiskáren] **Přetisk:** černý text a tenké černé linky přetiskovat (overprint ON), barevné plochy vykrojit (OFF). Finidr přetisk černého textu do 17 pt opravuje sám.
- [praxe, specifikace tiskáren] **Bílá nikdy na přetisk:** zmizí (PrintPortal, Flyeralarm). Častá chyba u bílého loga zkopírovaného ze vzorníku.
- [praxe] **Přímé barvy nenastavovat na přetisk** (vyšla by jiná barva než ve vzorníku), **lak a fólie naopak ano** (§6).
- [praxe] Kontrola: Acrobat Pro, Print Production > Output Preview, zapnout simulaci přetisku a projít separace.

## 3. Spadávka, bezpečný okraj, značky, PDF boxy
| Tiskárna (typ) | Spadávka | Bezpečný okraj | Poznámka |
|---|---|---|---|
| eprinting.cz (digitál, ploché) | 2 mm; plakáty 3 mm; bannery 20 mm | 5 mm od ořezu, 5 mm od bigu | |
| PrintPortal.cz | min. 2 mm | 3 mm (velkoformát 10 mm) | značky 5 mm dlouhé, odsazené min. 3 mm |
| CaesarOffice.cz | min. 5 mm | text min. 4 mm | |
| Onlineprinters | 2 mm | 4 mm | |
| Finidr (knihy) | 3 mm (obálka 5, potah desek 14) | 3 mm | vyžaduje TrimBox a MediaBox, BleedBox |
| Grafobal (obaly) | 2,5 mm (laminovaný karton 5) | 2 mm od výseku a bigu | |
| tecompaper.cz (etikety) | 2 mm | 1,5 mm uvnitř výseku | |
| Vistaprint (USA) | 0,125 in (3,2 mm) | 0,125 in | |
[specifikace tiskáren, odkazy v Zdrojích]

- [praxe] Rámeček těsně u ořezu je past: řezání má toleranci, rámeček vyjde nesouměrný. Buď daleko od kraje (aspoň bezpečný okraj), nebo přes spadávku.
- [specifikace tiskáren] **Ořezové značky:** odsazené víc, než je spadávka, aby nelezly do spadávky (Finidr: značky začínají za spadávkou; Adobe: offset větší než spadávka, z výtahu). Flyeralarm značky v souboru nechce, generuje si je sám. Zeptat se; bez dotazu je dát mimo spadávku.
- **PDF boxy:** [praxe, PDF/X přes Wikipedii] PDF/X musí mít TrimBox (nebo ArtBox) a BleedBox, když se tiskne se spadávkou. TrimBox = čistý formát, BleedBox = formát se spadávkou, MediaBox ≥ BleedBox. Zkontrolovat v Acrobatu (Output Preview, nebo Set Page Boxes) nebo skriptem (§10).

## 4. PDF/X, písma, rozlišení, minimální linky a text
- **Verze PDF/X** [praxe, přes Wikipedii a specifikace tiskáren]:
  | Verze | Co umí | Kdy |
  |---|---|---|
  | PDF/X-1a | jen CMYK a přímé barvy, průhlednost sloučená, písma vložená | Finidr ho má jako ideál; bezpečná záloha všude |
  | PDF/X-3 | navíc RGB a Lab s ICC profilem, tiskárna převádí | Flyeralarm, CaesarOffice |
  | PDF/X-4 | živá průhlednost a vrstvy, barevná správa, výstupní profil vložený | Grafobal „nejvhodnější“, Onlineprinters PDF/X-4:2010, eprinting.cz, PrintPortal |
  Výchozí volba: PDF/X-4 s výstupním profilem podle papíru; když tiskárna chce X-1a nebo staré RIPy, X-1a.
- [specifikace tiskáren] **Písma:** vložená, nebo převedená do křivek (Grafobal, vyrobapro chtějí křivky). Kontrola `pdffonts`. Pro češtinu písmo s latin-ext.
- **Rozlišení obrázků ve výsledné velikosti** [specifikace tiskáren]:
  - ofset a digitál: 300 ppi (Finidr minimum 144, ideál 300; Flyeralarm 300 až 356; Grafobal doporučuje 350);
  - čárová kresba (1bitová): 1200 ppi (Finidr minimum 600);
  - plakát od A2: 150 ppi; banner 100 až 150; nad 2 m² stačí 150 (PrintPortal); velkoformát podle vzdálenosti v `tiskove-techniky-a-materialy.md` §6.
- **Minimální linky** [specifikace tiskáren]: pozitivní 0,25 pt (0,09 mm), negativní (bílá linka v ploše) 0,5 pt (eprinting.cz, Flyeralarm); Finidr minimum 0,075 mm. Obaly (Grafobal) pozitiv 0,15 mm, negativ 0,2 mm.
- **Minimální text** [specifikace tiskáren]: grotesk 6 pt, patkové 7 pt, inverzní 8 pt, slabé řezy (Light) ne pod 9 pt (eprinting.cz); Finidr 5 pt z jedné barvy a 8 pt, když je text složený ze 2 a více barev; Grafobal 5 pt pozitiv, 6 pt negativ. Text k pohodlnému čtení výrazně víc (`typografie.md` §10).
- [specifikace tiskárny] **QR kód:** aspoň 15 × 15 mm, klidová zóna aspoň 2 mm, vektor, tmavý na světlém (eprinting.cz); u dlouhé URL víc, test telefonem z vytištěného vzorku. Čárové kódy: `obalove-materialy.md` §6.

## 5. Přímé barvy, bílá, digitál
- [specifikace tiskáren] Název přímé barvy v souboru přesně podle vzorníku (např. `PANTONE 177 C`); přímou barvu, která není v objednávce, tiskárna převede do CMYK (Finidr). Nepoužité přímé barvy ze souboru smazat.
- [praxe] Pantone C (natíraný) a U (nenatíraný) jsou různé vzorníky; Pantone převedený do CMYK je „nejbližší procesní ekvivalent“, ne shoda. Hodnoty z knihovny Adobe se mohou lišit od Color Bridge vzorníku (převod přes profil dokumentu). Pro brand barvu uvést v manuálu obojí a ověřit na nátisku.
- [specifikace tiskáren] **Digitální tisk** běžně tiskne jen CMYK, Pantone i RGB převede a přesnou shodu nezaručí (tecompaper.cz). Výjimky: HP Indigo s míchanými barvami (`tiskove-techniky-a-materialy.md` §1).
- [praxe] **Bílá barva** (na barevný papír, fólii, kraft, plexi): vlastní přímá barva, název podle tiskárny (běžně „White“, konvenci neověřeno), na přetisk. Velkoformát digitálně tiskne CMYK + bílou (vyrobapro).

## 6. Podklady pro zušlechtění
Obecné pravidlo [specifikace tiskáren, shoda zdrojů]: každé zušlechtění je **samostatná vektorová vrstva nebo samostatná stránka/PDF ve 100 % jedné barvy** (100 K nebo pojmenovaná přímá barva), **na přetisk**, bez rastru, přesně ve stejné velikosti a poloze jako tisk (včetně spadávky). Masky různých zušlechtění se nepřekrývají. Nikdy jen „udělejte to zlatě“.

| Zušlechtění | Jak dodat | Minima a odstupy | Zdroj |
|---|---|---|---|
| Parciální UV lak (spot UV) | samostatné PDF nebo přímá barva „Varnish“ (signální barva, např. 100 Y), nejvyšší vrstva | linka min. 0,4 mm, text min. 8 pt grotesk / 9 pt patkové, maska min. 3 mm od ořezu (eprinting.cz); obaly negativ 0,4 mm, pozitiv 0,1 mm (Grafobal) | [specifikace tiskáren] |
| 3D (reliéfní) lak | přímá barva „3D-Lack“, na přetisk | linka 0,2 pt pozitiv / 0,4 pt negativ, text 5 pt / 7 pt, 0,5 mm od ořezu, 1 mm od bigu, ne celoplošně | [specifikace, druck.at] |
| Horká ražba fólie | samostatná vektorová vrstva 100 %, přímá barva pojmenovaná podle fólie (Goldfolie, Silberfolie…) | linka min. 0,3 mm, negativ (mezera) min. 0,7 mm, plocha ideálně do 70 × 70 mm (Topac); obaly negativ 0,3 mm, pozitiv 0,1 mm (Grafobal); soutisk s tiskem až 1 mm (druck.at) | [specifikace tiskáren] |
| Studená fólie (ofset) | lepidlo jako 5. barva („cold stamping“), fólie stříbrná pod tiskem, přetisk barvou dá barevný kov | barevný kov nejde dopředu simulovat, placený test (Finidr) | [specifikace, Finidr] |
| Ražba, slepotisk (emboss, deboss) | černá = ražená plocha, samostatná vrstva | nejmenší detail 0,5 mm, min. 5 mm od kraje (eprinting.cz); u obalů podle materiálu s DTP | [specifikace tiskáren] |
| Výsek | technická přímá barva (názvy Die, CutContour, Stanze podle tiskárny) na přetisk, netiskne se; nebo jen šablona tiskárny | text min. 5 mm od výseku a bigu (eprinting.cz), 2 mm u obalů (Grafobal) | [specifikace tiskáren] |
| Big, perforace | vlastní vrstva nebo přímá barva, nebo jen šablona tiskárny | | [specifikace tiskáren] |
| Výsek samolepky (print and cut) | „CutContour“, 100 K, bez výplně, pozadí přetáhnout přes kontury o spadávku (2 mm) | | [specifikace, eprinting.cz] |

- [praxe] **Fólie a soutisk:** ražba je samostatný průchod, tolerance je nevyhnutelná (až 1 mm). Nenavrhovat jemný soutisk fólie s tiskem ani tenký fóliový rámeček u ořezu. Pod fólii tisk nevykrajovat (fólie je krycí, vykrojení dělá soutiskové chyby; Topac), sousedící prvky se potkávají v půlce fólie.
- [specifikace, Topac] Na matný UV lak nejde razit fólie, na lesklý UV lak jen do tahu 2 mm.
- [praxe] Výsek a big nekreslit sám: tvar dodává tiskárna nebo konvertor pro svůj nástroj (u ploché tiskoviny šablona, u obalů `obalove-materialy.md` §6). eprinting.cz chce výsekové a bigovací linky jen jako orientaci v šabloně, ne v tiskových datech: zeptat se, jak to chce konkrétní tiskárna.
- [praxe] Laminace a lak mění barvu (tmavne, tónuje); Finidr hodnotí shodu barev na nelaminovaném archu. Efekty a kdy dávají smysl: `obalove-materialy.md` §4.

## 7. Brožury, vazba, skládání
- [specifikace tiskárny] Vazba V1 (sešitová, skoba): počet stran násobek 4, stránky v PDF jednotlivě v pořadí čtení, ne v archových dvojstranách (eprinting.cz), pokud tiskárna nechce jinak.
- [praxe, Rogue Print] Posun stran v hřbetu (creep): u sešitové vazby nad zhruba 40 stran znatelný, nad 60 stran až kolem 5 mm na stranu; okraje aspoň 3 mm, u papíru nad 150 g/m² víc. Kompenzaci dělá tiskárna při vyřazování, designér nechá rezervu. Vzorec mm na arch jsem nenašel.
- [praxe] Silnější papír se láme a praská, hlavně proti směru vlákna: big zeptat u tiskárny (u obalu a obálky automaticky). Hranici „big od 170 g/m²“ dokládají jen dva výtahy (Heidelberg, Feldmühle), primární stránka nečtena (`tiskove-techniky-a-materialy.md` §2).
- [specifikace tiskárny] Text aspoň 5 mm od přehybu (eprinting.cz).

## 8. Nátisk a schválení barvy
- [specifikace, Finidr] Závazná barevná reference je jen **certifikovaný digitální nátisk** podle ISO 12647-7 s kontrolním proužkem (Ugra/Fogra MediaWedge), štítkem s datem a profilem, z dodaných dat v měřítku 1:1. Laserový nebo inkoustový výtisk ani laminovaný arch referencí nejsou. Grafobal přijímá jen nátisk ze svého DTP.
- [praxe] Monitor ani PDF náhled nejsou podklad ke schválení barvy. U digitálu stačí zkušební výtisk z ostrého stroje na ostrém papíru; u ofsetu nátisk, u hlavní brand barvy kontrola na stroji (`obalove-materialy.md` §5).
- [praxe] Číselné tolerance ISO 12647-7 v aktuálním vydání jsem neověřil; v zadání pro tiskárnu nechat tolerance ΔE na dohodě.

## 9. Kontrolní seznam před předáním tiskárně
- [ ] Tiskárna, technika, papír, formát, náklad, zušlechtění známé; mám její šablonu a technické podmínky.
- [ ] Formát: čistý formát + spadávka podle tiskárny (výchozí 3 mm); TrimBox a BleedBox sedí (§3).
- [ ] Bezpečný okraj (výchozí 4 až 5 mm): text, logo, QR, telefony, špičky ilustrací uvnitř; ověřeno měřením, ne okem.
- [ ] Barvy: CMYK v profilu podle papíru, nebo RGB s profilem jen tam, kde to tiskárna bere; TAC ≤ 300 % (nebo podle tiskárny); žádný Lab a nepojmenovaná přímá barva; nepoužité vzorníky pryč.
- [ ] Malý text a linky jen 100 K a na přetisk; velké černé plochy sytou černou; registrační černá nikde mimo značky; bílá ne na přetisk (náhled přetisku v Acrobatu).
- [ ] Přímé barvy pojmenované přesně podle vzorníku a objednávky.
- [ ] Rozlišení obrázků ve výsledné velikosti (300 ppi, čárová 1200, velkoformát podle vzdálenosti).
- [ ] Minimální linky (0,25 pt pozitiv, 0,5 pt negativ) a text (6 pt, inverzní 8 pt, Light 9 pt) podle tiskárny.
- [ ] Písma vložená nebo v křivkách, čeština kompletní (`pdffonts`, vyhledat ř, ů, ě v extrahovaném textu).
- [ ] Zušlechtění: každé jako samostatná vektorová maska ve 100 %, pojmenovaná, na přetisk, ve stejné poloze; odstupy od ořezu a minima podle §6; masky se nepřekrývají.
- [ ] Výsek, big, perforace podle šablony tiskárny, netisknou se.
- [ ] Brožura: násobek 4 stran, jednotlivé stránky v pořadí, rezerva na posun.
- [ ] PDF/X-4 (nebo X-1a, když to tiskárna chce), výstupní profil vložený; ořezové značky podle tiskárny, mimo spadávku. Ověřit v souboru, ne podle nastavení: `GTS_PDFXVersion` v Info a `OutputIntents` v katalogu (PyMuPDF `xref_get_key(pdf_catalog(), "OutputIntents")`).
- [ ] Číslovaná tiskovina (unikátní ruby): kromě líce a rubů zvlášť i jeden soubor pro oboustranný tisk (líc, rub 1, líc, rub 2 …); stránky ověřit z textu PDF před převodem do křivek.
- [ ] Spad ověřit renderem (pruh mezi TrimBoxem a BleedBoxem plně pokrytý na všech hranách), ne jen podle boxů.
- [ ] Texty vytažené z PDF a zkontrolované: překlepy, telefony a čísla číslici po číslici, ceny, data.
- [ ] Náhled ořezaný podle TrimBoxu (200 dpi), líc i rub; nezávislá kontrola čerstvým subagentem.
- [ ] Nátisk nebo zkušební výtisk u barevně kritických zakázek objednaný; do předávky napsat, co se má převést a co ne.

## 10. Vlastní pipeline (HTML, Design plátno, Figma)
- [praxe] Chromium dává RGB PDF bez boxů: buď to tiskárna převede (napsat do předávky a poslat jako PDF s RGB a sRGB profilem), nebo převod a profil dodá tiskárna či DTP. Pro barevně kritickou zakázku (brand barva, velké tmavé plochy) převod do CMYK s profilem podle papíru udělat před předáním (Ghostscript nebo Acrobat), ne nechat náhodě.
- [praxe] **PDF boxy:** MediaBox = BleedBox = formát se spadávkou, TrimBox = přesný čistý formát vycentrovaný. Chromium zaokrouhluje stránku na celé body, proto TrimBox dopočítat a vycentrovat (PyMuPDF `set_trimbox`, `set_bleedbox`).
- [praxe] Písma statická TTF s latin-ext, ověřit `pdffonts`.
- [praxe] Okraje kontrolovat v kódu při každém buildu (vzdálenost prvků od ořezu a od sebe), ne jen okem.
- [praxe] **Kubův preset jako specifikace:** jeho Illustrator joboptions „Tisk univerzal X-4_2026“ (PDF/X-4, PDF 1.6, Coated FOGRA39, obrázky 300 ppi bikubicky nad 450 ppi, ořezové a spadové značky 0,25 pt, info o stránce) a „Tisk univerzal X1-a“ jsou v `~/Library/Application Support/Adobe/Adobe PDF/Settings/`. Bez šablony tiskárny exportovat podle X-4 presetu, X-1a jen jako zálohu.
- [praxe] **Písma do křivek:** Ghostscript `-dNoOutputFonts` (ověřit `pdffonts` = žádné písmo). Pozor: na PDF 1.3 dělá z některých glyfů bitmapové masky 720 ppi; X-1a proto stavět z už převedeného X-4 souboru. Ghostscript na PDF 1.3 zahodí TrimBox a BleedBox: vrátit je PyMuPDF po převodu.
- [praxe] **Malý text a černá po převodu:** převod z RGB udělá z tmavého textu sytou čtyřbarvu a ze šedé směs CMYK; ve streamu přepsat na čistou K (a šedé popisky na K tón) a 100 % K text a linky nastavit na přetisk (ExtGState `/op true /OPM 1`), ostatní barvy výslovně bez přetisku.
- [praxe] **Stránka se značkami vypadá jako špatný formát:** 210 × 99 se značkami a okrajem má MediaBox 230 × 119; správně je to, když TrimBox = čistý formát. Do předávky napsat formát a spad slovy.
- [praxe] **Výsek samolepky bez Illustratoru:** vektorové PDF jde napsat ručně (Python): výplň v DeviceCMYK, výsek jako `/Separation /CutContour` s alternativou 100 M, linka 0,25 pt, ExtGState přetisk; ověřit Ghostscriptem `-sDEVICE=tiffsep` (vznikne samostatný plát CutContour). Vzor `build_samolepka.py` v témže klientském repu.
- [praxe] **Kontrola nezávislým agentem** (Sonnet, jen čte) našla shodu na všech bodech; pro obrovské soubory (duplex 300 str.) stačí kontrola skriptem plus render vybraných stran.
- [praxe] Figma neumí CMYK, přímé barvy ani PDF/X: z Figmy jen podklad, finální tisková data přes InDesign nebo Illustrator, nebo dodat jako RGB s domluvou s tiskárnou. Zušlechtění exportovat jako samostatné stránky s maskou ve 100 % černé.

## Neověřeno a otevřené
- Velké české webové tiskárny (Printo, Pelcl, Helloprint.cz) se nepodařilo načíst; tabulka v §3 je ze 7 jiných tiskáren.

## Zdroje
- Profily: ICC registry PSO Coated v3 https://registry.color.org/profile-registry/PSOcoated_v3, PSO Uncoated v3 https://registry.color.org/profile-registry/PSOuncoated_v3_FOGRA52, GRACoL2006 https://registry.color.org/profile-registry/GRACoL2006_Coated1v2, CMYK registry https://registry.color.org/cmyk-registry/; ECI ke stažení https://eci.org/doku.php_id=en:downloads.html, ECI offset standardy https://eci.org/doku.php_id=en_colorstandards_offset.html, ECI/Fogra prezentace ISO 12647-2:2013 https://eci.org/lib/exe/arbeitsmittel_iso_12647-2_2013_-_suessl_-_2015-10-01.pdf; WAN-IFRA https://wan-ifra.org/wpf/icc/ (vše čteno).
- České tiskárny (čteno): Finidr technické podmínky https://www.finidr.cz/data/files/co-nabizime/zakaznicky_manual/SOP%20STUDIO%20601%20Technicke%20podminky%20tiskovych%20dat.pdf; Grafobal https://grafobal.cz/download/Prepress-jak-na-to.pdf; eprinting.cz https://www.eprinting.cz/docs/manuals/Graficky-manual-Digital-Avenue.pdf; PrintPortal https://printportal.cz/pdf-parametry; CaesarOffice https://www.caesaroffice.cz/jak-pripravit-data; vyrobapro https://vyrobapro.cz/tiskova-data/pos.pdf; tecompaper https://www.tecompaper.cz/jak-pripravit-tiskova-data.
- Zahraniční tiskárny (čteno): Flyeralarm checklist https://www.flyeralarm.com/blog/wp-content/uploads/Flyeralarm_Checkliste_Druckdatenerstellung-1.pdf; Onlineprinters https://onlineprinters.ie/c/faq/settings-print-pdf; Vistaprint https://www.vistaprint.com/hub/business-card-file-prep/; druck.at UV lak https://cdn.druck.at/sites/default/files/infoblatt_partielle_UV-Lackierung.pdf a zušlechtění https://cdn.druck.at/sites/default/files/Veredelte%20Produkte_ALLGEMEIN%20Info.pdf; Topac fólie https://www.topac.de/fileadmin/content/c_Leistungen/Folienpraegung.pdf.
- Praxe (čteno): PDF/X https://en.wikipedia.org/wiki/PDF/X; Rich black https://en.wikipedia.org/wiki/Rich_black; 4over4 https://www.4over4.com/guide/rich-black-explained-the-cmyk-recipe; Rogue Print, creep https://rogueprintandmail.com.au/how-to-factor-page-creep-in-booklets/.
- Jen výtahy z vyhledávání: Adobe nápověda k ořezovým značkám a Output Preview (stránky vracely 403), GWG 2022 oznámení https://gwg.org/2022/03/30/ghent-workgroup-releases-new-specification-gwg-2022.
