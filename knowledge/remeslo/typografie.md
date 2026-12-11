---
tema: Typografie ve značce
zdroj: viz Zdroje na konci
jistota: střední (česká pravidla a čitelnostní studie vysoká až střední; čísla Apple HIG a čeština free písem vysoká; pravidla praxe střední; ČSN čtena jen z výtahů; na zakázce jako celek zatím nevyzkoušeno)
aktualizovano: 2026-12-10
---

# Typografie ve značce

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Výběr písma pro novou značku | §1 Co rozhoduje, §2 Kritéria a postup, §3 Druhy písma, §4 Párování, §14 Licence |
| Typografická kapitola manuálu | §4 Systém rolí, §6 Škála a hierarchie, §16 Typografický manuál |
| Šablony postů, bannery, malé obrazovky | §6 Škála, §10 Tisk vs. obrazovka, §13 Čitelnost; formáty v `socialni-site.md` |
| Pitch deck nebo prezentace | §5 Kombinace v praxi, §6 Škála, §8 Stavba textových bloků |
| Obal, signage, malé velikosti | §12 Písmo na obalu a v malých velikostech, §13 Čitelnost; velikost podle vzdálenosti a formátu `velikost-a-mnozstvi-informaci.md` |
| Tiskovina (minima písma a linek) | §10 Tisk vs. obrazovka; data pro tiskárnu `tisk-a-predtisk.md` |
| Web a UI | §8 Stavba textových bloků, §11 Variabilní písma a web |
| Korektura české sazby | §9 Česká typografická pravidla, §17 Typické chyby |
| Free písmo místo placeného | §15 Kvalitní free písma, §14 Licence |

Kdy použít: projekt potřebuje typografická rozhodnutí (výběr a párování písma, typografický systém značky, sazba delšího textu, obal, signage, web). Cíl: rozhodovat jako zkušený typograf, česká sazba bez chyb.

Navazuje na, neopakuje: `designing-visuals` (sekce Typography: škála, display a textová sazba, AI defaultní písma, detaily) a `.claude/skills/designing-visuals/references/impeccable.md`; `.claude/skills/brand-studio/references/design.md` (max dvě rodiny, zdarma písma podle rolí, DESIGN.md tokeny); `lettering.md` (vlastní písmo, wordmark, diakritika do hloubky, licence pro logo); `motion.md` (kinetická typografie). Kde to tam je, tady jen odkaz.

## 1. Typografie ve značce: co rozhoduje
- **Písmo je hlas, sazba je chování.** Volba písma dává charakter; jak se sází (velikosti, prostor, rytmus, detaily) rozhoduje, jestli značka působí pečlivě. Většina brand typografie selže na sazbě, ne na volbě. [praxe]
- **Typografie slouží textu.** Bringhurst: typografie existuje, aby ctila obsah; podstatný úkol typografa je text interpretovat a předat. Nejdřív přečíst skutečný text značky, pak volit. [praxe, autorita]
- **Písmo nese značku víc než logo.** Logo se vidí jednou na ploše, písmo v každé větě. Proto ho vybírat podle nejčastějšího výstupu (obal, web, prezentace), ne podle loga. [praxe] (navazuje na „najdi nejvídanější artefakt“ v `brand-studio`)
- **Méně, ale do hloubky.** Jedna rodina s dost řezy, šířkami a optickými velikostmi je silnější než tři písma. [praxe] (Google Fonts Knowledge: druhé písmo jen, když umí něco, co první neumí)

## 2. Výběr písma pro značku: kritéria a postup
**Kritéria** (v tomhle pořadí vyřazovat):
1. **Jazyková podpora:** celá čeština (ěščřžýáíéúůďťň a verzálky, svislý háček u ď ť), slovenština, plus trhy klienta (polština, maďarština, případně cyrilice). Bez toho konec. Test řetězců v `lettering.md` sekce 6. [důkaz pro tvary, praxe pro postup]
2. **Licence a cena** pro všechna použití: desktop, web (počet zobrazení), aplikace, video, logo, obal, Office u klienta. Přehled v sekci 14. [praxe]
3. **Rozsah:** řezy (aspoň regular, medium nebo semi-bold, bold, kurzíva), šířky, optické velikosti nebo textová a displejová verze, tabulkové a proporcionální číslice, kapitálky, šipky a symboly, které značka potřebuje (€, Kč, %, ×, šipky). [praxe]
4. **Funkce v malé velikosti a na médiu:** výška x, otevřené tvary, rozlišení Il1 a O0, chování v tisku a na displeji. [praxe, viz sekce 13]
5. **Charakter:** sedí na strategii značky a na předmět (impeccable: „písmo jako předmět ze světa klienta“). Popsat třemi slovy z positioningu a porovnat. [praxe]
6. **Odlišitelnost:** co používá konkurence v kategorii (projít 10 až 20 značek, Fonts In Use) a AI defaultní seznam v `designing-visuals`. Písmo, které má půlka kategorie, nenese značku. [praxe]
7. **Dostupnost a provoz:** kdo bude písmo používat (agentura, interní tým, Canva, Word), jak se k němu dostane, záložní písmo. [praxe]

**Postup**
1. Brief pro typografii: tři slova charakteru, hlavní výstupy, jazyky, rozpočet, kdo bude sázet.
2. Široký pool 15 až 25 kandidátů: české a nezávislé písmolijny (sekce 19), knihovny (Google Fonts, Adobe Fonts, free zdroje v sekci 15) až nakonec. AI homogenizuje, Kubovy tipy první.
3. Rychlé vyřazení podle bodů 1 až 3 (specimen, seznam znaků, EULA). Zůstane 4 až 6.
4. **Test na reálném obsahu**, ne na pangramech: skutečný claim, odstavec z webu, cena, tabulka, obal v měřítku 1:1, jméno značky. Česky, s diakritikou, ve finálních velikostech. Tisknout, ne jen monitor. [praxe]
5. Shortlist 2 až 3 směrů jako hotové ukázky (obal, web, post) pro Kubu, s cenou licence u každého.
6. Po výběru: koupit trial nebo licenci na klienta (sekce 14), zapsat rozhodnutí do `docs/decisions/` klienta.

## 3. Druhy písma a k čemu se hodí
- **Vox-ATypI** (Maximilien Vox 1954, ATypI přijala 1962): humanes, garaldy, réales, didony, mécanes, linéales, incises, scriptes, manuaires; později doplněno lomené a nelatinková písma. ATypI klasifikaci v roce 2021 formálně přestala podporovat a náhrada zatím není. Brát jako společný slovník, ne jako systém výběru. [důkaz] (ATypI, Blaze Type)
- **Prakticky rozhoduje konstrukce:** osa (šikmá, nebo svislá), kontrast tahu, apertury (otevřené, nebo uzavřené tvary c e a s), výška x a šířka. Z nich se dá odhadnout, kde písmo vydrží, dřív než ho člověk vysází. Sloupce „sděluje“ a „kde funguje“ jsou praxe a konvence, ne výzkum. [praxe]
- AI = na AI defaultním seznamu v `designing-visuals` (potřebuje důvod, který jiné písmo nesplní). Zdarma = Google Fonts, čeština ověřena (sekce 15).

| Druh | Stavba | Co sděluje | Kde funguje | Kde selže | Příklady |
|---|---|---|---|---|---|
| humanistická a renesanční antikva (humanes, garaldy) | šikmá osa, nízký až střední kontrast, malá výška x, otevřené tvary, stopa pera | tradice, kniha, kultivovanost | dlouhý text v tisku, kniha, kultura, víno, prémiové služby | malé UI na displeji, technické tabulky | Bembo, Sabon, Jannon (Storm), EB Garamond zdarma; Cormorant AI |
| přechodová antikva (réales) | téměř svislá osa, vyšší kontrast, větší výška x, ostřejší patky | racionalita, instituce, noviny | editorial, výroční zprávy, text na webu | jako display bez optické velikosti bývá nevýrazná | Baskerville Original (Storm), Times, Source Serif 4 zdarma; Newsreader a Lora AI |
| didona (moderní antikva) | svislá osa, extrémní kontrast, vlasové patky bez náběhu | móda, luxus, drama | display, móda, kosmetika, titulky časopisů | malý a inverzní text, novinový papír, video (vlasy zmizí) | Bodoni, Didot, Walbaum, Bodoni Moda zdarma (osa opsz); Playfair AI |
| egyptienka (slab, mécanes) | silné patky, nízký kontrast, často velká výška x; clarendon s náběhy, geometrický slab bez | robustnost, řemeslo, plakát, vstřícnost | obal, signage, plakát, nadpisy, text na displeji | luxus a jemnost, dlouhý text v tučném řezu | Clarendon, Archer, Zilla Slab a Besley zdarma |
| raný grotesk (19. století, akcidenční) | mírný kontrast, nepravidelnosti, menší výška x, mnoho šířek | tisk, průmysl, poctivost bez nostalgie | display, plakát, editorial, značka s historií | drobný text na displeji, kde je třeba neutralita | Akzidenz-Grotesk, Franklin Gothic, News Gothic, Libre Franklin zdarma |
| neogrotesk | svislá osa, uzavřené apertury, vodorovná zakončení, velmi jednotný | neutralita, korporát, švýcarský modernismus | UI, korporátní systémy, data, wayfinding | značka, která má mít hlas; drobný text čtený letmo | Helvetica, Univers, Neue Haas Unica; Inter v textu ano, jako display AI |
| geometrický grotesk | tvary z kruhu a čtverce, jednotný tah, kruhové o, často menší výška x | modernismus, čistota, budoucnost | logo, display, architektura, móda, krátké texty | dlouhý text, malé UI, rozlišení Il1 | Futura, Avenir, Neutraface; Outfit, Plus Jakarta, DM Sans AI |
| humanistický grotesk | tvary z psané ruky, otevřené apertury, mírný kontrast, pravá kurzíva | lidskost, srozumitelnost, služby | dlouhý text na displeji, UI, signage, obal, zdravotnictví | chladná nebo luxusní značka (snadno působí úředně) | Frutiger, Gill Sans, Skolar Sans (Rosetta), Fira Sans a Source Sans 3 zdarma |
| neproporcionální (mono) | všechny znaky stejně široké, sans nebo slab kostra | kód, stroj, data, psací stroj | kód, technické údaje, kódy produktů, časy, ceníky | odstavce; mono jako kostým „technického“ | Courier, Fragment Mono, JetBrains Mono, Martian Mono zdarma; Space Mono a IBM Plex Mono AI |
| display a psané (script) | navrženo pro velké velikosti, výrazný detail; psané formální, neformální, štětcové | nejsilnější hlas, podle konkrétního tvaru | logo, obalový název, plakát, kampaň, jedno slovo | cokoli pod velikost titulku, verzálky v psaném, slabé akcenty | Bistro Script (Suitcase), Young Serif a Gloock zdarma; Syne AI |
| lomené (textura, švabach, fraktura) | úzké, lomené oblouky, vysoká hustota | tradice, pivo, hudba, řemeslo; historická zátěž, posoudit kontext | pivovar, hudba, tetování, jedno slovo | text, malé velikosti, chybějící háčky | Fette Fraktur, Grenze Gotisch a Pirata One zdarma; UnifrakturMaguntia nemá ě č ř (ověřeno) |
| šablonové (stencil) | tahy přerušené můstky | průmysl, logistika, stavba, DIY | obal, signage, kampaň, merch, nadpisy | text, malé velikosti (můstky jsou šum), luxus | Stencil, Big Shoulders Stencil zdarma; Stardos a Allerta Stencil nemají češtinu (ověřeno) |
| variabilní superrodiny | jedna kostra v serifu, sansu, mono nebo v osách (šířka, opsz, vlastní) | systém; hlas určuje kostra | velké značky, více platforem, responzivní web, data plus text | velký soubor, jednotvárnost, Office bez os | Skolar a Skolar Sans (Rosetta), Season (Displaay), Recursive a Roboto Flex zdarma; IBM Plex AI |

## 4. Párování a systém rolí
- **Nejdřív jedna rodina.** Kontrast uvnitř rodiny (velikost, řez, šířka, verzálky, prostrkání) obvykle stačí. Superrodina (sans a serif na stejné kostře) je bezpečný krok dál. [praxe] (Google Fonts Knowledge)
- **Párovat kontrastem, ne podobností.** Dvě podobná písma (dva grotesky) vypadají jako chyba. Pár má být zjevně jiný v jedné ose (konstrukce, kontrast tahu, šířka) a příbuzný v jiné (výška x, proporce, éra). [praxe] (Google Fonts, font matrix)
- **Každé písmo jedna role, nikdy se nemíchají v jednom řádku.** Viz `designing-visuals`.
- **Role v brand systému** (pojmenovat v manuálu i v tokenech):
  | Role | Úkol | Typické nastavení |
  |---|---|---|
  | display | claim, titulky, obalový název | jeden řez, těsné prostrkání, autorské zlomy |
  | text | odstavce, web, tiskoviny | regular, kurzíva pro zdůraznění, plné nastavení sazby |
  | funkční (UI, popisky) | navigace, tlačítka, štítky, tabulky | stejná rodina jako text, medium, tabulkové číslice |
  | data (volitelně) | ceny, nutriční tabulky, technické údaje | tabulkové číslice; mono jen pro kód a data |
  | záložní | Office, e-mail, systém | metricky blízké systémové písmo, sepsané v manuálu |
- **Záložní písma jsou součást systému.** Klient bude psát nabídky ve Wordu a PowerPointu bez licence; určit Office písmo (např. Arial, Calibri, Georgia podle charakteru) a šablony s ním. Na webu nastavit fallback se `size-adjust` a `ascent-override` v `@font-face`, aby se layout při načtení písma neposouval. [důkaz pro existenci CSS vlastností, praxe pro postup]

## 5. Kombinace písem v praxi
Navazuje na sekci 4 (kontrast v jedné ose, příbuznost v jiné). Pět modelů, od nejbezpečnějšího: [praxe] (Google Fonts Knowledge, font matrix)
1. **Superrodina:** serif a sans (případně mono) na stejné kostře, výška x a rytmus sedí samy. Pro vícejazyčné a velké systémy první volba.
2. **Kontrast konstrukce, sdílené proporce:** jiný druh (antikva a grotesk), ale podobná výška x, šířka a éra. Nejčastější zdroj dobrého páru.
3. **Display a neutrální tahoun:** výrazné písmo jen na pár slov (název, claim), všechno ostatní klidný grotesk nebo antikva. Display nesmí do textu ani UI.
4. **Serif text, sans UI:** čtení v antikvě, ovládání, štítky a data v grotesku. Typické pro nakladatele, média, e-shop s obsahem.
5. **Mono jako funkční vrstva:** jen čísla, kódy, časy, technické údaje; ideálně mono ze stejné rodiny jako sans (`designing-visuals`: mono jen jako struktura).

**Kolik stylů na jeden kus:** 1 až 2 rodiny, 2 až 3 velikosti (strop 5, skill), 2 až 3 řezy (regular, medium nebo semi-bold, bold) plus kurzíva. V celém brand systému 6 až 8 pojmenovaných rolí (sekce 8, tokeny). Když je třeba víc, chybí hierarchie prostorem a pozicí, ne písmo. [praxe]

| Vzor (podle druhu) | Příklad | Kdy |
|---|---|---|
| jeden grotesk, kontrast jen velikostí a řezem | Neue Haas Unica, Hanken Grotesk | UI, korporát, produkt s jasným obsahem |
| superrodina antikva plus grotesk | Skolar a Skolar Sans; Source Serif 4 a Source Sans 3 | publikace, instituce, vícejazyčné trhy |
| didona display plus neogrotesk text | Bodoni Moda a Neue Haas Unica | móda, kosmetika, kultura |
| úzký raný grotesk display plus přechodová antikva text | Franklin Gothic Condensed a Source Serif 4 | noviny, editorial, aktivistický tón |
| humanistická antikva text plus humanistický grotesk UI | Literata nebo EB Garamond a Fira Sans | kniha, nakladatel, obsahový e-shop |
| egyptienka display plus humanistický grotesk | Zilla Slab a Source Sans 3 | obal, gastro, řemeslo, signage |
| geometrický grotesk display plus garalda text | Futura a Sabon | architektura, galerie, kultura |
| expresivní display (stencil, lomené, psané) plus neutrální grotesk | Big Shoulders Stencil a Public Sans | kampaň, pivovar, merch; display na pár slov |
| grotesk plus mono ze stejné nebo příbuzné rodiny | FK Grotesk a FK Grotesk Mono; Hanken Grotesk a Fragment Mono | data, ceník, jízdní řád, technické listy |
| jedna variabilní rodina, osy místo druhého písma | Bricolage Grotesque (opsz, wdth), Roboto Flex | responzivní web, motion, malý rozpočet |
| antikva s optickou velikostí pro text i display | Literata, Source Serif 4 (opsz) | editorial bez druhé rodiny |

**Jak pár otestovat** [praxe]
1. Stejný skutečný text v obou rolích (claim, odstavec, cena, štítek), ve finálních velikostech, na jedné ploše vedle sebe.
2. Čeština v obou: „Příliš žluťoučký kůň úpěl ďábelské ódy“, verzálky „ŽLUŤOUČKÝ KŮŇ ÚPĚL“, ď ť ľ, čísla s mezerou a Kč. Akcenty obou písem musí mít podobnou váhu a výšku.
3. Výška x: srovnat v jedné velikosti; když se liší víc než o pár procent, upravit velikost role, na webu `size-adjust`.
4. Šedá hodnota: přimhouřit oči, odstavec obou písem má působit jako záměrně jiná textura, ne jako chyba.
5. Záměna: kdyby místo druhého písma byl jen jiný řez prvního, ztratilo by se něco? Když ne, druhé písmo vyřadit.
6. Tisk a telefon, ne jen monitor.

## 6. Typografická škála a hierarchie
Velikosti, poměry, proklad a prostrkání jsou v `designing-visuals`; tahák čísel podle média, harmonie sousedních velikostí, text vedle velkého nadpisu a kontroly v kódu v `pomery-a-hierarchie.md`. Navíc:
- **Škála podle média, ne jedna pro všechno.** Web, obal, prezentace a tiskovina mají vlastní sadu 3 až 5 velikostí odvozenou ze stejných rolí. Poměry modulární škály (např. 1,25 nebo 1,5) jsou pomůcka, ne zákon; finální velikosti zaokrouhlit a posoudit okem. [praxe]
- **Proklad klesá s velikostí, prostrkání taky.** Text kolem 1,4 až 1,6, display pod 1,1; malý text a verzálky mírně prostrkat, velký text mírně stáhnout. [praxe] (shodné se skillem)
- **Optická velikost:** stejné písmo v 8 pt a 80 pt potřebuje jiné tvary. Když rodina má textovou a displejovou verzi nebo osu `opsz`, používat je podle velikosti; displejový řez v textu je tmavý a hustý, textový v titulku těžkopádný. [praxe]
- **Tokeny podle role, ne podle čísla:** `text-body`, `text-lead`, `display-l`, ne `font-18`. Pak jde změnit škálu bez přepisu systému. [praxe] (DESIGN.md v `brand-studio`)
- **Hierarchie i bez velikosti:** pozice, prostor nad a pod, verzálky, barva inkoustu. Kurzíva a tučné jen pro skutečné zdůraznění, ne pro úroveň nadpisu. [praxe]

## 7. Sazba delšího textu a editorial
- **Délka řádku:** skill dává 45 až 75 znaků. Butterick 45 až 90 znaků včetně mezer. Dyson a Kipping 1998: na obrazovce se řádky o 100 znacích četly rychleji než o 25 znacích při stejném porozumění, ale čtenáři hodnotili jako nejpohodlnější střední délku (kolem 55 znaků). Dyson sám píše, že výsledky studií nejsou úplně konzistentní. Prakticky: 55 až 75 znaků pro pohodlí, delší jen u textu ke skenování. [důkaz, střední]
- **Velikost textu:** Butterick tisk 10 až 12 pt, web 15 až 25 px; skill 17 až 19 px. Rozhoduje výška x, ne bodová velikost (Legge a Bigelow). Dvě písma ve „stejné“ velikosti mohou mít výrazně jinou výšku x; srovnávat vytištěné nebo na displeji vedle sebe. [důkaz]
- **Odstavec:** buď mezera, nebo odsazení prvního řádku (velikost zhruba jeden čtverčík), nikdy obojí; za nadpisem a na začátku sekce se neodsazuje. [praxe] (Bringhurst, Butterick, impeccable)
- **Zarovnání:** na webu a v úzkých sloupcích doleva. Do bloku jen v tisku, s dělením slov a kontrolou řek a nerovných mezer; v češtině s dlouhými slovy blok bez dělení selže. [praxe]
- **Dělení slov (čeština):** v textu ano, v titulcích, claimech a na obalu ne. Nenechat na řádku jedno nebo dvě písmena, nedělit vlastní jména a čísla, nejvýš dvě až tři dělení po sobě. Slovo se spojovníkem rozdělené v místě spojovníku: spojovník se opakuje na začátku dalšího řádku (česko-|-slovenský). [praxe, ověřit v IJP]
- **Vdovy a sirotci (parchanti):** žádný poslední řádek odstavce na začátku sloupce nebo stránky, žádný první řádek odstavce sám na konci. Na webu aspoň `text-wrap: pretty` u odstavců a `balance` u nadpisů. [praxe]
- **Editorial rytmus:** jedna účaří síť (baseline grid) pro text, perex výrazně větší, mezititulky jedním stylem, citáty (pull quotes) jen skutečné a krátké, popisky obrázků v roli „small“. Hochuli: kvalitu sazby dělá detail (písmeno, slovo, řádek, mezery, interpunkce). [praxe, autorita]
- **Číslice:** v textu proporcionální nebo minuskové (old style), v tabulkách, cenách a datech tabulkové verzálkové. [praxe]
- **Zdůraznění:** kurzíva; tučné jen pro skenování (klíčová slova v návodu). Podtržení jen pro odkaz. Verzálky v textu jen pro zkratky, prostrkané kolem 5 až 10 %. [praxe] (Butterick)

## 8. Stavba textových bloků (UX/UI a editorial)
Čísla pro velikosti, display a text jsou v `designing-visuals` (Typography) a platí přednostně; tady mikropravidla mezi nimi.

**Proklad jako funkce velikosti a délky řádku**
- Čím větší písmo, tím menší poměr prokladu; čím delší řádek, tím víc prokladu. Refactoring UI: široké odstavce až kolem 2, úzké kolem 1,5; malý text potřebuje relativně víc než velký. Apple HIG: dlouhé pasáže a široké sloupce volnější proklad, ve třech a více řádcích nikdy těsný. [důkaz pro směr, autorita]
- Systémy to ukazují v číslech: Material 3 body large 16/24 (1,5), display large 57/64 (1,12); Apple iOS body 17/22 (1,29), large title 34/41 (1,21). Butterick pro tisk 120 až 145 % velikosti. Web delšího textu podle skillu 1,45 až 1,6. [důkaz pro čísla systémů]
- Orientačně podle role: small 1,5 až 1,6; body 1,45 až 1,6; lead 1,3 až 1,4; nadpis sekce 1,1 až 1,25; display 0,85 až 1,05 (skill). Mezikroky lead a nadpis jsou praxe. Proklad psát bez jednotky (`line-height: 1.5`), aby se dědil s velikostí. [praxe]

**Délka řádku v ch a em**
- Skill 45 až 75 znaků; Every Layout dává jako axiom strop `max-inline-size: 60ch`. Jednotka `ch` je šířka nuly, průměrný znak bývá užší, takže 60ch dá obvykle víc než 60 znaků; změřit na konkrétním písmu. [důkaz pro axiom, praxe pro převod]
- Prakticky: text 60 až 70ch, perex a popisky do 45ch, nadpisy 20 až 30ch, aby se lámaly do dvou až tří řádků. [praxe]

**Odstavce a nadpisy (blízkost)**
- Odstavec: mezera, nebo odsazení (sekce 7). Mezera mezi odstavci zhruba 0,5 až 1 výška řádku; odsazení kolem 1 em. [praxe]
- Nadpis patří k textu pod ním: mezera nad nadpisem aspoň dvojnásobek mezery pod (skill). Prakticky nad 2 až 3 výšky řádku textu, pod 0,5 až 1. Mezititulek bez prostoru nad sebou vypadá jako tučný odstavec. Gestalt blízkost, čísla jsou praxe. [praxe]
- Hierarchie bloků: mezera uvnitř skupiny menší než mezi skupinami, vždy aspoň o jeden krok škály mezer. [praxe] (impeccable: seskupení blízkostí před kontejnery)

**Seznamy a odrážky**
- Text položek začíná na stejné svislici jako odstavec, odrážka nebo číslo visí do okraje (ne odsazený blok uvnitř bloku). V CSS `list-style-position: outside`, styl přes `::marker`. [praxe]
- Odrážka je • nebo krátká linka v barvě textu, ne spojovník; čísla tabulková, zarovnaná vpravo. Mezera mezi položkami menší než mezi odstavci; víceřádkové položky dostanou víc. [praxe]
- Visící interpunkce (uvozovky, odrážky do okraje) v displeji a citátech; `hanging-punctuation` umí jen některé prohlížeče, jinak záporné odsazení. [praxe, podpora ověřit]

**Popisek plus hodnota, popisky obrázků, citáty**
- Label a hodnota: label tlumeným inkoustem nebo menší, hodnota silnější; mezera label a hodnota menší než mezi páry; ve sloupcích zarovnat, tabulkové číslice. Ne verzálky prostrkané nad každým údajem (skill: tell). [praxe]
- Popisek obrázku: role small, blízko obrázku (mezera menší než k textu), zarovnaný na hranu obrázku, do 45ch. [praxe]
- Vytažený citát (pull quote): jen skutečná věta z textu, krátká, o 1 až 2 kroky škály větší, visící uvozovky; nejvýš jeden na obrazovku nebo dvoustranu. [praxe]

**Tlačítka a UI text**
- Text tlačítka: velikost body nebo o krok menší, medium nebo semi-bold, malá písmena kromě prvního (sentence case), sloveso. Dotyková plocha 44 px (skill, Apple), Material uvádí 48 dp. [praxe, 48 dp ověřit]
- Minimum: Apple iOS výchozí 17 pt, minimum 11 pt; Material body medium 14, label small 11. Skill drží sekundární text na webu od 13 px; pro hustou aplikační UI viz rozpor dole. [důkaz pro systémy]

**Vertikální rytmus**
- Základní jednotka = 4 nebo 8 px, nebo výška řádku body; všechny mezery jako násobky. Přesnou účaří síť na webu nevynucovat, stačí rytmus mezer; v tisku síť ano (sekce 7). [praxe]

**Modulární škála: poměry a kdy který**
| Poměr | Název | Krok 5 = násobek body | Kde |
|---|---|---|---|
| 1,2 | malá tercie | 2,5× | hustá UI, dashboardy, mobil |
| 1,25 | velká tercie | 3,1× | web produktu, obecné rozhraní |
| 1,333 | kvarta | 4,2× | editorial, web s obsahem, prezentace |
| 1,5 | kvinta | 7,6× | plakát, landing hero, slidy |
| 1,618 | zlatý řez | 11,1× | plakát, obálka, kampaň; rychle přeroste |
- Modulární škálu do webové typografie přenesl Tim Brown (A List Apart 2011, nástroj modularscale), opírá se o Bringhursta; dvojitá škála (dva základy) dá víc použitelných kroků. [důkaz pro původ]
- Ze škály brát jen 3 až 5 kroků a přeskakovat: skill chce display aspoň 4× body, což malá tercie dá až v osmém kroku. Proto hustá UI s malým poměrem plus display mimo škálu (ve vw), nebo větší poměr pro velké obrazovky. Výsledek zaokrouhlit a posoudit okem (sekce 6). [praxe]

**Dynamika velikosti, řezu a prostrkání**
- Větší velikost: těsnější prostrkání i proklad; malá velikost: volnější prostrkání a víc prokladu; světlé na tmavém o něco víc obojího (impeccable). Display čísla ve skillu. [praxe]
- Apple tabulka pro SF Pro to dokládá v malých velikostech (+41/1000 em v 6 pt, 0 ve 12 pt, minus 26/1000 em v 17 pt), od 24 pt je ale opět kladná, protože písmo přepíná na displejovou optickou velikost. Tabulky prostrkání platí pro konkrétní písmo; písmo s osou `opsz` část práce dělá samo. [důkaz]
- Tučný řez v textu potřebuje o chlup víc prokladu, verzálky víc prostrkání (sekce 7, skill). [praxe]

**Responzivní a fluidní typografie**
- `clamp(min, preferovaná, max)` místo skoků v breakpointech. Utopia generuje celou škálu: zadá se minimální a maximální viewport (v jejích knihovnách výchozí 320 až 1240 px), základní velikost a poměr pro oba konce, např. 18 px s poměrem 1,2 na mobilu a 20 px s poměrem 1,25 na desktopu. Malá obrazovka dostane plošší škálu, velká strmější. [důkaz pro nástroj, čísla jsou příklad]
- Preferovaná hodnota musí obsahovat `rem` (např. `calc(1rem + 0.5vw)`), čisté `vw` nereaguje na zoom a ohrozí WCAG 1.4.4 (zvětšení na 200 %). [praxe, WCAG důkaz]

**UI type tokeny**
- Material 3: role display, headline, title, body, label, každá large, medium, small (15 stylů; Expressive přidává zdůrazněné varianty). Hodnoty mimo uvedené ověřit v m3.material.io. Apple iOS (výchozí velikost): large title 34/41, title 1 28/34, title 2 22/28, title 3 20/25, headline 17/22 semi-bold, body 17/22, callout 16/21, subhead 15/20, footnote 13/18, caption 1 12/16, caption 2 11/13. [důkaz]
- Pro značku stačí 6 až 8 tokenů podle role (display, headline, title, lead, body, small, label, data), každý = velikost, proklad, řez, prostrkání, případně osa `opsz`. Pojmenování podle role (sekce 6). [praxe]

## 9. Česká typografická pravidla
Opora: ČSN 01 6910:2014 (úprava dokumentů; samotný text normy jsem nečetl, pravidla jsou z univerzitních výtahů), Internetová jazyková příručka ÚJČ, Pravidla českého pravopisu. Norma připouští pro některé jevy víc způsobů; v rámci značky zvolit jeden a dodržet ho. [důkaz]

**Nezlomitelná mezera** (Unicode U+00A0, HTML `&nbsp;`, Word Ctrl+Shift+mezerník, InDesign Alt+Cmd+X na Macu):
- za jednopísmennými předložkami a spojkami **k, s, v, z, o, u, a, i** (a velkými K, S, V, Z, O, U, A, I): „v Praze“, „a proto“ nesmí zůstat na konci řádku. Pravidlo je jen české. [důkaz, výtahy z ČSN]
- mezi číslem a jednotkou nebo značkou: „5 kg“, „250 ml“, „20 °C“, „100 Kč“, „5 %“. [důkaz]
- v datu za tečkami: „28. 11. 2026“; v zkratkách z více slov: „s. r. o.“, „a. s.“ (jednoslovné zkratky jako „tj.“, „např.“ bez mezery uvnitř); mezi titulem a jménem a mezi iniciálou a příjmením: „J. “. [důkaz]
- ve skupinách číslic: „1 250 000“. Číslo telefonu ve skupinách: „+420 777 123 456“. [důkaz pro skupiny číslic, praxe pro telefon]
- U wordmarků, claimů a obalů hlídat ručně, automatika v nástrojích (Figma, Canva) tohle nedělá. Na webu doplnit při sazbě obsahu nebo skriptem (typograf, texy). [praxe]

**Čísla, procenta, jednotky**
- Desetinná čárka: „3,5 %“. Tisíce mezerou, ne tečkou ani čárkou: „12 500 Kč“. Čtyřmístná čísla mohou být bez mezery („2026“, letopočty vždy bez). [důkaz]
- „5 %“ = pět procent (s mezerou); „5% roztok“ = pětiprocentní (bez mezery). Totéž „20 °C“ vs. „20°“ (úhel). [důkaz, IJP podle výtahů]
- Měna: „100 Kč“, „1 250,50 Kč“; zápis „100,- Kč“ je obchodní zvyk, typograficky čistší je „100 Kč“. [praxe]
- Násobení a rozměry znakem krát (×, U+00D7), ne písmenem x: „210 × 297 mm“. [praxe]

**Spojovník a pomlčka** (zde popsáno slovy, znaky nepsat do Kubových textů ručně, viz pravidlo bez pomlček v CLAUDE.md)
- **Spojovník** (krátký znak z klávesnice) bez mezer: složená slova a spojení „česko-slovenský“, „Frýdek-Místek“, „e-mail“, „PR-ový“. [důkaz]
- **Pomlčka s mezerami z obou stran** (U+2013, HTML `&ndash;`): vsuvka a oddělení ve větě. V Kubových vlastních textech se nepoužívá vůbec (čárka, dvojtečka, závorka). U klienta, který ji chce, jen tato podoba, nikdy dlouhá anglická pomlčka (U+2014). [důkaz pro typ znaku, Kubovo pravidlo pro jeho texty]
- **Pomlčka bez mezer:** rozsah „od do“ u čísel a časů (strany, otevírací doba, roky) a vztah dvou jednoslovných jmen (trať Praha, znak, Brno, vše bez mezer). U Kuby rozsah slovy („7 až 16 h“), na obalu a v jízdním řádu u klienta pomlčka bez mezer. [důkaz]
- Pomlčka nesmí stát na začátku řádku; zlom před ní ošetřit nezlomitelnou mezerou. [praxe, výtahy]
- Mínus u čísel je samostatný znak (U+2212), ne spojovník. [praxe]

**Uvozovky, apostrof, výpustka**
- České uvozovky „takto“: dole devítka (U+201E), nahoře šestka (U+201C), těsně k textu. Vnořené ‚takto‘ (U+201A, U+2018). Nikdy rovné " ani anglické “…”. Francouzské »…« jen jako vědomá volba značky, a pak v české podobě se špičkami dovnitř. [důkaz pro „ “, praxe pro » «]
- Apostrof je ’ (U+2019), ne rovná čárka '. Odlišit od svislého háčku u ď ť, který je součástí písmene (`lettering.md`). [důkaz]
- Výpustka je jeden znak … (U+2026). Za slovem bez mezery, když se vypouští konec slova nebo věta pokračuje; s mezerou před ní, když stojí místo celého slova. [praxe, výtahy]

**Zkratky, datum, čas, adresy**
- Datum: „28. 11. 2026“ nebo „28. listopadu 2026“, den a měsíc bez nuly (ne „01. 01.“). ISO „2026-11-28“ jen v datech a souborech. Čas: „9.30“ nebo „9:30“; v rámci značky jeden zápis. [důkaz pro datum, praxe pro čas]
- Řadové číslovky s tečkou: „1. místo“, „21. století“. [důkaz]
- Právní forma: „Firma, s. r. o.“ (čárka před, mezery s nezlomitelnými mezerami). Obchodní rejstřík může mít „s.r.o.“; v logu a sazbě se řídit zápisem klienta. [důkaz, výtahy]
- Ulice a číslo: „Vinohradská 12“, PSČ „120 00 Praha 2“. [praxe]

**Verzálky a diakritika:** v sazbě verzálkami se diakritika nikdy nevynechává (ŽLUŤOUČKÝ, ne ZLUTOUCKY). Kontrolovat kolize akcentů s řádkem nad při těsném prokladu (`designing-visuals`, `lettering.md`). [praxe]

## 10. Tisk vs. obrazovka
- **Tisk:** písmo se v tisku roztéká (nárůst tiskového bodu), na nenatíraném papíře a v novinovém tisku víc. Jemné serify a vlasové tahy mizí; inverzní (světlé na tmavém) malé písmo slévá. Pro malé a inverzní texty volit řez o stupeň silnější nebo písmo s nízkým kontrastem tahu. [praxe]
- **Minima v tisku (výchozí, platí specifikace tiskárny):**
  | Co | Výchozí minimum | Zdroj |
  |---|---|---|
  | Text ke čtení z 30 až 40 cm (brožura, menu na stole, leták) | 9 až 12 pt podle výšky x; pro starší čtenáře a přístupné tiskoviny 12 pt, ideálně 14 pt; nadpisy aspoň o 20 % větší | [praxe] Butterick 10 až 12 pt; [směrnice] RNIB a UKAAF (clear print) |
  | Spodní hranice plynulého čtení | výška x 1,4 mm při 40 cm (úhel 0,2°); knihy sedí kolem 0,24° | [důkaz] Legge a Bigelow 2011 |
  | Drobný text pozitivně (ofset) | natíraný papír od 6 pt, nenatíraný od 8 pt | [praxe, návody tiskáren] |
  | Inverzní drobný text | o stupeň větší a silnější než pozitivní; 6 pt je agresivní mez, 8 pt a víc v polotučném grotesku je bezpečné i na nenatíraném | [praxe, návody tiskáren] |
  | Vlasová linka | ofset 0,25 pt (0,09 mm), digitál 0,4 pt, inverzní tah 0,3 pt | [praxe, návody tiskáren] |
  | Technologie s hrubším bodem (sítotisk, riso, knihtisk, flexo, polep) | vlastní minima | `tiskove-techniky-a-materialy.md`, flexo `obalove-materialy.md` §3 |
- **Výpočet výšky x z bodů:** 1 pt = 0,3528 mm; výška x bývá 0,28 až 0,58 velikosti písma (průměr 0,46 přes 1049 písem, Legge a Bigelow). 12 pt s průměrnou výškou x dá asi 1,9 mm. [důkaz pro rozsah, výpočet]
- **Malý text jednou barvou:** drobný text a vlasové linky ne v CMYK skladbě ani v rich black (soutisk je posune); jedna barva, ideálně 100 K nebo přímá barva. [praxe]
- **Obrazovka:** vykreslování závisí na OS a hustotě pixelů. Tenké řezy (Thin, Light) na běžných displejích a ve videu po kompresi mizí; text pod 300 až 400 váhy jen ve velkých velikostech. Tmavý režim: o stupeň lehčí řez nebo mírně víc prostrkat. [praxe]
- **Prezentace a video:** velikost podle vzdálenosti a plochy, ne podle bodů. Titulky a texty ve videu držet mimo okraje 9:16 a ověřit po exportu (`motion.md`). [praxe]
- **Vždy test na finálním médiu:** tisk na cílový papír, náhled na telefonu, obal na skutečném materiálu. [praxe]

## 11. Variabilní písma a web
- **Co to je:** jeden soubor s osami (váha `wght`, šířka `wdth`, optická velikost `opsz`, sklon, vlastní osy). Výhoda: libovolné mezistupně, plynulá responzivní sazba, animace osy (`motion.md`). [důkaz] (web.dev)
- **Subset podle jazyka:** čeština potřebuje znaky z bloku Latin Extended-A (ě, ř, ů, ď, ť, ň a další), tedy subset latin plus latin-ext. Google Fonts posílá subsety přes `unicode-range` sám; u vlastního hostingu subsetovat tak, aby čeština zůstala celá. Chybějící znak spadne do záložního písma a „ř“ v jiném písmu je viditelná chyba. [důkaz pro Unicode bloky, praxe pro postup]
- **Formát a načítání:** WOFF2, přednačíst (`preload`) jen hlavní textový řez, `font-display: swap` nebo `optional` podle toho, jestli je horší záblesk záložního písma, nebo jeho chybějící text. Fallback s `size-adjust` proti posunu layoutu (sekce 4). [praxe]
- **Licence webfontu** bývá podle počtu zobrazení nebo domén a odděleně od desktopu; variabilní verze někdy jen ve vyšším balíčku. Ověřit před návrhem webu. [praxe]
- **Výchozí pozice os:** v manuálu uvádět čísla os (např. `wght 430`), ne „Regular“; v Office a Canvě, kde variabilní osy nejdou, dodat statické instance stejných hodnot. [praxe]

## 12. Písmo na obalu, signage a v malých velikostech
**Obal**
- **Povinné údaje u potravin v EU:** výška x aspoň 1,2 mm; u obalu, jehož největší plocha je menší než 80 cm², aspoň 0,9 mm (nařízení 1169/2011, čl. 13 a příloha IV). Předpis měří výšku x, ne body. [důkaz]
- **Převod na body je výpočet, ne konstanta:** 1 pt = 0,3528 mm. Písmo s výškou x 0,50 čtverčíku potřebuje pro 1,2 mm zhruba 6,8 pt, s výškou x 0,45 zhruba 7,6 pt. Změřit výšku x konkrétního písma (v Glyphs, FontDrop nebo z metrik) a velikost spočítat, s rezervou na tisk. [výpočet z definice]
- Malý text na obalu: písmo s velkou výškou x, otevřenými tvary, nízkým kontrastem; ne kondenzovaný, ne light. Kontrast inkoustu proti podkladu i na kraftu, kovu a průhledné fólii. [praxe]
- Hierarchie čela obalu podle `brand-studio` (značka, co to je, jeden rozdíl, varianta); typograficky: jeden display řez pro název, jedna role pro variantu, zbytek na záda. Kontrola na regálu z 1,5 až 2 m a na fotce v e-shopu velikosti miniatury. [praxe]
- Zakřivené a deformované plochy (lahve, plechovky, sáčky): písmo zkreslí tvar; posoudit na 3D maketě nebo vytištěném prototypu, ne na plochém výkresu. [praxe]

**Signage a orientační systémy**
- Pozitivní kontrast (světlé na tmavém) s retroreflexní fólií vytváří záři (halation). Clearview byl navržen proti ní a v pozitivním kontrastu měl v testech Penn State a TxDOT delší vzdálenost čitelnosti než Highway Gothic; v negativním kontrastu (tmavé na světlém) prostá výměna písma vyšla hůř a pomohl až silnější řez. FHWA dočasné schválení později změnila; aktuální stav jsem neověřil. Poučení: řez volit podle směru kontrastu. [důkaz, americké silnice, přenos na jinou signage je hypotéza]
- Reimer, Mehler a kol. (MIT AgeLab, 2014): na displeji v autě humanistický grotesk (Frutiger) zkrátil u mužů celkovou dobu pohledů o 10,6 % proti hranatému grotesku (Eurostile); u žen menší nebo žádný efekt. Pro text čtený letmým pohledem volit otevřené humanistické tvary. [důkaz, jedna skupina autorů, simulátor]
- Na dálku pomáhá větší prostrkání a rozlišitelné tvary (Il1, 6 a 8, ů a ú); samé verzálky potřebují o 15 % vyšší písmo než malá písmena se zvětšeným prvním (USSC). [praxe; důkaz pro 15 %]
- **Výška písma podle vzdálenosti** (vzorce USSC, MUTCD, ADA, DGUV a tabulka po metrech): `velikost-a-mnozstvi-informaci.md` §1.

## 13. Čitelnost a přístupnost (co říkají studie)
- **Neexistuje nejčitelnější písmo pro všechny.** Wallace a kol. 2022: rozdíl mezi nejrychlejším a nejpomalejším písmem pro konkrétního čtenáře byl zhruba 35 % rychlosti při stejném porozumění, ale nejlepší písmo se lišilo člověk od člověka a preference rychlost nepředpovídala. Pro značku: nevolit podle „čitelnosti“ jako marketingového argumentu, ale vyřadit zjevně špatné tvary a pak rozhodnout charakterem. [důkaz]
- **Patkové vs. bezpatkové:** Arditi a Cho 2005 (jen 4 účastníci) a Gasser a kol. 2005 nenašli systematický rozdíl v běžné velikosti; starší studie mají smíšené výsledky. Volba patek je otázka charakteru, ne čitelnosti. [důkaz, malé vzorky]
- **Velikost:** Legge a Bigelow 2011: plynulé čtení v rozsahu zhruba 0,2° až 2° úhlové výšky x, při 40 cm odpovídá výšce x asi 1,4 mm až 14 mm. Pod kritickou velikostí čtení prudce zpomaluje; nad ní velikost rychlost nezvyšuje. Proto malý text je problém výšky x, ne bodů. [důkaz]
- **Známost tvarů:** Beier a Larson 2013 zkoumali vliv známosti tvarů písma na výkon a preference; neobvyklé tvary v textové velikosti zpomalují víc než v titulku. Detail jejich výsledků jsem nečetl celý. [důkaz, neúplně ověřeno]
- **Písma „pro dyslektiky“:** Wery a Diliberto 2017 (12 dětí): OpenDyslexic nezlepšil přesnost ani rychlost proti Arial a Times, děti ho nepreferovaly; metaanalýza 2026 hlásí jen omezené přínosy. Nepoužívat jako argument přístupnosti; víc pomáhá velikost, proklad, délka řádku a jasná struktura. [důkaz]
- **WCAG 2.2:** kontrast textu 4,5:1, velkého textu 3:1 (skill). SC 1.4.12: obsah se nesmí rozbít, když si uživatel nastaví proklad 1,5, mezeru za odstavcem 2× velikost písma, prostrkání 0,12 em a mezislovní mezeru 0,16 em. Neznamená to, že tak se má sázet; jen žádné pevné výšky boxů s textem. Text musí jít zvětšit na 200 %, text v obrázcích ne. [důkaz]
- **Prakticky:** rozlišitelné Il1 a O0 v UI a kódech, minimální velikost podle skillu, žádný text jen v obrázku na webu, verzálky jen na krátké řádky. [praxe]

## 14. Licence a náklady přehledově
Podrobně pro logo a obal: `lettering.md` sekce 10. Tady jen rámec:
- **Typy licencí:** desktop (počet uživatelů nebo počítačů), web (zobrazení nebo domény), aplikace, e-book a dokumenty, video a vysílání, logo a ochranná známka, server a dynamické generování (šablony, konfigurátory, Canva). Každé použití zvlášť ověřit v EULA. [praxe]
- **Licenci vlastní klient** na svůj subjekt; Kuba používá trial nebo svou licenci jen na návrh. [praxe] (`lettering.md`)
- **Rozpočet předem:** u retail písma se cena zásadně mění podle velikosti firmy, počtu uživatelů a webového provozu; nabídku od písmolijny vyžádat před prezentací směrů, ne po schválení. Konkrétní částky sem nepatří (`standards/penize-v-projektech.md`). [praxe]
- **Open source (SIL OFL)** z Google Fonts: zdarma pro všechna běžná použití, ale bez odlišitelnosti a s rizikem AI defaultů. Dobrý záložní a funkční font, slabý hlas značky. [praxe]
- **Úprava existujícího písma a vlastní písmo:** `lettering.md` sekce 2 a 11 (brief pro písmolijnu). Custom úprava retail písma od české písmolijny (rozšíření sady, alternativní znaky, vlastní řez) bývá dostupnější než celé vlastní písmo. [praxe, ceny neověřeny]

## 15. Kvalitní free písma a knihovny
Licenční rámec v sekci 14. SIL OFL: zdarma pro všechna běžná použití včetně loga, webu a vložení do aplikace; písmo samotné se nesmí prodávat; upravená verze nesmí nést rezervovaný název. Vždy přečíst licenční soubor konkrétní rodiny. [důkaz pro OFL obecně]

**Knihovny a co od nich čekat**
- **Google Fonts** (fonts.google.com): skoro vše OFL, kvalita nevyrovnaná. Filtrovat: známá písmolijna nebo autor, víc řezů a kurzíva, osa `opsz` nebo `wdth`, latin-ext, novější přidání nebo aktualizace. Google Fonts Knowledge má článek Choosing reliable typefaces. Pozor na AI defaulty, většina z nich je odtud. [praxe]
- **Fontshare** (Indian Type Foundry): zdarma pro osobní i komerční užití podle EULA ITF, ale není to open source (část rodin je OFL); soubory se nesmí šířit dál, odkazovat na fontshare.com. Satoshi, General Sans nebo Switzer jsou ve webových šablonách všude, odlišitelnost malá. Češtinu jsem neověřil (web byl nedostupný). [důkaz pro licenci, praxe]
- **Velvetyne** (Francie, kooperativa): libre písma, většinou OFL, experimentální display; žádá uvedení autora a písmolijny. Diakritika často neúplná. [důkaz]
- **Collletttivo** (Itálie): vše zdarma pod OFL, osobní i komerční užití a úpravy, s uvedením autora. Display a grotesky s charakterem. [důkaz]
- **Uncut.wtf**: katalog volných písem nezávislých autorů; licence se liší písmo od písma, celková licence katalogu není. [důkaz]
- **The League of Moveable Type**: starší open source písmolijna (League Gothic, League Spartan); OFL. [praxe, výběr rodin ověřit]
- **Open Foundry**: kurátorovaný katalog open source písem; podrobnosti jsem neověřil. [neověřeno]
- **Badass Libre Fonts by Womxn**: sbírka libre písem od autorek, svobodné licence. **Use & Modify** (Raphaël Bastide, Velvetyne): kurátorovaný seznam libre písem. **Font Library** (fontlibrary.org): komunitní archiv libre písem, kvalita velmi kolísá. [důkaz pro existenci a zaměření]
- **Adobe Fonts**: v předplatném Creative Cloud, užití pro osobní i komerční práci včetně webu přes kit; soubory se nepředávají klientovi a s koncem předplatného licence končí. Na značku klienta jen, když klient má vlastní předplatné nebo se licence koupí u písmolijny. [praxe, podmínky ověřit u konkrétní rodiny]
- **Fontsource** (fontsource.org): open source písma jako npm balíčky pro vlastní hosting na webu (výkon, soukromí, žádné volání Googlu). Nástroj, ne knihovna s jiným výběrem. [praxe]

**Vybrané rodiny zdarma** (Google Fonts, OFL). Čeština ověřena 28. 11. 2026 přes Google Fonts API: obsahují ěščřžýáíéúůďťňó, verzálky, „ “ ‚ ‘ a …; tvar ď ť a váhu akcentů posoudit okem (`lettering.md`). [důkaz pro znaky]
| Rodina | Druh | K čemu |
|---|---|---|
| Literata (TypeTogether, Praha) | současná textová antikva, opsz | dlouhý text, e-knihy, editorial |
| Source Serif 4 | přechodová antikva, opsz | editorial, web, superrodina se Source Sans 3 |
| Spectral (Production Type) | textová antikva pro obrazovku | elegantní delší text |
| EB Garamond | garalda | kniha, kultura |
| Alegreya a Alegreya Sans | kaligrafická antikva plus grotesk | literatura, superrodina |
| Yrsa (Rosetta, Brno) | textová antikva | delší text, latinka |
| Gelasio (Eben Sorkin) | antikva v metrice Georgie | záložní písmo za Georgii |
| Bodoni Moda | didona, opsz | display, móda |
| Zilla Slab (Typotheque) | egyptienka | nadpisy, obal, text |
| Besley | clarendon | obal, titulky |
| Young Serif, Gloock | display antikva | titulky, obalový název |
| Source Sans 3, Fira Sans | humanistický grotesk | UI, text, mnoho řezů |
| Public Sans (USWDS) | neutrální grotesk | veřejný sektor, UI |
| Libre Franklin | raný grotesk (Franklin) | editorial, nadpisy |
| Schibsted Grotesk, Hanken Grotesk, Familjen Grotesk | grotesky s charakterem | značka, web, UI |
| Bricolage Grotesque | expresivní grotesk, opsz a wdth | display a text v jedné rodině |
| Atkinson Hyperlegible Next (Braille Institute) | grotesk s rozlišitelnými znaky | přístupnost, UI, signage |
| Archivo | grotesk s osou šířky | data, plakát, úzké sloupce |
| Big Shoulders (a Stencil) | úzký display, opsz | plakát, signage |
| Fragment Mono, JetBrains Mono, Martian Mono | mono | data, kód, funkční vrstva |
| Recursive, Roboto Flex | variabilní superrodiny | systém v jednom souboru; Roboto je všudypřítomné |
| Grenze Gotisch, Pirata One | lomené | display |
- Na AI defaultním seznamu (jen s důvodem): Fraunces, Newsreader, Instrument Sans a Serif, Space Grotesk (autor Florian Karsten, Brno), DM Sans, Outfit, Plus Jakarta, IBM Plex, Inter jako display. [důkaz]
- Experimentální libre písma (Velvetyne, Collletttivo, uncut.wtf) testovat na češtině vždy, tam chybí nejčastěji. [praxe]

## 16. Typografický manuál značky: co do něj patří
Psát pro toho, kdo ho otevře (`brand-studio`, „Guidelines people actually use“). Obsah:
1. Písma a role (tabulka ze sekce 4), přesné názvy řezů a hodnoty os, kde je stáhnout, kdo vlastní licenci.
2. Škála pro každé médium (web, obal, prezentace, sociální sítě, tiskoviny) ukázaná na reálném formátu, ne v tabulce.
3. Proklad, prostrkání, délka řádku, zarovnání, odstavec, číslice.
4. Záložní písma pro Office, e-mail a web, s hotovými šablonami.
5. Česká pravidla jako krátký tahák (sekce 9): uvozovky, nezlomitelné mezery, čísla a měna, datum, zápis právní formy, pravidlo pro pomlčku.
6. Vícejazyčnost: které jazyky písmo pokrývá, co dělat s jazyky mimo sadu.
7. Pět nejčastějších chyb jako obrázky (sekce 17).
8. Do DESIGN.md: typografické tokeny podle rolí plus próza „proč“.

## 17. Typické chyby a AI slop
- Písmo z AI defaultního seznamu bez důvodu (`designing-visuals`); Inter nebo DM Sans na všem „protože je čitelný“.
- Displejový řez v textu, textový v obřím titulku; light řez na obalu nebo ve videu.
- Diakritika doplněná z jiného písma, chybějící ř nebo ů ve webovém subsetu, verzálky bez háčků.
- Rovné uvozovky " a apostrof ', anglické “ ”, tři tečky místo výpustky, x místo ×, spojovník místo mínusu.
- Předložka „v“ nebo „a“ na konci řádku v claimu, „5%“ ve významu pět procent, „01. 01. 2026“, „12.500 Kč“.
- Text do bloku na webu, centrovaný odstavec, dvojí odstavcový signál (mezera i odsazení).
- Pět velikostí, které jsou skoro stejné; tučné jako jediný nástroj hierarchie.
- Kurzíva nebo barva na jednom slově titulku jako „ozvláštnění“ (skill).
- Dvě podobná písma vedle sebe; třetí písmo „na popisky“.
- Manuál bez záložních písem: klient pak sází v Calibri na vlastní pěst.
- Návrh v písmu, na které klient nemá rozpočet; licence řešená až po schválení.

## 18. Kontrolní seznam
- [ ] Písmo prošlo testem celé češtiny a jazyků klienta ve finální velikosti (řetězce z `lettering.md`)
- [ ] Licence pokrývá všechna použití a vlastní ji klient; cena známá před prezentací
- [ ] Max dvě rodiny, role pojmenované, žádné míchání v řádku
- [ ] Škála pro každé médium, tokeny podle rolí, optické velikosti využité
- [ ] Text: délka řádku 55 až 75 znaků, proklad 1,4 až 1,6, zarovnání doleva (web), bez vdov a sirotků
- [ ] Česká pravidla: uvozovky „ “, nezlomitelné mezery (předložky, čísla a jednotky, datum, s. r. o.), desetinná čárka, mezery v tisících, správný typ pomlčky u klienta, rozsahy slovy u Kuby
- [ ] Tabulkové číslice u cen, tabulek a dat
- [ ] Malý text: výška x změřená, na potravinovém obalu aspoň 1,2 mm (0,9 mm pod 80 cm²)
- [ ] Inverzní a malý text o řez silnější, jedna barva v tisku
- [ ] Web: WOFF2, subset s latin-ext, `font-display`, fallback se `size-adjust`, obsah přežije SC 1.4.12
- [ ] Záložní písma pro Office a e-mail v manuálu i šablonách
- [ ] Kontrola na finálním médiu: tisk, telefon, regál, video po exportu
- [ ] Nic z AI defaultního seznamu bez napsaného důvodu

## 19. Reference a kde hledat
- **Knihy:** Bringhurst, The Elements of Typographic Style (principy, sazba, interpunkce); Butterick, Practical Typography (zdarma online, praktické hodnoty); Lupton, Thinking with Type (systém, škála, mřížka; thinkingwithtype.com); Hochuli, Detail in Typography (mezery, slovo, řádek); Tschichold, The Form of the Book (kniha a proporce); Spiekermann, Stop Stealing Sheep (jak písmo funguje v praxi).
- **Online:** Google Fonts Knowledge (výběr, párování, variabilní písma, glosář); Fonts In Use (jak značky písma skutečně používají, hledat i podle kategorie a země, fontsinuse.com); Typewolf (trendy a páry, brát jako přehled toho, čeho je hodně, ne jako doporučení); web.dev (webfonty a výkon); Readability Matters a Readability Consortium (výzkum čitelnosti).
- **Čeština:** Internetová jazyková příručka ÚJČ (prirucka.ujc.cas.cz); ČSN 01 6910:2014 (koupit přes ÚNMZ, jinak výtahy univerzit v zdrojích); Typo.cz a projekt Diacritics Filipa Blažka (diakritika).
- **České a české okolí písmolijny** (silná čeština z principu, vhodné i na custom úpravy; rodiny podle Fonts In Use, Adobe Fonts, Devroye a webů písmolijen, katalogy úplné nejsou):
  - Suitcase Type Foundry (Tomáš Brousil, Praha, od 2003, jeden člověk): retail i custom, velké textové systémy. Tabac a Tabac Big (ostrá antikva, kontrastní display), RePublic, Atrament, Kulturista, Purista, Nudista, Magion, Monopol, Katarine, Idealista, Bistro Script. Na korporát, editorial, obal. suitcasetype.com [důkaz]
  - Briefcase Type Foundry (Praha, odnož Suitcase): vydává písma českých autorů, kteří nechtějí vlastní písmolijnu, a oživuje českou typografickou historii. BC Novatica (původně pro TV Nova 2007, volná od 2014), BC Alphapipe (Radek Sidun, geometrický grotesk), BC Liguria (Jan , 2014), BC Falster Grotesk, BC Mikser, BC Unciala Grand. Web přes Adobe Fonts nebo Fonts In Use. [důkaz]
  - Displaay (Martin Vácha, Praha, od 2014 nebo 2016, zdroje se liší; vede s Danielem Quiskem): Reckless (antikva, diplomová práce 2014), Jokker (hravý grotesk, 7 řezů), Season (2024, plynule mezi antikvou a groteskem, Season Sans, Serif, Mix), Hellix, Bagoss; dál Lazzer, Greed, Avantt, Azeret Mono. Současný brand a web, retail i custom. displaay.net [důkaz]
  - Heavyweight (Filip Matějíček a Jan Horčík, Praha, od 2013 nebo 2014): písma vznikají pro konkrétní projekty. Pano (2016, velmi široký grotesk, původně logotyp značky závodních kol, 3 řezy s kurzívami), Topol, Gletscher. Expresivní display, kultura, móda. Web heavyweight-type.com (adresu ověřit). [důkaz]
  - Rosetta (Brno, od 2011, David Březina, José Scaglione, Veronika Burian): vícepísmové systémy (latinka, řečtina, cyrilice, indická, arabská, arménská písma). Skolar a Skolar Sans, Adapter, Handjet (variabilní, 23 elementárních tvarů), Aisha a Nassim (Titus Nemeth), Arek; Yrsa a Rasa zdarma na Google Fonts. Nejlepší volba, když značka potřebuje víc písem než latinku. rosettatype.com [důkaz]
  - TypeTogether (Veronika Burian a José Scaglione, od 2006, vedená z Prahy, tým po světě): textová písma pro editorial a značky. Bree, Adelle, Karmina, Ronnia, Maiola, Tablet Gothic; Literata a Abril Fatface zdarma na Google Fonts. type-together.com [důkaz]
  - Storm Type Foundry (František Štorm, Praha, od 1993): klasická i současná česká písma, vzor kvalitních akcentů (`lettering.md`). Jannon, Baskerville Original a Baskerville Neo, Splendid Quartett, Anselm, Carot, Beletria. Kniha, kultura, instituce, revivaly. stormtype.com [důkaz]
  - Florian Karsten Typefaces (Brno): FK Grotesk (2018) a FK Grotesk Mono, FK Roman (2019, variabilní s osami wght a opsz), FK Display, FK Raster Grotesk; autor Space Grotesk (Google Fonts, na AI seznamu). Současné grotesky pro web a kulturu. fonts.floriankarsten.com [důkaz]
  - Superior Type (Vojtěch Říha, Praha): lettering a písma inspirovaná nápisy na českých hřbitovech. (v) design (Vít Šmejkal, Praha, od 2006). Petra-D Type Foundry (Petra Dočekalová, od 2025, distribuce přes Type Network). Katalogy jsem neprošel. [důkaz pro existenci]
  - Pozor: **Tokotype není česká**, je to indonéská písmolijna (Gumpita Rahayu); jejím nejznámějším písmem je Plus Jakarta Sans, které je na AI defaultním seznamu. [důkaz]
- **Slovensko a Polsko**
  - Typotheque (Peter Biľak, rodák ze Slovenska, sídlo Haag, od 1999, začátky s bratislavským ui42): Fedra, Lava, Zilla Slab (pro Mozillu, zdarma); špičková vícepísmová podpora. Biľak spoluzakládal i Indian Type Foundry (provozuje Fontshare). typotheque.com [důkaz]
  - Capitalics (Varšava, uváděná jako první polská nezávislá písmolijna; spoluzakladatel Borutta, Designer of the Year 2019 Polish Graphic Awards a spoluautor indexu Typoteka). Maciotype (Maciej Grabowski, Krakov). Polská písma mají ą ę ł ś ź, čeština tím není zaručená, testovat. Rodiny jsem neověřoval. [důkaz pro existenci]
  - Přehledy: luc.devroye.org/czechia.html a poland.html, typoteka.pl (historie polského písma).
- **Kontrola znakové sady:** specimen a seznam znaků písmolijny, FontDrop nebo Wakamai Fondue (co font obsahuje, OpenType funkce), test v cílové aplikaci.

## Neověřeno a otevřené
- Text ČSN 01 6910:2014 jsem nečetl, jen výtahy; detaily výpustky, času a pomlčky na začátku řádku ověřit v IJP nebo normě.
- Pravidlo opakování spojovníku při dělení podle paměti a praxe, v IJP neověřeno.
- Minima pro tisk (§10) jsou z návodů tiskáren a směrnic RNIB, ne z normy; vzdálenost řeší `velikost-a-mnozstvi-informaci.md`. DIN 1450 (tabulka velikostí podle vzdálenosti) je placená, nečtena.
- Aktuální stav schválení Clearview u FHWA neověřen. Logo podmínky českých písmolijen viz `lettering.md` (neověřeno).
- Material 3: ověřeny jen display large 57/64, headline large 32/40, body large 16/24 a velikosti title large 22, body medium 14, label small 11; zbytek a dotyková plocha 48 dp z paměti. Refactoring UI a Utopia jen z výtahů vyhledávání (weby nedostupné).
- Čeština Fontshare, Velvetyne, Collletttivo a retail písem ze sekce 19 neověřena; Google Fonts ověřeny jen na přítomnost znaků, ne na kvalitu akcentů.
- Open Foundry a podmínky Adobe Fonts neověřeny; Lazzer, Greed, Avantt (Displaay) a adresa heavyweight-type.com nepotvrzeny novým zdrojem.
- Rozpor se skillem (UI): skill drží sekundární text od 13 px a body 17 až 19 px; Material a Apple jdou v hustém aplikačním UI na 11 až 14. Skill platí pro brand a web, pro aplikační UI zatím nerozhodnuto. Proklad: skill 1,45 až 1,6, Butterick pro tisk 1,2 až 1,45, Refactoring UI u širokých odstavců až 2.

## Zdroje

- Principy: Robert Bringhurst, The Elements of Typographic Style (Hartley & Marks, 4. vyd. 2012; citace „Typography exists to honor content“ a „The typographer's one essential task is to interpret and communicate the text“ podle https://www.viget.com/articles/typography-must-honor-content/)
- Matthew Butterick, Practical Typography (https://practicaltypography.com/summary-of-key-rules.html, https://practicaltypography.com/line-length.html)
- Jan Tschichold, Die neue Typographie (1928) a The Form of the Book; Jost Hochuli, Detail in Typography (Hyphen Press); Ellen Lupton, Thinking with Type (https://thinkingwithtype.com); Erik Spiekermann, Stop Stealing Sheep & Find Out How Type Works (knihy, čerpáno z obecné znalosti, ne z textu).
- Párování: Google Fonts Knowledge, Choosing type a Pairing typefaces within a family or superfamily (https://fonts.google.com/knowledge/choosing_type, https://fonts.google.com/knowledge/choosing_type/pairing_typefaces_within_a_family_superfamily, https://fonts.google.com/knowledge/choosing_type/pairing_typefaces_based_on_their_construction_using_the_font_matrix).
- Čeština: ČSN 01 6910:2014 (text normy jsem nečetl, jen výukové výtahy: https://is.muni.cz/el/phil/jaro2013/HIB0241/Strucna-pravidla-hladke-sazby.pdf, https://digitalizace.rvp.cz/files/npi-typografie-digi-web.pdf, https://www.rtsoft.cz/wp-content/uploads/2021/10/Typografický-tahák-RTsoft.pdf, https://dl1.cuni.cz/mod/resource/view.php?id=364968); Internetová jazyková příručka ÚJČ AV ČR (https://prirucka.ujc.cas.cz); Živa, Pomlčka a spojovník (https://www.ziva.avcr.cz/files/ziva/pdf/pomlcka-a-spojovnik.pdf).
- Čitelnost: Legge a Bigelow 2011, Does print size matter for reading?, Journal of Vision 11(5):8 (https://pmc.ncbi.nlm.nih.gov/articles/PMC3428264); Dyson a Kipping 1998, Visible Language (https://journals.uc.edu/index.php/vl/article/view/5671) a Dyson, Line length revisited; Wallace a kol. 2022, Towards Individuated Reading Experiences, ACM TOCHI, doi 10.1145/3502222 (https://jeffhuang.com/papers/Readability_TOCHI22.pdf); Beier a Larson 2013, Information Design Journal 20(1) (https://microsoft.com/en-us/research/uploads/prod/2021/06/Beier-Larson-2013-how-does-typeface-familiarity-affect-reading-performance-and-reader-preference.pdf); Arditi a Cho 2005, Vision Research 45(23) (podle review https://pmc.ncbi.nlm.nih.gov/articles/PMC4612630); Wery a Diliberto 2017, Annals of Dyslexia (https://pmc.ncbi.nlm.nih.gov/articles/PMC5629233); Reimer, Mehler a kol. 2014, MIT AgeLab, humanist vs. square grotesque (https://news.mit.edu/2012/agelab-automobile-dashboard-fonts-1005, https://pmc.ncbi.nlm.nih.gov/articles/PMC5213401); Clearview: Garvey a kol., Penn State (https://www.mautc.psu.edu/docs/PSU-2013-02.pdf), TxDOT 0-4984 (https://library.ctr.utexas.edu/hostedPDFs/tti/0-4984-1.pdf), https://en.wikipedia.org/wiki/Clearview_(typeface).
- Přístupnost: WCAG 2.2, Understanding SC 1.4.12 Text Spacing (https://www.w3.org/WAI/WCAG22/Understanding/text-spacing).
- Obal: Nařízení (EU) 1169/2011, čl. 13 a příloha IV (https://food.ec.europa.eu/food-safety/labelling-and-nutrition/food-information-consumers-legislation/language-and-presentation-food-information_en, https://europa.eu/youreurope/business/product-rules-compliance/food/labelling-rules/).
- Variabilní písma a web: web.dev, Variable fonts a Reduce web font size (https://web.dev/articles/variable-fonts, https://web.dev/articles/reduce-webfont-size); Cloud Four, Get More For Less With Variable Fonts (https://cloudfour.com/?p=5611); Adobe Community, Variable fonts are massive file sizes (https://community.adobe.com/questions-438/variable-fonts-are-massive-file-sizes-738538).
- Písmolijny: https://www.suitcasetype.com/about, https://fonts.adobe.com/foundries/briefcase-type, https://displaay.net/about, https://fontsinuse.com/foundry/1577/heavyweight, https://luc.devroye.org/czechia.html (Rosetta), https://tokotype.com/about.
- Klasifikace: https://www.atypi.org/atypi-de-adopts-vox-atypi-typeface-classification, https://blazetype.eu/blog/voxatyp-i, https://blazetype.eu/blog/history-of-type-classification.
- Stavba bloků a UI: Apple HIG Typography (https://developer.apple.com/design/human-interface-guidelines/typography, tabulky Dynamic Type a prostrkání SF Pro čteny); Material 3 type scale podle Android Compose Typography (https://developer.android.com/reference/kotlin/androidx/compose/material3/Typography, m3.material.io nedostupné); Refactoring UI, Line-height is proportional (https://refactoringui.com/previews/line-height-is-proportional, jen výtah z vyhledávání); Every Layout, Axioms (https://every-layout.dev/rudiments/axioms/); Butterick, Line spacing (https://practicaltypography.com/line-spacing.html); Utopia (https://utopia.fyi/type/, https://utopia.fyi/blog/clamp/, npm utopia-core-scss a postcss-utopia, jen výtah z vyhledávání); Tim Brown, More Meaningful Typography, A List Apart 2011 (https://alistapart.com/article/more-meaningful-typography/); WCAG 2.2 SC 1.4.4.
- Free písma: Google Fonts Knowledge, Choosing reliable typefaces (https://fonts.google.com/knowledge/choosing_type/choosing_reliable_typefaces); metadata rodin z https://github.com/google/fonts; test češtiny přes Google Fonts CSS API s parametrem text a kontrolou cmap (28. 11. 2026); ITF, Introducing Fontshare (https://www.indiantypefoundry.com/news/introducing-fontshare); Velvetyne FAQ a Libre Friends (https://velvetyne.fr/about/faq/, https://velvetyne.fr/velvetyne-libre-friends); Collletttivo (https://collletttivo.it/licensing).
- Písmolijny, doplněk: https://fonts.adobe.com/foundries/suitcase-type-foundry, https://typographica.org/typeface-reviews/bc-liguria, https://fontsinuse.com/foundry/2366/displaay-type-foundry, https://typewolf.com/pano, https://www.walkerart.org/reader/type-designers-qa-heavyweight/, https://fonts.adobe.com/foundries/rosetta, https://www.type-together.com/info, https://www.myfonts.com/foundry/Storm, https://fonts.floriankarsten.com/fk-grotesk, https://fontstand.com/news/foundry-profiles/superiortype-searching-for-the-perfect-curve, https://typenetwork.com/articles/petra-dočekalová-joins-type-network, https://en.wikipedia.org/wiki/Typotheque, https://www.myfonts.com/foundry/Borutta, https://luc.devroye.org/poland.html.
- Tisk a vzdálenost (doplněno 10. 12. 2026): Legge a Bigelow 2011 (https://legge.dl8.umn.edu/sites/legge.psych.umn.edu/files/2020-08/Legge%20Bigelow%202011%20Does%20size%20matter%20for%20reading%3F%20A%20review%20of%20findings%20from%20vision%20science%20and%20typography.pdf, čteno); RNIB clear print přes Sensory Trust (https://www.sensorytrust.org.uk/information/factsheets/access-information-print.html, čteno); minima tiskáren jen z výtahů vyhledávání (https://v2.4over4.com/guide/how-to-choose-and-set-up-fonts-for-printing, https://help.tradeprint.co.uk/hairlines, https://support.jukeboxprint.com/en/articles/4214205-what-is-the-smallest-font-size-i-should-use); USSC 2018 (https://usscfoundation.org/wp-content/uploads/2018/03/USSC-Guideline-Standards-for-On-Premise-Signs-2018.pdf, čteno).
