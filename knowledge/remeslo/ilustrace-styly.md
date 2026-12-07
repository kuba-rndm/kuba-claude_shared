---
tema: Styly digitální ilustrace
zdroj: viz Zdroje na konci
jistota: střední (existence a popis ukázek z výpisů vyhledávání vysoká; řemeslné znaky praxe; prompt popisy a AI chyby praxe a hypotézy, na zakázce zatím nevyzkoušeno)
aktualizovano: 2026-11-30
---

# Styly digitální ilustrace

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Výběr stylu pro nový ilustrační systém | Jak katalog používat, Rychlý výběr, pak 2 až 3 styly z kategorií A až G, Rychlý test stylu |
| Klient chce "něco jako Corporate Memphis" nebo trend | #5 Corporate Memphis, Typické chyby |
| Popis stylu do AI promptu bez jména autora | u vybraného stylu řádek s popisem do promptu a AI chybami; ověřené prompty v `galerie-ilustraci.md` |
| Napojení stylu na barvy, písmo a značku | Jak styl napojit na systém značky, Kontrolní seznam |
| Hledání referencí a ukázek | u stylu odkazy na ukázky, Kde hledat inspiraci |

Katalog stylů, aby Claude uměl styl pojmenovat, zadat ilustrátorovi a přeložit do promptu. Systém ilustrace značky, brief, maskoti a AI postup série jsou v `ilustrace.md` (tady se neopakují). Malba, riso, linoryt a uhel jako skutečná média: `malba-a-tradicni-media.md`; tady jen jejich digitální emulace. Koláž: `kolaz.md`. 3D: `3d.md`. Hotové looky s promptem: `smery/` (např. `smery/grain-art-plakat.md`). Zákazy v `designing-visuals` (gradientové 3D bloby, izometrický clip art, line art lidí u notebooků, generické postavy à la Corporate Memphis) platí i tady.

**Vygenerované ukázky (28 stylů, jeden námět, Gemini 3.1 Flash Image přes Figmu, 28. 11. 2026):** (soukromý Figma soubor) . Slouží k rozpoznání stylu, ne jako reference kvality. Celkem 50 ukázek: 28 stylů z katalogu (slabší kusy přegenerované 29. 11.), 29 až 36 zjednodušené a černobílé (jedna linka, silueta, geometrická redukce, piktogram kola, vlasová linka, sumi, negativní prostor, uhel), 37 až 41 technické (konstrukční skica, blueprint, izometrický obrysový výkres ve stylu `templates/prompts/izometricky-vykres.md`, patentový výkres, explodovaný pohled), 42 jednoduchá modelína (stop-motion), 43 až 50 3D postava na bílém k vyříznutí (jednoduchá a detailní modelína, matný soft 3D, vinylová hračka, low poly, chrom, nafukovací, voxel).

Poučení z generování: prompt ve stylu konkrétního filmu nebo studia (modelína à la známý stop-motion) vrací skoro kopii jejich postavy; postavu vždy popsat vlastní (vlasy, oblečení, barvy), techniku obecně.

## Jak katalog používat

1. **Vybírej podle osobnosti značky a použití, ne podle trendu.** Nejdřív věta, co má ilustrace dělat (vysvětlit, pobavit, dát prestiž, nést emoci), pak kde žije (ikona 24 px, obal, billboard, motion). Trend je to, co vybrala konkurence před rokem.
2. **Styl je výchozí bod, ne systém.** Ze stylu udělej pravidla značky (paleta s rolemi, tloušťka linky, míra detailu, tvarová abeceda) podle `ilustrace.md`, sekce 2.
3. **Hledej v kategorii klienta prázdné místo.** Když všichni konkurenti mají plochý vektor, i lepší plochý vektor zmizí. [praxe]
4. **Žijící autoři**: v moodboardu a zadání ano, v AI promptu jen při průzkumu. Finální prompt používá řádek „Prompt popis“ (pravidlo v `README.md`).
5. **Odkazy**: všechny ukázky jsou [ověřeno ve vyhledávání] (objevily se ve výpisu, stránku jsme nenačetli). Před použitím na zakázce otevři a zkontroluj, že ukázka odpovídá popisu.

### Rychlý výběr

| Styl | Osobnost | Typické použití | Riziko generičnosti a AI looku |
|---|---|---|---|
| Plochý vektor s negativním prostorem | elegantní, jistá, chytrá | editorial, kampaň, plakát | střední |
| Geometrický (Bauhaus, švýcarský) | racionální, kulturní, hravě přísná | kultura, architektura, B2B, festival | střední |
| Mid-century modern | optimistická, řemeslná, nostalgická | obal, kniha, cestování, jídlo | vysoké |
| Memphis a post-Memphis | hlučná, sebevědomá, vtipná | event, móda, interiér, mladá FMCG | vysoké |
| Corporate Memphis (anti-vzor) | bezpečná, anonymní | nepoužívat | velmi vysoké |
| Organické tvary a bloby | klidná, přírodní, měkká | wellness, food tech, fintech | velmi vysoké |
| Monoline | čistá, technická, tichá | UI, spoty, ikony, B2B | vysoké |
| Ligne claire | přehledná, vypravěčská, evropská | editorial, mapa, wimmelbild, cestování | nízké |
| Tlustý obrys a cartoon | drzá, přímá, vtipná | kampaň, social, maskot, merch | střední |
| Čmáranice a fix | spontánní, lidská, neformální | kavárna, kultura, social, packaging | střední |
| Zrno a šumový přechod | teplá, filmová, současná | editorial, plakát, app onboarding | vysoké |
| Digitální kvaš a malířský look | poetická, autorská, prémiová | kniha, obal, kampaň s emocí | střední |
| Riso emulace | nezávislá, kreativní, lokální | kultura, zin, kavárna, event | vysoké |
| Rastr a pop | hlasitá, retro, ironická | kampaň, móda, hudba | střední |
| Sítotisk look | řemeslná, hudební, sběratelská | plakát, merch, pivo, festival | nízké |
| Dřevoryt a rytina digitálně | tradiční, poctivá, dědictví | potraviny, alkohol, řemeslo, heritage | střední |
| Psychedelie a 70s | uvolněná, smyslová, odvážná | hudba, alkohol, cannabis, móda | střední |
| Papírový řez a vrstvy | pečlivá, hmatová, laskavá | sezónní kampaň, děti, kultura | střední |
| Izometrie (dobře udělaná) | systémová, přehledná, hravá | infografika, mapa, explainer | velmi vysoké |
| Low poly | herní, technická, retro digitální | hry, tech event, motion | vysoké |
| Soft 3D a clay | hravá, chutná, dotyková | FMCG, děti, app, social | velmi vysoké |
| Chrom a Y2K | rychlá, módní, digitální | hudba, móda, streetwear, tech launch | velmi vysoké |
| Pixel art | herní, nostalgická, komunitní | hry, tech, merch, social | střední |
| ASCII a dithering | technická, undergroundová, chytrá | dev tools, AI, kultura, web | střední |
| Generativní a procedurální | živá, datová, systémová | kultura, instituce, tech, identita | nízké (když je logika skutečná) |
| Naivní a dětský | upřímná, laskavá, nefiremní | potraviny, děti, malé značky | střední |
| Konceptuální editorial | inteligentní, překvapivá | editorial, výroční zpráva, B2B kampaň | nízké (myšlenka se negeneruje) |
| Anime a manga vliv | energická, fanouškovská, mladá | food, gaming, beauty, mladé publikum | střední |

## A. Plochý a geometrický

### 1. Plochý vektor s negativním prostorem
- **Poznávací znaky:** pár velkých ploch bez obrysu, figura a pozadí sdílí hrany, negativní prostor dokresluje tvar; 3 až 5 plných barev; žádný gradient ani textura; silný ořez a diagonála.
- **Co komunikuje:** jistotu, eleganci, „řekli jsme to jedním tahem“.
- **Kde funguje / kde ne:** plakát, obálka, kampaň, motion; slabší na detailní vysvětlování a malé spoty s mnoha prvky.
- **Nástroje a výroba:** Illustrator (Shape Builder, Pathfinder), Figma; vyhrává kompozice a skica, ne nástroj. Proti filtru: ručně posunuté hrany, ne geometricky dokonalé.
- **Prompt popis:** `flat vector illustration from a few large interlocking shapes, no outlines, figure and ground share edges so negative space completes the forms, four flat saturated colours plus off-white, no gradients, no texture, bold crop`
- **AI chyby:** zbytkové gradienty, rozmazané hrany, negativní prostor jen náhodný (nečte jako druhý obraz), příliš mnoho drobných tvarů.
- **Ukázky:** Malika Favre, nepublikovaná obálka New Yorkeru (https://www.itsnicethat.com/news/malika-favre-the-new-yorker-illustration-140917) [ověřeno ve vyhledávání]; Communication Arts, profil Favre (https://www.commarts.com/features/malika-favre) [ověřeno ve vyhledávání].

### 2. Geometrický (Bauhaus, švýcarský, futurismus)
- **Poznávací znaky:** kruh, čtverec, trojúhelník, půlkruh jako stavebnice; primární nebo omezená paleta; mřížka a modulární opakování; postavy jako blokové siluety.
- **Co komunikuje:** řád, kulturu, inteligentní hravost.
- **Kde funguje / kde ne:** kultura, architektura, festival, B2B, wayfinding, pattern; ne pro emoci zblízka a jemné výrazy.
- **Nástroje a výroba:** Illustrator s mřížkou, Figma komponenty (tvar jako komponenta = systém). Odvoď modul z loga nebo písma, jinak je to Bauhaus kostým.
- **Prompt popis:** `geometric poster illustration built only from circles, squares, triangles and half circles on a strict grid, flat primary colours plus black and off-white, blocky stylised figures, no outlines, no shading`
- **AI chyby:** tvary mimo mřížku o pár pixelů, nesoudržné poloměry, falešné „Bauhaus“ písmo v obraze.
- **Ukázky:** Aga Giecko, Bauhaus ke stému výročí (https://www.creativeboom.com/work/bauhaus-illo/) [ověřeno ve vyhledávání]; Vertigo, identita Creative Moreland z kruhu a čtverce (https://www.creativeboom.com/work/vertigo-/) [ověřeno ve vyhledávání]; Olimpia Zagnoli, rozhovor (https://www.hermanmiller.com/en_mde/stories/why-magazine/olimpia-zagnoli-interview/) [ověřeno ve vyhledávání].

### 3. Mid-century modern
- **Poznávací znaky:** stylizace zvířat a předmětů do zjednodušených tvarů, posunutá (nesoutiskem inspirovaná) barva vůči kresbě, tlumené teplé palety (hořčice, tyrkys, korál), drobná textura tisku, „kolébavá“ linka.
- **Co komunikuje:** optimismus, řemeslo, nostalgii bez kýče.
- **Kde funguje / kde ne:** obal, kniha, cestování, jídlo, mapy; riziko, že bude vypadat jako tisíc Etsy plakátů.
- **Nástroje a výroba:** Illustrator nebo Procreate, sada texturních štětců a překryv barvy o pár px. Ber hodnoty éry (zjednodušení, humor), ne jen její look (Zara Picken tak o své práci mluví).
- **Prompt popis:** `1950s inspired stylised illustration, animals and objects reduced to simple shapes, colour fills slightly offset from the drawing, muted mustard, teal, coral and cream palette, light print texture, gentle humour`
- **AI chyby:** všechno v jedné béžové, mlhavá patina místo tiskové textury, retro písmo s nesmysly.
- **Ukázky:** Owen Davey, Folio (https://folioart.co.uk/illustrator/owen-davey/) [ověřeno ve vyhledávání]; Zara Picken, Eye on Design (https://eyeondesign.aiga.org/the-purpose-driven-work-of-graphic-designer-turned-illustrator-zara-picken/) [ověřeno ve vyhledávání]; Mads Berg, rozhovor (https://www.pushing-pixels.org/2013/02/08/illustrators-at-work-interview-with-mads-berg.html) [ověřeno ve vyhledávání].

### 4. Memphis a post-Memphis
- **Poznávací znaky:** klikyháky, terrazzo skvrny, pruhy, zubaté vzory, kontrastní černá a bílá s pastely a sytými barvami; plochy a vzor místo figury.
- **Co komunikuje:** drzost, hru, sebevědomou nekorektnost (původně proti „dobrému vkusu“).
- **Kde funguje / kde ne:** event, prostor, móda, merch, mladé FMCG; špatně pro důvěru a vážná témata.
- **Nástroje a výroba:** vzorová knihovna v Illustratoru, omezená paleta (Walala drží 4 barvy plus černou a bílou, aby se vzory snesly). Vzor odvozuj z místa nebo produktu, jinak je to šablona.
- **Prompt popis:** `bold postmodern pattern composition, squiggles, terrazzo dots, stripes and zigzags, four saturated colours plus black and white, flat graphic surfaces, no figures`
- **AI chyby:** vzory se slévají, přeplácanost bez hierarchie, náhodné 3D stíny.
- **Ukázky:** Camille Walala, Industry City Brooklyn (https://www.dezeen.com/2018/05/18/camille-walala-covers-brooklyn-building-colourful-memphis-style-graphics-industry-city-wanted-design/amp/) [ověřeno ve vyhledávání]; Walala, Eye on Design (https://eyeondesign.aiga.org/how-camille-walala-went-from-selling-cushions-on-a-market-to-designing-a-nightclub/) [ověřeno ve vyhledávání]; Creative Bloq, 10 ikonických příkladů Memphis (https://www.creativebloq.com/inspiration/10-iconic-examples-of-memphis-design) [ověřeno ve vyhledávání].

### 5. Corporate Memphis (anti-vzor, znát a nedělat)
- **Poznávací znaky:** plochá barva, dlouhé ohebné končetiny, malé hlavy bez obličeje, neurčitá pleť (fialová, modrá), vznášející se listy a bubliny, utopická pohoda. Původ obvykle připisován systému Alegria (Buck pro Facebook, 2017), sporné.
- **Co komunikuje:** anonymní tech firmu; dnes čte jako šablona.
- **Kde funguje / kde ne:** nikde pro novou značku; jen jako vědomá parodie.
- **Nástroje a výroba:** nedělat. Když klient chce „přátelské lidi“: postavy z jeho světa, skutečné proporce a pleť (`ilustrace.md`, sekce 2 a 10).
- **Prompt popis:** do negativního promptu: `no faceless figures with elongated bendy limbs, no purple or blue skin, no floating leaves and speech bubbles, no generic tech startup illustration`
- **AI chyby:** modely do něj padají samy, kdykoli prompt řekne „friendly people illustration“.
- **Ukázky:** Eye on Design, co říkají kritiky Corporate Memphis (https://eyeondesign.aiga.org/what-the-think-pieces-about-corporate-memphis-tell-us-about-the-state-of-illustration/) [ověřeno ve vyhledávání]; Wikipedia (https://en.wikipedia.org/wiki/Corporate_Memphis) [ověřeno ve vyhledávání]; Creative Bloq (https://www.creativebloq.com/news/corporate-memphis-style-is-dead) [ověřeno ve vyhledávání].

### 6. Organické tvary a bloby
- **Poznávací znaky:** měkké amorfní tvary, překryvy barev, žádné rohy; buď ploché, nebo s jemným přechodem; často jako systémový prvek, ne ilustrace s příběhem.
- **Co komunikuje:** klid, přírodu, měkkost, „lidskou“ technologii.
- **Kde funguje / kde ne:** wellness, potraviny, biotech, pozadí a motion; jako jediný obrazový prvek je prázdný.
- **Nástroje a výroba:** Illustrator (Blob Brush, Width tool), Figma, motion v After Effects. Tvar odvoď z něčeho skutečného (Storytel: monolitické černé tvary jako základ; &Walsh: příroda proteinu), jinak je to zakázaný gradientový blob.
- **Prompt popis:** `soft organic shapes derived from [REAL SOURCE], flat colours from the brand palette overlapping to make a third colour, matte, no gloss, no 3D, no gradient mesh`
- **AI chyby:** lesklé 3D bloby, duhové přechody, tvary bez vazby na značku.
- **Ukázky:** Illo, Storytel identita (https://illo.tv/storytel-visual-identity) [ověřeno ve vyhledávání]; Communication Arts, Flexible expressions (https://www.commarts.com/columns/flexible-expressions) [ověřeno ve vyhledávání]; &Walsh pro výrobce proteinů (https://www.creativeboom.com/work/walshs-clean-and-nature-inspired-identity-for-the-worlds-most-advanced-designer-proteins/) [ověřeno ve vyhledávání].

## B. Linka

### 7. Monoline
- **Poznávací znaky:** jedna tloušťka linky všude, kulatá zakončení, uzavřené nebo otevřené tvary, žádná nebo jedna výplňová barva; málo detailu.
- **Co komunikuje:** pořádek, lehkost, technickou přesnost.
- **Kde funguje / kde ne:** UI, spoty, ikony, B2B explainer, bílý prostor; na plakátu a obalu z dálky mizí.
- **Nástroje a výroba:** Illustrator nebo Figma tah (stroke), ne výplň, dokud není hotovo; pak Outline Stroke. Zapsat tloušťku vůči velikosti plochy. Pro lidskost jedna úmyslná nepravidelnost (Brian Rea je jemná linka s myšlenkou, ne technický monoline).
- **Prompt popis:** `single weight line illustration, uniform 2 px stroke at 1600 px width, round caps, mostly open shapes, one accent colour fill in one place, lots of white space`
- **AI chyby:** linka nestejně tlustá, čáry se nenapojují, ruce a prsty, zakázaný „people at laptops“ motiv.
- **Ukázky:** Tubik, ilustrační systém z monoline ikon (https://tubikstudio.com/blog/important-not-important-illustration-system-for-people-who-care/) [ověřeno ve vyhledávání]; Brian Rea, Modern Love (https://www.dutchuncle.co.uk/blog/illustrating-love-brian-reas-20-year-legacy-with-the-new-york-times-modern-love-column) [ověřeno ve vyhledávání]; Smashing Magazine, Brand illustration systems (https://www.smashingmagazine.com/2019/12/brand-illustration-systems-visual-identity/) [ověřeno ve vyhledávání].

### 8. Ligne claire (čistá linka)
- **Poznávací znaky:** stejně silná černá kontura všude, žádné šrafy, ploché sytě barevné výplně, žádné stíny nebo jen ploché, propracované prostředí a perspektiva; tradice Hergého, varianta „atomový styl“ 50. let.
- **Co komunikuje:** přehlednost, vypravěčství, evropskou komiksovou kulturu, inteligentní humor.
- **Kde funguje / kde ne:** editorial, cestovní ruch, mapy, wimmelbild, obal s příběhem; ne pro ikony a velmi malé formáty.
- **Nástroje a výroba:** Procreate nebo Illustrator s monoline štětcem, vrstva linky a pod ní ploché barvy (jako komiksový kolorista). Perspektivu stavět pořádně, tady se nefixluje.
- **Prompt popis:** `clear line comic illustration, uniform black contour on every shape, no hatching, flat bright colours, detailed architecture with correct perspective, even daylight, no shadows except small flat ones`
- **AI chyby:** linka se ztenčuje a mizí, šrafy a gradienty, deformovaná perspektiva, „Tintin“ postavy (riziko kopie).
- **Ukázky:** Vincent Mahé (https://www.itsnicethat.com/articles/vincent-mahe-editorial-illustrations-130417) [ověřeno ve vyhledávání]; Jan Van Der Veken (https://www.itsnicethat.com/articles/jan-van-der-veken) [ověřeno ve vyhledávání]; Janne Iivonen (https://www.creativeboom.com/work/janne/) [ověřeno ve vyhledávání].

### 9. Tlustý obrys a cartoon (včetně maskotů)
- **Poznávací znaky:** silná černá štětcová linka s mírnou modulací, plné ploché barvy pod ní, gag nebo pozorování, málo prostředí; postavy s jednou výraznou vlastností.
- **Co komunikuje:** přímost, humor, odvahu, „neber se vážně“.
- **Kde funguje / kde ne:** kampaň, social, merch, animace, maskot, sociální témata s nadsázkou; ne pro luxus a vážné finance.
- **Nástroje a výroba:** inkoust a štětec naskenovaný a vektorizovaný, nebo Procreate se štětcem s tlakem; Jullien podle výpisu kreslí jedním štětcem a barvu doplňuje digitálně. Maskot: pravidla a model sheet v `ilustrace.md`, sekce 4.
- **Prompt popis:** `bold brush ink outline with slight pressure variation, flat solid colour fills, simple characters with one exaggerated feature, visual gag, minimal background, no shading`
- **AI chyby:** příliš uhlazená linka (vektor bez ruky), smajlíkové obličeje, gag chybí, linka se láme na nesmyslných místech.
- **Ukázky:** Jean Jullien pro citizenM (https://www.creativeboom.com/work/jean-julliens-quirky-animations-introduce-two-new-hotels-in-paris-for-citizenm/) [ověřeno ve vyhledávání]; Jullien pro Childline (https://www.itsnicethat.com/articles/jean-jullien-childline) [ověřeno ve vyhledávání]; Animade, maskot Extra Nice pro It's Nice That (https://animade.tv/work/its-nice-that-extra-nice) [ověřeno ve vyhledávání].

### 10. Čmáranice a fix
- **Poznávací znaky:** rychlá smyčková linka, fix nebo štětcové pero se seříznutým hrotem, přetahy přes okraje, viditelný směr tahu, často jedna barva na papíře nebo bílá na černé.
- **Co komunikuje:** spontánnost, lidskost, ruku autora, neformálnost.
- **Kde funguje / kde ne:** kavárna, kultura, festival, social, ručně psaný tón; ne pro přesnou informaci a systémy se stovkami kusů.
- **Nástroje a výroba:** skutečný fix a sken (nejlepší), Procreate s fixovým štětcem s texturou, Illustrator Image Trace s ponechanými nepravidelnostmi. Kreslit rychle, vybírat z mnoha; pomalu kreslená čmáranice je vidět.
- **Prompt popis:** `loose felt tip marker drawing, fast looping single strokes, visible stroke direction and slight ink pooling, lines overshooting the forms, one colour on uncoated paper`
- **AI chyby:** čmáranice příliš rovnoměrná a dekorativní, falešné písmo, smyčky bez stavby tvaru.
- **Ukázky:** Cocolia, identita se smyčkami (https://itsnicethat.com/articles/cocolia) [ověřeno ve vyhledávání]; The Northern Block, fix se seříznutým hrotem (https://www.itsnicethat.com/articles/the-northern-block-hubsch-graphic-design-project-110923) [ověřeno ve vyhledávání]; Marion Deuchars, ručně psaná kampaň (https://www.itsnicethat.com/news/marion-deuchars-laurence-king-handwritten-campaign-160916) [ověřeno ve vyhledávání].

## C. Textura a zrno

### 11. Zrno a šumový přechod
- **Poznávací znaky:** ploché tvary stínované zrnitým sprejem místo hladkého gradientu, tečkování v tmavých místech, tlumené pastelové nebo filmové palety, měkké světlo, často malé postavy ve velké krajině.
- **Co komunikuje:** teplo, filmovou atmosféru, tichou současnost.
- **Kde funguje / kde ne:** editorial, plakát, kniha, onboarding; v malé velikosti a v kompresi sociálních sítí se zrno slije do špíny.
- **Nástroje a výroba:** Procreate nebo Photoshop s grain štětci, Illustrator (grain v Appearance, viz Tuts+). Zrno jen v tvarech a stínech, nikdy jako jedna vrstva šumu přes celek (to je filtr).
- **Prompt popis:** `flat shapes shaded with fine grainy spray instead of smooth gradients, stippling in dark areas, muted cinematic palette, soft side light, small figures in a large calm landscape, grain only inside shapes`
- **AI chyby:** šum přes celý obraz včetně pozadí, plastický hladký gradient pod zrnem, všechno pastelově fialové.
- **Ukázky:** Tom Haugomat, Grain Edit (https://grainedit.com/?p=8641) [ověřeno ve vyhledávání]; Haugomat pro Tesco, Handsome Frank (https://www.handsomefrank.com/insights/read/tesco_haugomat) [ověřeno ve vyhledávání]; Karolis Strautniekas, Folio (https://folioart.co.uk/illustrator/karolis-strautniekas/) [ověřeno ve vyhledávání]. Náš prompt: `smery/grain-art-plakat.md`.

### 12. Digitální kvaš a malířský look
- **Poznávací znaky:** matné krycí plochy, viditelný tah štětce na okrajích, kříďová světla, papír prosvítá v tenkých místech, omezená paleta, světlo zlaté hodiny.
- **Co komunikuje:** poezii, autorství, prémiovost, čas.
- **Kde funguje / kde ne:** kniha, obal, kampaň s emocí, editorial; ne pro UI a rychlé série spotů.
- **Nástroje a výroba:** Procreate (gouache štětce, papírová textura), Photoshop (Kyle T. Webster štětce), nebo hybrid: začít skutečnou kvaší, dokončit digitálně. Skutečné médium: `malba-a-tradicni-media.md`, sekce 8.
- **Prompt popis:** `digital gouache painting, opaque matte colour with visible brush drag at the edges, chalky highlights, paper texture showing in thin areas, limited palette of five colours, warm low evening light`
- **AI chyby:** lesk a airbrush, příliš mnoho detailu všude stejně, tahy bez směru tvaru, „kvaš“ bez stop štětce.
- **Ukázky:** Holly Stapleton, kvaš a digitál (https://www.creativeboom.com/work/holly-stapleton/) [ověřeno ve vyhledávání]; Apple, Victo Ngai v Procreate (https://apps.apple.com/us/story/id1470268360) [ověřeno ve vyhledávání]; Procreate, Janice Sung (https://procreate.com/insight/2018/janice-sung) [ověřeno ve vyhledávání].

## D. Tisk a retro

### 13. Riso emulace
- **Poznávací znaky:** 2 až 3 přímé barvy (fluo růžová, modrá, žlutá), průsvitný přetisk dá třetí barvu, nesoutisk, zrnitý raster, nerovnoměrné krytí.
- **Co komunikuje:** nezávislost, lokální kulturu, DIY.
- **Kde funguje / kde ne:** kultura, zin, kavárna, event, social; jako „riso“ filtr na korporátu působí jako kostým.
- **Nástroje a výroba:** každá barva na vlastní vrstvě ve stupních šedi, režim Multiply, posun o pár px, rastr a zrno na vrstvu; nejlepší je skutečný riso tisk a sken (`malba-a-tradicni-media.md`, Riso).
- **Prompt popis:** `two colour risograph look, fluorescent pink and blue ink only, translucent overprint making a purple third colour, slight misregistration, grainy halftone, uneven ink coverage, uncoated paper`
- **AI chyby:** plná CMYK barevnost, dokonalý soutisk, digitální šum místo rastru, víc než čtyři barvy.
- **Ukázky:** Rose Wong, riso knihy (https://www.itsnicethat.com/articles/rose-wong-risograph-txt-books-illustration-090320) [ověřeno ve vyhledávání]; Lauren Cory, riso mezi digitálem a analogem (https://www.itsnicethat.com/articles/lauren-cory-homestead-illustration-project-150524) [ověřeno ve vyhledávání]; 11:11 Collective, riso animace (https://www.itsnicethat.com/articles/1111-collective-graphic-design-discover-200325) [ověřeno ve vyhledávání].

### 14. Rastr a pop (halftone)
- **Poznávací znaky:** viditelné body rastru jako tón, silná kontura, primární barvy, komiksové výseky, často černobílý rastr plus jedna nebo dvě barevné plochy.
- **Co komunikuje:** hlasitost, retro, ironii, tisk a masovou kulturu.
- **Kde funguje / kde ne:** kampaň, móda, hudba, sport; rychle zevšední, Lichtenstein pastiš je klišé.
- **Nástroje a výroba:** Photoshop (Color Halftone na samostatném kanálu, ne na celku), Illustrator (Phantasm, halftone vzory), rastr v jednom úhlu a velikosti pro celý systém.
- **Prompt popis:** `pop print illustration, large visible halftone dots as the only shading, thick black contour, primary red, yellow and blue plus black, one flat colour block behind the figure`
- **AI chyby:** body různé velikosti a úhlu v jednom obraze, rastr deformovaný na tvaru, nesmyslné komiksové bubliny s textem.
- **Ukázky:** Gary Taxali (https://garytaxali.com/about-gary-taxali) [ověřeno ve vyhledávání]; Joseph McDermott, IllustrationX (https://www.illustrationx.com/news/1948/illustrator_profile_-_joseph_mcdermott) [ověřeno ve vyhledávání].

### 15. Sítotisk look (gig poster)
- **Poznávací znaky:** 2 až 5 krycích barev, každá s ostrou hranou, přetisk a „trapping“, drobné nečistoty, papírová textura, ruční písmo integrované do obrazu.
- **Co komunikuje:** řemeslo, hudbu, sběratelskost, nákladově poctivý tisk.
- **Kde funguje / kde ne:** plakát, merch, pivo, festival, limitovaná edice; v UI a malých spotech ztrácí smysl.
- **Nástroje a výroba:** kresba po barevných separacích (jako pro skutečný tisk), Photoshop kanály nebo Illustrator s přímými barvami; tisknout skutečně, kde to jde.
- **Prompt popis:** `screen printed poster, four opaque flat inks with crisp edges, slight overprint where colours meet, small specks and uneven ink density, cream stock texture, integrated hand drawn lettering`
- **AI chyby:** gradienty mezi barvami, víc barev než u sítotisku, „vintage“ škrábance po celém obraze.
- **Ukázky:** Landland (https://www.itsnicethat.com/articles/landland) [ověřeno ve vyhledávání]; Telegramme Studio (https://www.itsnicethat.com/articles/telegramme) [ověřeno ve vyhledávání]; Communication Arts, Joining the gig poster revolution (https://commarts.com/columns/joining-the-gig-poster-revolution) [ověřeno ve vyhledávání].

### 16. Dřevoryt, linoryt a rytina digitálně
- **Poznávací znaky:** černý reliéf, bílé řezy dlát (linoryt hrubé, rytina jemné paralelní šrafy sledující tvar), žádné tónové přechody, tón jen hustotou čar.
- **Co komunikuje:** tradici, poctivost, dědictví, „vyrobeno rukou“.
- **Kde funguje / kde ne:** potraviny, alkohol, řemeslo, etikety, heritage; riziko „craft beer klišé“.
- **Nástroje a výroba:** scratchboard v Procreate (černá plocha, vyškrabávat bílou), Illustrator s vlastními štětci (Tuts+), Photoshop štětce. Šrafy musí sledovat tvar, jinak to je filtr. Skutečný linoryt: `malba-a-tradicni-media.md`.
- **Prompt popis:** `relief print look, bold black areas with white gouge cuts following the form, fine parallel engraving lines for tone, no gradients, slight ink speckle, one colour on cream paper`
- **AI chyby:** šrafy nesledují tvar, míchání perokresby a rytiny, nesmyslná textura dláta, nečitelné detaily.
- **Ukázky:** Michael Halbert, scratchboard (https://theinspirationgrid.com/scratchboard-illustrations-by-michael-halbert) [ověřeno ve vyhledávání]; Steven Noble, scratchboard (https://stevennoble.com/blog/tag/scratchboard-art/) [ověřeno ve vyhledávání]; Royal Academy, jak funguje dřevoryt (https://royalacademy.org.uk/article/magazine-woodwork-how-does-it-work-anne-desmet-ra) [ověřeno ve vyhledávání].

### 17. Psychedelie a 70s
- **Poznávací znaky:** tekoucí tvary, soustředné vlnité linie, obrysy opakované do vln, teplé palety (oranžová, hnědá, fialová) nebo komplementární vibrace, deformované písmo, surrealistické motivy.
- **Co komunikuje:** uvolnění, smyslovost, únik, nadsázku.
- **Kde funguje / kde ne:** hudba, alkohol, festival, móda, cannabis; ne pro důvěru a jasné vysvětlení.
- **Nástroje a výroba:** Illustrator (Offset Path pro vlny, Envelope Distort), Procreate. Jedna obsahová myšlenka, jinak je to tapeta.
- **Prompt popis:** `1970s psychedelic poster illustration, flowing shapes outlined by repeating concentric wavy lines, warm orange, brown and violet palette, surreal scale shifts, flat colour with light print grain`
- **AI chyby:** vlny se kříží a slévají, nečitelné „retro“ písmo, přeplněnost bez fokusu.
- **Ukázky:** Miro Denck (https://itsnicethat.com/articles/miro-denck-illustration-051217) [ověřeno ve vyhledávání]; Ellen van Engelen (https://www.itsnicethat.com/articles/ellen-van-engelen-280317) [ověřeno ve vyhledávání]; Adobe, trend Psych Out (https://blog.adobe.com/en/publish/2021/08/03/psych-out-design-is-funky-bold-trending-now) [ověřeno ve vyhledávání].

## E. Objem a 3D look

### 18. Papírový řez a vrstvy
- **Poznávací znaky:** vrstvy papíru s měkkým vrženým stínem mezi nimi, struktura papíru, ostré řezané hrany, omezená paleta barevných papírů, mělká hloubka.
- **Co komunikuje:** pečlivost, ruční práci, laskavost, sezónnost.
- **Kde funguje / kde ne:** Vánoce a sezóna, děti, kultura, známky, kampaň; v UI vypadá jako šablona Icons8.
- **Nástroje a výroba:** skutečný papír a foto (nejpoctivější), nebo digitálně: Photoshop vrstvy s texturou papíru a stínem z jedné strany, Blender pro kontrolu světla (Eiko Ojala kombinuje kresbu s papírovou texturou a stínem). `3d.md` pro světlo.
- **Prompt popis:** `layered cut paper illustration, five sheets of coloured paper stacked with soft short shadows from the top left, visible paper fibre, crisp cut edges, shallow depth, limited palette`
- **AI chyby:** stíny z různých stran, plastický lesk, papír bez tloušťky hran, příliš mnoho vrstev.
- **Ukázky:** Owen Gildersleeve (https://theinspirationgrid.com/handcrafted-worlds-layered-papercut-art-by-owen-gildersleeve/) [ověřeno ve vyhledávání]; Helen Musselwhite, Royal Mail a Chester Zoo (https://www.creativeboom.com/work/helen-musselwhite/) [ověřeno ve vyhledávání]; Eiko Ojala, editorial s papírovou texturou (https://www.thisiscolossal.com/2017/10/new-paper-textured-editorial-illustrations-by-eiko-ojala/) [ověřeno ve vyhledávání].

### 19. Izometrie (dobře udělaná vs clip art)
- **Poznávací znaky:** rovnoběžná projekce bez úběžníku, mřížka 30°, stejné měřítko všude; dobrá izometrie má hustý vlastní obsah (město klienta, skutečné procesy), drobné příběhy a humor, clip art má šedomodré servery a lidi u notebooků.
- **Co komunikuje:** přehled, systém, „celý svět na jedné ploše“.
- **Kde funguje / kde ne:** mapa, infografika, wimmelbild, explainer, kampaň s detailem; ne jako generický obrázek k SaaS (zákaz v `designing-visuals`).
- **Nástroje a výroba:** Illustrator s izometrickou mřížkou (DKNG kurz), Blender s ortografickou kamerou. Obsah inventarizovat ze skutečného světa klienta dřív, než se kreslí.
- **Prompt popis:** `isometric illustration on a 30 degree grid, no vanishing point, dense scene of [CLIENT'S REAL PLACES AND PROCESSES], many small story moments, flat colours with one consistent light direction, no servers, no laptops, no floating icons`
- **AI chyby:** porušená projekce (část v perspektivě), budovy se slévají, generické tech předměty.
- **Ukázky:** Rod Hunt, izometrické město pro reklamní kampaň (https://rodhunt.com/expansive-cityscape-advertising-campaign-illustration) [ověřeno ve vyhledávání]; DKNG, kurz izometrie (https://www.skillshare.com/en/classes/3D-Illustration-Creating-Isometric-Designs-in-Adobe-Illustrator/413873071) [ověřeno ve vyhledávání]; Folio, izometrické ilustrace (https://folioart.co.uk/illustration/style/isometric/) [ověřeno ve vyhledávání].

### 20. Low poly
- **Poznávací znaky:** fasetované plochy s plochým stínováním, viditelné trojúhelníky, analogické palety, často izometrické diorama.
- **Co komunikuje:** herní a digitální kulturu, retro 3D, hravou techniku.
- **Kde funguje / kde ne:** hry, tech event, motion, diorama; po roce 2015 rychle zestárl, bez vlastní myšlenky působí jako 2014.
- **Nástroje a výroba:** Blender nebo Cinema 4D, flat shading, decimate; světlo a barva rozhodují (Reynolds podle výpisu nemá pevný rozpočet polygonů, drží ostré fasety).
- **Prompt popis:** `low poly 3D diorama, faceted geometry with flat shading, visible triangles, analogous colour palette, soft single light, small isometric world on a floating base`
- **AI chyby:** hladké zaoblení mezi fasetami, smíšená hustota polygonů, plastový lesk.
- **Ukázky:** Timothy J. Reynolds, Vice (https://www.vice.com/en/article/tim-reynolds-ilow-poly-isometric-worldsi-are-a-fantastical-feast-for-the-eyes) [ověřeno ve vyhledávání]; Reynolds, Dribbble rozhovor (https://dribbble.com/stories/2012/10/24/timeout-with-timothy-j-reynolds) [ověřeno ve vyhledávání].

### 21. Soft 3D a clay
- **Poznávací znaky:** měkké zaoblené tvary, matný povrch s jemnou nerovností (otisky prstů), měkké světlo, sytá jednoduchá paleta, „mačkatelnost“.
- **Co komunikuje:** hravost, chuť, dotek, přístupnost.
- **Kde funguje / kde ne:** FMCG, sladkosti, děti, app, social, animace; nejvíc zaplavený AI styl, bez vlastní tvarové abecedy splývá.
- **Nástroje a výroba:** skutečná plastelína a foto (Hudson Christie), nebo Blender (subdivision, displacement pro otisky, SSS). Nedokonalost řídit: otisky, švy, prach. Detail v `3d.md`.
- **Prompt popis:** `handmade clay look, matte modelling clay with visible fingerprints and small seams, slightly uneven rounded forms, soft studio light from above, simple saturated palette, shallow depth of field`
- **AI chyby:** lesklý plast místo hlíny, dokonale symetrické tvary, všechno „cute“ se stejnýma očima, gradientové pozadí.
- **Ukázky:** Burn & Broad pro Nike, 3D s texturou hlíny (https://www.itsnicethat.com/news/burn-and-broad-nike-kids-never-done-playing-graphic-design-131022) [ověřeno ve vyhledávání]; Hudson Christie pro Clay, sponzorovaný obsah (https://www.itsnicethat.com/articles/clay-illustration-sponsored-content-130826) [ověřeno ve vyhledávání]; Lovers, My/Mochi (https://www.itsnicethat.com/news/lovers-my-mochi-advertising-220721) [ověřeno ve vyhledávání].

### 22. Chrom a Y2K
- **Poznávací znaky:** tekutý kov a zrcadlové odlesky, průsvitný plast, perleť, bublinové 3D písmo, tribal a hvězdičky, gradienty ostré modré a stříbrné.
- **Co komunikuje:** rychlost, digitální módu, nostalgii po roce 2000.
- **Kde funguje / kde ne:** hudba, móda, streetwear, launch, merch; krátká trvanlivost (Eye on Design se ptá, jestli vydrží), na dlouhou identitu riskantní.
- **Nástroje a výroba:** Blender nebo Cinema 4D s HDRI (odlesk dělá prostředí, ne materiál), Photoshop jen na doladění. Vlastní HDRI ze světa značky odliší od stocku.
- **Prompt popis:** `liquid chrome 3D form with mirror reflections of [SPECIFIC ENVIRONMENT], bubbly inflated shapes, cool blue and silver palette, dark studio background, crisp highlights`
- **AI chyby:** odlesky bez prostředí (šedý šum), nesmyslné písmo v chromu, totožný look jako tisíce stockových sad.
- **Ukázky:** Eye on Design, Y2K je zpět (https://eyeondesign.aiga.org/the-y2k-aesthetic-is-fully-back-but-can-it-stick-around/) [ověřeno ve vyhledávání]; Eye on Design, tekutý kov (https://eyeondesign.aiga.org/the-futuristic-gleam-of-liquid-metal-is-everywhere-right-now-heres-why/) [ověřeno ve vyhledávání]; Dribbble, Y2K trendy (https://dribbble.com/stories/2022/06/02/y2k-design-trends) [ověřeno ve vyhledávání].

## F. Pixel a digitálně nativní

### 23. Pixel art
- **Poznávací znaky:** pevná pixelová mřížka, omezená paleta (často 8 až 32 barev), ruční anti-aliasing nebo žádný, dithering pro tón, izometrická nebo boční herní perspektiva.
- **Co komunikuje:** herní kulturu, nostalgii, komunitu, digitální řemeslo.
- **Kde funguje / kde ne:** hry, tech, merch, social, animace, velká města plná detailu; v tisku vyžaduje zvětšení po celých násobcích.
- **Nástroje a výroba:** Aseprite, Photoshop s Nearest Neighbor, pevné plátno (např. 128 × 128) a export po celých násobcích. Nikdy zmenšovat fotku, kreslit pixel po pixelu.
- **Prompt popis:** `hand placed pixel art at 128 by 128 resolution, strict pixel grid, limited palette of 16 colours, no anti aliasing blur, dithering for shading, side view game perspective, crisp scaled up without smoothing`
- **AI chyby:** pixely různé velikosti v jednom obraze, rozmazané hrany, nekonzistentní mřížka, „pixel filtr“ na fotce. Kontrolovat zoomem.
- **Ukázky:** eBoy, zakázky (https://www.eboy.com/pages/commissions) [ověřeno ve vyhledávání]; The Verge, dokument eBoy and the perfection of pixels (https://vimeo.com/99745654) [ověřeno ve vyhledávání]; Jude Buffum, pixel art pro značky a obaly (https://www.behance.net/judebuffum) [ověřeno ve vyhledávání].

### 24. ASCII a dithering
- **Poznávací znaky:** 1-bit (černá a papír), tón jen vzorem teček (Bayer pravidelný, Atkinson rozptýlený), nebo znaky písma jako pixely; obvykle fotka nebo 3D převedené do vzoru.
- **Co komunikuje:** technickou kulturu, terminál, underground, „surové“ AI a dev nástroje.
- **Kde funguje / kde ne:** dev tools, AI, kultura, web, motion; drobný dithering v tisku a kompresi zmizí nebo moaréuje.
- **Nástroje a výroba:** Photoshop (Indexed Color, Diffusion), Ditherpunk nebo vlastní skript (p5.js, Processing), TouchDesigner pro pohyb. Zvolit jeden algoritmus a velikost bodu pro celý systém.
- **Prompt popis:** `1-bit dithered image, near black on paper white only, ordered Bayer dot pattern for all tones, visible square pixels, no greys, high contrast subject`
- **AI chyby:** šedé tóny, nepravidelný rozmazaný vzor, ASCII znaky jako nesmysly.
- **Ukázky:** Denis Kuchta, pixelizovaná identita Art Vilnius (https://www.itsnicethat.com/articles/denis-kuchta-art-vilnius-300916) [ověřeno ve vyhledávání]; Cartesia, identita s ditheringem a duotónem (https://visie.io/media/brand-identity-2024-589661) [ověřeno ve vyhledávání].

### 25. Generativní a procedurální
- **Poznávací znaky:** obraz vzniká z pravidel a dat (tvarová sada, parametry, náhoda se semínkem), každá aplikace jiná, ale zjevně ze stejné rodiny.
- **Co komunikuje:** živost, data, otevřenost, instituci, která se mění.
- **Kde funguje / kde ne:** kultura, festival, instituce, tech, motion, personalizace; špatně, když logika nemá obsah (náhodný šum jako dekor).
- **Nástroje a výroba:** p5.js, Processing, TouchDesigner, Figma pluginy, Cavalry; skill `algorithmic-art`. Nejdřív věta, co data znamenají (ADC: tvary vázané na význam z veřejných materiálů), pak parametry a hranice, které drží značku.
- **Prompt popis:** (AI obraz tu nepomůže, styl je kód) pro moodboard: `generative system made of six simple shapes arranged by rules, many variations of one family, flat brand colours, grid based, clean`
- **AI chyby:** generovaný obraz jen „vypadá“ generativně, ale nemá pravidla, takže nejde zopakovat.
- **Ukázky:** CLEVER°FRANKE, ADC identita (https://www.cleverfranke.com/project/adc-brand-identity) [ověřeno ve vyhledávání]; Field, Scalable Storytelling pro festival architektury (https://field.io/work/scalable-storytelling) [ověřeno ve vyhledávání]; Hex, TBMC (https://www.hex.inc/work/the-brand-memory-company) [ověřeno ve vyhledávání].

## G. Expresivní a editorial

### 26. Naivní a dětský
- **Poznávací znaky:** vratké linky, nerovné tvary, ploché kompozice bez perspektivy, sytá barva, proporce podle důležitosti, ne podle skutečnosti.
- **Co komunikuje:** upřímnost, laskavost, malou poctivou firmu, „nic neschováváme“.
- **Kde funguje / kde ne:** potraviny, mléčné a dětské výrobky, kavárny, malé značky; nedokonalost potřebuje pevnou strukturu kolem (`../branding/naive-design.md`).
- **Nástroje a výroba:** skutečná kresba (pastelky, fix, levný papír), sken; Procreate s nevyhlazenou linkou. Kreslit levou rukou nebo rychle, nefixlovat zpětně.
- **Prompt popis:** `naive drawing with wobbly crayon lines, uneven shapes, flat composition with no perspective, objects sized by importance, bright saturated colours, paper texture, sincere and unpolished`
- **AI chyby:** „falešně dětské“ (uhlazené vektory s nakřivo), dokonalá symetrie, stejné obličeje.
- **Ukázky:** Simpy pro Them 1888, měkká ilustrace místo zlatomodrého kategorického kódu (https://creativeboom.com/news/simply-brings-danish-design-to-the-asian-milk-powder-market) [ověřeno ve vyhledávání]; Bun Studio, obal psích pamlsků (https://www.creativeboom.com/work/bun-studio/) [ověřeno ve vyhledávání]; Dieline, Kids are the new creative (https://newsletter.thedieline.com/p/shelf-life-125-kids-are-the-new-creative) [ověřeno ve vyhledávání].

### 27. Konceptuální editorial (vizuální metafora, i jako koláž)
- **Poznávací znaky:** jedna myšlenka, dva spojené předměty nebo posunutý význam, minimum prvků, styl podřízený pointě; často foto koláž s archivními obrazy (`kolaz.md`).
- **Co komunikuje:** inteligenci, překvapení, respekt ke čtenáři.
- **Kde funguje / kde ne:** editorial, výroční zpráva, B2B kampaň, obálka, plakát s tématem; ne jako výplň bez textu, ke kterému patří.
- **Nástroje a výroba:** skica tužkou na 20 až 50 malých miniaturách, teprve pak styl (Niemann podle NPR začíná pointou a pracuje pozpátku). Metafory stárnou, kontroluj klišé (žárovka, šachy, puzzle). Postup v `ilustrace.md`, sekce 3.
- **Prompt popis:** AI neumí myšlenku; prompt až pro hotovou skicu: `conceptual editorial illustration of [THE APPROVED VISUAL METAPHOR IN ONE SENTENCE], two or three elements only, large empty background, [CHOSEN STYLE FROM THIS CATALOGUE]`
- **AI chyby:** doslovná ilustrace titulku, klišé metafory, přeplněná scéna místo jedné pointy.
- **Ukázky:** Christoph Niemann v rozhovoru pro It's Nice That (https://itsnicethat.com/features/christoph-niemann-in-conversation-illustration-230919) [ověřeno ve vyhledávání]; Niemann, Colossal (https://www.thisiscolossal.com/2023/03/interview-christoph-niemann/) [ověřeno ve vyhledávání]; Chantal Jahchan, koláž s jedním sdělením (https://www.itsnicethat.com/articles/nicer-tuesdays-new-york-february-chantal-jahchan-110425) [ověřeno ve vyhledávání]; Mark Harris, foto koláž (https://www.itsnicethat.com/articles/mark-harris-illustration-discover-300425) [ověřeno ve vyhledávání].

### 28. Anime a manga vliv
- **Poznávací znaky:** výrazné oči a stylizované vlasy, cel shading (ploché stíny s ostrou hranou), rychlostní linky, dramatické úhly kamery, jídlo a předměty kreslené s láskou a leskem.
- **Co komunikuje:** energii, fanouškovskou kulturu, mladé publikum, japonskou estetiku.
- **Kde funguje / kde ne:** food (ramen, fast food), gaming, beauty, streetwear, animované kampaně; bez skutečného autora z kultury působí jako přivlastnění nebo levný pastiš.
- **Nástroje a výroba:** Clip Studio Paint, Procreate; cel shading na samostatných vrstvách. Pro kampaň spolupráce se skutečným anime režisérem nebo studiem (Wagamama s Mads Broni a Passion Animation).
- **Prompt popis:** `anime influenced illustration, clean lineart, cel shading with hard edged flat shadows, dynamic low camera angle, speed lines, food drawn with glossy loving detail, saturated evening palette`
- **AI chyby:** generický „AI anime“ obličej (všichni stejní), přesycený lesk, chybné ruce, nečitelné japonské znaky.
- **Ukázky:** Wagamama, kampaň s Mads Broni a Passion Animation Studios (https://www.creativeboom.com/work/an-anime-inspired-campaign-for-wagamama-by-danish-anime-director-mads-broni-and-passion-animation-studios/) [ověřeno ve vyhledávání]; Shiseido, influenceři jako manga (https://lbbonline.com/news/influencers-become-manga-illustrations-for-beauty-brand-shiseido) [ověřeno ve vyhledávání]; Acky Bright o globálních spolupracích (https://animecorner.me/japanese-illustrator-acky-bright-discusses-global-collaborations-and-original-work-at-anime-expo-2025/) [ověřeno ve vyhledávání].

## Jak styl napojit na systém značky

- **Zamknout tři věci dřív než cokoli dalšího:** paleta s rolemi (pozadí, hmoty, akcent na jednom místě, linka nebo nejtmavší tón), tloušťka linky vůči velikosti plochy (nebo „bez linky“), míra detailu pro každou velikost (hero tři úrovně, spot dvě, ikona jedna). [praxe]
- **Styl ohnout, ne převzít:** tvarovou abecedu odvoď z loga, písma nebo produktu (`ilustrace.md`, sekce 2). Riso, rastr nebo zrno ber jako jedno pravidlo textury s logikou média, ne jako vrstvu navíc.
- **Jeden styl na systém.** Dva styly jen s jasnou rolí (např. ligne claire pro scény, monoline pro UI spoty), se sdílenou paletou a tloušťkou linky.
- **Zapsat do manuálu** jako „ano / ne“ dvojice a stylový blok promptu, který se nemění (postup série v `ilustrace.md`, sekce 8).

## Rychlý test stylu (3 rámce)

Než se styl navrhne Kubovi nebo klientovi, udělej v něm tři kusy se skutečným obsahem klienta:
1. **Hero** (plakát, obal nebo hlavní obraz webu): nese myšlenku a projde testem zakrytého loga?
2. **Spot** (jedna věc, 200 až 400 px): drží styl i s jedním předmětem, nebo se rozpadne na clip art?
3. **Malá velikost** (48 px, favicon, ikona, náhled v feedu): čte silueta, nezmizí textura, nezmizí linka?
Vedle sebe v Figmě, na světlém i tmavém pozadí. Když jeden ze tří selže, styl pro tuhle značku nesedí, nebo potřebuje pravidlo pro malé velikosti. [praxe]

## Typické chyby

- Styl vybraný podle trendu nebo Pinterestu, ne podle osobnosti a použití.
- Look bez řemesla: filtr přes celek (šum, rastr, papír), místo textury s logikou média.
- Dva až tři styly v jednom systému bez rolí (obrys vedle bezobrysu, různé perspektivy).
- Styl, který v kategorii používají všichni (soft 3D v FMCG, bloby ve wellness, izometrie v SaaS).
- Kopie konkrétního žijícího autora místo převzetí mechanismu (negativní prostor, počet barev, ořez).
- Styl bez myšlenky: hezké, přenosné ke konkurenci.
- Neověřená malá velikost: hero funguje, ikona je šmouha.

## Kontrolní seznam

1. Styl vybraný z osobnosti a použití; jednou větou proč tenhle a ne vedlejší.
2. Kategorie klienta prověřená: styl ji neopakuje.
3. Paleta s rolemi, tloušťka linky a míra detailu zapsané.
4. Tři rámce (hero, spot, malá velikost) se skutečným obsahem, vedle sebe.
5. Textura a efekty mají logiku média, nejsou filtr přes celek.
6. Finální prompt bez jména žijícího autora, s řádkem „Prompt popis“ upraveným na značku.
7. AI chyby daného stylu zkontrolované ve 100 % (sekce u stylu), ruce a písmo vždy.
8. Ukázky v moodboardu otevřené a zkontrolované (tady jsou jen z výpisu vyhledávání).
9. Zákazy z `designing-visuals` (gradientové bloby, izometrický clip art, lidé u notebooků, Corporate Memphis) dodržené.

## Kde hledat inspiraci

- **Ceny a ročenky:** Society of Illustrators (výroční soutěž a ročenka), AOI World Illustration Awards, Communication Arts Illustration Annual, American Illustration, 3x3 Illustration Annual, D&AD (kategorie Illustration).
- **Magazíny:** It's Nice That (tagy Illustration, Risograph), Creative Boom (Illustration), AIGA Eye on Design, Creative Review, Grain Edit (mid-century a retro), Colossal.
- **Agentury (portfolia podle stylu):** Folio (stránky podle stylu, např. isometric), Handsome Frank, Dutch Uncle, IllustrationX (styly jako wood engraving, anime), Début Art, Jelly London.
- **Platformy:** Behance kurátorované galerie (Illustration), Dribbble jen pro UI a spot styly, Procreate Insight pro procesy.
- **Postupy:** Tuts+ (grain, linorytové štětce), Skillshare kurzy konkrétních autorů (DKNG izometrie).

**Neověřeno:** žádná stránka nenačtena v plném znění (fetch blokovaný pro itsnicethat.com a další); všechny ukázky jen z výpisu vyhledávání, obsah obrázků jsme neviděli. Tvrzení o technice autorů (Jullien štětec plus digitální barva, Reynolds bez rozpočtu polygonů, Walala čtyři barvy) jen z výpisů. Prompt popisy a AI chyby jsou praxe a odvození, na zakázce nevyzkoušené. Nenalezeno: kvalitní případová studie Corporate Memphis přímo od Bucku, Creative Review zdroje (ve výsledcích nebyly), silná brandová ukázka čistého zrna a čistého ditheringu.

## Zdroje

- Rešerše 28. 11. 2026, jen výpisy vyhledávání (fetch v cloudu blokovaný, žádná stránka nenačtena v plném znění). Hlavní zdroje: It's Nice That (https://www.itsnicethat.com), Creative Boom (https://www.creativeboom.com), AIGA Eye on Design (https://eyeondesign.aiga.org), Communication Arts (https://www.commarts.com), Creative Bloq (https://www.creativebloq.com), Dezeen (https://www.dezeen.com), agentury Folio (https://folioart.co.uk), Handsome Frank (https://handsomefrank.com), Dutch Uncle (https://www.dutchuncle.co.uk), IllustrationX (https://www.illustrationx.com).
- Corporate Memphis: https://en.wikipedia.org/wiki/Corporate_Memphis, https://eyeondesign.aiga.org/what-the-think-pieces-about-corporate-memphis-tell-us-about-the-state-of-illustration/, https://www.creativebloq.com/news/corporate-memphis-style-is-dead.
- Y2K a chrom: https://eyeondesign.aiga.org/the-y2k-aesthetic-is-fully-back-but-can-it-stick-around/, https://eyeondesign.aiga.org/the-futuristic-gleam-of-liquid-metal-is-everywhere-right-now-heres-why/.
- Generativní identity: https://www.cleverfranke.com/project/adc-brand-identity, https://field.io/work/scalable-storytelling.
- Výroba: Tuts+ grain v Illustratoru (https://design.tutsplus.com/tutorials/how-to-make-grain-noise-textures-in-illustrator--cms-40662), Tuts+ linorytové štětce (https://design.tutsplus.com/tutorials/create-a-set-of-art-brushes-you-can-use-to-make-a-linocut-style-illustration--cms-21964).
- Konkrétní ukázky u každého stylu. Poznávací znaky, nástroje, prompty a AI chyby jsou praxe a odvození, ne studie.
