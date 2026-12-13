---
tema: Ilustrace ve značce
zdroj: viz Zdroje na konci
jistota: střední (fakta o systémech značek z jejich vlastních stránek vysoká; řemeslná pravidla praxe; AI postup praxe a hypotézy, na zakázce zatím nevyzkoušeno)
aktualizovano: 2026-11-30
---

# Ilustrace ve značce

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Ilustrační systém značky a jeho kapitola v manuálu | §2 Ilustrační systém, §7 Škálování, §11 Kontrolní seznam |
| Editorial nebo konceptuální ilustrace (článek, kampaň) | §3 Konceptuální ilustrace, §10 Typické chyby |
| Maskot nebo postava | §4 Postavy a maskoti, §8 AI (konzistence série) |
| Spot ilustrace a ikony na web nebo do aplikace | §5 Spot ilustrace, ikony, piktogramy |
| Ilustrace na obal | §6 Ilustrace na obalu; tisk v `obalove-materialy.md` |
| AI série v jednom stylu, vektorizace | §8 AI a ilustrace, §10 Typické chyby a AI slop |
| Zadání ilustrátorovi | §9 Brief a výstupy, §2 rozhodnutí systému |

Kdy použít: projekt potřebuje ilustrační systém značky, editorial nebo konceptuální obraz, postavu nebo maskota, spot ilustrace, ilustraci na obal nebo explainer. Cíl: kresba nese myšlenku a vlastní tvarový jazyk značky, nečte jako banka obrázků ani jako AI.

Souvisí (nečíst celé, jen když je třeba): katalog stylů s ukázkami `ilustrace-styly.md`, obrazová pravidla a „Drawing the subject“ v `.claude/skills/designing-visuals/SKILL.md` (tři úrovně detailu, jeden grafický jazyk, zákazy), malované a tiskové looky v `malba-a-tradicni-media.md` (tady se neopakují), kurátorovaný prompt `smery/grain-art-plakat.md`, nedokonalost na pevné struktuře `../branding/naive-design.md`, kresba skutečných objektů `../branding/Ilustrace a motion, poučení z praxe.md`, animace postav `motion.md`, maskot jako brand asset `../branding/Pastier, 4 brand fundamentals R.I.T.I. (Bold Brno 2023).md`, prompty `.claude/skills/nano-banana-prompting/SKILL.md` (Stylized looks) a `.claude/skills/nano-banana-prompting/references/prop-sheet.md`.

## 1. Kdy ilustrace ve značce a kdy ne

Ano, když:
- Věc nejde poctivě vyfotit: abstraktní služba, software, budoucí stav, pocit, proces, data o lidech, které nechceš ukazovat. [praxe]
- Značka potřebuje rozpoznatelný kód, který konkurence nemá: styl ilustrace je jeden z deseti typů brand codes (Pastier) a „málo používaná distinktivní aktiva“ jsou silnější než postava sama. [praxe]
- Je potřeba držet jeden jazyk na stovkách ploch (app, web, obal, social) bez focení každé situace. Dropbox budoval systém i kvůli škále, ilustraci dřív dělal jeden člověk. [důkaz] (Dropbox Design, část 2, jen výpis)

Ne, když:
- Produkt sám je hrdina a jde vyfotit (jídlo, kosmetika, nábytek). Kresba ho oslabí nebo zkreslí. [praxe]
- Obraz má nést přesnou informaci: ONS ilustrace výslovně nepoužívá pro data, jako logo, hlavičku ani avatar; u citlivých témat dává přednost ikonám. [důkaz] (ONS, výpis) Skotský design system: obraz jen při potřebě uživatele lépe pochopit text, nikdy místo textu. [důkaz]
- Ilustrace je jen výplň („aby tam něco bylo“). GOV.UK: co nejméně vizuálních prvků. [důkaz] Test: když neumíš jednou větou říct, co obrázek sděluje, škrtni ho. [praxe]

## 2. Ilustrační systém značky: rozhodnutí a jejich zápis do manuálu

Systém je soubor rozhodnutí, ne sada obrázků. Každé rozhodnutí zapiš do manuálu jako pravidlo s příkladem „ano“ a „ne“. Pořadí, v jakém rozhodovat:

1. **Role ilustrace**: co dělá a co ne (vysvětluje, baví, dává emoci, nahrazuje foto). Airbnb (Jennifer Hom) postavilo styl na třech hodnotách: poctivost, rozmanitost, vlastnitelnost; ilustrace zůstávají lehké, aby nesoupeřily s bílým prostorem. [důkaz] (Airbnb Design, AIGA)
2. **Tvarová abeceda**: z čeho se všechno staví. Duolingo: vše ze tří tvarů (zaoblený obdélník, kruh, zaoblený trojúhelník), všechny hrany zaoblené, špičaté tvary jsou mimo značku, co nejméně tvarů, které ještě čtou. [důkaz] (design.duolingo.com) Headspace staví z oranžového kruhu loga. [důkaz] Mailchimp (DIA) odvodil tvary a linku Freddieho z loga a z křivek písma Means. [důkaz] Nejsilnější zdroj tvarů je proto vlastní logo, písmo nebo produkt. [praxe]
3. **Linka**: bez obrysu, obrys jedné tloušťky, nebo modulovaná ruční linka. Zapsat tloušťku vůči výšce plochy nebo v px pro referenční velikost, zakončení (kulaté, rovné), zda obrys uzavírá tvar, nebo se láme. Míchat obrysové a bezobrysové prvky v jedné scéně je nejčastější chyba „víc autorů“. [praxe]
4. **Rohy a křivky**: jeden poloměr zaoblení (nebo dva), jeden typ křivky. Ostré vs zaoblené nese charakter (viz sekce 4). [praxe]
5. **Perspektiva a prostor**: plochá (bez úběžníku), axonometrie nebo izometrie, volná perspektiva. Duolingo odmítá oválné stíny, protože naznačují perspektivu; stín je vodorovná pilulka pod objektem. [důkaz] Jedna perspektiva v celém systému. [praxe]
6. **Proporce lidí**: výška hlavy vůči tělu, ruce (prsty, nebo palčáky), tvář (oči, pusa, nic), délka končetin. Zapsat v číslech („postava 5 hlav“) a jedním obrázkem s mřížkou. [praxe]
7. **Míra detailu**: tři úrovně z `designing-visuals` (velké hmoty, popisné středy, odměna na druhý pohled); pro každou velikost (sekce 5) zvlášť. [praxe]
8. **Světlo a stín**: žádný, ploché tónové kroky, nebo zrno a šrafura; z jaké strany. Gradienty jen tam, kde je systém dovolí. [praxe]
9. **Textura**: žádná, zrno, tisk, papír, tužka. Dropbox 2017 kombinoval hrubé grafitové skicy s barevnými abstraktními plochami, návrat k ručnímu ranému stylu. [důkaz] (GDUSA, TechCrunch) Textura musí mít logiku média, jinak čte jako filtr. [praxe]
10. **Paleta a role barev**: ne „barvy značky“, ale role: pozadí, hlavní hmoty, akcent (jedno místo), pleť, linka. Omezená paleta na scénu (ONS: omezená paleta v každé scéně, barevné schéma podle tématu obsahu). [důkaz] Pleť nikdy jako „brand fialová“ místo skutečných tónů, pokud to není vědomé rozhodnutí celého systému. [praxe]
11. **Kompozice a ořez**: ilustrace na čisto (spot), scéna s horizontem, nebo ořez přes okraj; kde zůstává místo na text. [praxe]
12. **Zakázané věci**: seznam s obrázky (co děláme jinak než Corporate Memphis, sekce 10).

Zápis do manuálu: stránka „systém na jednom listu“ (tvary, linka, paleta s rolemi, proporce postavy, tři příklady velikostí), pak „ano / ne“ dvojice, pak hotové příklady pro každý typ (hero, spot, ikona, obal). Bez toho další ilustrátor nebo AI driftuje do průměru. [praxe]

## 3. Konceptuální a editorial ilustrace: myšlenka první

- **Myšlenka před kresbou.** Niemann: ve chvíli, kdy začneš kreslit, je na rešerši pozdě; potřebuješ zásobu obrazů a příběhů, složitou myšlenku sdělit co nejmenším množstvím prostředků. [praxe] (Colossal, TED) Katty Huertas (NYT): netrávit čas skicami, energii dát do nápadu; skica je jen nástroj, jak myšlenku ukázat art directorovi. [praxe]
- **Emoce, ne převyprávění.** Brian Rea u Modern Love čte esej o víkendu, dva dny ho nechá uležet a teprve pak skicuje; obraz má běžet souběžně s textem, ne ho ilustrovat doslova. Podle profilu za stovky ilustrací použil symbol srdce jen dvakrát. [praxe] (LAist, Ara; počet ilustrací se ve zdrojích liší)
- **Méně je víc, ale z rozhodnutí.** Malika Favre: jednoduchost je estetika jako každá jiná, ale věří v „less is more“; její přístup je spíš designový než ilustrátorský (negativní prostor, plochá barva). [praxe] (Plastik) Jean Jullien: kresba jako nejpřímější komunikace, bez překladu. [praxe] (Avant Arte)
- **Postup, který funguje i s AI:**
  1. Napiš jednu větu, co má čtenář pocítit nebo pochopit (ne co je na obrázku).
  2. Vypiš 20 a víc slov a předmětů, které s tématem souvisí (doslovné i vzdálené).
  3. Spoj dva nesouvisející předměty do jednoho obrazu (vizuální metafora, „smashing things together“), nebo jednu věc posuň (měřítko, materiál, chybějící část). [praxe]
  4. Udělej 6 až 10 hrubých miniatur, vyber 2 až 3 pro art directora. Op-ed rytmus NYT bývá skici do dvou hodin, finál týž den. [praxe] (Eye on Design, jen výpis)
  5. Teprve teď styl. Styl bez nápadu je dekorace.
- **Klišé, která vyřadit dřív, než přijdou:** žárovka za nápad, ozubená kola za proces, puzzle za spolupráci, raketa za růst, srdce za lásku, lidé u notebooku za práci. Když je to první, co napadne tebe, napadne to i model. [praxe]
- Doslovnost je nejčastější spor s editory i klienty; ukazuj aspoň jednu doslovnou a jednu odvážnou variantu. [praxe] (SND Roundtable, jen výpis)

## 4. Postavy a maskoti

- **Silueta první.** Duolingo při překreslení Dua (2019) označilo siluetu za nejdůležitější část; neatraktivní celkový tvar nezachrání žádný detail. Duo byl přestavěn z půlkruhových křídel a nohou ve tvaru pilulky. [důkaz] (Duolingo blog, Design Week) Test: vyplň postavu černě bez vnitřní kresby; musí být poznat, kdo to je a co dělá. [praxe]
- **Tvarový jazyk** jako konvence: kruh = přátelské a bezpečné, čtverec = stabilní a spolehlivé, trojúhelník = dynamické nebo nebezpečné. Je to praxe animace, ne výzkum. [praxe] Opakovat jeden tvar napříč postavou (Duolingo doporučuje opakování tvarů pro soudržnost). [důkaz]
- **Přehánět klíčové rysy** skoro až do karikatury (Duolingo), jinak postava splyne. [praxe]
- **Tři až čtyři slova povahy** před kresbou, každé se musí dát ukázat (gesto, tvar, pohyb). Mailchimp: Freddie se usmívá, mrká, občas plácne dlaní, ale nemluví. Takové „smí a nesmí“ patří do manuálu. [důkaz] (Mailchimp style guide)
- **Model sheet**: dokument, který drží vzhled, pózy a gesta, když postavu kreslí víc lidí; kreslit mimo něj je „off-model“. [důkaz] (Wikipedia, Model sheet) Obsah: otáčka (zepředu, tři čtvrtě, z boku, zezadu), konstrukce a proporce, výrazy (6 až 12), pózy a gesta, ruce, barevný list s hexy, velikostní srovnání s dalšími postavami, „ne“ příklady. Výrazy otáčku doplňují, nenahrazují. [praxe]
- **Maskot vs postavy bez identity**: Headspace oficiálně maskota nemá, jeho postavy jsou záměrně nejednoznačné, různých tvarů a barev; rebrand 2024 rozšířil výrazy i mimo úsměv. [důkaz] (Standards, It's Nice That) Vyber vědomě: jeden maskot (silné aktivum, drahá péče), nebo rodina neutrálních postav (flexibilní, slabší rozpoznatelnost). [praxe]
- Maskot není univerzální řešení, je to jedna cesta k distinktivnímu aktivu (viz poznámka Pastier). [praxe, Kubův názor 24. 11. 2026]
- Maskot musí fungovat malý (favicon, push notifikace), jednobarevně a v pohybu. Když se má hýbat, rovnou rozdělit na části pro rig (Rive, Lottie, viz `motion.md`). [praxe]

## 5. Spot ilustrace, ikony, piktogramy (hranice)

- **Ikona** = symbol s minimem detailu, který ještě nese metaforu, typicky 16 až 24 px (Atlassian výchozí 16 px, Meta 24 dp). **Spot** = jeden koncept, větší a výraznější, pro prázdné a chybové stavy, onboarding (Atlassian). **Hero / scéna** = příběh, lidé, prostředí. [důkaz]
- Detail klesá s velikostí. Žádný systém nedává obecnou minimální velikost spotu; Qt uvádí ilustrativní ikony od 112 px, Meta spoty 48 dp, Atlassian „spot heroes“ pro 600 px. Hranice si urči sám pro každý projekt. [důkaz] (jednotlivé systémy) Visa: velkou ilustraci nezmenšovat do místa ikony, je na to moc detailní. [důkaz]
- Atlassian spoty se obvykle vyhýbají lidem. [důkaz] Pravidlo: čím menší, tím méně lidí a tím víc předmětů. [praxe]
- **Piktogram** (navigace, obal, signage) patří k typografii a ikonám, ne k ilustraci: jednoznačnost, mřížka, stejná optická váha, žádný styl navíc. [praxe]
- Pro každou úroveň zapiš: velikostní rozsah, tloušťku linky, počet barev, zda smí obsahovat lidi, zda smí mít pozadí. Zkouška: stejný motiv nakresli ve třech velikostech a zkontroluj, že je poznat jako jedna rodina. [praxe]

## 6. Ilustrace na obalu

- **Variantnost se plánuje od začátku.** Yorkshire Tea (Turner Duckworth, malíř Andrew Hutchinson): jedna malovaná scéna, ze které vznikly tři varianty doplněním barevných akcentů, a barevné kódování řady. [důkaz] (IllustrationX) Tesco Finest: kompozice s prvky, které jdou vyjmout pro různé plochy obalu. [důkaz] (Creative Boom)
- Řada potřebuje **pevnou a proměnnou vrstvu**: pevné je kompozice, rámec, linka, typografie a místo pro logo; mění se motiv, barva příchutě, jeden předmět. Bez toho každá varianta působí jako jiná značka. [praxe]
- Kresba se stavět kolem povinných prvků (logo, název, gramáž, výživové údaje, EAN, záložky a spoje), ne naopak. Klidné místo pro logo patří do zadání. [praxe]
- Produkt a suroviny na ilustraci musí odpovídat skutečnosti (tvar, barva, co uvnitř je); jinak klamání, ne styl. [praxe] Detailní vazba na claimy: `../branding/claimy-a-regulace.md`.
- Kontrola v reálné velikosti (obal na regálu z 1,5 m, e-shop dlaždice 200 px): čte se silueta a barva, ne detail. [praxe]
- Tisk: přímé barvy vs CMYK, převod do vektoru nebo vysoké rozlišení, přetisky, laky; tisková omezení řešit s tiskárnou před finální kresbou. Malované obaly: `malba-a-tradicni-media.md`. [praxe]

## 7. Škálování systému (víc ilustrátorů, šablony, AI)

- **Kit, ne galerie.** Do knihovny (Figma) patří stavební kameny: tvary, ruce, hlavy, vlasy, oblečení, předměty, pozadí, stíny, jako komponenty s variantami. Kdo staví z kitu, nedriftuje. [praxe]
- **Rozmanitost jako součást kitu.** Atlassian u „meeples“ rozšířil škálu pleti, vlasů a rysů; dřív postavy pleť neměly a četly se tím jako bílé. Celopostavové hero scény dovolily realističtější rozsah tělesných typů. Skupiny tří a víc s modrým pozadím jsou předem vyvážené. [důkaz] (Atlassian blog a Medium, výpis) Pravidla: skutečné tóny pleti, různé věky, těla, pomůcky (brýle, sluchadla, vozík, hůl), nikdo jen kvůli kvótě v pozadí; kdo je v hlavní roli, se střídá. [praxe]
- **Víc autorů**: Dropbox při rozjezdu nechal několik ilustrátorů skicovat varianty stylu, pak jeden vybral a sepsal. [důkaz] (Dropbox část 2) Asda Exceptional: tři styly drží pohromadě společná barevnost a jedna ruka. [praxe, jen výpis] Pravidlo: buď jeden autor, nebo pevná pravidla a referenční list, nikdy „každý po svém“. [praxe]
- **Proces s ilustrátory**: Airbnb Tyrus (toolkit pro externí ilustrátory) pokrývá zadání, originalitu, termíny a feedback. [důkaz] Pro nás: zadání, schválení skici, schválení barvy, finál, předání souborů; feedback vždy písemně a odkazem na pravidlo manuálu. [praxe]
- **Referenční list (style sheet)** na jednu stranu: 3 až 5 hotových ilustrací, tvarová abeceda, paleta s rolemi, proporční mřížka postavy, linka v px, 3 „ne“ příklady. Stejný list dostane ilustrátor i AI. [praxe]
- **Engine na typové kresby**: kde se motivy opakují (budovy, produkty, předměty), generovat je stejným skriptem nebo kitem jako zakázkové, chybějící prvek přidat do enginu (viz `../branding/Ilustrace a motion, poučení z praxe.md`). [praxe, ověřeno u nás]

## 8. AI a ilustrace: série, konzistence, vektorizace, prompty

**Kde AI pomáhá:** šíře směrů na začátku (moodboard, 10 stylových cest za hodinu), miniatury kompozic, varianty barevnosti, prop a character sheety jako podklad, pozadí a textury, objem spotů, když je systém hotový. **Kde ne:** myšlenka (homogenizuje, viz CLAUDE.md), přesná podoba produktu a textu, konzistentní postava přes desítky scén bez kontroly, čisté vektory do tisku a animace, ruce a počty prstů. [praxe]

**Série a konzistence**
- Nano Banana Pro bere až 14 referenčních obrázků a podle Googlu drží podobu až 5 lidí; Google sám píše, že konzistence postav napříč úpravami se může lišit. Doporučuje u každé reference napsat její roli (póza, styl, pozadí). [důkaz] (Google blog, Google Cloud)
- Postup série: (1) jedna schválená hero ilustrace jako stylová kotva, (2) character a prop sheety (`nano-banana-prompting`, reference prop-sheet) jako reference identity, (3) stálý stylový blok promptu, který se nemění, (4) v každém promptu se mění jen SUBJECT a COMPOSITION, (5) vždy přiložit kotvu a sheet a pojmenovat role. Každá generace začíná od nuly; paměť je jen v referencích a v textu. [praxe]
- Kontrola série: dej všechny kusy vedle sebe v Figmě a kontroluj tloušťku linky, poloměr rohů, proporce hlavy, odstín pleti, počet barev. Kus, který vybočuje, přegenerovat, ne „doladit okem“. [praxe]

**Vektorizace**
- AI dává rastr. Pro systém (ikony, spoty, animace, tisk ve velkém) potřebuješ vektor: buď překreslit v Figmě nebo Illustratoru podle AI předlohy (nejčistší), nebo trasovat (Image Trace, Vectorizer) a ručně vyčistit body, sjednotit barvy na paletu a tloušťky linek. [praxe] Nativně vektorové modely (Recraft se stylovými referencemi) existují; jejich kvalitu uvádí jen výrobce, neověřeno. [hypotéza]
- Po trasování zkontroluj: počet uzlů, rozpadlé křivky, barvy mimo paletu, zbytečné skupiny, obrys vs výplň. Pro animaci rozdělit do vrstev po částech těla. [praxe]

**Žijící autoři v promptu nikdy.** Jméno klidně do moodboardu a zadání, v promptu vždy popis konkrétních věcí. Příklad převodu:
- Reference v moodboardu: „něco jako Malika Favre“.
- V promptu: `flat vector illustration built from a few large interlocking shapes, no outlines, figure and ground share edges so negative space completes the forms (a profile read through the gap between two shapes), maximum four flat colours at full saturation plus off-white, no gradients, no texture, strong diagonal composition, one figure cropped by the frame, generous empty area`.
- Proč to funguje: model dostane mechanismus stylu (negativní prostor, sdílené hrany, počet barev, ořez), ne jméno, které by ho táhlo ke kopii nebo k průměru.

Kostra 1: start ilustračního systému (jedna hero scéna a pravidla)
```
A finished hero illustration that defines the illustration system for [BRAND], a [WHAT IT IS] for [AUDIENCE]. The image shows [ONE IDEA IN ONE SENTENCE, e.g. "a small team turning a messy pile of paper into one clear path"], told through [SPECIFIC OBJECTS FROM THE CLIENT'S WORLD].

FORMAT LOCK
[16:9], edge-to-edge [warm off-white] background, one standalone scene, calm area on the [left] third for a headline.

SHAPE VOCABULARY
Everything is built from [rounded rectangles, circles and quarter circles] with one corner radius; no sharp points. Shapes are derived from [THE LOGO'S CURVE / THE PRODUCT'S SILHOUETTE].

LINE
[No outlines; forms are separated by colour only] OR [one uniform dark outline about 2 px at 1600 px width, round caps, closed shapes].

PEOPLE
Characters about [5] heads tall, simple oval heads, dot eyes and a short line mouth, mitten hands, realistic proportions in the body, a natural range of skin tones, ages and body types; no exaggerated long limbs, no tiny heads.

PERSPECTIVE AND LIGHT
[Flat frontal view with no vanishing point]. Shadows are flat horizontal pills under objects. Light as one flat darker tone step on the [right] side of forms, no gradients.

DETAIL
Three levels: big shapes that read at a glance, middle shapes that describe (handles, windows, buttons), and two or three small details that reward a second look ([SPECIFIC DETAILS]).

PALETTE
[#HEX background], [#HEX main masses], [#HEX secondary], [#HEX skin range is free], [#HEX one accent used in one place only], [#HEX line or darkest tone]. Flat colour.

TEXTURE
[None] OR [fine even print grain only inside the darkest shapes].

NEGATIVE PROMPT
No text, no logos, no glossy 3D, no gradients, no isometric clip art, no people at laptops, no floating abstract blobs, no purple or blue skin, no extra fingers, no stock-illustration look.

Keep every element inside this shape vocabulary and this palette; if something cannot be drawn with these shapes, simplify it until it can.
```

Kostra 2: sada spot ilustrací ve stejném systému (přiložit hero z kostry 1 jako stylovou referenci)
```
Image 1 is the style reference: match its shape vocabulary, corner radius, line treatment, palette and level of detail exactly. Do not copy its content.

Create a set of [6] spot illustrations on one sheet, arranged in a [3 by 2] grid with equal spacing, each on its own [off-white] square, for use at [120 to 240 px] in a product interface.
Spots: 1 [EMPTY INBOX: an open drawer with one folded paper], 2 [ERROR: a plug pulled out of a socket], 3 [SUCCESS: ...], 4 [...], 5 [...], 6 [...].

Rules for every spot: one object or one small action per spot, no people or only hands, maximum [4] colours from the reference palette plus background, the same [no outline / 2 px outline] as the reference, a flat horizontal pill shadow under the main object, two levels of detail only (no small details at this size), the main shape fills about 60 percent of its square, all objects seen from the same [frontal] angle.

No text, no labels, no numbers, no gradients, no 3D, no new colours, no background scenes.
Keep line weight, corner radius and shadow identical across all six spots.
```

Kostra 3: průzkum maskota (pak vybraný směr do `nano-banana-prompting` (reference prop-sheet) na otáčku a výrazy)
```
A character exploration sheet for a brand mascot of [BRAND], a [WHAT IT IS]. The mascot is a [CREATURE OR OBJECT, tied to the brand's name, product or origin], with a personality that is [3 TO 4 WORDS, e.g. curious, steady, a little stubborn].

Show [6] different design directions side by side on a [light grey] background, [16:9], each as a full-body front view at the same height, with a solid black silhouette of the same design small underneath it.
Directions vary only in base shape language: 1 built mostly from circles, 2 from rounded squares, 3 from rounded triangles, 4 a mix led by [THE LOGO'S SHAPE], 5 [very small body with oversized head], 6 [long body with tiny limbs].

Every direction: a silhouette that reads without inner detail, one exaggerated signature feature [e.g. oversized ears, one bent antenna], simple dot or bean eyes, maximum [3] colours from [#HEX, #HEX, #HEX] plus white, flat colour, no outlines OR one uniform outline, readable when reduced to a 32 px icon.

No text, no labels, no realistic fur or textures, no glossy 3D, no generic cute animal clichés, no copying of existing famous mascots.
Keep all six at the same scale and the same flat rendering so only the shape language differs.
```

## 9. Brief pro ilustrátora a výstupy

Brief (písemně, jedna až dvě strany; podle Illustrators Australia a Handsome Frank, doplněno praxí):
1. Projekt a značka v pěti větách, publikum, kde to žije.
2. Jedna věta, co má obraz sdělit nebo vyvolat (myšlenka, ne motiv).
3. Počet a typy kusů (hero, spoty, ikony, postava, obal), formáty, velikosti, kde text.
4. Povinné prvky a co nesmí chybět (skutečné objekty, produkt, místa), s fotkami.
5. Systém: manuál nebo referenční list, paleta s rolemi; co je pevné a kde má autor volnost.
6. Reference: proč se líbí (konkrétní vlastnost), ne „jako tohle“. Žádné „udělej mi X“ od jiného žijícího autora.
7. Proces: počet skic a kol korektur (obvykle jedna až dvě v ceně, další placené), termíny skic, barvy, finálu. [praxe] (Illustrators Australia)
8. Výstupy: vektor (AI, SVG, PDF) s pojmenovanými vrstvami, rastr v rozlišení pro tisk, paleta, kit komponent v Figmě, rozdělení na části pro animaci, verze malá a jednobarevná, sken originálu u ruční práce. Zdrojové soubory nejsou automaticky součástí, musí to být ve smlouvě. [důkaz] (AOI agreement, neoficiální kopie)
9. Licence v přehledu: účel, média, území, doba, exkluzivita; autor obvykle drží autorské právo a dává licenci, Illustrators Australia nedoporučuje převod práv; právo autora na vlastní propagaci, pokud se písemně nedohodne jinak; storno poplatek. [důkaz] Maskot a systém značky chtějí širší a dlouhodobou licenci (nebo výhradní), to se řeší předem. [praxe] Česká smlouva podle autorského zákona, pravidlo v prace/CLAUDE.md (není v kopii). Ceny a sazby sem nepatří.
10. Použití AI: zda autor AI smí použít a zda smíme jeho práci dávat AI jako referenci. Napsat výslovně. [praxe]

## 10. Typické chyby a AI slop

- **Corporate Memphis (Alegria).** Systém pro Facebook 2017 od Buck a Xoany Herrery, zevšedněl kopírováním. Znaky: plochá barva bez prolínání, dlouhé ohebné končetiny, malá těla, minimum nebo nic v obličeji, postavy bez rozlišení výšky, váhy a etnicity, utopický optimismus. [důkaz] (Wikipedia, Creative Bloq, Eye on Design) Obrana existuje (styl má víc variability, než kritici přiznávají), ale pro novou značku je to vyhořelý kód. [praxe]
- **Generické postavy**: lidé u notebooků, high five, ukazování na graf, vznášející se dokumenty a bubliny. Nic z klientova světa. [praxe]
- **Chybějící myšlenka**: hezký obrázek, který jde přenést ke konkurenci. Test zakrytého loga z `designing-visuals`. [praxe]
- **Míchání systémů**: obrysové ikony vedle bezobrysové ilustrace, tři perspektivy, různé tloušťky linek, různé ruce. [praxe]
- **Příliš dokonalé**: rovnoměrné linky, stockové proporce, žádná ruka ani názor (čte jako generované). [praxe]
- **AI tells**: ruce a prsty, zdeformované vzory a textury (podle Tuts+ silnější důkaz než nesrovnalosti v pozadí), slévající se předměty, nesmyslný text, postava jiná v každém obrázku, světlo odjinud než stín, kouřové gradienty v „ploché“ ilustraci, lesk navíc, stejný lehce rozmazaný okraj všude, nesymetrické oči, náhodné drobné předměty, které nic neznamenají. Žádný znak sám nic nedokazuje. [praxe] (Tuts+, Creative Bloq)
- **Diverzita jako nálepka**: nereálné barvy pleti místo skutečných, jedna osoba s vozíkem v rohu, všichni stejně štíhlí. [praxe]
- **Zmenšené hero** použité jako ikona, nebo ikona zvětšená na plakát. [praxe]

## 11. Kontrolní seznam

1. Myšlenka jednou větou; obraz projde testem zakrytého loga.
2. Ilustrace je na tomhle místě potřeba (nejde to poctivě vyfotit, neplní roli dat ani textu).
3. Systém zapsaný: tvary, linka, rohy, perspektiva, proporce, detail, světlo, textura, paleta s rolemi, ořez, zákazy.
4. Postava: silueta čte černě, model sheet existuje, výrazy a pravidla „smí, nesmí“.
5. Velikosti: hero, spot, ikona vedle sebe jako jedna rodina; detail klesá s velikostí.
6. Lidé: skutečné tóny pleti, různé věky a těla, nikdo jako kvóta.
7. Obal: pevná a proměnná vrstva, místo pro logo a povinné údaje, produkt pravdivý, kontrola v reálné velikosti.
8. Série: kotva a reference přiloženy, kusy vedle sebe sedí v lince, rozích, proporcích a barvách.
9. AI: žádné jméno žijícího autora ve finálním promptu, ruce, text a vzory zkontrolované ve 100 %, vektor vyčištěný.
10. Výstupy a licence v briefu, zdroje zapsané (ruka, AI, kit).
11. Prohlédnuto ve 100 % i v cílové velikosti, na světlém i tmavém pozadí.

## 12. Reference a kde hledat

- Systémy značek: design.duolingo.com (illustration, characters), atlassian.design (illustrations, iconography), Dropbox Design (Medium, brand.dropbox.com), Airbnb Design (Your Face Here, Tyrus), ONS brand guidelines (illustration), Mailchimp style guide, Standards.site (Headspace a další manuály).
- Editorial a koncept: Christoph Niemann (TED, kniha Abstract Sunday, Netflix Abstract), Brian Rea (Modern Love, NYT), Malika Favre, Jean Jullien, Maira Kalman, Edel Rodriguez; podcast Design Matters (výroční díl s ilustrátory, PRINT 2025); NYT Opinion art direction.
- Postavy: model sheety studií animace (Wikipedia, Model sheet jako vstup), Duolingo blog o tvarovém jazyce.
- Kritika a trendy: AIGA Eye on Design, Creative Review, Creative Boom, It's Nice That, Creative Bloq.
- Zadání a licence: Association of Illustrators (AOI, standardní smlouva, ověřit na webu AOI), Illustrators Australia, agentury Handsome Frank, Dutch Uncle, IllustrationX, Début Art, Jelly London (portfolia a průvodci commissioningem).
- AI: Google Nano Banana Pro prompting tips a Google Cloud prompting guide; náš skill `nano-banana-prompting` (včetně prop sheetů).

**Neověřeno:** plné texty všech zdrojů (jen výpis vyhledávání); Stripe a Slack ilustrační pravidla (nenalezeno); přesné hodnoty tloušťky linek ve veřejných manuálech (nikde nenalezeno, čísla v kostrách jsou výchozí odhad k ladění); oficiální text AOI briefu; kvalita nativních vektorových AI modelů; detail Asda Exceptional.

## Zdroje

- Systémy značek: Dropbox Design, Illustrating a more human brand 1 a 2 (https://medium.com/dropbox-design/illustrating-a-more-human-brand-part-1-e1cfe3c28d9, https://medium.com/dropbox-design/illustrating-a-more-human-brand-part-2-d2e9494cc8a3)
- TechCrunch, Dropbox brand update 2017 (https://techcrunch.com/2017/10/03/dropbox-brand-update-streamlines-its-logo-and-takes-aim-at-creatives/); GDUSA o Dropbox 2017 (https://gdusa.com/?p=27474)
- Duolingo design guide, Illustration a Characters (https://design.duolingo.com/illustration, https://design.duolingo.com/illustration/characters); Duolingo blog, Reshaping Duo (https://blog.duolingo.com/reshaping-duo/) a Shape language (https://blog.duolingo.com/shape-language-duolingos-art-style/); Design Week, Duolingo owl makeover (https://www.designweek.co.uk/issues/2-6-january-2019/duolingo-owl-receives-makeover-as-app-becomes-more-gamified)
- Atlassian Design, Illustrations a Spot (https://atlassian.design/foundations/illustrations, https://atlassian.design/resources/illustration-library/spot/); Atlassian, Designing inclusive illustrations (https://www.atlassian.com/blog/inside-atlassian/designing-inclusive-illustrations-at-atlassian); Illustrating balanced and inclusive teams (https://medium.com/designing-atlassian/illustrating-balanced-and-inclusive-teams-c548166c7540)
- Mailchimp a COLLINS 2018: Design Week (https://www.designweek.co.uk/issues/1-7-october-2018/mailchimp-rebrand-aims-to-unify-bran), The Brand Identity o DIA (https://the-brandidentity.com/project/dia-utilise-character-and-concept-to-kinetically-unify-mailchimps-identity-and-digital-presence), Mailchimp style guide (https://styleguide.mailchimp.com/voice-and-tone/)
- Headspace: It's Nice That o Italic Studio (https://www.itsnicethat.com/articles/italic-studio-headspace-graphic-design-project-250424), Standards, Headspace (https://standards.site/examples/headspace)
- Airbnb: Jennifer Hom, Your Face Here (https://airbnb.design/your-face-here), Tyrus toolkit (https://portorocha.com/airbnb-tyrus, https://www.itsnicethat.com/news/airbnb-tyrus-toolkit-illustration-261020)
- Veřejná správa: ONS brand guidelines, Illustration (https://service-manual.ons.gov.uk/brand-guidelines/illustration); Scottish Government design system, Images (https://designsystem.gov.scot/styles/images); GOV.UK Design System, Images (https://design-system.service.gov.uk/styles/images)
- Corporate Memphis: Wikipedia (https://en.wikipedia.org/wiki/Corporate_Memphis); AIGA Eye on Design (https://eyeondesign.aiga.org/what-the-think-pieces-about-corporate-memphis-tell-us-about-the-state-of-illustration/); Creative Bloq (https://www.creativebloq.com/news/corporate-memphis-style-is-dead).
- Editorial: Colossal, rozhovor s Christophem Niemannem (https://www.thisiscolossal.com/2023/03/interview-christoph-niemann/); Niemann TED (https://rosetta.to/u/ted/you-are-fluent-in-this-language-and-don-t-even-know-it-christoph-niemann); LAist o Brianu Reaovi (https://laist.com/2019/08/21/modern_love_la_artist_brian_rea.php); Ara, Brian Rea (https://en.ara.cat/culture/the-illustrator-of-the-emotions-of-the-new-york-times-who-exhibits-in-gracia_1_5853245.html); Plastik, Malika Favre (https://plastikmagazine.com/interview/malika-favre); Avant Arte, Jean Jullien (https://avantarte.com/artists/jean-jullien); Skillshare, Katty Huertas (https://www.skillshare.com/en/classes/digital-editorial-illustration-in-procreate/546213643); Eye on Design, Ping Zhu a NYT op-ed (https://eyeondesign.aiga.org/the-first-thing-i-ever-designed-illustrator-ping-zhus-crash-course-in-rapid-op-ed-turnover-for-the-ny-times/); SND, Roundtable s ilustrátory (https://medium.com/sndcampus/roundtable-what-illustrators-have-to-say-about-working-with-art-directors-a85488eccb2); Longreads, The smashing things together approach (https://longreads.com/2017/06/14/the-smashing-things-together-approach-to-editorial-illustration/).
- Postavy: Wikipedia, Model sheet (https://en.wikipedia.org/wiki/Model_sheet); Creative Bloq, How shape can make or break your character art (https://www.creativebloq.com/art/digital-art/how-shape-can-make-or-break-your-character-art).
- Ikony a velikosti: Atlassian Iconography (https://atlassian.design/foundations/iconography); Visa design, Icons and illustrations (https://design.visa.com/components/icons-illustrations/usage/); Meta Horizon, Icons and images (https://developers.meta.com/horizon/design/styles_icons_images/).
- Obaly: IllustrationX, Yorkshire Tea a Andrew Hutchinson (https://www.illustrationx.com/news/6889/insideout_how_andrew_hutchinson_refreshed_the_yorkshire_tea_box_art_%E2%80%93_the_proper_way); Creative Boom, How brands are using illustration 2025 (https://www.creativeboom.com/insight/how-brands-are-using-illustration-to-tell-their-stories-in-2025).
- AI: Google, Introducing Nano Banana Pro (https://blog.google/technology/ai/nano-banana-pro/) a 7 tips (https://blog.google/products/gemini/prompting-tips-nano-banana-pro/); Google Cloud, Ultimate prompting guide for Nano Banana (https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana); Tuts+, Is this image AI generated (https://design.tutsplus.com/articles/is-this-image-ai-generated--cms-108441).
- Zadání: Illustrators Australia, Commissioning guidelines (https://www.illustratorsaustralia.com/tips/commissioning-guidelines/); Handsome Frank, How to brief an illustrator (https://handsomefrank.com/insights/read/how-to-brief-an-illustrator); AOI Illustrator Commissioner Agreement (neoficiální kopie: https://forum.svslearn.com/assets/uploads/files/1576062453262-aoi_illustratorcommissioneragreement.pdf).
- Všechny zdroje čteny jen přes výpis vyhledávání (fetch v cloudu blokovaný), ne v plném znění.
