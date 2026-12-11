---
tema: Generativní a programatická ilustrace a animace
zdroj: vlastní skici 30. 11. 2026 (`generativni/skicy.html`, artefakt (soukromý artefakt)); inspirace Kubovým videem s matematickou animací; algoritmy jsou veřejně známé (Recamán, Clifford, Truchet, Bayer, Perlinův šum, marching squares); sekce Inspirace a zdroje: rešerše přes vyhledávání 30. 11. 2026 (tylerxhobbs.com, inconvergent.net, creativeapplications.net, artblocks.io, field.io, pentagram.com, neue.no, onformative.com, sagmeister.com, natureofcode.com, thebookofshaders.com, paulbourke.net, vam.ac.uk, toledomuseum.org)
jistota: vysoká (algoritmy a kód běží), střední (doporučené použití ve značkách je praxe, na zakázce nevyzkoušeno)
aktualizovano: 2026-11-30
---

# Generativní ilustrace

Obraz nekreslí ruka ani AI model, ale pravidlo v kódu: tečky, čáry, pole, shluky, rastry. Výhoda pro značku: nekonečně variant ze stejného systému (semínko), přesná kontrola, export do vektoru i videa, žádný AI look. Kreslené a malované looky jsou v `ilustrace-styly.md` a `galerie-ilustraci.md`.

## Osmnáct stylů v živých skicách

Kuba 30. 11. 2026: „je jich dobrá tak půlka, ale něco tam je“. Výběr zatím neurčil; až ho řekne, oblíbené označit tady a slabé zlepšit nebo vyřadit.
| Styl | Princip | Kde se hodí |
|---|---|---|
| Oblouky na číselné ose | Recamánova posloupnost, každý krok půlkruh | datové a vědecké značky, motion intro, plakát |
| Prvočísla v polárních souřadnicích | bod (p, p rad), při oddálení spirály | tech, fintech, data storytelling |
| Proudové pole | částice po směrech z Perlinova šumu | organické značky, textil, pohybové pozadí |
| Fylotaxe | zlatý úhel 137,5°, jako slunečnice | příroda, food, logo systém |
| Truchetovy dlaždice | čtverce se čtvrtkruhy, náhodné otočení | pattern na obal a identitu, generativní logo |
| Rastrová vlna | tečky řízené vlnou a šumem | tisk, riso, sport, hudba |
| Vrstevnice | marching squares nad šumovým terénem | outdoor, architektura, data |
| Moaré | dvě sady kruhů, interference | optika, móda, plakát |
| Podivný atraktor | Cliffordovy rovnice, mlha bodů | luxus, kosmetika, hudba, video |
| Shluky | circle packing, růst do kontaktu | komunita, buňky, pattern |
| 1bitový rastr | Bayerův dithering 8 × 8 | retro tech, hry, riso, zin |
| Harmonograf | tlumená kyvadla, jedna čára | klidné značky, ex libris, ražba |
| Spirograf | hypotrochoida, kolečko v kole; poměr zubů dá květ nebo hvězdu | hravé a dětské značky, ražba, ornament |
| Juliova množina | fraktál z opakování z² + c, parametr obíhá | věda, tech, hudba, video, textil |
| Fraktální strom | rekurzivní dělení větví, houpání | příroda, vzdělávání, růstové značky |
| ASCII pole | šumové pole převedené na znaky podle hustoty | tech a developer značky, hudba, zin |
| Barevný dithering | šum do čtyř plochých barev Bayerovou maticí | hudba, móda, kultura, riso ve čtyřech barvách |
| Bublinky | metaballs, pole koulí nad prahem se slévá | nápoje, kosmetika, hravé značky, UI motion |

## Jak z toho udělat značku [praxe]
- **Systém, ne obrázek:** zafixovat algoritmus, paletu, hustotu a tloušťku; měnit jen semínko a vstup (data, jméno, datum, zvuk). Každý nosič pak má vlastní variantu, která patří do rodiny.
- **Vstup z obsahu:** nejsilnější je, když kód kreslí skutečná data klienta (prodeje, trasy, počasí, hlas), ne náhodu.
- **Jedna barva vede**, pozadí plné, nejvýš jeden akcent; hustota je hlavní výrazový prostředek.
- **Pohyb je zdarma:** stejná skica běží jako video nebo smyčka; délku a easing podle `motion.md`.

## Nástroje a export
- **Kód:** canvas nebo p5.js (web, rychlé skici), Processing, TouchDesigner (živé instalace), Cavalry a výrazy v After Effects (motion), Figma pluginy na pattern.
- **Export:** SVG pro tisk a ražbu (kreslit vektorově, ne pixely), PNG ve vysokém rozlišení, video z vykreslených snímků (ffmpeg), web přímo živě.
- **Postup s Claudem:** popsat princip a pravidla, Claude napíše skicu, render a screenshot zkontroluje, parametry ladit tlačítkem semínka. Kód skic: `generativni/skicy.html`.

## Typické chyby
- Náhoda bez pravidla (vypadá jako šum, ne jako systém).
- Příliš mnoho barev a efektů; generativní obraz žije z kontrastu hustoty.
- Animace všeho naráz; jeden pohyb, ostatní klid.
- Rastrový export tam, kde bude tisk nebo ražba.

## Inspirace a zdroje
Rešerše 30. 11. 2026 přes vyhledávání (globální anglické zdroje). Odkazy jsou jen ty, které se objevily ve výsledcích [ověřeno ve vyhledávání]; stránky samotné nebyly otevřené. Žijící autoři (Riley, Mohr, Nake a všichni ze Současných) slouží jako reference a do moodboardu; do finálního AI promptu nikdy jméno, místo něj popis principu (viz `README.md`). Mrtvé průkopníky jde jmenovat pro techniku.

### Průkopníci a klasici
- **Vera Molnár** (1924 až 2023): mřížky soustředných čtverců, do kterých dávkuje „trochu nepořádku“; (Des)Ordres, 1974. Učí: řád plus řízená odchylka. [Toledo Museum](https://infiniteimages.toledomuseum.org/collection/desordres)
- **Georg Nees**: Schotter (1968 až 1970), řada čtverců, náhoda roste směrem dolů. Učí: jeden parametr náhody jako vyprávění. [V&A](https://collections.vam.ac.uk/item/O221321/schotter-print-nees-georg/)
- **Frieder Nake**: Hommage à Paul Klee (1965), plotr podle Kleeho obrazu. Učí: překlad malířské kompozice do pravidel. [DAM](https://dam.org/museum/artists_ui/artists/nake-frieder/hommage-a-paul-klee/)
- **Manfred Mohr**: od roku 1973 láme symetrii krychle a hyperkrychle, krychle jako „abeceda“. Učí: jedna geometrická struktura jako celý vizuální jazyk. [Haus Konstruktiv](https://hauskonstruktiv.ch/en/artists/manfred-mohr)
- **Lillian Schwartz**: Pixillation (1970, Bell Labs, s Kenem Knowltonem), počítačový obraz plus ručně malovaná okénka. Učí: hybrid kódu a ruky. [The Henry Ford](https://thehenryford.org/collections-and-research/digital-collections/artifact/519817)
- **John Whitney**: Catalog (1961) z protiletadlového zaměřovače, Lissajousovy spirály v titulcích Vertiga. Učí: harmonický pohyb, spirograf jako motion. [Wikipedia](https://en.wikipedia.org/wiki/John_Whitney_(animator))
- **Sol LeWitt**: wall drawings jako psané instrukce, které provádí jiní (např. #118, padesát náhodných bodů spojených čarami). Učí: pravidlo je dílo, provedení je varianta. [SFMOMA](https://www.sfmoma.org/read/drawing-with-instructions)
- **Bridget Riley** (op art, reference): Movement in Squares (1961), šachovnice, která se zhušťuje a láme. Učí: pohyb ze statického rastru jen hustotou. [Arts Council Collection](https://artscouncilcollection.org.uk/artwork/movement-squares)

### Současní autoři
- **Tyler Hobbs**: Fidenza, proudová pole; esej je nejlepší úvod do techniky (mřížka úhlů, binování úhlů na hranaté čáry). [Flow Fields](https://tylerxhobbs.com/words/flow-fields)
- **Anders Hoff (inconvergent)**: biologické vzory z jednoduchých pravidel: hyphae, differential growth, sand splines, plotrové kresby. [Generative](https://inconvergent.net/generative)
- **Zach Lieberman**: denní skici od roku 2016, spoluautor openFrameworks; hodně skic skončilo v komerčních projektech. [CAN profil](https://www.creativeapplications.net/people/zach-lieberman/)
- **Casey Reas**: Process, nejdřív text vztahů (jako partitura), pak software; spoluautor Processingu. [Process](https://reas.com/process)
- **Matt DesLauriers**: Meridian (Art Blocks 2021), krajiny z tisíců tahů barvy; zápisky o kódu. [Notes on Meridian](https://mattdesl.substack.com/p/notes-on-meridian)
- **Nervous System**: Floraform, simulace rostoucí elastické plochy, výstup 3D tisk a šperk. Vzor pro produkt z algoritmu. [Floraform](https://starts-prize.aec.at/floraform)
- **Manolo Gamboa Naon (Manoloide)**: geometrie a barva jako hlavní téma, chaos proti řádu. [Artnome rozhovor](https://www.artnome.com/news/2018/8/8/generative-art-finds-its-prodigy)
- **Kjetil Golid**: mřížky, buněčné automaty, otevřený kód a nástroje. [Art Blocks](https://www.artblocks.io/artist/kjetil-golid)
- **Dmitri Cherniak**: Ringers, provázek namotaný na kolíky, 1 000 variant z jednoho skriptu. Učí: extrémně úzký systém, nekonečná rodina. [Art Blocks rozhovor](https://www.artblocks.io/article/in-conversation-with-dmitri-cherniak)
- **LIA**: rakouská průkopnice software artu od 1995, kresebné a malířské kvality z kódu. [liaworks](https://www.liaworks.com/category/software-art/)
- **Licia He**: generativní akvarel přes plotr AxiDraw, štětce a vlastní nástroje. Most z kódu do fyzického tisku. [Verse](https://verse.works/series/licia-he-by-licia-he)
- **Saskia Freeke**: denní geometrické animace od 2015 (Processing). Ideální pro smyčky a motion pattern. [Smashing](https://shop.smashingmagazine.com/2020/09/learnings-coding-artwork/)
- **Marcin Ignac (Variable)**: data art pro Nike, IBM, s JKR generativní datový nástroj pro Centersquare. „Data mají tvar.“ [Data Stories](https://datastori.es/153-data-art-and-visual-programming-with-marcin-ignac-from-variable/)
- **Refik Anadol**: Machine Hallucinations, datové malby z milionů snímků (StyleGAN). Spíš AI než pravidlo; reference pro měřítko instalace. [Coral Dreams](https://refikanadol.com/works/coraldreams/)
- Dále ověřit: Joshua Davis ([Generate](https://joshuadavis.com/Generative-Generate), Processing a HYPE), Field.io (viz identity níže).

### Generativní identity značek
| Značka | Studio, rok | Co dělá algoritmus | Vstup |
|---|---|---|---|
| [MIT Media Lab](https://www.creativeapplications.net/project/mit-media-lab-identity-processing/) | TheGreenEyl (Richard The, E Roon Kang), 2011 | Processing skládá kužele na čtvercové mřížce, 40 000 tvarů ve 12 barevných kombinacích | náhoda v rámci mřížky |
| [MIT Media Lab](https://www.pentagram.com/work/mit-media-lab?setKey=4) | Pentagram (Bierut), 2014 | stejná mřížka, z ní monogram ML a 23 značek výzkumných skupin; generativita zkrocená do systému | mřížka 2011 |
| [Casa da Música](https://sagmeister.com/work/casa-da-musica/) | Sagmeister, 2007 | tvar budovy (Koolhaas) jako logo, nástroj vzorkuje obraz a 17 barvami plní fasety | obraz (např. portrét Beethovena, plakát akce) |
| [Visit Nordkyn](https://neue.no/work/visit-nordkyn/) | Neue, 2010 | logo jako sněhová vločka mění tvar a barvu (od minus 25 do 25 °C), na webu se obnovuje | živá data z norského meteoústavu: vítr a teplota |
| [Oi](https://onformative.com/work/oi/) | Wolff Olins a Onformative, 2016 | hlasitost řídí velikost, výška tónu tvar a barvu; uživatel si uloží statickou i pohyblivou verzi | zvuk: hlas, tleskání, hudba |
| [Fugue](https://www.dezeen.com/2015/03/22/sagmeister-walsh-animated-visual-identity-logo-fugue-computing-cloud-software/) | Sagmeister & Walsh, 2015 | logo se neustále přegenerovává do hudby | hudba |
| [adidas REAL/RAW/FAST](https://field.io/work/real-raw-fast-identity-system) | Field.io, 2022 | v reálném čase remixuje databázi brand obsahu na skupinách obrazovek v prodejnách, napojeno na CMS Scala | knihovna obsahu značky |
| [113 Spring](https://field.io/work/113-spring-generative-brand-expressions) | Field.io, 2025 | biofilní generativní systém portrétů, mění se s komunitou budovy | lidé a prostor |
| [KUNST RAUM STADT](https://www.udk-berlin.de/en/university/strategic-marketing-unit/campaigns-and-designs/generative-appearance-of-kunst-raum-stadt/) | UdK Berlin | částicový systém, částice znázorňují pohyb lidí | pohyb lidí ve městě |
| [OCAD University](https://www.brucemaudesign.com/work/ocadu) | Bruce Mau Design, 2011 | nealgoritmický, ale stejný princip: rámec „oken“, třetí okno každý rok navrhují absolventi | práce studentů |

- Kontrapříklady: City of Melbourne (Landor, 2009) je flexibilní M, ne generativní; Spotify Wrapped je datově řízený motion (2025 v Rive, kód plní animace daty), ne generativní kresba. Kunsthalle s opravdu generativní identitou se ve vyhledávání nenašla.
- Česko: solidní algoritmická identita nenalezena. Signal Festival (Jan Brož, Jan , 2023) použil AI (Stable Diffusion, Runway) na rozložení loga do spektra, tedy AI, ne pravidlo. [Signal](https://www.signalfestival.com/en/news/introducing-the-visual-identity-of-this-years-edition-it-was-created-by-jan-broz-jan-novak-and-ai/)
- Přehledová kniha k tématu: CodeCrafted, Generative Design in Branding. [CAN](https://www.creativeapplications.net/books/codecrafted-generative-design-in-branding/)
- Vzorec, který se opakuje [praxe]: pevná mřížka nebo tvar plus jeden živý vstup (data, zvuk, obraz, lidé). Nejsilnější případy (Nordkyn, Oi) mají vstup, který vypráví o značce.

### Zdroje k učení
- **The Nature of Code** (Daniel Shiffman, kniha zdarma online, p5.js) a jeho kanál The Coding Train: náhoda, síly, fraktály, automaty. [natureofcode.com](https://natureofcode.com/introduction/)
- **Generative Design** (Groß, Bohnacker, Laub, Lazzeroni; p5.js vydání 2018): nejlepší designérská učebnice, kód zdarma. [Kniha](https://benedikt-gross.de/projects/generative-design-visualize-program-create-with-javascript-in-p5-js), [kód](https://github.com/generative-design/Code-Package-p5.js)
- **Eseje:** Tyler Hobbs ([Flow Fields](https://tylerxhobbs.com/words/flow-fields)), Anders Hoff ([Generative](https://inconvergent.net/generative)).
- **Generative Artistry** (Tim Holman): krátké tutoriály v JS, často přestavby slavných děl. [Úvod](https://tholman.com/post/generative-artistry)
- **Paul Bourke:** fraktály a geometrie křivek s kódem. [Fraktály](https://paulbourke.net/fractals/), [geometrie](https://paulbourke.net/geometry/). Spirograf matematicky: [The Spirograph and Beyond (Bridges 2007)](https://archive.bridgesmathart.org/2007/bridges2007-75.html)
- **The Book of Shaders** (Gonzalez Vivo, Lowe): fragment shadery krok za krokem, živý editor. [thebookofshaders.com](https://thebookofshaders.com/)
- **Genuary:** každý leden 31 denních zadání (např. „nakresli 10 000 něčeho“). Dobrý trénink i zásobník nápadů. genuary.art [ověřeno ve vyhledávání jen jako adresa v textu], [prompty 2022](https://genuary2022.github.io/prompts)

### Nástroje
- **p5.js** (web, nejrychlejší skici, Processing Foundation): [GitHub](https://github.com/processing/p5.js). Processing pro desktop a tisk.
- **Shadertoy:** komunita GLSL shaderů v prohlížeči (Quílez, Jeremias). Rastry, šum, metaballs, fraktály v reálném čase. [Wikipedia](https://en.wikipedia.org/wiki/Shadertoy)
- **Hydra** (Olivia Jack): live coding videa v prohlížeči, řetězení oscilátorů a kamer. [CDM](https://cdm.link/hydra-olivia-jack/)
- **TouchDesigner** (Derivative): nodový real time pro instalace a zvukově reaktivní vizuály. [User Guide](https://derivative.ca/UserGuide/TouchDesigner)
- **Cavalry:** procedurální 2D motion, nody a data, šablony s nekonečnými variantami a stejnou značkou. Nejbližší nástroj pro brand motion. [cavalry.studio](https://cavalry.studio/)

### Galerie a feedy pro průběžnou inspiraci
- **CreativeApplications.Net**: nejlepší kurátorovaný přehled kreativního kódu, profily autorů a projektů. [CAN](https://www.creativeapplications.net/people/thegreeneyl/)
- **Art Blocks**: kurátorované generativní série s rozhovory s autory. [Artisté](https://www.artblocks.io/artist/matt-deslauriers)
- **fxhash**: otevřená platforma bez kurátora, obrovské množství skic, dobré na trendy. [Průvodce](https://nftnow.com/guides/a-guide-to-fxhash/)
- **Infinite Images (Toledo Museum)** a **SIGGRAPH Digital Art Archive**: historie a klasici. [Toledo](https://infiniteimages.toledomuseum.org/collection/desordres), [SIGGRAPH](https://digitalartarchive.siggraph.org/?p=11273)
- **Gorilla Sun**: blog a newsletter o generativním umění, Genuary rekapitulace. [Blog](https://www.gorillasun.de/blog/genuary-2024-personal-recap/)
- **Are.na**: kanály a editorial o generativních systémech ve výuce. [Editorial](https://www.are.na/editorial/visualizing-sound)
- **Behance:** hledat „generative identity“ (např. [Visit Nordkyn](https://www.behance.net/gallery/82205989/Visit-Nordkyn)); konkrétní kurátorovaný kanál neověřen.
- Studia k sledování: [Field.io](https://field.io/work/scalable-storytelling), [Onformative](https://onformative.com/work/oi/), Variable.

### Kudy začít [praxe]
- Tečky, rastry, dithering: Book of Shaders a Shadertoy, z klasiků Riley a Molnár.
- Čáry a pole: esej Tylera Hobbse o proudových polích nestačí sama, doplnit The Nature of Code (síly, šum).
- Shluky a růst: inconvergent (differential growth), Nervous System (Floraform).
- Spirograf, harmonograf, fraktály: Paul Bourke, Bridges 2007, z klasiků Whitney.
- Brand systém: nejdřív case studies Nordkyn, Oi a MIT Media Lab, pak Cavalry nebo p5.js na prototyp.
- Na pravidelné prohlížení stačí tři: CAN, Art Blocks, Gorilla Sun; v lednu Genuary.
