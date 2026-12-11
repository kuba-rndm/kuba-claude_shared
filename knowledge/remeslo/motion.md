---
tema: Motion ve značce (motion identita, animace loga, kinetická typografie, web, sociální sítě, AI video)
zdroj: viz Zdroje na konci
jistota: "tokeny a čísla ze systémů vysoká (čteno ze zdrojových balíčků); spring modely (Apple, Motion, React Spring, Material) vysoká; výpočty BPM a snímků vysoká; přístupnost vysoká; rytmus, stagger a mapování osobnost → pohyb a křivky střední až nízká (praxe a hypotéza); sociální sítě a AI video střední až nízká (sekundární a dodavatelské zdroje)"
aktualizovano: 2026-12-07
---

# Motion ve značce

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Animace loga na web (intro, hover, loader) | §2 Principy, §3c Tabulka křivek, §3f Délky, §4 Animace loga, §6 Web a scroll, §11 Kontrolní seznam |
| Motion identita a kapitola pohybu v manuálu | §2 Principy, §3i Easing podle osobnosti, §3h Rytmus, §4 Motion identita, §9 Výstupy |
| Animovaný post, Reels nebo Stories | §7 Sociální sítě, §5 Kinetická typografie; formáty a bezpečné zóny v `socialni-site.md` |
| Kinetická typografie, explainer | §5 Kinetická typografie, §3g Časování, §3h Rytmus |
| Animace na webu (vstupy sekcí, scroll, reduced motion) | §3f Délky, §6 Web a scroll, skill `designing-visuals` (Motion) |
| AI video (Kling, Seedance) do kampaně | §8 AI video, §10 Typické chyby |
| Export a předání videa | §9 Nástroje a výstupy, §11 Kontrolní seznam |
| Ladění křivky nebo springu | §3a až §3e, §3j Chyby v easingu |

Navazuje na: `designing-visuals` (sekce Motion, pravidla pro web), `knowledge/branding/motion-explainer.md` (kinetická typo, Kubův feedback), `knowledge/nastroje/Motion/Remotion skills.md` (nástroj), `knowledge/claude-workflow/nastroje-a-prostredi.md` (render do MP4). Tady nic z toho neopakuju, jen odkazuju.

## 1 Kdy a proč pohyb ve značce

- **Motion je část identity, ne efekt.** Studia stavějí třívrstvý systém: principy odvozené ze strategie → chování (pár pojmenovaných pohybů) → pravidla použití. Koto u Faculty: principy "balanced, straightforward, bright". Vucko u Etsy: tři chování (Blooming, Responsive, Dimension) a zásada "functional by default, expressive when earned". [praxe]
- **Animace loga není motion identita.** Logo sting je jeden výstup; identita je jazyk, který říká, proč a jak se značka hýbe všude (typo, layout, přechody, UI). [praxe]
- **Kinetická identita** (Mitch Paone, DIA): pohyb je organizační princip systému, statika je "zmrazený snímek". DIA u SMLXL začali v pohybu a ke statice se vrátili. Hodí se, když značka žije hlavně na obrazovce. [praxe]
- **Kdy pohyb do zakázky patří:** značka žije na obrazovkách (app, web, sociální sítě, eventy, vysílání), produkt je služba nebo proces (pohyb vysvětlí, co statika ne), nebo je pohyb přímo idea (proměna, růst, rytmus). Jinak stačí 3 až 5 pravidel v manuálu ("motion jen když značka hýbe", `identita-craft.md`). [praxe]
- **Apple HIG:** pohyb přidávat účelně, nikdy jako jediný nosič informace; nadbytečná animace rozptyluje a může vadit fyzicky. [důkaz, oficiální guideline]

## 2 Motion principy: z osobnosti značky k pohybu

Postup [praxe]:
1. Vzít 3 až 4 přívlastky z brand platformy. Pro každý napsat jednu větu "jak se hýbe" a jednu "jak se nehýbe" (stejně jako voice "jsme X, ne Y").
2. Pojmenovat 2 až 4 chování (slovesa): "rozvine se", "zaklapne", "proteče". Každé chování = jedna křivka, jedno tempo, jeden směr. Přesné termíny: skill `animation-vocabulary` (emilkowalski/skills).
3. Odvodit z konstrukce loga nebo signature device (mřížka, řez, tah, tvar). Pohyb, který z ní nevychází, je cizí.
4. Ověřit na třech kontextech: logo, titulek, přechod mezi scénami. Když chování nefunguje na všech třech, není to systém.

Mapování (výchozí bod k ladění, ne pravidlo) [praxe až hypotéza]:

| Osobnost | Tempo | Křivka | Charakter |
|---|---|---|---|
| Klidná, prémiová | 400 až 700 ms, málo událostí | Carbon expressive, Fluent easyEase; bez překmitu | prolínačky, pomalý posun, maska, hodně stání |
| Přesná, technická, B2B | 150 až 250 ms | Carbon productive, Material standard | pohyb po mřížce, ostré masky, zaklapnutí, žádná rotace |
| Hravá, přátelská | 250 až 450 ms | spring s malým překmitem (bounce 0,2 až 0,3) | přetažení a dosednutí, mírný squash, změna měřítka |
| Energická, sportovní | nástup rychlý (100 až 200 ms), dojezd delší | Material emphasized decelerate, Polaris ease-out | střihy do rytmu, motion blur, velké posuny |
| Lidská, řemeslná | animace "na dvojky" (12 snímků za s) | ruční, nepravidelná | chvění tahu (boil), ručně kreslený pohyb |
| Instituce, autorita | málo pohybu, dlouhé stání | standard, symetrická | stírání (wipe), typografie stojí, pohyb jen v obsahu |

- Jedna značka mívá dva režimy, jako Carbon (produktivní a expresivní): produktivní pro UI a opakované věci, expresivní pro hero momenty, logo a kampaň. Zapsat do manuálu, kdy který. [důkaz, Carbon spec]
- Konkrétní křivky, springy, délky, stagger a tempo pro každou osobnost: sekce 3i.

## 3 Časování a easing: čísla

Easing, délka a rytmus rozhodují o charakteru pohybu víc než to, co se hýbe. Pořadí práce: rytmus celku (3h) → délky (3f) → křivky (3a až 3d) nebo springy (3e) → detail snímek po snímku (3g).

### 3a Co je easing a jak číst křivku

- **Easing = průběh hodnoty v čase.** Osa x je čas (0 až 1), osa y postup (0 až 1). Strmost křivky v daném místě je rychlost. Lineární = stálá rychlost; ease-out = strmá na začátku, plochá na konci (brzdí). [důkaz, definice v CSS a Penner]
- **cubic-bezier(x1, y1, x2, y2):** body P0 (0, 0) a P3 (1, 1) jsou pevné, P1 řídí rozjezd, P2 dojezd. x musí být 0 až 1, y smí ven (y nad 1 = překmit, pod 0 = couvnutí, rodina back). [důkaz, CSS Easing spec]
- **Jak číst čísla** (vlastnost Bézierovy křivky) [důkaz, matematika]:
  - počáteční rychlost ≈ y1 ÷ x1 krát průměrná: easeOutExpo (0.16, 1, …) startuje zhruba 6krát rychleji, Material emphasized decelerate (0.05, 0.7, …) zhruba 14krát;
  - koncová rychlost ≈ (1 − y2) ÷ (1 − x2): y2 = 1 znamená měkké dosednutí na nulu; Carbon productive má y2 = 0,9, takže dojede se zbytkem rychlosti (asi 16 % průměru) a "zaklapne". Proto působí věcně, expressive (y2 = 1) měkce.
- **Value graph vs. speed graph:** value graph je křivka výše (kde objekt je), speed graph je její derivace (jak rychle jede). Ease-out ve speed graphu = vrchol vlevo, pád k nule vpravo; plocha pod křivkou = ujetá dráha. [důkaz; School of Motion, Adobe help]
- **Proč tak, ne jinak** [praxe, shoda Material, Carbon, Fluent, Kowalski, Val Head]:
  - **Vstup ease-out:** reaguje hned (rychlý start působí pohotově) a dosedne do klidu tam, kam má jít pozornost.
  - **Výstup ease-in:** rozjede se a odchází v plné rychlosti; konec už nikdo sledovat nemusí. Kratší než vstup.
  - **Pohyb po ploše ease-in-out:** začátek i konec jsou vidět, objekt se rozjede z klidu a do klidu dojede.
  - **Lineárně:** smyčky, rotace, marquee, progres, kamera s motion blur, data v čase. Jinde působí mechanicky.
- **Asymetrie je výchozí:** rychlý start, dlouhé dosednutí (0.16, 1, 0.3, 1; 0.22, 1, 0.36, 1). Material emphasized je dokonce složená křivka: za první šestinu času urazí 40 % dráhy, zbytek dosedá (path `M 0,0 C 0.05,0 0.133,0.06 0.167,0.4 C 0.208,0.82 0.25,1 1,1`). Symetrický ease-in-out sine je bezpečný, ale generický. [důkaz pro hodnoty Material; praxe pro úsudek]

### 3b Rodiny křivek (Robert Penner) a co sdělují

Penner sepsal rovnice v knize Programming Macromedia Flash MX (2002, kap. 7, kód s copyrightem 2001, BSD licence); z nich vychází easings.net, GSAP, jQuery a většina nástrojů. Každá rodina má In, Out a InOut. [důkaz, zdroj rovnic]

| Rodina | Matematika (tvar In) | Charakter | Kdy |
|---|---|---|---|
| Sine | čtvrt sinusovky | nejjemnější, téměř lineární | prolínačky, pomalé drifty, klidné značky |
| Quad | t² | mírná | drobné UI, barva, průhlednost |
| Cubic | t³ | střední, univerzální | výchozí pro většinu pohybů |
| Quart, Quint | t⁴, t⁵ | výrazná, dlouhé dosednutí | prémiové nástupy, velké plochy, titulky |
| Expo | 2^(10(t−1)) | nejostřejší start, skoro "vystřelí" | energické vstupy, hero, logo hit |
| Circ | 1 − √(1 − t²) | tvrdé zabrzdění na konci | mechanické, technické dojezdy |
| Back | překmit asi 10 % (Pennerova konstanta s = 1,70158) | přetáhne a vrátí se | hravé značky, dosednutí ikon; pozor na kýč |
| Elastic | tlumená sinusovka | pružina, několik kmitů | jen jako idea (hra, děti); v UI skoro nikdy |
| Bounce | odrazy míčku | fyzikální gag | jen když jde o odraz; jinak AI slop (sekce 10) |

- Elastic a bounce nejdou zapsat jako cubic-bezier. Na webu přes CSS `linear()` (body křivky, podpora Chrome 113, Firefox 112, Safari 17.2, Baseline od prosince 2023) nebo spring v JS. [důkaz, MDN a Chrome docs]

### 3c Referenční tabulka křivek

[důkaz: hodnoty čtené ze zdrojových balíčků, viz Zdroje na konci; Penner podle easings.net v aproximaci postcss-easings 4.0.0]

| Název | cubic-bezier | Použití |
|---|---|---|
| CSS ease (výchozí v prohlížeči) | 0.25, 0.1, 0.25, 1 | nic; znamená "nikdo nerozhodl" |
| Material 3 standard | 0.2, 0, 0, 1 | utilitní pohyb po ploše |
| Material 3 standard decelerate / accelerate | 0, 0, 0, 1 / 0.3, 0, 1, 1 | utilitní vstup / výstup |
| Material 3 emphasized decelerate | 0.05, 0.7, 0.1, 1 | výrazný vstup (M3 výchozí) |
| Material 3 emphasized accelerate | 0.3, 0, 0.8, 0.15 | výrazný výstup |
| Carbon productive standard / vstup / výstup | 0.2, 0, 0.38, 0.9 / 0, 0, 0.38, 0.9 / 0.2, 0, 1, 0.9 | UI, opakované věci, "zaklapnutí" |
| Carbon expressive standard / vstup / výstup | 0.4, 0.14, 0.3, 1 / 0, 0, 0.3, 1 / 0.4, 0.14, 1, 1 | hero momenty, upozornění |
| Fluent easyEase / easyEaseMax | 0.33, 0, 0.67, 1 / 0.8, 0, 0.2, 1 | měkký pohyb / dramatický přesun |
| Fluent decelerateMax / accelerateMax | 0.1, 0.9, 0.2, 1 / 0.9, 0.1, 1, 0.2 | silný příjezd / silný odjezd |
| Polaris ease-out | 0.19, 0.91, 0.38, 1 | obecný vstup |
| easeOutCubic | 0.33, 1, 0.68, 1 | univerzální vstup |
| easeOutQuint | 0.22, 1, 0.36, 1 | dlouhé prémiové dosednutí |
| easeOutExpo | 0.16, 1, 0.3, 1 | energický vstup; výchozí příjezd v `designing-visuals` |
| easeInOutCubic / easeInOutQuart | 0.65, 0, 0.35, 1 / 0.76, 0, 0.24, 1 | přesun po ploše, přechod scén |
| easeInOutSine | 0.37, 0, 0.63, 1 | klidné prolínačky, drift |
| easeOutBack / easeInOutBack | 0.34, 1.56, 0.64, 1 / 0.68, −0.6, 0.32, 1.6 | překmit pro hravé značky |
| Emil Kowalski: silný ease-out, plocha, šuplík | 0.23, 1, 0.32, 1 / 0.77, 0, 0.175, 1 / 0.32, 0.72, 0, 1 | [praxe] web a UI |

- Apple cubic-bezier tokeny nepublikuje; od iOS 17 je ve SwiftUI výchozí animace spring (3e). [důkaz, WWDC23]
- Material doporučuje párovat křivku s délkou; sekundární tabulka (nečteno přímo na m3.material.io): emphasized 500 ms, emphasized decelerate 400, emphasized accelerate 200, standard 300, standard decelerate 250, standard accelerate 200. [střední]

### 3d Vlastní křivka a graph editor

- **Začít od pojmenované křivky** z 3c, měnit jedno táhlo naráz, porovnávat A/B vedle sebe v reálné rychlosti a zpomaleně. Nevymýšlet od nuly (easing.dev, easings.co, cubic-bezier.com). [praxe, Kowalski]
- **Ladění táhel:** delší vodorovné táhlo u P2 = delší dosednutí (prémiovější, ale líné, když přeženu). Strmější P1 = svižnější start. y nad 1 = překmit; pro větší objekty méně. [praxe]
- **After Effects** [praxe; názvy funkcí důkaz, Adobe help]:
  - Easy Ease F9, Easy Ease In Shift+F9, Easy Ease Out Cmd/Ctrl+Shift+F9. Výchozí Easy Ease = rychlost 0 a influence 33,33 % (neověřeno v dokumentaci, ověř v Keyframe Velocity). To je jen startovní bod, ne hotový easing.
  - Keyframe Velocity (Cmd/Ctrl+Shift+K nebo Alt dvojklik na klíč): influence 0 až 100 % = jak dlouho se rychlost blíží cílové hodnotě. Silný příjezd: influence na cílovém klíči 70 až 90 %, na výjezdu 0 až 30 %. [praxe, ověř okem]
  - **Speed graph** na načasování pozice a měřítka (vidím, kde je rychlost nejvyšší); **value graph** na překmit, rotaci, time remap a když potřebuju přidat klíč. Pozici rozdělit na X a Y (Separate Dimensions), jinak value graph nejde rozumně upravit.
  - Převod cubic-bezier do AE ručně jen přibližně (influence ≈ x1 × 100 na výjezdu a (1 − x2) × 100 na příjezdu); přesně přes plugin (Flow, Ease Copy) nebo naopak exportem do CSS. [hypotéza pro vzorec; ověř na grafu]
- **Figma, Rive, Jitter:** vlastní bezier i spring v prototypu; před předáním zapsat čísla do tokenů, ne "jako ve Figmě". [praxe]

### 3e Spring fyzika

- **Parametry:** stiffness (tuhost, jak silně táhne k cíli, tedy rychlost), damping (tlumení, jak rychle zmizí kmity), mass (setrvačnost, těžší = líněji). Poměr tlumení ζ = damping ÷ (2 × √(stiffness × mass)): ζ pod 1 překmitne, ζ = 1 kriticky tlumený (nejrychlejší dojezd bez překmitu), nad 1 přetlumený (plíživý). [důkaz, fyzika tlumeného oscilátoru; Josh Comeau a Maxime Heckel to vysvětlují pro designéry]
- **Apple (WWDC23 Animate with springs):** místo tří čísel dvě: **duration** (vnímaná délka, stabilní, i když se mění bounce) a **bounce** (−1 až 1; 0 kriticky tlumený, nad 0 překmit, pod 0 přetlumený). Settling duration (kdy se pohyb fakt zastaví) je delší a nepředvídatelná: na ni nečekat, další krok spouštět podle vnímané délky. [důkaz, přepis přednášky]
  - Převod: mass = 1, stiffness = (2π ÷ duration)², damping = 4π × (1 − bounce) ÷ duration (pro bounce ≥ 0). Příklad duration 0,5 a bounce 0,2: stiffness asi 158, damping asi 20. [důkaz pro vzorec stiffness; damping odvozen z ζ = 1 − bounce, shodně s kódem Motion, přepis Apple je zde zkomolený]
  - Apple: když nevíš, bounce 0 (univerzální); 0,15 skoro necítit; 0,3 už znatelně pruží; nad 0,4 je na UI přehnané. Presety `.smooth` (bez odrazu), `.snappy` (malý odraz), `.bouncy` (větší). [důkaz]
- **Motion (Framer Motion), motion-dom 14.14.0:** fyzikální výchozí stiffness 100, damping 10, mass 1 (ζ = 0,5, tedy dost pružné); režim podle času: duration 800 ms a bounce 0,3; `visualDuration` (výchozí 0,3 s) = čas, kdy pohyb vizuálně dorazí, a doznívání jde navíc. Bounce převádí na ζ = 1 − bounce "jako SwiftUI". Kowalski: `{ type: "spring", duration: 0.5, bounce: 0.2 }`. [důkaz, zdrojový kód; praxe Kowalski]
- **React Spring presety** (tension = stiffness, friction = damping, mass 1) [důkaz, @react-spring/core 10.1.2; ζ dopočteno]: default 170/26 (ζ 1,0), gentle 120/14 (0,64), wobbly 180/12 (0,45), stiff 210/20 (0,69), slow 280/60 (1,8), molasses 280/120 (3,6).
- **Material 3** [důkaz, material-components-android]: rychlost springu podle velikosti nebo dráhy: fast pro malé prvky (přepínač, tlačítko), default pro to, co kryje část obrazovky (šuplík, bottom sheet), slow pro celou obrazovku. Prostorové springy ζ 0,9, stiffness 1400 / 700 / 300 (vnímaná délka podle Apple vzorce asi 170 / 240 / 360 ms, odvozeno); efekty (barva, průhlednost) ζ 1, stiffness 3800 / 1600 / 800, nikdy nepřekmitnou. Jeden prvek může mít dva springy: tvar spatial, barva effects.
- **Kdy spring vyhrává** [důkaz pro přerušení, Apple; praxe ostatní]: gesta (spring převezme rychlost prstu), přerušení a změna cíle uprostřed (zachová rychlost, křivka začne od nuly a cukne), fyzické objekty (karty, šuplíky), hravé a "živé" značky.
- **Kdy ne:** pevná časová osa (video na hudbu, logo sting, sekvence, kde musí sedět snímek), průhlednost a barva s překmitem, klidné, institucionální a luxusní značky s bounce nad 0, reduced motion. Ve videu spring dopočítat a dlouhý dozvuk oříznout. [praxe]
- **Rozsahy na start** [praxe, shoda Apple, Kowalski, Material]: UI a web bounce 0 až 0,15, duration 0,3 až 0,5 s; hravá značka bounce 0,2 až 0,3; nikdy nad 0,4. V jednotkách fyziky ζ 0,7 až 1 pro většinu, 0,5 až 0,7 jen hravé.

### 3f Délky: systémy, vzdálenost, vnímání

**Délky v systémech** [důkaz, čteno ze zdrojových tokenů]:
- Carbon: 70, 110, 150, 240, 400, 700 ms (fast 01 a 02 mikrointerakce, moderate výchozí a toast, slow velké rozbalení, 700 ms hero přechody a ztmavení pozadí).
- Material 3: 50 až 1000 ms v 16 krocích (short 50 až 200, medium 250 až 400, long 450 až 600, extra long 700 až 1000).
- Fluent 2: 50, 100, 150, 200, 250, 300, 400, 500 ms.
- Polaris: 0 až 500 ms po 50, plus 5000 ms (smyčky).

**Délka podle dráhy a velikosti:** větší dráha a větší plocha = delší čas, ale ne úměrně. IBM Motion počítá délku nelineárně: s rostoucí dráhou se prvek pohybuje o něco rychleji, aby vnímaná rychlost zůstala stejná, a velký prvek trochu zpomalí. Material totéž řeší výběrem rychlosti springu podle velikosti. Prakticky: když dráha vzroste 4krát, délka zhruba 1,5 až 2krát, ne 4krát. [důkaz pro princip, IBM a Material; praxe pro poměr]

**Vnímání** [důkaz, Nielsen 1993 podle Millera 1968; ostatní praxe]:
- Do 0,1 s působí odezva okamžitě (přímá manipulace); do 1 s zůstane tok myšlenky. Zpětná vazba na dotyk tedy musí začít do 100 ms, i když animace trvá déle.
- Val Head: UI animace začínat v rozsahu 200 až 500 ms a ladit okem; NN/g uvádí 100 až 500 ms podle složitosti a dráhy. [střední, přes vyhledávání]
- Přepočet na snímky: 1 snímek = 41,7 ms při 24 fps, 40 ms při 25, 33,3 ms při 30, 16,7 ms při 60. 200 ms = 5 snímků při 25 fps, 6 při 30; 300 ms = 7 až 8 při 25, 9 při 30.

**Pravidla** [praxe, shoda Kowalski, Material, Carbon, Owl-Listener]:
- Vstup ease-out (rychle začne, dojede), výstup ease-in a kratší než vstup (vstup 250, výstup 200 ms), pohyb po ploše ease-in-out, lineárně jen smyčky a progres.
- Nikdy ease-in na reakci na uživatele: působí líně.
- UI do 300 ms; modální okna a šuplíky do 500 ms. Stisk 100 až 160 ms, tooltip 125 až 200, rozbalovací menu 150 až 250.
- Stagger 30 až 80 ms mezi položkami, nerovnoměrně, celá sekvence do 500 až 700 ms. Web podle `designing-visuals`: 60 až 90 ms, posun 16 až 32 px. Detail v 3h.
- Větší plocha a delší dráha = delší čas. Brand video a logo sting nejsou UI: tam platí čas na přečtení a rytmus hudby, ne 300 ms.
- Nikdy z `scale(0)`: začít od 0,9 a výš s průhledností. Stisk tlačítka scale 0,95 až 0,98.
- Čím častěji to člověk vidí, tím méně animace: 100krát denně nic, desítkykrát minimum, občas standard, poprvé smí potěšit. [praxe, Kowalski; Apple HIG říká totéž obecně, důkaz]
- Ladit zpomaleně (2 až 5krát) a snímek po snímku. [praxe]

### 3g Časování a spacing z klasické animace

Základ: Disneyho 12 principů (Frank Thomas a Ollie Johnston, The Illusion of Life, 1981) a Richard Williams, The Animator's Survival Kit (kapitola "It's All in the Timing and the Spacing"). Pro UI je doplňuje Willenskomer (UX in Motion). [důkaz pro zdroje; aplikace na značku praxe]

- **Timing vs. spacing:** timing = kolik snímků pohyb trvá; spacing = jak daleko od sebe jsou jednotlivé fáze. Easing je spacing: fáze nahuštěné u klíče = zpomalení (Disney "slow in and slow out"). Spacing chart = čárky mezi klíči, které ukazují, kam padnou mezifáze (půlení směrem ke klíči = ease). V AE totéž ukáže motion path s tečkami snímků. [důkaz, Williams; praxe]
- **Na jedničky a na dvojky:** nová fáze každý snímek (ones) vs. každý druhý (twos, 12 fází za s při 24 fps). Williams animuje skoro vše na jedničky, rychlé pohyby a pohyb kamery vždy. Twos dávají ruční, řemeslný dojem; v AE přes Posterize Time nebo `posterizeTime(12)`. Nemíchat bez záměru. [důkaz pro Williamsovu praxi, sekundárně; praxe]
- **Hold a moving hold:** úplné zastavení v charakterní animaci "umře"; moving hold je stání s nepatrným pohybem. Ve značce: koncový snímek loga stojí, ale může 1 až 2 s driftovat o 1 až 2 % měřítka. Titulek stojí čistě. [praxe]
- **Anticipace:** malý pohyb opačným směrem před hlavním (stažení o 2 až 5 %, 3 až 6 snímků). Pro hravé a energické značky a logo hit; v UI skoro nikdy, protože zdržuje reakci. [praxe]
- **Překmit a dosednutí:** přejet cíl a vrátit se (back, spring). Překmit menší u velkých ploch; text a barva ne. [praxe; Material effects springy nepřekmitávají, důkaz]
- **Follow-through a overlapping action:** části se nezastaví naráz. Vedoucí prvek dosedne, navazující 2 až 4 snímky po něm. To je stagger na konci pohybu a nejlevnější způsob, jak pohyb oživit. [praxe]
- **Sekundární akce:** drobný doprovodný pohyb (stín, podtržení, ikona) podporuje hlavní a nekonkuruje mu. [praxe]
- **Oblouky:** přirozený pohyb jde po oblouku, přímka XY působí strojově. V AE zakřivit motion path; pro technické značky naopak přímka a mřížka. [praxe]
- **Squash and stretch:** zachovat objem. UI: stisk scale 0,95 až 0,98. Logo jen, když to konstrukce dovolí; wordmark se nedeformuje (sekce 4). [praxe]
- **Staging a exaggeration:** jedna věc naráz, zbytek stojí; přehánět jen to, co nese myšlenku. [důkaz, Disney principy; praxe]

## 3h Rytmus a choreografie

Rytmus = vzorec událostí a pauz v čase. Stejně jako v sazbě rozhoduje prázdné místo, tady rozhoduje stání. [praxe]

**Stagger a offset** [praxe, Kowalski, Willenskomer "offset and delay", Material; čísla nejsou ze studie]:
- Celková délka = (počet prvků − 1) × offset + délka jednoho. Příklad: 6 položek, offset 50 ms, délka 300 ms = 550 ms.
- Proč 30 až 80 ms: pod zhruba 30 ms to oko čte jako jeden pohyb, nad zhruba 100 ms jako samostatné události a celek se vleče. [hypotéza, praxe]
- Nad 5 až 7 prvků offset zkracovat, skupinovat (řádek, blok) nebo staggerovat jen to, co je vidět. Nerovnoměrný offset (zkracuje se) působí přirozeněji než stejný.
- Směr: v pořadí čtení, od místa doteku, od středu ven. Směr říká, odkud věc přišla.

**Choreografie a hierarchie** [praxe; Carbon a Material mají vlastní stránky o choreografii, nečteno]:
- Co se hne první, vede oko. Hlavní prvek první, podpůrné za ním; CTA a logo nikdy nečekají na dekoraci.
- Překryv: další pohyb začne, než předchozí doběhne (překryv 30 až 50 % délky) pro plynulost; čistě po sobě jen pro vyprávění krok za krokem.
- Jedna hlavní událost naráz. Když se hýbou dvě věci, jedna je výrazně menší nebo pomalejší.

**Opakování a variace** [praxe]: jedno chování se opakuje (rozpoznatelnost), mění se velikost, délka nebo směr (živost). Přízvuk = porušení vzorce (delší hold, větší pohyb, ticho). Bez opakování není systém, bez variace je to šablona.

**Tempo celku** [praxe]: hustota událostí za sekundu. Klidné video: jedna událost za 1 až 2 takty, dlouhé holdy. Energické: událost na každou dobu, střih na půldoby jen ve špičce. Tempo střídat: zrychlení k vrcholu (logo, sdělení), pak výdech.

**Hudba: doby na snímky** [důkaz pro výpočet]:
- Snímků na dobu = fps × 60 ÷ BPM. Takt 4/4 = 4 doby.

| BPM | 25 fps doba / takt | 30 fps doba / takt | 24 fps doba / takt |
|---|---|---|---|
| 120 | 12,5 / 50 snímků (2 s) | 15 / 60 | 12 / 48 |
| 100 | 15 / 60 (2,4 s) | 18 / 72 | 14,4 / 57,6 |
| 90 | 16,67 / 66,67 (2,67 s) | 20 / 80 | 16 / 64 |

- Necelá čísla: počítat polohu každé doby od začátku (doba n = round(n × fps × 60 ÷ BPM)), nezaokrouhlovat délku doby, jinak se střih rozjede s hudbou. V AE markery na vrstvě se zvukem (tapnout hvězdičkou na numerické klávesnici při přehrávání), pak klíče přichytit k markerům. [praxe]
- Celé snímky na dobu dávají BPM, které dělí fps × 60: při 25 fps 60, 75, 100, 125, 150; při 30 fps 60, 72, 75, 90, 100, 120, 150, 180; při 24 fps 60, 72, 80, 90, 96, 120, 144, 160, 180. Když jde vybrat hudbu, vybrat podle toho. [důkaz, výpočet]
- **Přízvuky:** velké události (logo, střih scény, hlavní titulek) na první dobu taktu, menší na 2 až 4. Na dobu má **dosednout** klíčová póza nebo přijít střih, ne začít pohyb. Mnoho střihačů stříhá 1 až 2 snímky před dobou, aby to působilo "na beat". [praxe, hypotéza; ověř na projektu]
- **Dýchání:** pauza a hold jsou součást rytmu. Před hlavním sdělením zpomalit nebo ztichnout, po něm nechat stát aspoň 1 takt.

**Smyčky pro sociální sítě** [praxe; délky hypotéza]:
- Délka v celých taktech: při 120 BPM 2 takty = 4 s, 4 takty = 8 s; při 100 BPM 2 takty = 4,8 s. Typicky 3 až 8 s.
- Bez švu: poslední snímek je jeden krok před prvním stavem, ne jeho kopie (dvakrát stejný snímek = zaškobrtnutí). Pohyb ve švu nesmí stát, pokud nestojí i jinde.
- Lineární nebo ease-in-out cyklus, nikdy ease-out do švu (zastaví se a cukne).

**Rytmus kinetické typografie** [důkaz pro rychlost čtení; praxe pro převod]:
- Brysbaert (2019, metaanalýza 190 studií): tiché čtení dospělých v angličtině průměrně 238 slov za minutu u odborného textu (asi 4 slova za s), běžný rozsah 175 až 300. Text v pohybu, který člověk nezná, se čte pomaleji.
- Titulkové normy Netflixu pro řadu evropských jazyků (slovenština, nizozemština, chorvatština): dospělí nejvýš 17 znaků za s, děti 13; titulek aspoň 5/6 s, nejvýš 7 s. Čeština nezjištěna, nejspíš podobně. [střední, přes vyhledávání]
- Převod: minimální stání řádku = počet znaků ÷ 17 s, nikdy pod 1 s; pro reklamu a nový pojem přidat rezervu. Řádek 34 znaků = aspoň 2 s. Pak kontrola nahlas (sekce 5).
- Slova přicházejí v rytmu řeči nebo hudby (slovo na dobu nebo půldobu), ne v pravidelném strojovém taktu, pokud to není idea.

## 3i Easing a rytmus podle osobnosti značky

Doplňuje tabulku v sekci 2 čísly. Hodnoty křivek jsou ze systémů (3c), přiřazení k osobnosti je výchozí bod k ladění. [hypotéza až praxe]

| Osobnost | Křivky | Spring | Délky (UI / video) | Stagger | Tempo a rytmus |
|---|---|---|---|---|---|
| Klidná | Carbon expressive (0.4, 0.14, 0.3, 1), easeInOutSine | bounce 0, duration 0,6 až 0,8 s | 400 až 700 ms / přechod 0,8 až 1,5 s | 80 až 120 ms nebo žádný | 60 až 90 BPM, událost za 1 až 2 takty, dlouhé holdy |
| Přesná | Carbon productive (0.2, 0, 0.38, 0.9), M3 standard (0.2, 0, 0, 1) | bounce 0, duration 0,25 až 0,35 s | 150 až 250 ms / 0,3 až 0,5 s | 20 až 40 ms, pravidelně | na dobu, po mřížce, ostré dojezdy (y2 pod 1) |
| Energická | easeOutExpo (0.16, 1, 0.3, 1), M3 emphasized decelerate | bounce 0,1 až 0,2, duration 0,3 až 0,4 s | nástup 100 až 200 ms / střih na každou dobu | 30 až 50 ms | 120 až 140 BPM, zrychlení k vrcholu, motion blur |
| Hravá | easeOutBack (0.34, 1.56, 0.64, 1) | bounce 0,2 až 0,35 (nad 0,4 nikdy) | 250 až 450 ms / 0,4 až 0,8 s | 40 až 70 ms, nepravidelně | anticipace, synkopa, překmit |
| Luxusní | easeOutQuint (0.22, 1, 0.36, 1), Fluent decelerateMax (0.1, 0.9, 0.2, 1) s delší délkou | bounce 0, duration 0,8 až 1,2 s | 600 až 1200 ms / přechod 1 až 2 s | 100 až 150 ms nebo jeden prvek | málo událostí, moving hold, ticho, žádný překmit |
| Technická | lineárně pro data a progres, Carbon productive, `steps()` pro psaní textu | ζ 1, žádný překmit | 100 až 200 ms / 0,2 až 0,4 s | 15 až 30 ms (znak, řádek) | strojová pravidelnost, mřížka, metronom |

- Dva režimy na značku (sekce 2): produktivní pro UI, expresivní pro hero; v obou stejná rodina křivek, jen jiná délka a amplituda. [důkaz, Carbon; IBM Motion: oba režimy se mají "cítit stejně"]

## 3j Chyby v easingu a rytmu, kontrolní seznam

**Typické chyby** [praxe; doplňuje sekci 10]:
- Lineárně všechno (stroj) nebo výchozí `ease` a Easy Ease všude (nikdo nerozhodl).
- Bounce, elastic a back jako dekorace, ne jako chování značky; překmit na barvě a průhlednosti.
- Stejná délka pro každou dráhu a velikost; velká plocha za 200 ms, ikona za 600 ms.
- Symetrický ease-in-out na vstupu (líný start); ease-out do švu smyčky.
- Stagger příliš dlouhý (offset přes 100 ms, celek přes 1 s v UI) nebo stejný pro 20 položek.
- Všechno se hýbe zároveň; nebo všechno postupně a nic nevede.
- Žádné holdy: text zmizí, než se přečte; logo nestojí.
- Ignorovaný beat: střihy a dosednutí mimo doby; smyčka, která není v celých taktech; zaokrouhlené doby, které se rozjedou.
- Spring s dlouhým dozvukem ve videu; čekání na settling duration v UI.

**Kontrolní seznam:**
- [ ] Každá křivka je pojmenovaná z tokenů (3c) a vím proč; vstup ease-out, výstup ease-in a kratší, přesun ease-in-out.
- [ ] Délka odpovídá dráze a velikosti; zpětná vazba začne do 100 ms.
- [ ] Spring: bounce 0 až 0,3 podle osobnosti, nikdy nad 0,4; barva a průhlednost bez překmitu.
- [ ] Stagger 30 až 80 ms (web 60 až 90), celek spočítaný, hlavní prvek první.
- [ ] Hudba: doby přepočtené na snímky od začátku, přízvuky na první dobu, smyčka v celých taktech.
- [ ] Holdy: každý text stojí aspoň znaky ÷ 17 s a nejméně 1 s; koncový snímek stojí.
- [ ] Zkontrolováno v speed graphu a zpomaleně; poslední snímek smyčky není kopie prvního.

## 4 Animace loga a motion identita

**Postup** [praxe]:
1. Rozebrat konstrukci loga: z čeho je postavené (tahy, moduly, řez, mřížka), co je jeho příběh. Pohyb má tuhle stavbu ukázat, ne zakrýt.
2. Kubův tah nebo seed první (skica pohybu, reference, rytmus), pak teprve AI nebo agent (`Remotion skills.md`, CLAUDE.md bod 5).
3. 3 až 5 principů a 2 až 4 chování (sekce 2), na jedné stránce.
4. Styleframes (klíčové snímky) a animatic (hrubé časování bez detailu) dřív než finální animace. Schvaluje se pohyb, ne render.
5. Varianty stingu: dlouhá (intro, outro), krátká (pre-roll, sociální sítě), smyčka, výstup, statický koncový snímek. Délky [hypotéza, ověř na projektu]: dlouhá 3 až 5 s, krátká 1 až 2 s, koncový snímek stojí aspoň 1 s.
6. Rozšíření do systému: typo, přechody, layouty pro video, ikony, data.
7. Motion manuál a knihovna.

**Motion manuál, obsah** [praxe; veřejný příklad: motion guide Australian Museum se šablonami pro Premiere a AE]:
- Principy (věta "jak se hýbe / jak ne") a chování s ukázkovými smyčkami.
- Tokeny: 4 až 6 délek, 3 až 5 křivek (cubic-bezier a spring), stagger, stejně pojmenované v AE, Figmě, Remotionu a CSS.
- Logo: všechny varianty, minimální velikost a doba, co se nikdy nedělá (deformace, rotace, rozpad do částic).
- Typografie v pohybu (sekce 5), přechody mezi scénami (2 až 3 povolené), layout pro video (bezpečné zóny, titulky, pozice loga).
- Zvuk: zvukové logo nebo pravidla hudby, pokud jsou. Pohyb a zvuk navrhovat spolu.
- Šablony: AE projekt nebo MOGRT, Remotion komponenty, Lottie nebo Rive pro web a app.
- Export specs (sekce 9), Do's and Don'ts (5 nejčastějších chyb), Known Gaps.
- Kontrola: ukázat chování na cizím obsahu (nový titulek, nová fotka). Když nedrží, systém ještě není.

## 5 Kinetická typografie

Kubova pravidla z explaineru platí (`motion-explainer.md`): žádné glitche a záblesky, čisté řezy uvnitř slov, dva řezy grotesku, tempo podle hustoty informace, barva jen s významem. Navíc [praxe]:
- **Čitelnost první:** každý řádek stojí tak dlouho, aby ho přečetl dvakrát někdo, kdo ho nezná. Kontrola: pustit cizímu člověku nebo si to přečíst nahlas.
- Animuje se jednotka smyslu (slovo, řádek, číslo), ne každé písmeno. Rozpad na písmena jen, když je to idea.
- Jedna věc v pohybu naráz; zbytek stojí. Oko sleduje jedno místo.
- Pohyb vychází z písma: proměnné osy (váha, šířka) u variabilního fontu, řez, maska po účaří, rytmus na beat. Neutrální posuny nahoru jsou výchozí šablona, ne návrh.
- Diakritika a čeština: vyzkoušet nejdelší české slovo a háčky v masce (ořez nad versálkami). Masky dělat s rezervou nad i pod.
- Na mobilu a v 9:16 titulky větší, než se zdá: min. velikost ověřit na telefonu, ne na monitoru. [praxe]

## 6 Web a scroll

Pravidla jsou v `designing-visuals` (sekce Motion): jeden podpisový moment, choreografie po sekcích, zpětná vazba pod rukou, transform, opacity a clip-path, žádné scroll hijacking. Tady jen doplnění:
- **Tokeny na web:** stejné délky a křivky jako v motion manuálu, jako CSS proměnné (`--ease-out`, `--dur-moderate`), override pro reduced motion v `:root`. [praxe, Owl-Listener motion-system]
- **Reduced motion (přesná verze; skill `designing-visuals` ji říká zkráceně „méně a jemněji, ne nic: omezený stav je hotový stav“):** obsah je hned v cílovém stavu a nic nechybí ani nezůstane prázdné. Pryč jde: posun a zoom velkých ploch, změna měřítka, rotace, spirály, parallax, pohyb řízený scrollem a automatické smyčky. Smí zůstat: krátké prolnutí průhlednosti nebo barvy a zpětná vazba pod rukou bez posunu (stisk, hover), protože WCAG 2.3.3 za „motion animation“ změny barvy, rozmazání a průhlednosti nepočítá. [důkaz] Nestačí stejnou animaci jen zkrátit. Spouštěče u vestibulárních poruch: zoom a posun velkých ploch, rotace, spirály, parallax. [důkaz, MDN] V kódu: `@media (prefers-reduced-motion: reduce)` přepíše tokeny a vypne posuny, ne celé přechody.
- **Smooth scroll:** výchozí je bez knihovny (designing-visuals). MengTo připouští právě jednu (Lenis nebo Locomotive) napojenou na GSAP ScrollTrigger pro scrubované příběhové weby. Výjimka jen, když je to idea webu a Kuba souhlasí; nikdy dvě.
- **První snímek kompletní** bez JS, videa a WebGL; navigace a CTA použitelné dřív, než doběhne intro. [praxe, MengTo]
- Pohyb, který jde přerušit a vrátit (spring zachová rychlost, CSS keyframes začínají od nuly). [praxe, Kowalski; Apple HIG: nechat lidi pohyb zrušit, důkaz]

## 7 Sociální sítě a krátké video

- **Formáty** [praxe]: 9:16 1080 × 1920 (Reels, TikTok, Shorts, Stories), 4:5 1080 × 1350 (feed), 1:1 1080 × 1080, 16:9 1920 × 1080. Meta reklamy uvádí 9:16 i v 1440 × 2560. [střední, sekundární]
- **Bezpečné zóny 9:16, mřížka 3:4, obálky a formáty sítí:** `socialni-site.md` §2 až §5 (tam čísla se zdroji a daty). Před publikací přiložit overlay dané platformy.
- **Bez zvuku:** navrhovat pro ztlumené přehrávání, titulky a text na obraze nesou sdělení; zvuk je bonus. Studie Verizon Media a Publicis uvádí vyšší zapamatování reklamy s titulky. [střední, sekundární]
- **Smyčka:** poslední snímek navazuje na první (stejná pozice, stejný stav), aby šev nebyl vidět. Délka smyčky do hudby (celé takty). [praxe]
- Animovaný post: jeden pohyb, jedna myšlenka; statický snímek musí fungovat i jako náhled (první snímek nebo vybraná obálka). [praxe]

## 8 AI video (Kling, Seedance) vs. ruční animace

- **AI ano:** atmosféra, záběry prostředí a produktu, nálada a reference, rychlý animatic, b-roll, proměny materiálu. Prompty: skill `ai-video-prompting` (Kling, Seedance). [praxe]
- **AI ne:** logo, typografie, přesná geometrie, UI, cokoliv, co se musí opakovat stejně (systém, šablona). Text v pohybu se podle testů rozpadá při rychlé kameře a u okrajů 9:16; recenze si odporují. [nízká až střední, dodavatelské srovnání a jeden nezávislý test]
- **Hybrid je výchozí:** AI plate (podkladový záběr) + logo, typo a grafika nad tím v Remotionu nebo AE. Značku nikdy nenechat generovat modelem.
- **Délka klipu:** Kling 3.0 obvykle 5 až 15 s na generaci, Seedance 2.0 do 15 s. [nízká, srovnávací weby, ověř v aplikaci]. Delší celek = střih více klipů s jednou referencí (obrázek, postava, světlo).
- **Konzistence:** postava, produkt a světlo ujíždějí mezi záběry; držet start frame z Nano Banana a stejný popis. Kontrolovat snímek po snímku (ruce, logo na produktu, text, fyzika).
- **K ověření před klientskou dodávkou:** komerční licence výstupů a podmínky tarifu Kling a Seedance. [nezjištěno]

## 9 Nástroje a výstupy

| Nástroj | Na co | Pozor |
|---|---|---|
| After Effects | logo stingy, brand video, šablony (MOGRT), největší ekosystém | export do webu přes Bodymovin (Lottie) jen pro podmnožinu efektů |
| Remotion | video kódem, šablony z dat, verze a jazykové mutace, render agentem | licence nad 3 zaměstnance (`Remotion skills.md`), animace jen přes `useCurrentFrame` |
| Rive | interaktivní animace se stavy (app, web, maskot), malé soubory | vlastní runtime; čísla o velikosti jsou od výrobce |
| Lottie / dotLottie | jednoduché smyčky, ikony, ilustrace na web a app | dotLottie (zip) menší než JSON; čísla od LottieFiles |
| Figma (Smart Animate, motion) | prototypy přechodů, styleframes, rychlé ukázky | ne finální produkce |
| Jitter | rychlé animované posty a UI ukázky z Figmy | omezené křivky, ověřit export |
| Cavalry | procedurální a datová animace, generativní systémy | menší komunita |
| HTML canvas + Playwright | animace přímo od Clauda do MP4 | postup v `nastroje-a-prostredi.md` |

[praxe; o Rive a Lottie jen dodavatelské zdroje, střední]

**Exportní specifikace** [praxe, ověř s příjemcem]:
- Master: ProRes 422 HQ; s průhledností ProRes 4444. Web a sociální sítě: H.264 MP4 (yuv420p), web s průhledností WebM VP9 nebo HEVC s alfou pro Safari.
- Snímková frekvence podle cíle: 25 fps pro evropské vysílání (PAL), 24 film, 30 sociální sítě, 60 UI a hladké ukázky. V jednom projektu nemíchat.
- Rozlišení podle sekce 7, plus 3840 × 2160 master pro 16:9.
- GIF jen jako nouzový náhled. Pro každou variantu poster frame (statický snímek).
- Pojmenování: `znacka_logo-sting_dlouhy_16x9_25fps_v03.mov`.

## 10 Typické chyby a AI slop v pohybu

- Stejný fade-up na každém bloku; tucet postupných nástupů v hero; hover lift na všech kartách. [designing-visuals]
- Bounce a elastic easing bez důvodu, pulzující tečky, třpytivý text, rotující odznaky, glitch, chromatická aberace, záblesky. [praxe; záblesky navíc riziko WCAG 2.3.1]
- Pohyb, který nic neříká o značce: logo přiletí ze tmy s lens flare, částice, 3D rotace zlatého loga.
- Všechno se hýbe zároveň; nic nestojí, oko neví, kam.
- Stejná rychlost a křivka vstupu i výstupu; výstup pomalejší než vstup; ease-in na reakci.
- Linear všude (mechanické) nebo výchozí `ease` z nástroje (nikdo nerozhodl).
- Logo deformované, rozpadlé nebo rozmazané přes čitelnost; logo, které se ukáže až v poslední vteřině sociálního videa.
- Text, který zmizí dřív, než se dá přečíst; titulky v zóně UI platformy.
- AI video: měnící se tvář a produkt, nesmyslná fyzika, rozpadlý text, "plovoucí" kamera bez motivace, příliš lesklé světlo.
- Dlouhá oscilace kolem 0,2 Hz (Apple HIG ji výslovně uvádí jako nepříjemnou), dlouhé smyčky bez pauzy. [důkaz]
- Reduced motion = prázdná místa, protože se animace nespustila. [designing-visuals]

## 11 Kontrolní seznam před odevzdáním

- [ ] Každý pohyb jde obhájit jednou větou z principů; co neobhájím, vyhodit.
- [ ] Délky a křivky jsou z tokenů, ne náhodné; vstup ease-out, výstup kratší.
- [ ] Viděno celé v reálné rychlosti, zpomaleně (2 až 5krát) a jako kontaktní arch snímků; první a poslední snímek fungují jako statika.
- [ ] Smyčka bez švu; logo a sdělení do 1 až 2 s u sociálního videa.
- [ ] Každý text přečtený nahlas v reálném čase; čeština a diakritika v maskách bez ořezu.
- [ ] Bezpečné zóny 9:16 přiložené overlayem; ověřeno na telefonu, ne na monitoru.
- [ ] Žádné záblesky víc než 3krát za sekundu (WCAG 2.3.1, úroveň A); automatický pohyb delší než 5 s na webu jde zastavit (WCAG 2.2.2). [důkaz]
- [ ] Reduced motion podle §6: hotový stav, žádné posuny, zoom ani parallax, nic nechybí; web bez JS má kompletní první snímek.
- [ ] Exporty podle specifikace (kodek, fps, rozlišení, alfa, poster frame), přehrané v cílovém přehrávači.
- [ ] AI záběry zkontrolované snímek po snímku; logo a text nad nimi ručně, ne generované.
- [ ] Zvuk: funguje bez něj; když je, sedí střihy na beat.
- [ ] Licence: hudba, fonty pro video a web, AI výstupy, Remotion.

## 12 Reference a kde hledat

- **Systémy (čísla):** IBM Carbon motion, Material 3 motion (vč. springů, M3 Expressive), Fluent 2 motion, Polaris tokeny, Apple HIG Motion. Odkazy v sekci Zdroje.
- **Easing nástroje:** easing.dev, easings.co (doporučuje Kowalski). Nevymýšlet křivky od nuly.
- **Motion identita:** Mitch Paone a DIA (kinetická identita, esej Time Is the Material), Koto (Offbrand, principy → chování → pravidla), Vucko pro Etsy, Studio Output, guide "How to design a brand with motion" (https://studio-output.com/guides/how-to-design-a-brand-with-motion, nečteno).
- **Studia ke sledování:** ManvsMachine, Buck, DixonBaxi, Koto, Collins, Pentagram, DIA. Jejich motion manuály nejsou veřejné; učit se z případovek a reelů. [nečteno pro tuto poznámku]
- **Kde hledat:** The Brand Identity (sekce motion), Brand New (UnderConsideration), Awwwards (filtr animace a interakce), Motionographer, Vimeo Staff Picks; Kubovy záložky v `knowledge/nastroje/Design/Design inspirace.md`.
- **Agent skills na web s pohybem:** MengTo `build-awwwards-quality-sites` a sada GSAP skillů (masked-reveal, staggered-word-reveal, marquee-loop); používat přes filtr `designing-visuals`, ne místo něj.

## Zdroje

- IBM Carbon, motion tokeny: balíček @carbon/motion 11.57.0, tokens/motion.tokens.json (npm, čteno 28. 11. 2026); https://carbondesignsystem.com/elements/motion/overview/
- Google Material 3, motion tokeny a springy: balíček @material/web, tokens/versions/latest/sass/_md-sys-motion.scss (npm, čteno 28. 11. 2026); https://m3.material.io/styles/motion/overview
- Microsoft Fluent 2, tokeny: balíček @fluentui/tokens 1.0.0-alpha.25 (npm, čteno 28. 11. 2026); https://fluent2.microsoft.design/motion
- Shopify Polaris, tokeny: balíček @shopify/polaris-tokens 9.4.2, dist/css/styles.css (npm, čteno 28. 11. 2026)
- Apple Human Interface Guidelines, Motion: https://developer.apple.com/design/human-interface-guidelines/motion (čteno celé, změna 9. 9. 2025)
- Emil Kowalski, skills/emil-design-eng/SKILL.md: https://github.com/emilkowalski/skills (čteno celé)
- Owl-Listener, designer-skills, motion-system a animation-principles: https://github.com/Owl-Listener/designer-skills
- MengTo, Skills, build-awwwards-quality-sites: https://github.com/MengTo/Skills/tree/main/agent-skills/web-design/build-awwwards-quality-sites
- W3C WCAG 2.2, 2.3.1 Three Flashes, 2.3.3 Animation from Interactions, 2.2.2 Pause Stop Hide: https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html (přes vyhledávání, stránka neotevřena)
- MDN, prefers-reduced-motion: https://developer.mozilla.org/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion (přes vyhledávání)
- Issara Willenskomer, UX in Motion Manifesto: https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto (přes vyhledávání)
- Koto (Offbrand), Reel talk: https://offbrandkoto.substack.com/p/reel-talk-the-power-of-branded-motion (přes vyhledávání)
- Creative Review, Vucko a Etsy: https://www.creativereview.co.uk/vucko-motion-design-brand-identity-etsy-spotify-wrapped/ (přes vyhledávání)
- Mitch Paone (DIA), Time Is the Material: https://mitchpaone.substack.com/p/time-is-the-material-from-motion ; The Brand Identity, DIA SMLXL: https://the-brandidentity.com/project/start-in-motion-and-work-back-to-static-dia-create-a-generative-system-for-tech-start-up-smlxl (přes vyhledávání)
- Facebook a Nielsen, mobilní video (sekundárně přes Business Insider a Social Media Today, 2016 až 2023)
- Kling 3.0 a Seedance 2.0: srovnání Artlist, fal.ai, Kittl, kling.ai/blog (přes vyhledávání, většinou dodavatelé)
- Rive a LottieFiles, vlastní blogy obou výrobců (přes vyhledávání)
- Robert Penner, easing equations (Programming Macromedia Flash MX, kap. 7; kód BSD); cubic-bezier aproximace easings.net z balíčku postcss-easings 4.0.0, index.js (npm, čteno 28. 11. 2026)
- Apple WWDC23, Animate with springs (session 10158): https://developer.apple.com/videos/play/wwdc2023/10158/ (přepis čten 28. 11. 2026)
- Motion (Framer Motion), balíček motion-dom 14.14.0, animation/generators/spring.mjs (npm, čteno 28. 11. 2026); React Spring, @react-spring/core 10.1.2, presety config (npm, čteno)
- Material Components Android, docs/theming/Motion.md (springy, křivky, délky): https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md (čteno)
- IBM Motion, README (dynamická délka): https://raw.githubusercontent.com/IBM/motion/master/README.md (čteno); Carbon motion overview a choreography (přes vyhledávání)
- Val Head, How fast should your UI animations be: https://valhead.com/?p=2978 ; NN/g, Animation duration: https://www.nngroup.com/articles/animation-duration/ ; Nielsen, response time limits (vše přes vyhledávání, stránky neotevřeny)
- Brysbaert 2019, How many words do we read per minute, Journal of Memory and Language, DOI 10.1016/j.jml.2019.104047 (abstrakt přes vyhledávání)
- Netflix Timed Text Style Guides, reading speed (slovenský, nizozemský, chorvatský průvodce přes vyhledávání; český neotevřen)
- Frank Thomas a Ollie Johnston, The Illusion of Life (1981); Richard Williams, The Animator's Survival Kit (obsah přes vyhledávání, kniha nečtena)
- Chrome for Developers a MDN, CSS linear() easing: https://developer.chrome.com/docs/css-ui/css-linear-easing-function (přes vyhledávání)
- Adobe help, Speed a Keyframe Velocity v After Effects; School of Motion, graph editor: https://www.schoolofmotion.com/tutorials/graph-editor-after-effects (přes vyhledávání)
- Josh Comeau, A friendly introduction to spring physics: https://joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/ (nečteno, jen odkaz)
- Kubova praxe: knowledge/branding/motion-explainer.md, designing-visuals SKILL.md

- Reference z Kubových záložek (12/2026): Stageshow, skill na UI animace, který výsledek natočí a opraví (`../reference/ai-design-nastroje-a-postupy.md`); Simon Vergely, absurdní fyzika ve 2D (`../reference/inspirace-a-zajimavosti.md`); Scenario Kinetic Film, beat sheet před animací.
