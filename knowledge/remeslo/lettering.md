---
tema: Lettering a vlastní písmo
zdroj: viz Zdroje na konci
jistota: střední (konstrukce, vektory a diakritika vysoká až střední; AI a licence střední, mění se; na zakázce zatím nevyzkoušeno)
aktualizovano: 2026-11-30
---

# Lettering a vlastní písmo ve značce

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Wordmark nebo logotyp | §2 Lettering, nebo upravené písmo, §3 Konstrukce, §5 Postup a testy, §6 Diakritika, §13 Kontrolní seznam |
| Úprava existujícího písma na logo | §2, §3, §10 Licence písem |
| Lettering na obal, plakát nebo kampaň | §7 Lettering na obalu a plakátu, §8 Ruční looky |
| Česká diakritika v logu nebo titulku | §6 Česká diakritika do hloubky |
| AI na průzkum letteringu | §9 AI a lettering, §12 Typické chyby a AI slop |
| Zadání letteristovi nebo písmolijně | §11 Brief, §10 Licence |

Kdy použít: projekt potřebuje wordmark, logotyp, ručně kreslený titulek na obal, plakát nebo kampaň, úpravu existujícího písma do loga nebo vlastní font. Cíl: výsledek obstojí před typografem, česká diakritika je navržená, ne přilepená.

Souvisí: typografická pravidla sazby v `.claude/skills/designing-visuals/SKILL.md` (Typography), systém značky v `.claude/skills/brand-studio/references/design.md`, logo jako vektor a zátěžový test v `../branding/identita-craft.md`, ruční média a pravidlo o jménech v promptech v `malba-a-tradicni-media.md`, 3D typo v `3d.md`, kinetická typo v `motion.md`.

## 1. Lettering, písmo, kaligrafie: kdy co

- **Kaligrafie** je psaní: tvar vzniká tahem nástroje (perem, štětcem) v jednom průchodu. **Lettering** je kreslení: písmena se stavějí, obtahují a opravují, dokud nesedí. Hische: „calligraphy is writing and lettering is drawing“. [důkaz] (Google Fonts, citát)
- **Písmo (font)** jsou předpřipravená písmena určená k opakovanému použití v libovolném pořadí. Lettering je navržený pro jedno konkrétní slovo a jednu kompozici. [důkaz] (Coles, Type Network)
- Důsledek: v letteringu každý pár a každé písmeno reaguje na sousedy (ligatura, zkrácený dotah, sdílený tah), ve fontu musí každé písmeno fungovat se všemi. Hische proto v letteringu neříká „kerning“, ale prostě mezery. [důkaz] (Smashing Magazine)
- **Kdy co:** jedno slovo nebo krátký titulek s výrazem = lettering. Text, který se mění (názvy příchutí, ceny, claimy v 16 trzích) = písmo, případně písmo s letteringovým logem. Projev ruky a rytmu psaní = kaligrafie nebo kaligraficky založený lettering. [praxe]

## 2. Vlastní lettering, nebo upravené písmo

| Volba | Kdy | Riziko |
|---|---|---|
| Hotové písmo beze změn | rychlý start, malý rozpočet, interní značka | nulová odlišitelnost, licence (kap. 10) |
| Upravené písmo (logotyp) | dobrý základ existuje, chybí charakter v detailu | licence úprav, „font s jedním trikem“ |
| Vlastní lettering wordmarku | jméno je hlavní nosič značky, potřeba vlastnictví | čas, řemeslo, diakritika |
| Vlastní písmo (custom font) | mnoho touchpointů, víc trhů, dlouhá životnost | čas a rozpočet řádově vyšší, správa licencí |

- Vlastní lettering nebo písmo odvozené z místa nebo předmětu je nejsilnější tah, když to rozpočet unese. [praxe] (brand-studio, design.md)
- **Co upravit na existujícím písmu** (od nejmenšího zásahu): prostrkání a vyrovnání párů okem; jedno nebo dvě charakteristická písmena (koncovka, dotah, napojení); poměr výšek (x-výška, délka dotahů); ligatura v konkrétním páru; tloušťka a kontrast pro velikost použití. Změny musí sdílet logiku se zbytkem písmen, jinak je to „font s jedním trikem“. [praxe]
- **Custom font v přehledu:** rozsah dohodnout jako sadu řezů a znaků (kap. 11). Variabilní font nese osy (váha, šířka, optická velikost) v jednom souboru, hodí se tam, kde značka žije v mnoha velikostech a na webu. [praxe] Ceny a časy nevyplňovat z paměti: XY a poptat.

## 3. Základy konstrukce

Pořadí rozhodnutí: kostra (tvar a proporce) → váha → kontrast a osa → rytmus a prostor → detail (koncovky, swashe). Detail nezachrání kostru. [praxe]

**Kostra**
- Nejdřív nakreslit písmena jako jednotahovou čáru (monolinie), teprve na ní stavět tloušťku. Kostra rozhoduje o šířkách, otevřenosti (apertura) a proporcích: široké, úzké, geometrické, humanistické. [praxe] (Flor, Barber; z popisů knih a kurzů)
- Jedna logika šířek: kulatá písmena (O, C, D) mají vlastní šířku, rovná (H, N) vlastní; nemíchat geometrické O s úzkým N bez důvodu. [praxe]

**Kontrast a osa (Noordzij)**
- **Translace:** širokohrotý nástroj drží stálý úhel, kontrast vzniká směrem tahu, osa je šikmá (humanistické a renesanční tvary). **Expanze:** tloušťka roste tlakem (pružné špičaté pero), osa bývá svislá, tenké vlasové tahy (klasicistní, didot, copperplate). **Rotace:** úhel nástroje se během tahu mění, většinou jen vedlejší efekt. [důkaz] (Noordzij 1991, jako teoretický model)
- Pravidlo: v jednom slově jeden model kontrastu a jedna osa. Míchání translace a expanze je nejčastější chyba amatérského letteringu i AI. [praxe]
- Kontrast se počítá vůči kostře: tlusté tahy tam, kde by je nástroj udělal. Kontrast „obráceně“ (tlusté vodorovné tahy) je legitimní efekt (italian, western), ale jen celý, ne v jednom písmenu. [praxe]

**Rytmus a prostor**
- Prostor uvnitř písmen (punce) a mezi nimi má mít podobný optický objem. Mezery nejsou mechanicky stejné, jsou opticky stejné. [praxe] (Ohno, Spacing; obecná typografická praxe)
- Kontrola rytmu: rozmazat nebo zmenšit slovo a hledat díry (typicky kolem L, T, A, V, r) a shluky (rn, mm, ii). [praxe]
- Ligatury, swashe a alternativy s mírou: jeden swash na slovo nese výraz, tři ho zahltí. Swash vychází z tahu písmene (pokračování dotahu nebo koncovky), ne z ornamentu přidaného navrch. [praxe]

## 4. Od skici k vektoru

1. **Miniatury** (thumbnails): rychle, malé, řešit hierarchii slov a kompozici, ne detail. Hische: thumbnails slouží k tomu, aby nejdůležitější slova dostala důraz. [důkaz] (CreativePro TypeTalk)
2. **Zpřesňování přes pauzák**, vrstvu po vrstvě: kostra, pak tloušťka, pak optika. [praxe] (Flor, popis kurzu) Huerta řeší koncept nejdřív na rýsovacím prkně, až pak v počítači. [důkaz] (CreativePro)
3. **Vektor nad skicou**, ne autotrace. Automatické trasování dává stovky bodů a zvlněné křivky.
   - Body na **extrémech** (nejvyšší, nejnižší, nejlevější, nejpravější bod křivky), úchyty vodorovně nebo svisle (Shift). Snadno se edituje a export do fontu to vyžaduje. [důkaz] (FontLab, Glyphs, Ohno)
   - Výjimka: mělké křivky a drobné detaily extrém nepotřebují; ale žádný bod „skoro na extrému“ (FontLab má toleranci 1°). [důkaz] (FontLab)
   - **Žádné zlomy (kinks):** hladký bod tam, kde je křivka plynulá; rohový jen v ostrém rohu. [důkaz] (FontLab)
   - Co nejméně bodů; úchyty uvnitř pomyslného trojúhelníku mezi body; vyvážené délky úchytů na obou stranách bodu. [praxe] (FontLab, Tuts+)
   - Digitalizace má sklon tvar „znormalizovat“ a ztuhnout; porovnávat se skicou a vracet napětí křivek. [praxe] (Flor, popis kurzu)
4. **Optické korekce** (oko, ne pravítko):
   - **Přetahy (overshoot):** kulatá a špičatá písmena (O, S, A, V) přesahují účaří a výšku verzálek, jinak vypadají menší. Obvyklé rozpětí asi 1 až 3 % výšky u O, Karow uvádí 3 % pro O a 5 % pro A; nejsou to normy. [důkaz] (Wikipedia, Monotype)
   - Vodorovné tahy tenčí než svislé při stejném dojmu tloušťky; příčka H a E mírně nad geometrickým středem; horní polovina S, B, 8 menší než dolní; spoje oblouku a dříku (n, m, h) zúžit, jinak tmavnou. [praxe] (obecná praxe písmařů)
5. **Mezery okem:** začít od rovných párů (HH, nn), pak kulaté (OO), pak smíšené; kontrolovat obráceně (vzhůru nohama) a zmenšeně. [praxe]

## 5. Wordmark a logotyp: postup a testy

1. Slovo v plném znění s diakritikou, verzálkami i minuskami; vypsat písmena, která budou problém (Ř, Ů, ď, ť, dvojice jako „Tě“, „Vá“).
2. Dvacet až třicet miniatur v různých konstrukcích, ne variací jednoho tvaru. Kubovy seedy první.
3. Tři směry dotažené ve vektoru, každý s jasným principem (jedna věta: z čeho tvar vychází).
4. Zátěžový test na vybraném (níže), opravy, finál.
5. Odvozené verze: hlavní, malá (zjednodušená pro malé velikosti), jednobarevná, inverzní; konstrukční list s ochrannou zónou a minimem.

**Testy** [praxe, část důkaz]
- **Velikost:** od billboardu po favicon 16 px a tisk na šířku asi 12 mm. Tenké tahy a malé punce selhávají první; řešení je samostatná malá verze (otevřené punce, volnější mezery, silnější vlasové tahy), ne zmenšenina. [praxe] (CreativePro)
- **Inverze:** bílá na černé opticky tenčí a menší, roztékání barvy tenké tahy ještě ubírá; inverzní verze mírně zesílit. [praxe] (CreativePro; Lloyd's of London měl podle vlákna na Typedrawers zesílenou inverzní verzi, neověřeno)
- **Jedna barva**, černobíle, bez přechodů; potisk na fólii a karton (roztékání), ražba a slepotisk (tenké tahy pod asi milimetr se při ražbě slévají: neověřené číslo, ověřit s tiskárnou).
- **Obrazovka:** 1x i retina, tmavý a světlý režim, vedle UI písma (výška x loga a písma, viz `identita-craft.md`).
- **Kontext:** vedle tří konkurentů v regálu, v rušném pozadí, otočené o 90° na boku obalu.
- **Čitelnost bez kontextu:** ukázat na vteřinu někomu, kdo jméno nezná; přečte ho? [praxe]

## 6. Česká diakritika do hloubky

**Fakta o tvarech**
- Háček (caron) je v typografii „caron“, v lingvistice „háček“. Na c, s, z, r, e, n a na verzálkách Č Š Ž Ř Ě Ň Ď Ť je klasický tvar „v“. [důkaz] (Wikipedia, Unicode)
- **Svislý háček** na ď, ť (a slovenské ľ, Ľ) má podobu apostrofu vpravo od dotahu (u Ľ vpravo od dříku). Unicode a Google Fonts Guide tuto podobu pro češtinu a slovenštinu požadují. Verzálky Ď a Ť mají normální háček nad písmenem. [důkaz] (Unicode kap. 7, Google Fonts Guide)
- Svislý háček má být menší a hlavně užší než apostrof nebo čárka, a musí se od apostrofu lišit i v mezerách. [důkaz] (TUGboat, Horák a kol.)
- Kroužek (ů, Ů) je samostatný znak, ne „o“ ani stupeň; pochází ze zápisu „uo“. Na verzálce Ů sedí nad písmenem, ne v něm. [důkaz] (Wikipedia, Ring)

**Návrhová pravidla**
- Diakritika je součást návrhu od první skici, ne dodatek (Štorm). Hlavsa dával akcentům skoro stejnou váhu jako základním písmenům a kvůli dobrému akcentu upravoval i základní tvary. [důkaz] (Type Culture, o Hlavsovi a Štormovi)
- Akcent nese **kontrast a logiku tahu** písmene: v písmu s kontrastem má háček tlustou a tenkou stranu podle nástroje, v monolinii stejnou tloušťku jako tahy. Hlavsova kritika: háček, který „neodráží silný kontrast písmene“. [důkaz] (Type Culture)
- **Akcenty na verzálkách** bývají nižší, plošší, robustnější a blíž k písmenu než na minuskách; dnes je běžné kreslit dvě sady. [důkaz] (Microsoft, Typedrawers) V sazbě verzálkami je nad A nebo O málo místa, akcenty se „stlačí“. [důkaz] (Twardoch)
- **Stohování:** ve wordmarku na dvou řádcích nebo s těsným prokladem kolidují Ř, Ů, Ě s dotahy a descendery řádku nad. Proklad řešit podle nejvyššího akcentu, nebo kompozici upravit (posun, sdílený prostor), nikdy akcent nezmenšovat pod čitelnost. [praxe]
- **Mezery u ď ť:** svislý háček nesmí narážet do dalšího písmene ani nechat díru. Páry ťo, ďa, ť., ď) vyrovnat okem; podle jednoho písmaře má mít ď stejnou šířku s háčkem i bez. [praxe] (Typedrawers, jeden názor)
- **Polohu akcentu** ladit opticky nad těžištěm písmene, ne nad geometrickým středem rámečku (A, L, r mají těžiště jinde). [praxe]
- **Čárka** (á, é, í, ó, ú, ý) má mít směr a sklon v souladu s osou písma; přesný úhel z ověřeného zdroje nemám. [hypotéza]
- **Zkratky, které nedělat:** háček jako zrcadlená stříška (^), čárka jako tečka, kroužek jako kolečko z jiného písma, háček vynechaný „kvůli čistotě“. Pro českého čtenáře je to chyba, ne styl. [praxe]
- **Diakritika jako prvek značky:** háček nebo kroužek může nést symbol, ale jen když zůstane čitelný jako znak a funguje v malé verzi. [praxe]

**Testovací řetězce** (vždy v obou velikostech písma a ve finálním fontu, ne v záskoku)
```
Příliš žluťoučký kůň úpěl ďábelské ódy
PŘÍLIŠ ŽLUŤOUČKÝ KŮŇ ÚPĚL ĎÁBELSKÉ ÓDY
ťo ďa ť. ď) Ťo Ďa ŘÍ ŮŽ ěř ĚŘ Ľudo ľa
```
Pro CE trhy navíc slovenština (Ä Ĺ Ľ Ô Ŕ), polština (Ą Ć Ę Ł Ń Ś Ź Ż), maďarština (Ő Ű).

## 7. Lettering na obalu, plakátu, v kampani

- **Obal:** jméno produktu musí přežít regál (vzdálenost, světlo, úhel), převod na víc velikostí balení a jazykové mutace. Lettering na jméno produktu, systémové písmo na proměnné texty (příchuť, gramáž, složení). [praxe]
- Více SKU s letteringem: postavit „abecedu na míru“ jen z písmen, která jména potřebují, ve stejné konstrukci, aby nová příchuť nevyžadovala nového letteristu. [praxe]
- **Plakát:** lettering a kompozice jsou jedno rozhodnutí; slovo se kreslí do formátu, ne do obdélníku. Hierarchie z velikosti a konstrukce, ne z počtu stylů. Huerta hledá ve slově nebo symbolu něco, co se stane jedinečným obrazem. [důkaz] (Graphéine, parafráze)
- **Kampaň:** jeden letteringový princip (konstrukce, kontrast, koncovky) pro všechny headliny, ne jiný lettering na každém médiu. Když headliny přibývají, princip převést do písma nebo sady alternativ. [praxe]

## 8. Ruční looky a jejich výroba

- **Sign painting:** olejový smalt (typicky 1 Shot Lettering Enamel), plochý štětec se seříznutým hrotem (chisel), opěrná hůl (mahl stick) pro klidnou ruku; abeceda gothic (bezpatková) se staví z dříků, příček, diagonál a oblouků. [důkaz] (Lettering Daily, Jackson's, bl.ag) Charakter: štětcem tvarované konce tahů, lehce zaoblené rohy, stínování a obrysy jako vrstvy.
- **Štětcové a fixové písmo:** expanze tlakem, vlasové tahy nahoru, tlusté dolů; napojení tahů ukazuje směr psaní. **Křída:** suché okraje, textura tabule, často vrstvení stínů a dekorací.
- **Jak vyrobit, aby to nevypadalo jako filtr** [praxe]:
  - Nejlepší: skutečný sign painter nebo kaligraf maluje na médium, skenovat ve vysokém rozlišení, vybrat nejlepší tahy, skládat.
  - Vektorizace ručního tahu: držet texturu okraje jen tam, kde je vidět (velké formáty), malá verze čistá.
  - Opakující se písmena (dvě „a“ v jednom slově) mají v ruční práci malé odchylky; ve wordmarku zvolit jednu formu, v kampani nechat alternativy, aby to nečetlo jako copy-paste.
  - Nedělat: digitální font „hand-drawn“ s rozostřením a šumem; stejná textura přes všechna písmena.

## 9. AI a lettering

**Co umí a co ne**
- Text v obraze se výrazně zlepšil: benchmark STRICT (2025) hodnotí GPT-4o jako blízké lidskému výkonu u vloženého textu (angličtina, čínština, francouzština). [důkaz] (arXiv 2505.18985)
- Vícejazyčné vykreslování bylo v roce 2024 u komerčních modelů slabé, u testované sady téměř nulová přesnost. [důkaz] (Glyph-ByT5-v2, starší modely)
- Google sám přiznává, že malý text, jemné detaily a přesný pravopis nemusí fungovat dokonale. [důkaz] (Google, Nano Banana Pro tips)
- Diakritika: přímý benchmark na háčky a čárky jsem nenašel. Hlášení uživatelů o chybně umístěné diakritice (rumunština, DALL-E) jsou anekdoty. [praxe] Očekávat: háček jako stříška, posunutá čárka, chybějící kroužek, ď ť s klasickým háčkem.
- Strukturálně: model nekreslí písmena jako systém, takže stejné písmeno vypadá v jednom slově dvakrát jinak, osa a kontrast se mění v půli slova, křivky nemají logiku bodů. [hypotéza, odvozeno z principu generování]

**Jak AI použít**
- Ano: rychlá explorace směru (konstrukce, nálada, kompozice slova v prostoru, materiál a textura, mockup na obal nebo zeď), moodboard vlastní, prezentační mockupy s už hotovým vektorem.
- Ne: finální wordmark, logo, cokoli s diakritikou do tisku, cokoli, co se má registrovat jako ochranná známka. Výstup AI se vždy překreslí ve vektoru podle kap. 4.
- Postup: AI explorace → výběr principu → překreslení od kostry → vlastní diakritika → testy. Do promptu přesné znění textu v uvozovkách a popis stylu písma. [důkaz] (Google Developers, DeepMind prompt guide)
- Delší slova a diakritiku zkoušet zvlášť, nebo generovat jen kompozici s placeholderem a lettering dokreslit. [praxe]
- Jména žijících letteristů a písmařů v briefu a moodboardu, v promptu jen při hledání směru, ve finálním nikdy; v promptu popsat konstrukci, kontrast, tah, koncovky, proporce, texturu. [Kubovo rozhodnutí, 28. 11. 2026, viz `malba-a-tradicni-media.md`]

**Kostry promptů (jen explorace, nikdy finál)**
```
EXPLORATION ONLY, not final artwork. Create an image of a single word of custom lettering: "[WORD]".
Construction: [condensed / wide / geometric / humanist] letterforms built on a [monoline / broad-nib translation / pointed-pen expansion] skeleton,
[low / high] stroke contrast with a consistent [vertical / slanted ~20 degrees] stress, [bracketed serifs / flat terminals / ball terminals / brush-tapered ends].
Proportions: [tall x-height / short ascenders], tight even spacing, [one] restrained swash extending from the final letter only.
Flat [ink colour] on [ground colour], no shadows, no gradients, no outline stroke, centred on a plain background, letters fully visible.
Every repeated letter must have the same shape.
```
```
EXPLORATION ONLY, mood and material reference. Create an image of hand-painted shop-window lettering reading "[SHORT WORD]",
painted with a flat chisel brush in glossy enamel: sans-serif block letters with slightly rounded brush-made corners,
a [colour] drop shade offset down-right and a thin [colour] keyline, visible brush ridges in the paint, painted on [glass / wood board / plaster wall],
daylight from the left, straight-on view. Text must be spelled exactly as given.
```
Text s diakritikou psát přesně (např. "ŘEZNICTVÍ") a počítat s tím, že se háčky a čárky stejně překreslí.

## 10. Licence písem pro logo a obal

Neplatí jedno pravidlo; rozhoduje EULA konkrétního písma. [důkaz] (srovnání níže)
- Některé písmolijny oddělují **desktop licenci** (tvorba grafiky) a **logo licenci** (logo ve veřejném užití, úprava obrysů, ochranná známka): Production Type, TypeType, Emtype (logo licence podle počtu zaměstnanců). [důkaz]
- Jiné povolují logo v desktop licenci: Creative Market (s podmínkami: písmo upravené a ne dominantní prvek), Swiss Typefaces (logo i registrace, jen když vektory zůstanou neupravené). Dalton Maag podle Yahoo „obvykle ano“. [důkaz]
- **Úprava obrysů** je zvláštní bod: u některých výslovně v logo licenci, u jiných zakázaná. Upravené písmo jako font dál nedistribuovat (sub-licence). [důkaz] (Production Type, Creative Market)
- České písmolijny (Suitcase Type, Displaay, Briefcase Type): logo podmínky z výpisu jsem neověřil; Displaay oceňuje podle velikosti firmy a užití, Suitcase má EULA z července 2026. Před použitím přečíst celou EULA. [důkaz, neúplné]
- **Licence vlastní klient**, ne Kuba: licenci kupuje nebo převádí na subjekt, který logo používá (Production Type vydává logo licenci jen tomu, kdo logo užívá). [důkaz]
- Open source písma (SIL OFL): obecně se považují za použitelná v logu i obalu a s úpravami; omezení Reserved Font Name se týká distribuce upraveného fontu pod původním jménem. [praxe, ověřit v OFL FAQ před použitím]
- Obal: kromě loga ověřit i tisk (desktop), web (webfont), aplikace a video, pokud se písmo použije i tam. [praxe]

## 11. Brief pro letteristu nebo písmolijnu

- **Kontext:** značka, idea v jedné větě, kde je to slovo nejvíc vidět, konkurence, co se nesmí podobat.
- **Přesné znění** všech slov s diakritikou, verzálky nebo minusky, alternativní délky (zkrácené jméno).
- **Použití a minima:** nejmenší velikost (px a mm), média (obal, ražba, obrazovka, signage), jednobarevnost, inverze.
- **Reference:** moodboard, zde lze jmenovat letteristy a písma; u každé reference napsat, co z ní platí (konstrukce, kontrast, ne celé).
- **Výstupy:** počet směrů a kol skic, finální vektor (AI, SVG, PDF), malá verze, mono a inverze, konstrukční list. U fontu: formáty (OTF, WOFF2, případně variabilní), řezy, znaková sada.
- **Znaková sada fontu:** minimálně čeština (Á Č Ď É Ě Í Ň Ó Ř Š Ť Ú Ů Ý Ž a minusky), lépe celý Latin Extended-A pro CE trhy; české uvozovky „ “ a ‚ ‘, pomlčky, číslice (tabulkové i proporcionální, pokud ceny), měna Kč, €. Výslovně chtít svislý háček u ď ť ľ Ľ a vyrovnání párů s ním.
- **Práva:** u loga převod nebo výhradní licence na klienta včetně registrace ochranné známky; u fontu rozsah licence (desktop, web, aplikace, počet uživatelů, území, doba). Kdo vlastní skici.
- **Časový plán a schvalovací body**, kdo dává komentáře, počet revizí v ceně. Částky do `prace/<klient>/`, ne do klientského repa.

## 12. Typické chyby a AI slop

- Míchaný model kontrastu (translace a expanze v jednom slově), osa, která se v půli slova otočí. [praxe]
- Stejné písmeno dvakrát jinak (AI), nebo naopak mechanicky stejné tam, kde se mělo přizpůsobit sousedům (font místo letteringu). [praxe]
- Mechanicky stejné mezery, díry kolem L, T, A; kulatá písmena bez přetahů vypadají menší. [praxe, důkaz u přetahů]
- Autotrace s desítkami bodů, zlomy v hladkých křivkách, body skoro na extrému. [důkaz] (FontLab)
- Diakritika z cizího písma, symetrická stříška místo háčku, ď ť s klasickým háčkem nebo s normálním apostrofem, akcenty na verzálkách stejné jako na minuskách. [důkaz, praxe]
- Swashe a ornamenty všude, stín, obrys a gradient na písmu, vintage textura přes všechno. [praxe]
- Trendové display písmo bez české sady, kde chybějící znaky doplní systém z jiného fontu. [praxe] (brand-studio)
- Logo jen jako text ve fontu, ne jako vektor: rozbije se u každého bez fontu. [Kuba rozhodl, `identita-craft.md`]

## 13. Kontrolní seznam

1. Jasné, proč lettering a ne písmo (kap. 1 a 2), princip tvaru v jedné větě.
2. Jedna kostra, jeden model kontrastu, jedna osa v celém slově.
3. Opticky vyrovnané mezery, přetahy kulatých a špičatých písmen, korekce příček a spojů.
4. Vektor: body na extrémech, žádné zlomy, minimum bodů, srovnáno se skicou.
5. Diakritika navržená k písmu, svislý háček u ď ť ľ Ľ, verzálkové akcenty zvlášť, testovací řetězce prošly.
6. Testy: 16 px a asi 12 mm, inverze, jedna barva, ražba a tisk s tiskárnou, tmavý a světlý režim, regál nebo kontext.
7. Malá verze, mono, inverze, konstrukční list hotové.
8. AI použitá jen na exploraci, finál překreslený, žádný žijící autor ve finálním promptu.
9. Licence: EULA přečtená, logo licence nebo převod práv na klienta vyřešené, úpravy obrysů povolené.
10. U fontu znaková sada včetně češtiny a CE ověřená v aplikaci, ne v náhledu.

## 14. Reference a kde hledat

- **Knihy:** Martina Flor, The Golden Secrets of Lettering (od skici k finálu); Ken Barber, House Industries Lettering Manual (styly a kreslení písmen); Gerrit Noordzij, The Stroke (teorie tahu a kontrastu).
- **Praktici:** Jessica Hische (lettering vs písmo, proces), Gerard Huerta (wordmarky, AC/DC, HBO; nejdřív papír), Ken Barber a House Industries, Martina Flor. Jen do briefu a moodboardu.
- **Vektory a mezery:** FontLab help (Rules for Vector Exports), Glyphs Learn (Drawing good paths), Ohno Type blog (Spacing, Drawing vectors).
- **Diakritika:** Google Fonts Guide (Diacritics), Microsoft Character design standards, David Březina „On diacritics“, projekt Diacritics Filipa Blažka (typo.cz), Manuál diakritiky Radka Siduna (UMPRUM), Insects Project, TUGboat 29/1, vlákna na Typedrawers. Typotheque (Peter Biľak) jako písmolijna se silnou jazykovou podporou; konkrétní článek o diakritice od Typotheque jsem nenašel.
- **České písmolijny** (vzor české sady a kontakt na zakázku): Suitcase Type Foundry, Briefcase Type, Displaay, Heavyweight, Storm Type (Štorm jako vzor akcentů podle TUGboat).
- **AI:** Google Developers a DeepMind prompt guide pro Gemini image; skill `nano-banana-prompting`.

## Zdroje

- Rozlišení pojmů: Google Fonts Knowledge, glosář Calligraphy (citát Jessica Hische, https://fonts.google.com/knowledge/glossary/calligraphy)
- Joseph Alessio, Understanding The Difference Between Type And Lettering, Smashing Magazine 2013 (podle přednášky J. Hische, https://www.smashingmagazine.com/2013/01/understanding-difference-between-type-and-lettering/)
- Stephen Coles, Lettering is not type, Type Network (https://typenetwork.com/articles/lettering-is-not-type).
- Konstrukce: Gerrit Noordzij, The Shape of the Stroke, RIDT 1991 (https://typemedia.org/assets/download/The%20Shape%20of%20the%20Stroke,%20RIDT%201991,%20pp%2034-42_low.pdf)
- The Stroke, Hyphen Press 2005 (https://hyphenpress.co.uk/the_stroke/); Type Network, The Gerrit Noordzij cube (https://typenetwork.com/articles/the-gerrit-noordzij-cube)
- Wikipedia, Overshoot (typography) (https://en.wikipedia.org/wiki/Overshoot_(typography)); Monotype Foundry Support, Lack of Overshoots (https://foundrysupport.monotype.com/hc/en-us/articles/360029597112-Lack-of-Overshoots)
- Ohno Type, Spacing (https://ohnotype.co/blog/spacing) a Drawing vectors (https://ohnotype.co/blog/drawing-vectors)
- FontLab 8, Rules for Vector Exports a Masterclass Better Vector Drawing (https://help.fontlab.com/fontlab/8/tutorials/calfonts/)
- Glyphs, Drawing good paths (https://glyphsapp.com/learn/drawing-good-paths/); Tuts+, How to vector your letterforms (https://design.tutsplus.com/tutorials/hand-lettering-how-to-vector-your-letterforms--cms-23248).
- Praktici: Martina Flor, The Golden Secrets of Lettering, 2017, ISBN 9781616895730 (https://www.chroniclebooks.com/products/the-golden-secrets-of-lettering)
- Ken Barber, House Industries Lettering Manual (https://www.randomhousebooks.com/books/536312/)
- CreativePro TypeTalk, Gerard Huerta (https://creativepro.com/?p=14718) a How to Work with a Lettering Artist (https://creativepro.com/?p=23248)
- Graphéine, rozhovor s G. Huertou (https://grapheine.com/en/magazine/interview-with-the-designer-of-the-ac-dc-and-hbo-logos-gerard-huerta/).
- Diakritika: Unicode Standard, kap. 7 (https://www.unicode.org/versions/latest/core-spec/chapter-7); Google Fonts Guide, Diacritics (https://googlefonts.github.io/gf-guide/diacritics.html)
- Microsoft, Character design standards, Diacritics (https://learn.microsoft.com/en-us/typography/develop/character-design-standards/diacritics)
- Horák a kol., TUGboat 29/1 (https://tug.org/TUGboat/tb29-1/tb91horak.pdf); kolega klienta Twardoch, Pickled text (https://www.twardoch.com/download/pickled_text_free.pdf)
- Type Culture, článek 21 o Hlavsovi a Štormovi (https://www.typeculture.com/wp-content/uploads/2016/02/tc_article_21.pdf)
- David Březina, On diacritics (I Love Typography, překlad https://habr.com/en/articles/52258); Filip Blažek, projekt Diacritics (typo.cz a designiq.cz, citováno v TUGboat)
- Radek Sidun, Manuál diakritiky UMPRUM (https://online.umprum.cz/?p=1451); Insects Project (https://www.fontsinuse.com/uses/19823/the-insects-project-problems-of-diacritic-des)
- Typedrawers, vlákna Czech/Slovak vertical caron kern string (https://typedrawers.com/discussion/comment/4114), Uppercase versus Lowercase diacritics (https://typedrawers.com/discussion/comment/14185/).
- Malé velikosti: CreativePro, Designing a Logo for Every Size (https://creativepro.com/?p=36567), TypeTalk: Scaling Logos (https://creativepro.com/typetalk-scaling-logos/); Tosche, Ink traps and pals (https://tosche.net/blog/ink-traps-and-pals).
- Sign painting: Lettering Daily, How to learn sign painting (https://lettering-daily.com/learning-sign-painting); Jackson's, Signwriting (https://www.jacksonsart.com/techniques/signwriting); bl.ag, Gothic alphabet strokes (https://bl.ag/intro-to-foundational-sign-painting-strokes-the-gothic-alphabet/).
- AI: STRICT benchmark, arXiv 2505.18985 (https://arxiv.org/abs/2505.18985); Glyph-ByT5-v2, arXiv 2406.10208 (https://arxiv.org/abs/2406.10208)
- Google Developers, How to prompt Gemini 2.5 Flash Image (https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/)
- Google, 7 tips for Nano Banana Pro (https://blog.google/products/gemini/prompting-tips-nano-banana-pro/); DeepMind, Nano Banana prompt guide (https://deepmind.google/models/gemini-image/prompt-guide/)
- OpenAI Community, DALL-E a rumunská diakritika (https://community.openai.com/t/dall-e-does-not-correctly-place-diacritics-accent-marks-in-romanian-language/1250658).
- Licence: Production Type, Logo license a Modifying fonts (https://help.productiontype.com/docs/licensing/license_types/logo_license); TypeType, Font licensing guide (https://typetype.org/blog/font-licensing-complete-guide-for-designers-and-business-clients/)
- Swiss Typefaces, Licenses (https://swisstypefaces.com/support/licenses); Creative Market, Font licenses (https://creativemarket.com/licenses/fonts); Emtype, Logotype License (https://emtype.net/img/usages/6/EMT-Logotype-License.pdf)
- Suitcase Type, Licensing (https://www.suitcasetype.com/licensing); Displaay, License (https://displaay.net/info/license); Briefcase Type EULA (https://fonts.adobe.com/marketplace/briefcase-type/eulas/8e743194d6).
- Skoro vše čteno jen přes výpis vyhledávání (fetch v cloudu blokovaný), ne v plném znění; knihy Flor, Barber, Noordzij nečteny.
