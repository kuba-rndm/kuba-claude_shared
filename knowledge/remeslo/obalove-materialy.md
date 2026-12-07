---
tema: Obalové materiály a tisk
zdroj: viz Zdroje na konci
jistota: vysoká (GS1, FIC, PPWR data, FOGRA), střední (praxe tiskáren, limity flexo a výseků se liší dodavatel od dodavatele), nízká (české detaily značení a EKO-KOM grafika, neověřeno)
aktualizovano: 2026-11-30
---

# Obalové materiály a tisk

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Nový obal od nuly | §1 Materiál a tisk dřív než grafika, §2 Materiály, §3 Tiskové technologie, §7 Konstrukce |
| Zušlechtění (ražba, lak, fólie) | §4 Zušlechtění a efekty, §3 omezení |
| Barvy a nátisk (Pantone, CMYK, podklad) | §5 Barva, §10 Spolupráce s tiskárnou |
| Tisková data a předtisková příprava | §6 Předtisková příprava, §13 Kontrolní seznam před tiskem |
| Recyklovatelnost a PPWR | §8 Udržitelnost a regulace EU |
| Test v regálu a mockupy, AI vizualizace obalu | §9 Regál a testování, §11 AI a obaly |

Jak navrhnout obal, který jde vyrobit, vypadá v regálu jako na obrazovce a projde regulací. Pro Kubu jako art directora a briefujícího designéra: co rozhodnout dřív než grafiku, na co se ptát tiskárny, co zkontrolovat před schválením. Navazuje na `.claude/skills/brand-studio/references/design.md` (Packaging: front of pack, variantní systém) a `.claude/skills/brand-studio/references/craft.md` (techniky tisku jako jazyk), rendery obalů jsou v `3d.md`, claimy a ekologická tvrzení v `../branding/claimy-a-regulace.md`. Co je tam, se tu neopakuje.

Pravidlo celé poznámky: **každé konkrétní číslo (tloušťka linky, spadávka, ochranná zóna) platí až po potvrzení specifikací tiskárny.** Čísla níže jsou z uvedených zdrojů jako výchozí bod, ne jako norma pro všechny stroje.

## 1. Materiál a tisk rozhodni dřív než grafiku
- [praxe] Materiál, tisková technologie a počet barev určují, co grafika smí: přechody, jemné linky, malý negativní text, fotky, metalické efekty. Grafika navržená bez nich se pak "překládá" a ztrácí.
- [praxe] Pořadí: produkt a jeho ochrana (bariéra, světlo, vlhkost, trvanlivost) → kanál (regál, e-shop, předplatné, export) → materiál a konstrukce → technologie a náklad → teprve grafika. Bariéru a trvanlivost dodává technolog nebo výrobce, ne designér.
- [praxe] U kategorie jako sportovní výživa (sáčky, dózy, tyčinky) mívá každý formát jiného dodavatele a jinou technologii: stejná brand barva vyjde na flexo fólii, offsetové krabičce a digitální etiketě jinak. Barevný standard počítej per materiál od začátku (kap. 5).
- [praxe] Variantní systém (co se mění per SKU) navrhuj s ohledem na tisk: když se mění jen jedna přímá barva nebo jedna deska, jsou změny levné; když se mění celý obraz v CMYK, každá varianta je nová sada desek nebo válců.

## 2. Materiály a kdy který
| Materiál | Kdy | Na co myslet v grafice |
|---|---|---|
| Skládačka (kartón, folding carton) | krabičky, multipacky, kosmetika, doplňky stravy | offset nebo digitál, jemný detail drží; bílý vs šedý rub; lak nebo laminace mění recyklaci (kap. 8) |
| Vlnitá lepenka | přepravní, e-commerce, displeje | potisk před zvlněním (preprint), přímo na hotovou lepenku (postprint, direct print), nebo kašírovaný ofsetový arch (litho-lam); kap. 3 |
| Kraft (hnědý papír, lepenka) | přírodní, řemeslný výraz | absorbuje, barvy matnější a tmavší, bílá jen jako krycí barva; nátisk nutný [praxe] |
| Natíraný vs nenatíraný papír | etikety, obaly, tiskoviny | natíraný drží barvu na povrchu (jasnější), nenatíraný ji pije (tlumenější) [důkaz, Pantone C vs U]; jiné profily (FOGRA51 vs 52) |
| Etikety (papír, fólie, samolepky) | dózy, láhve, sklo, plechovky v malém nákladu | digitál nebo flexo; na čiré fólii bílý podtisk; lepidlo a etiketa ovlivní recyklaci nádoby [praxe] |
| Flexibilní fólie a sáčky (pouch, stand-up, flow-pack) | prášky, tyčinky, snacky | flexo nebo hlubotisk, často tisk zrcadlově na rub průhledné vrstvy; laminát více materiálů se obtížně recykluje (kap. 8) |
| Plech (dózy, plechovky) | prémiové, sběratelské, nápoje | vlastní tiskové podmínky (FOGRA60 pro tisk na kov existuje, ECI); kovový podklad prosvítá bez bílé |
| Sklo | prémie, kosmetika, nápoje | etiketa, sítotisk nebo přímý potisk; barva skla mění barvu etikety |
| Plasty tuhé (PP, PE, PET dózy) | proteinové dózy, kelímky | IML (etiketa v formě), etiketa, sleeve, přímý potisk; barva a plnivo plastu ovlivní třídění (RecyClass má pokyny pro barevné vs přírodní) |
| Monomateriál (mono-PE, mono-PP, papírové bariéry) | kde jde o recyklovatelnost | slabší bariéra a jiný vzhled než lamináty; ověřit trvanlivost s výrobcem |

- [praxe] Kvalitu materiálu cítí ruka dřív, než oko přečte logo: gramáž, tuhost, zvuk otevření, povrch. Vzorník materiálů chtěj od tiskárny vždy (`craft.md`: papír je polovina designu).

## 3. Tiskové technologie a jejich omezení pro grafiku
| Technologie | Typicky | Silné | Omezení pro grafiku |
|---|---|---|---|
| Ofset (archový) | skládačky, etikety, litho-lam | jemný detail, fotky, stabilní barva podle ISO 12647-2 | papír a kartón, ne fólie; desky per barva |
| Flexotisk | fólie, sáčky, etikety, vlnitá lepenka | levnější desky než hlubotisk, rychlejší změny [praxe, Esko, PFFC] | nárůst tiskového bodu, minimální bod, horší jemné přechody a malý negativní text [důkaz, Esko] |
| Hlubotisk (gravure) | dlouhé náklady fólií | konzistence, plné plochy, tónové fotky | drahé válce, vyplatí se u dlouhých a opakovaných nákladů [praxe, PFFC] |
| Digitál (toner, inkjet, HP Indigo apod.) | prototypy, malé náklady, personalizace, testovací série | bez desek, varianty a jazyky levně | jiný gamut a povrch než konvenční tisk, počítat s rozdílem mezi digitálním vzorkem a ostrým nákladem [praxe] |
| Sítotisk | sklo, plast, speciální efekty, merch | silná vrstva barvy, krycí bílá, hmatový efekt | málo barev, ne jemné rastry |
| Knihtisk / letterpress | etikety, malé série | hloubka otisku, řemeslo | malé náklady, silné papíry (`craft.md`) |

Minimální velikosti ve flexo (příklady z tiskových specifikací, ne norma) [praxe, ověřit s tiskárnou]:
- Quad: pozitivní text 6 pt, negativní 8 pt, minimální bod 2 %.
- Elopak (Pure-Pak flexo): negativní a vícebarevný text minimálně 7 pt bold bezpatkové, tah aspoň 0,35 mm.
- Jiní dodavatelé mají 4 pt pozitiv a 5 pt negativ; rozptyl je velký. Proto číslo vždy z technické specifikace konkrétní tiskárny a stroje.
- Negativní text z vícebarevné plochy (soutisk) je nejrizikovější: kdo může, dává ho z jedné barvy nebo s obrysem [praxe].
- Přechody do nuly ve flexo "utnou" na minimálním bodu; přechod konči nad minimem nebo ho nech vyřešit prepress [důkaz, Esko].

Vlnitá lepenka [praxe, Smurfit Westrock, Packaging Corp., Packaging World]:
- Preprint: potisk role krycího papíru před zvlněním, hladší a kvalitnější grafika, vhodné pro stabilní opakované designy ve větším nákladu.
- Postprint (direct print): tisk na hotovou lepenku, hrubší, pro jednodušší grafiku.
- Litho-lam: ofsetový arch nalepený na vlnu, plná paleta a zušlechtění; arch přes hranu může praskat v ohybu.
- Konkrétní minimální náklady a počty barev u dodavatele (Smurfit Westrock uvádí pro preprint až 7 barev plus lak).

## 4. Zušlechtění a efekty
| Efekt | Funguje | Pozor |
|---|---|---|
| Lak lesk / mat (disperzní, UV) | ochrana, kontrast povrchů | celoplošný lak mění barvu; nátisk s lakem |
| Parciální UV lak (spot UV) | lesk proti matu, textura, skrytý vzor | soutisk a toleranci zjisti u tiskárny (neověřeno ve zdrojích); na matné laminaci nejvýraznější [praxe] |
| Soft touch (lak nebo laminace) | hmat, prémie | odírá se, nejvíc na tmavých plochách; laminace je fólie navíc, recyklace podle typu fólie [praxe, Packaging Digest a výrobci] |
| Horká ražba fólie (hot foil) | prémiový kov, i na strukturovaném papíru, kombinace s embosem | potřebuje kovovou raznici; není ideální přes silné krytí barvou [praxe, Resource Label, Century Label] |
| Studená fólie (cold foil) | kov inline ve flexo, přetisk barvou dává barevné kovy | jen hladký materiál; jemné detaily podle stroje a lepidla [praxe; zdroje se rozcházejí] |
| Metalické barvy | levnější kov, celoplošně | méně lesku než fólie; na nenatíraném se ztrácí |
| Slepotisk, ražba (emboss, deboss) | hmat, logo, vzor | gramáž a typ kartonu omezují hloubku; rub je vidět |
| Bílý podtisk | na čiré fólii a kovu, aby barvy nebyly průsvitné | vlastní přímá barva (deska), pojmenování podle tiskárny; na čiré fólii při tisku na rub jde bílá až za barvy [praxe, Avery, Consolidated Label] |

- [praxe] Kýč je efekt bez důvodu: fólie na všem, spot UV na fotce, soft touch plus lesk plus ražba plus kov. Jeden efekt, který nese myšlenku (logo, jedno slovo, symbol), plus kontrastní podklad.
- [praxe] Efekty se rozlišují materiálem dřív než barvou (`design.md`): matný papír vs lesklý lak udělá víc než další odstín.
- [praxe] Každý efekt je vlastní vrstva v souboru (přímá barva, přetisk), s jasným názvem; nikdy jen "udělejte to zlatě".
- [hypotéza] Fólie, laminace a některé laky mohou zhoršit recyklační třídu papírového obalu; ověřit v aktuálních pokynech a u svozové a recyklační praxe (kap. 8).

## 5. Barva: Pantone, CMYK, rozšířený gamut, podklad, nátisk
- [důkaz] Pantone vydává zvlášť vzorníky pro natíraný (C) a nenatíraný (U) papír; tatáž barva vypadá na každém jinak. Podklad urči před volbou barvy.
- [důkaz] Ofset v Evropě: ISO 12647-2:2013 a charakterizační data FOGRA51 (PSO Coated v3, prémiový natíraný papír) a FOGRA52 (PSO Uncoated v3, nenatíraný s optickými zjasňovači), měřené v podmínce M1; nahrazují starší FOGRA39. Do souborů pro ofset patří profil podle papíru, ne obecný CMYK.
- [důkaz] Rozšířený gamut (CMYK plus oranžová, zelená, fialová, CMYKOGV): Pantone Extended Gamut Guide simuluje přímé barvy sedmi barvami. Podle Pantone běžná CMYK trefí kolem 65 % přímých barev. Výhoda: více SKU a brand barev bez výměny přímých barev. Studie (Ryerson, přes FTA) ukázala, že různé systémy řízení barev skládají tutéž barvu velmi rozdílně, takže výsledek závisí na tiskárně.
- [praxe] Kdy přímá barva: hlavní brand barva na velké ploše, kde je odchylka vidět; kdy CMYK nebo CMYKOGV: fotky, mnoho variant, krátké série.
- [praxe] Brand manuál uvádí barvu per materiál: Pantone C, Pantone U, CMYK pro FOGRA51, CMYK pro FOGRA52, případně referenci na fólii a kraft. Bez toho si každá tiskárna "napasuje" vlastní.
- [praxe] Kraft, barevné papíry, kovy a čiré fólie: barva bez bílého podtisku se míchá s podkladem. Referenci schvaluj na skutečném materiálu.
- Nátisky:
  - [praxe] Monitor a RGB render nejsou podklad ke schválení barvy (kap. 11).
  - [praxe] Certifikovaný kontraktní nátisk (digitální proof podle profilu) pro ofset. Pro flexo, hlubotisk, kraft a fólie chtěj nátisk nebo zkušební tisk na skutečném materiálu, protože proof na papíru neukáže chování podkladu.
  - [praxe] Kontrola na stroji (press check): u první výroby a u hlavní brand barvy jet na tisk. Měřit spektrofotometrem proti dohodnuté referenci a toleranci (ΔE), ne jen očima; tolerance dohodnout předem ve specifikaci (číslo ověřit s tiskárnou).
  - [praxe] Hodnotit pod normovaným světlem (prohlížecí box), ne pod zářivkou v kanceláři.

## 6. Předtisková příprava
- Výsekový tvar (dieline): dodává ho konvertor nebo tiskárna pro konkrétní stroj, ne obrázek z internetu [praxe]. Vlastní vrstva nad grafikou, každá čára (řez, big, perforace) jako pojmenovaná přímá barva, nastavená na přetisk, nikdy tisknutá [praxe, výrobci obalů; ověřit konvenci dodavatele].
- Spadávka: běžně kolem 3 mm za řez, ochranná zóna textu od řezu a bigu podle zdrojů 2 až 5 mm [praxe, liší se dodavatelem; ověřit s tiskárnou]. U sáčků navíc svary, zip, trhací zářez a zóna, kde se fólie kroutí: tam nic důležitého.
- Přetisk a vykrojení (overprint, knockout): černý text přetiskovat, barevné plochy vykrojit; bílá nikdy na přetisk (zmizí). Kontrola náhledem přetisku v Acrobatu [praxe].
- Přesahy (trapping) dělá prepress tiskárny podle stroje; designér nepřidává ručně, ale vyhýbá se tenkým prvkům ze soutisku více barev [praxe, Esko].
- Text: převést nebo vložit písma, žádné RGB a žádné nepojmenované přímé barvy, obrázky v rozlišení pro tisk (konkrétní PPI a formát PDF/X podle tiskárny) [praxe].
- Povinné údaje na potravinách: výška písma x (x-height) aspoň 1,2 mm, u obalů s největší plochou pod 80 cm² aspoň 0,9 mm [důkaz, nařízení 1169/2011 čl. 13]. Zkontrolovat na skutečném písmu, ne v bodech (x-height se liší písmo od písma).
- Doplňky stravy (přehledově, ne právní rada): označení "doplněk stravy", doporučená denní dávka, varování před jejím překročením, věta, že nenahrazuje pestrou stravu, a uložení mimo dosah malých dětí [důkaz, směrnice 2002/46/ES čl. 6]. Česká prováděcí vyhláška a národní pravidla každého trhu: ověřit s regulatorním specialistou klienta. Claimy: `../branding/claimy-a-regulace.md`.
- Čárový kód EAN-13 [důkaz, GS1]:
  - Šířka modulu (X) 0,264 až 0,660 mm, jmenovitě 0,330 mm (100 %), tedy zvětšení 80 až 200 %. Pro kód na přepravním obalu minimum vyšší (0,495 mm).
  - Klidová zóna vlevo 11 modulů, vpravo 7 modulů; nic do ní nezasahuje (spadávka, rámeček, výsek, svar).
  - Výšku nezkracovat bez souhlasu (zkrácení zhoršuje čitelnost); pro automatické skenování GS1 Canada doporučuje 150 až 200 %.
  - Barva: tmavé čáry na světlém pozadí, ideál černá na bílé; čáry z jedné plné barvy, ne skládané z CMYK. Červené, oranžové a hnědé čáry nepoužívat (skener svítí červeně). Na kraftu, kovu a čiré fólii bílý podklad pod kód.
  - Umístění (zadní strana, ne přes ohyb, svar a zakřivení s malým poloměrem): podle GS1 General Specifications kap. 6; před tiskem ověřit verifikátorem nebo testem skenu na vzorku.
- QR kódy (GS1 Digital Link, odkazy): tmavé moduly na světlém, ne červená ani oranžová, klidová zóna podle GS1 [důkaz, GS1 UK]; minimální velikost podle obsahu URL, test na vzorku.

## 7. Konstrukce a rozbalování
- [praxe] Konstrukci dělá konvertor nebo konstruktér obalů; designér zadává cíl (ochrana, regál, rozbalení, opakované zavírání, skladnost, linka plnění) a kontroluje funkční vzorek.
- [praxe] Rozbalení je sled: první dotek, odpor otevření, co je vidět jako první, kde je návod, kam s obalem. Navrhuj ho jako storyboard, ne jako vnitřní potisk navíc.
- [praxe] Sportovní výživa: zip musí jít zavřít mokrou nebo zaprášenou rukou, odměrka dostupná bez prohrabávání prášku, dóza stabilní v plné i prázdné fázi. Testovat na reálném produktu, ne na prázdném vzorku.
- [důkaz, PPWR] Od 1. 1. 2030 zákaz prvků, které hlavně zvětšují vnímaný objem (dvojité stěny, falešná dna, zbytečné vrstvy), s výjimkami (např. chráněný design). Prémiový dojem tedy z materiálu a řemesla, ne z objemu.
- [důkaz, PPWR čl. 24] Od 1. 1. 2030 u skupinových, přepravních a e-commerce obalů poměr prázdného prostoru nejvýš 50 %; výplň (polštářky, bublinková fólie) se počítá jako prázdný prostor. Metodiku má Komise vydat do 12. 2. 2028.
- [praxe] E-commerce: obal musí přežít zásilku (pády, tlak), ne jen fotku. Unboxing pro sociální sítě nesmí jít proti limitu prázdného prostoru.

## 8. Udržitelnost a regulace EU přehledově (není právní rada)
- [důkaz] PPWR, nařízení (EU) 2025/40: v platnosti od 11. 2. 2025, obecně se použije od 12. 8. 2026, řada povinností nabíhá později. Komise vydala výkladové sdělení v červnu 2026 (C/2026/3084).
- [důkaz] Recyklovatelnost: od 1. 1. 2030 musí být obal recyklovatelný aspoň ve třídě C (aspoň 70 %), přísnější prahy později; kritéria pro jednotlivé materiály mají přijít v sekundárních předpisech (kolem roku 2028). Navrhuj už teď tak, aby obal prošel.
- [důkaz] Harmonizované značení složení materiálu pro třídění: podle CMS a dalších zhruba od srpna 2028, část dat závisí na prováděcích aktech; zdroje se v datech liší, ověřit v textu nařízení a prováděcím aktu.
- Návrh pro recyklaci flexibilních obalů:
  - [důkaz, CEFLEX] Doporučení: polyolefinové monomateriály (mono-PE, mono-PP, směsi PE a PP); návrh definice monomateriálu je aspoň 90 % jednoho polymeru (pracovní verze, ověřit aktuální D4ACE).
  - [důkaz, RecyClass D4R PE flexible coloured 2025] Inkousty a laky pod 5 % plně kompatibilní, 5 až 7 % podmíněně, nad 7 % nekompatibilní (jednotku a metodiku ověřit v dokumentu); inkousty mimo EuPIA Exclusion Policy nekompatibilní.
  - [důkaz, RecyClass 2026] U přírodních (nebarvených) fólií se zvažuje hranice pokrytí tiskem 30 % místo dosavadních 50 % (zatím doporučení komise, ne přijaté pravidlo). Celoplošný potisk průhledné fólie tedy může snížit hodnotu recyklátu.
  - [praxe] Metalizace, hliník, PET vrstvy a bariérové nátěry: kompatibilitu ověřit v RecyClass Approvals a technických review, ne odhadem.
- [praxe] Papír: laminace fólií, okénka z plastu a silné vrstvy laku zhoršují recyklaci; papírové "plastové" náhrady s nátěry nejsou automaticky recyklovatelné jako papír.
- Česko [nízká, ověřit]: zákon o obalech 477/2001 Sb. (novela 545/2020 Sb. zavedla kompozitní obal a ekomodulaci, novela 244/2022 Sb. příspěvek na úklid odpadu z obalů); EKO-KOM je autorizovaná obalová společnost, přes kterou firmy plní povinnost zpětného odběru a využití. Povinnosti značení § 6 zákona. EKO-KOM uvádí, že se připravují harmonizované štítky a značení na kontejnerech. Aktuální znění, poplatky podle materiálu a dobrovolné třídicí symboly: ověřit na ekokom.cz a u klienta.
- [praxe] Jiné trhy mají vlastní povinné značení (například francouzský Triman a italské environmentální značení): u exportu ověřit per trh, dokud harmonizace PPWR neplatí.
- Greenwashing:
  - [důkaz] Od 27. 9. 2026 zákaz obecných ekologických tvrzení bez doložení a neověřených značek udržitelnosti (směrnice 2024/825; detail v `../branding/claimy-a-regulace.md`).
  - [důkaz] Směrnice o ekologických tvrzeních (Green Claims) je v pracovním programu Komise na rok 2027 (4. 11. 2026) navržena ke stažení; formálně dosud nestažena. Zákaz z 2024/825 platí bez ohledu na ni.
  - [praxe] Na obal jen konkrétní a doložitelné: "papírová krabička bez plastového okénka", "fólie z mono-PE", podíl recyklátu s doložením. Ne "eco", "zelený obal", "šetrný k planetě", ne "100% recyklovatelné" bez důkazu, že se v cílové zemi skutečně recykluje.
  - [praxe] Recyklační symboly a mobiusova smyčka mají přesný význam; nevymýšlet vlastní "eko" ikony podobné certifikacím.

## 9. Regál a testování
- [praxe] Obal se posuzuje v kontextu: konkurence vedle, vzdálenost (nejdřív pohled z uličky, pak ruka), osvětlení prodejny, e-shop miniatura. Test z blízka na monitoru nic neříká.
- [praxe] Postup: černobílý test hierarchie (co se přečte první), miniatura v e-shopu (palcová velikost), regálová maketa s fotkami konkurence, fyzická maketa v reálném měřítku, nakonec vzorek z výroby nebo digitální prototyp na správném materiálu.
- [praxe] Fyzický prototyp ukáže, co render ne: lesk pod světlem, čitelnost na zakřivení dózy, zvrásnění fólie na sáčku, jak se kód skenuje, jak se odírá soft touch v tašce.
- [praxe] Více jazyků a trhů: test nejdelší jazykové mutace, ne angličtiny. Variantu s nejdelším textem stav jako první.
- [hypotéza] Měření pozornosti (eye tracking, testy rozpoznání) má smysl u velkých redesignů a odchodu od zavedeného vzhledu; pro malého klienta stačí strukturovaný test s pár lidmi z cílovky a regálová maketa. Metodika výzkumu: `../branding/diagnostika-a-vyzkum.md`.
- [praxe] Redesign zavedeného obalu: zachovat rozpoznávací prvky (barva, tvar, logo, klíčový symbol), které zákazník hledá; měnit po krocích a ověřit, že starý zákazník nový obal najde.

## 10. Spolupráce s tiskárnou a konvertorem
- Poptávka (RFQ) obsahuje [praxe]:
  - formát a konstrukci (výsek nebo rozměry, typ sáčku, uzávěr), materiál a gramáž nebo skladbu fólie, požadavky na bariéru a kontakt s potravinou,
  - náklad per varianta a roční odhad, počet SKU a jazykových mutací, opakování,
  - počet barev (CMYK, přímé barvy, bílá), zušlechtění, lak, laminace,
  - balení, paletizace, dodací místo, termín,
  - požadované nátisky, vzorky a dokumenty (prohlášení o shodě pro kontakt s potravinou, recyklovatelnost, certifikace materiálu).
- [praxe] Na začátku si vyžádej: výsekový tvar pro jejich stroj, technickou specifikaci dat (minimální linky, texty, body, spadávky, formát PDF, profil, pojmenování přímých barev a bílé), toleranci barev.
- [praxe] Ptej se, kde jsou omezení: co na jejich stroji nefunguje, co zdražuje, kde se kombinace efektů nepovede. Dobrá tiskárna řekne dřív, než se navrhne.
- [praxe] Schvalovací řetěz: data → kontrola prepressu tiskárny (preflight report) → nátisk nebo digitální vzorek → podpis klienta a Kuby → výroba → kontrola na stroji u první výroby → schválené referenční vzorky pro další náklady.
- [praxe] Každé schválení písemně a s verzí souboru. Opravy po schválení nátisku jdou přes nový nátisk.
- [praxe] Uchovej referenční vzorek z výroby a barevné reference; u dalšího nákladu se tiskne proti nim.

## 11. AI a obaly
- [praxe] AI mockup a render jsou koncept, ne důkaz: neukážou výsek, spadávku, skutečnou barvu na materiálu, ani zda efekt jde vyrobit. Vždy je značit jako koncept (`design.md`).
- [praxe] AI dobře poslouží na: rychlé směry, moodboardy materiálů, regálové kontexty, ideace konstrukcí, kontrolu hierarchie ve více variantách. Nikdy na: výrobní data, malé texty, nutriční tabulky, čárové kódy, přesné rozměry.
- [praxe] Fotorealistický mockup obalu klientovi zvyšuje očekávání (lesk, fólie, ideální světlo). Pokud mockup ukazuje efekt, musí existovat vzorek, že efekt na daném materiálu vypadá podobně.
- [praxe] Pravidlo: **fyzický vzorek před schválením.** Bez něj klient schvaluje obrázek, ne obal. Render pro e-shop až podle výrobních dat a vzorku (`3d.md`, kap. 6).
- [hypotéza] AI na kontrolu dat (texty, překlepy, jazykové mutace, povinné údaje) pomáhá jako druhá kontrola, nenahrazuje preflight tiskárny ani regulatorní kontrolu.

## 12. Typické chyby
- Grafika hotová dřív než volba materiálu a tiskárny; pak se škrtají přechody, fólie, malé texty.
- Výsek z internetu místo výseku konvertoru.
- Brand barva definovaná jen v Pantone C, aplikovaná na kraft nebo fólii bez bílé.
- Schválení barvy na monitoru nebo z kancelářské tiskárny.
- Negativní malý text z vícebarevné plochy ve flexo.
- Čárový kód zmenšený pod 80 %, zkrácený, v červené, přes ohyb nebo svar, bez klidové zóny.
- Povinné údaje pod 1,2 mm x-height, protože "se to tam nevešlo".
- Zušlechtění bez myšlenky (vše zlaté, vše lesklé), nebo efekt, který zničí recyklovatelnost.
- Vágní ekologická tvrzení a vymyšlené eko ikony.
- Unboxing s velkým prázdným prostorem a výplní (po 2030 problém u e-commerce).
- Bez fyzického vzorku a bez kontroly na stroji u první výroby.
- Jazykové mutace navržené až nakonec; nejdelší jazyk rozbije layout.

## 13. Kontrolní seznam před tiskem
- [ ] Materiál, skladba, technologie a tiskárna potvrzené; specifikace dat od tiskárny v ruce.
- [ ] Výsek od konvertoru, vrstva nad grafikou, čáry jako pojmenované přímé barvy na přetisk.
- [ ] Spadávka a ochranné zóny podle tiskárny; nic důležitého u řezu, bigu, svaru, zipu.
- [ ] Barvy: jen dohodnuté přímé barvy a CMYK se správným profilem; žádné RGB; bílá a efekty jako vlastní pojmenované vrstvy; přetisky zkontrolované v náhledu.
- [ ] Minimální linky, texty a body podle specifikace tiskárny.
- [ ] Povinné údaje: x-height aspoň 1,2 mm (0,9 mm pod 80 cm²), texty zkontrolované proti schválenému podkladu klienta; regulatorní kontrola od klienta podepsaná.
- [ ] EAN: velikost 80 až 200 %, klidová zóna 11 a 7 modulů, tmavá na světlé, plná barva, test skenu nebo verifikace.
- [ ] Značení obalu pro třídění a ekologická tvrzení ověřená pro každý trh.
- [ ] Nátisk nebo vzorek na skutečném materiálu schválený písemně, s verzí souboru.
- [ ] Fyzický vzorek nebo prototyp viděn v ruce a v regálovém kontextu.
- [ ] Termín kontroly na stroji u první výroby, tolerance barev dohodnutá.

## 14. Reference a kde hledat
- GS1: General Specifications (kap. 5 velikosti, kap. 6 umístění), národní GS1 (GS1 Czech Republic pro přidělení čísel; ověřit) a návody GS1 UK, GS1 Canada.
- Barva: FOGRA a ECI (profily PSO Coated v3, PSO Uncoated v3, tisk na kov FOGRA60), Pantone a X-Rite (vzorníky C, U, Extended Gamut).
- Flexo a prepress: Esko blog, FTA (FIRST, Flexographic Technical Association), specifikace konkrétních tiskáren.
- Výrobci materiálů a obalů s technickými návody: Smurfit Westrock, Mondi, Amcor, Constantia Flexibles, Huhtamaki (vyhledat jejich design guides pro konkrétní formát; v této rešerši otevřen jen Smurfit Westrock).
- Recyklace: RecyClass (design for recycling, approvals, technické review), CEFLEX D4ACE, 4evergreen pro papír (neověřeno v této rešerši).
- Regulace: Evropská komise (PPWR stránky a výkladové sdělení), EUR-Lex, přehledy právních firem; EKO-KOM a BusinessInfo.cz pro ČR; potravinové značení: nařízení 1169/2011, směrnice 2002/46/ES, Státní zemědělská a potravinářská inspekce (SZPI).
- Inspirace a příklady: The Dieline, Packaging of the World, Pentawards (jen jako reference provedení; výrobní realitu ověřit, mnohé jsou koncepty).

## Zdroje

- GS1: EAN/UPC Symbol Reference (GS1 Canada) https://www.gs1ca.org/gs1ca-components/documents/EAN-UPC-Symbol-Reference.pdf, GS1 UK velikost kódu https://gs1uk.org/knowledge-hub/barcodes/how-big-should-a-point-of-sale-barcode-be, GS1 UK barva kódu https://gs1uk.org/knowledge-hub/barcodes/what-colour-should-a-barcode-be, GS1 Ten steps to barcode implementation https://www.gs1.org/sites/gs1/files/2021-06/ten-steps-to-barcode-implementation.pdf, GS1 GSCN 23-169 umístění kódu https://www.gs1.org/docs/barcodes/GSCN-23-169-BarcodePlacement.pdf
- FOGRA characterisation data https://fogra.org/en/downloads/work-tools/characterisation-data, ICC registry FOGRA51 https://registry.color.org/cmyk-registry/fogra51 a FOGRA52 https://registry.color.org/cmyk-registry/fogra52
- X-Rite, Pantone Extended Gamut https://www.xrite.com/blog/pantone-extended-gamut-guide-helps-printers, https://www.xrite.com/blog/5-tools-to-print-extended-gamut
- PIWorld, Pantone Extended Gamut Guide https://www.piworld.com/article/pantones-new-extended-gamut-guide-closes-gap-cmyk-spot-color-printing
- FTA, expanded gamut study https://www.flexography.org/industry-news/expanded-gamut-study-evaluates-spot-color-reproduction-multicolor-printing/
- Esko, flexo prepress https://www.esko.com/en/blog/flexo-prepress-full-guide, packaging prepress https://www.esko.com/en/blog/the-complete-overview-of-packaging-prepress, flexo vs other methods https://www.esko.com/blog/flexo-vs-other-printing-methods-how-do-they-compare
- Quad, flexographic print specs https://www.quad.com/wp-content/uploads/2023/10/quad-packaging-flexographic-print-specs.pdf
- Elopak design guide Pure-Pak flexo https://design-guide.elopak.com/na-me/products/purepak-flexo
- PFFC, flexo vs gravure https://pffc-online.com/print/17081-the-pros-and-cons-of-flexo-vs-gravure-printing
- Smurfit Westrock, corrugated printing https://www.smurfitwestrock.com/solutions/corrugated-printing-solutions, preprint https://www.smurfitwestrock.com/products/retail-displays-and-signage/high-graphic-packaging/preprint-packaging
- Packaging Corp., preprint vs direct print https://www.packagingcorp.com/resource-hub/beyond-the-box/more-than-ink-on-paper/
- Packaging World, single-face laminated packaging https://www.packworld.com/leaders-new/materials/containers/article/21295282/singleface-laminated-packaging
- Resource Label a Century Label, hot vs cold foil https://www.resourcelabel.com/blog/2022/05/21/cold-foil-vs-hot-foil-for-labels/
- Avery, white underprint https://www.avery.co.uk/blog/tips/white-underprint-guidelines-for-labels, Consolidated Label, white plate https://consolidatedlabel.com/label-articles/make-white-plate-label-printing/
- Packaging Digest, carton finishes https://www.packagingdigest.com/packaging-design/how-to-choose-the-right-finish-for-your-carton
- Evropská komise, PPWR https://environment.ec.europa.eu/waste/packaging/, guidance notice C/2026/3084 https://eur-lex.europa.eu/eli/C/2026/3084/oj/eng
- CMS, PPWR přehled https://cms.law/en/cze/legal-updates/the-eu-packaging-and-packaging-waste-regulation-what-businesses-need-to-know
- Latham & Watkins, PPWR shrnutí https://www.lw.com/en/insights/european-packaging-and-packaging-waste-regulation-summary-of-provisions-and-new-guidance
- Packaging Gateway, empty space 50 % https://www.packaging-gateway.com/news/eu-sets-50-empty-space-cap-for-e-commerce-packaging/
- RecyClass, Design for Recycling Guidelines https://recyclass.eu/?p=644, Technical Review Inks on natural flexible packaging (2026) https://recyclass.eu/wp-content/uploads/2026/03/Technical-Review-Inks-on-natural-flexible-packaging.pdf, D4R PE flexible coloured 2025 (kopie Veolia) https://circpack.veolia.com/sites/g/files/dvc4656/files/document/2025/02/D4R-guidelines%20-%202025%20January%20-%20PE%20flexible%20coloured%20%281%29.pdf
- CEFLEX D4ACE https://ceflex.eu/public_downloads/D4ACE_Factsheet_Oct23.pdf, Packaging Europe o CEFLEX https://www.packagingeurope.com/ceflex-launches-new-design-guidelines-to-improve-recyclability-of-flexibles/
- EKO-KOM, Zákon o obalech a systém EKO-KOM 2025 https://www.ekokom.cz/wp-content/uploads/2025/05/Zakon-o-obalech-a-system-EKOKOM-2025-05-Jan-Prikryl.pdf
- BusinessInfo, značení obalů https://www.businessinfo.cz/clanky/sestkrat-ale-znaceni-obalu-a-zakladni-pozadavky-na-obaly/
- Loyens & Loeff, Green Claims Directive https://www.loyensloeff.com/insights/news--events/news/esg-update-green-claims-directive-set-to-be-withdrawn-but-anti-greenwashing-rules-remain/
- Nařízení (EU) 1169/2011 čl. 13 https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/language-and-presentation-food-information_en
- Směrnice 2002/46/ES čl. 6 https://eur-lex.europa.eu/eli/dir/2002/46
- The Dieline https://thedieline.com, Packaging of the World https://packagingoftheworld.com
