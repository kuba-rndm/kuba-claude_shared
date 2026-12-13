---
tema: Malba a tradiční média ve značce (olej, kvaš, akvarel, akryl, riso, linoryt, uhel), jak je řídit, aby nevypadaly jako AI
zdroj: viz Zdroje na konci
jistota: střední (řemeslo malby vysoká, AI tells a prompty praxe a hypotézy, na zakázce zatím nevyzkoušeno)
aktualizovano: 2026-11-30
---

# Malba a tradiční média ve značce

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Malba jako vizuál kampaně nebo obalu | §1 Proč malba, §2 Řemeslo oleje, §5 Hybridní postupy |
| AI malba, která nevypadá jako AI | §3 Proč AI malba vypadá jako AI, §4 Jak promptovat, §9 Kostry promptů, Typické AI chyby |
| Riso, linoryt, kvaš, akvarel nebo uhel | §8 Další média v kostce, §9 Kostry promptů |
| Zadání ilustrátorovi nebo malíři | §6 Zadání, §7 Právo a etika |
| Kontrola před odevzdáním | Kontrolní seznam |

Kdy použít: projekt chce malovaný key visual, malovanou ilustraci na obal, ručně dělanou texturu nebo tiskový look (riso, linoryt). Cíl: výsledek čte jako udělaný člověkem z barvy a papíru, ne „AI painting“.

Souvisí: obrazová pravidla v `.claude/skills/designing-visuals/SKILL.md` (Imagery), stavba promptu v `.claude/skills/nano-banana-prompting/SKILL.md`, kurátorovaný stylový prompt `knowledge/remeslo/smery/grain-art-plakat.md`, nedokonalost na pevné struktuře `knowledge/branding/naive-design.md`.

## 1. Proč malba ve značce, a kdy ne

- Ruční médium dnes nese signál „nešli jsme zkratkou“. Puresport (sportovní výživa) nahradil AI produktové fotky čtyřmi ručně malovanými zátišími (olej, akvarel, akryl, kvaš), obal musel zůstat dominantní, jako vyjádření „no shortcuts“. [důkaz] (Creative Review; jeden zdroj)
- Obaly: Tesco Finest čaje (Tom Haugomat, agentura Coley Porter Bell), požadavek na kompozice, ze kterých jdou vyjmout prvky pro různé plochy obalu [důkaz] (Creative Boom). Jim Beam Flavored (dřevoryty Andrew Davidson), Bettys Vánoce 2024 (Laura Barrett) [důkaz] (Mendola, katalog agentury, ne nezávislý zdroj).
- Digitální ilustrátoři vědomě vracejí viditelný tah, hrubé okraje a zrno papíru, protože hladká dokonalost začala číst jako AI [praxe] (Creative Bloq).
- Ne: když malba nemá vztah k myšlence ani k produktu (jen „aby to bylo hezké“), u dat, financí a UI, kde musí obraz nést přesnou informaci. Malba je styl celé série, ne jednoho postu. [praxe]

## 2. Řemeslo oleje: co dělá obraz obrazem

Pořadí rozhodnutí u malíře (a stejné pořadí v promptu): hodnoty → kompozice → teplota světla → barva → hrany → tah. [praxe]

**Hodnotová struktura před barvou**
- Notan (jap. „tma a světlo“): kompozice ve dvou až třech hodnotách (bílá, střední šedá, černá) jako náčrtek před malbou. Slabá kompozice se ukáže dřív, než se maluje. [praxe] (Gurney, Will Kemp)
- Jedna hodnota má zabírat většinu plochy; když náčrtek vypadá přeplácaně, přeskládat. [praxe] (Gurney)
- Test pro AI výstup: převést do černobílé a rozmazat. Pokud nezbydou dvě až tři čitelné hmoty, obraz nemá hodnotový plán. [hypotéza, odvozeno z praxe malířů]

**Omezená paleta**
- Zornova paleta: obvykle žlutý okr, červená (rumělka nebo kadmiová), slonovinová černá, titanová bílá. Nutí stavět formu hodnotou, ne odstínem, nejlíp sedí na portrét a pleť. [praxe] (Draw Paint Academy, Natural Pigments) Zda ji Zorn opravdu používal výhradně: neověřeno, zdroje se liší.
- Obecně: tři až pět pojmenovaných pigmentů drží sérii pohromadě líp než hex barvy. V promptu psát pigmenty (yellow ochre, ultramarine, burnt sienna), ne „vibrant colors“. [hypotéza]

**Světlo a teplota**
- Teplé proti studenému je nejzákladnější barevný vztah. Stín není nepřítomnost světla, ale oblast osvětlená jiným zdrojem (obloha, odraz). Teplé světlo obvykle dává studenější stíny a naopak. [praxe] (Gurney, Color and Light)
- Jeden hlavní zdroj světla, jasně pojmenovaný (okno vlevo, pozdní odpoledne). Víc zdrojů a „rim light“ ze všech stran je filmový, ne malířský jazyk. [praxe]

**Hrany**
- Tvrdá (ostrý přechod), měkká (postupný), ztracená (hranu tušíš, nevidíš). Tvrdé vystupují, měkké ustupují. Nejtvrdší hrana a největší kontrast patří ohnisku. [praxe] (Draw Paint Academy, Art Studio Life, Proko)
- Obraz s jedním typem hran (všechno ostré nebo všechno rozmazané) je plochý. Variabilita hran je jeden z nejsilnějších znaků ruky. [praxe]

**Tah a nanášení**
- Alla prima: mokré do mokrého, v jednom sezení, barvy se míchají na plátně, viditelné tahy, svěžest. Vrstvená malba: lazury (tenké průsvitné vrstvy přes zaschlou podmalbu), pravidlo „fat over lean“ (každá další vrstva víc oleje, jinak praská; jde o obsah oleje, ne tloušťku). [praxe] (Royal Talens, Eclectic Light)
- Impasto: hustá barva se stopou štětce nebo špachtle, světla bývají nejhustší, stíny tenké a průsvitné. [praxe]
- Tah sleduje tvar, který popisuje (kolem válce, po směru vlasů); vedle zahuštěných míst jsou klidná místa, kde malíř zjednodušil. [praxe] (vícero průvodců, bez přímého studijního důkazu)

**Podklad a fyzické stopy**
- Plátno (vazba viditelná v tenkých místech, ne přes impasto), lněné vs bavlněné, deska (hladší), papír na olej. Prosvítající tónovaný podklad (imprimatura v siena nebo okru) mezi tahy. [praxe]
- Stopy, které AI vynechává: nedomalované okraje, prosvítající podmalba nebo uhlový náčrt, stékance terpentýnu, změna záměru (pentimento), nerovnoměrný lesk. Dávkovat do vedlejších míst, ne do ohniska. [praxe]

## 3. Proč AI malba vypadá jako AI

- Studijně: lidé AI malbu od lidské rozeznají sotva nad náhodou, takže „pozná se to vždy“ neplatí; jednotlivé znaky jsou slabý důkaz. [důkaz, slabý] (studie z 2025 citovaná v přehledech, originál neověřen)
- Pro značku ale nejde o detekci, jde o kvalitu. Typické vady, které laik vnímá jako „levné“ [praxe/hypotéza]:
  - stejná hustota detailu všude, žádná hierarchie ohniska;
  - plastová, lakovaná hladkost a „glow“, kůže jako vosk;
  - tahy bez logiky tvaru (náhodná textura přes hotovou fotku), na všech místech stejně velké;
  - hrany buď všude rozmazané, nebo všude ostré;
  - přesycené barvy, žádné šedé tóny, světlo z více stran;
  - textura plátna rovnoměrně přes celý obraz včetně impasta;
  - fotografická perspektiva a hloubka ostrosti (bokeh) v „malbě“;
  - pseudo podpis, zmatené ruce a předměty.

## 4. Jak promptovat AI na autentickou malbu

Platí obecná stavba z `nano-banana-prompting` (věty, ne tagy; nejdůležitější první). Google sám doporučuje pojmenovat styl a médium konkrétně („pastel painting“, „charcoal drawing“) a odkazovat na umělecké směry. [důkaz] (Imagen prompt guide, Gemini tips) Navíc pro malbu [praxe/hypotéza]:

1. **Artefakt, ne styl.** „An oil painting on linen canvas, photographed flat in daylight“ místo „oil painting style“. Model pak kreslí předmět s fyzikou barvy.
2. **Médium, podklad, nástroj:** médium, podklad, velikost štětců (large flat bristle brushes, palette knife), technika (alla prima, visible underpainting).
3. **Hodnotový plán slovy:** „mostly dark low-key composition, one light shape on the product“, nebo přiložit vlastní notan náčrtek jako referenci kompozice.
4. **Paleta jako pigmenty**, tři až pět, plus „muted, greyed mid-tones“.
5. **Hrany a ohnisko:** „hardest edges and highest contrast only on [FOCAL]; lost edges in the background“.
6. **Směr nebo éra, ne žijící autor:** „late 19th century plein air“, „Dutch Golden Age still life“, „Ashcan School“, „Nordic naturalism“. Jména zemřelých mistrů jde použít pro techniku; žijící autory ve finálním promptu nejmenovat, převést na popis (sekce 7).
7. **Vyhnout se,** krátce na konci: no photographic depth of field, no glossy digital rendering, no glow, no text, no signature.
8. **Iterace slovy, ne hodem kostkou:** „same painting, thicker paint in the highlights, simplify the background into two values“. Gemini výslovně podporuje opravy v konverzaci. [důkaz] (Google Developers)

**Série a konzistence**
- Sepsat stylovou kartu (médium, podklad, paleta pigmentů, štětce, pravidlo hran, světlo, poměr stran) a vkládat ji do každého promptu doslova. [praxe]
- První schválený obraz přikládat jako referenci stylu („same medium, palette and brushwork as the reference“). [praxe] (také `grain-art-plakat.md`)
- Midjourney: `--sref` s obrázkem nebo kódem stylu, kód z `--sref random` jde znovu použít; verze sref volí `--sv`. [důkaz] (Midjourney docs)
- Měnit vždy jen jednu věc (motiv), nikdy styl a motiv naráz. [praxe]

## 5. Hybridní postupy (kvalita roste s podílem ruky)

Od nejlevnějšího po nejautentičtější [praxe, pořadí je hypotéza]:
1. **AI obraz + sken skutečné textury:** naskenovat nebo vyfotit plátno, papír, tahy štětce (boční světlo, aby byl vidět reliéf), vložit jako vrstvu (multiply nebo luminosity, nízká krytí) a maskou odkrýt jen tam, kde by barva byla tenká. (blogy o hybridních postupech, informativní)
2. **AI kompozice, ruční domalba:** AI navrhne kompozici a světlo, člověk přemaluje ohnisko a hrany digitálně (Procreate, Rebelle, ArtRage s fyzikou barvy) nebo fyzicky přes tisk.
3. **AI jako skica pro malíře:** výstup slouží jako reference kompozice, ilustrátor maluje skutečný obraz. Nejsilnější varianta pro KV a obal, který poběží roky.
4. **Fyzická malba, AI jen na adaptace:** originál se fotí a AI pomáhá s rozšířením formátu nebo variantami pozadí, ne s ohniskem.
- Vždy vést soubor zdrojů: co je AI, co sken, co ruka (název souboru, log promptů). Hodí se kvůli licenci i kvůli EU AI Act. [praxe]
- Pro sbírku textur: jednou namalovat a nafotit vlastní knihovnu (tahy oleje, kvaš na papíře, akvarelové skvrny, riso zrno, otisk linu) a používat ji napříč projekty. [hypotéza, stojí za vyzkoušení]

## 6. Zadání ilustrátorovi nebo malíři

Písemný brief obsahuje [praxe] (Illustrators Australia, Handsome Frank):
- projekt a myšlenku v jedné větě, kdo to uvidí, kde a jak velké (obal 8 cm vs billboard);
- médium a důvod (olej kvůli hloubce tmy, kvaš kvůli plochým barvám pro tisk), nebo nechat volbu na autorovi;
- počet obrazů, formáty, co musí jít vyjmout jako samostatné prvky (Tesco: extrahovatelné prvky pro různé plochy obalu);
- povinné prvky (produkt, obal musí být čitelný, logo místo), paleta značky, co je tabu;
- reference jako směr, ne předlohu ke kopii; ukázat i hodnotový náčrtek;
- licence: účel, média, území, doba; autor obvykle drží copyright a dává licenci; v ceně jedna až dvě korektury, další placené; storno poplatek. Česká strana: smlouva podle autorského zákona, kontrolovat s pravidlem v prace/CLAUDE.md (není v kopii). [praxe]
- Postup: skica v hodnotách → barevná skica → finální obraz → foto nebo sken originálu ve vysokém rozlišení (kdo fotí a v jaké kvalitě, patří do zadání). [praxe]

## 7. Právo a etika

- Styl sám o sobě není autorským právem chráněný (US Copyright Office), ale Office v Part 3 (pre-publication, květen 2025) uvádí, že napodobení stylu umožněné tréninkem může poškodit trh autora; nezávazné a sporné. [důkaz] (Lowenstein Sandler, sekundárně)
- Andersen v. Stability AI: žaloba umělců běží, nárok na „in the style of“ přes právo na podobu soud zatím nerozhodl. [důkaz] (Knowing Machines)
- EU AI Act čl. 50 platí od 2. 8. 2026: obsah, který může klamat (deepfake), musí být označený; u zjevně uměleckého díla stačí zmínka, která nekazí dílo. AI obrázek produktu, který může klamat o jeho vzhledu, je podle návrhu pokynů deepfake; skutečný produkt na AI pozadí obvykle ne. [důkaz] (text čl. 50, komentáře advokátních kanceláří; finální pokyny ověřit)
- Naše pravidlo (hybrid): žijící umělce klidně v zadání a moodboardu; jejich jméno v promptu jen při hledání směru. Ve finálním a klientském promptu nikdy: převést na popis stylu a konkrétních věcí (technika, médium, světlo, paleta, kompozice, proporce, textura, směr, éra) a přiložit naše schválené pokusy jako referenci. Když klient chce konkrétního žijícího autora, zaplatit si ho. Celé znění v `README.md`. [Kubovo rozhodnutí, 28. 11. 2026]
- Produkt na malbě musí odpovídat skutečnosti (tvar, barva, etiketa), jinak jde o klamání, ne o styl. [praxe]

## 8. Další média v kostce

**Kvaš (gouache)**
- Znaky: neprůhledná, matná, nesvítí; ploché barevné plochy s jemnou nerovností tahu, rozpíjí se znovu vodou, takže okraje vrstev mírně změknou. Médium plakátů, módní ilustrace a animace poloviny 20. století, protože se dobře reprodukovala. [praxe] (Jackson's, Art in Context)
- AI chyby: lesk, gradienty jako airbrush, příliš čisté vektorové hrany, „kvaš“ bez stop štětce.
- Kotvy: opaque matte gouache on cold-press paper, flat shapes with visible brush drag, slightly chalky lights, mid-century poster illustration, limited palette of [N] colours, small paper texture showing in thin areas.

**Akvarel**
- Znaky: průhlednost, bílá je papír (nikdy bílá barva), granulace pigmentu do zrna papíru, květy a zpětné zatečení (cauliflower blooms), tvrdé hrany schnoucích lazur, měkké mokré do mokrého. [praxe] (Winsor & Newton)
- AI chyby: krycí bílé světlo, rovnoměrné rozmazání, chybí tvrdé okraje lazur a granulace, příliš mnoho detailu.
- Kotvy: transparent watercolour on rough 300 gsm cotton paper, reserved white paper for highlights, granulating ultramarine, hard drying edges, a few blooms, loose wet-in-wet background.

**Akryl**
- Znaky: schne rychle, méně měkkého prolínání než olej, ostřejší hrany, sytější a plošší barva, může být hustý jako impasto. [praxe]
- Kotvy: acrylic on gessoed board, quick opaque strokes, crisp edges, flat saturated passages.

**Riso (risograph)**
- Znaky: jen přímé barvy (každá barva je samostatný válec), sójový inkoust, průsvitné vrstvy se míchají (fluo růžová přes žlutou dá oranžovou), nesoutisk obvykle 1 až 3 mm, zrnitý raster, lehké rozmazání, typické fluo růžová a modrá. [praxe] (Illinois riso guide, Wikipedia)
- AI chyby: přechody v plné CMYK barevnosti, perfektní soutisk, digitální šum místo rastru, víc než tři až čtyři barvy.
- Kotvy: two-colour risograph print, [INK 1] and [INK 2] only, visible halftone grain, slight misregistration, overprint creating a third colour, uncoated off-white paper.

**Linoryt a dřevoryt**
- Znaky: tisk z výšky, vyřezané je bílé, plné ploché barvy s ostrými hranami, stopy V a U dlát v pozadí, obraz zrcadlově (text řezat obráceně), u dřevorytu kresba letokruhů. [praxe] (Wikipedia Linocut)
- AI chyby: šrafy jako perokresba, plynulé tónové přechody, nekonzistentní šířka čar, nesmyslná textura dláta.
- Kotvy: hand-carved linocut print, bold black relief, gouge marks left in the background, uneven ink coverage with slight speckle, printed on cream Japanese paper.

**Uhel**
- Znaky: proutěný uhel (světlý, snadno gumovatelný, na stavbu), lisovaný (hluboká čerň); roztírání prstem a vytíráním, světla vytahovaná gumou, tónovaný papír jako střední tón a bílá křída na světla, zrno papíru v tazích. [praxe] (The Met, výukové materiály)
- AI chyby: čerň jako inkoust, chybí vytírané světla a zbytky stavebních čar, rovnoměrně šedý tón.
- Kotvy: charcoal drawing on toned grey paper, vine charcoal construction lines left visible, compressed charcoal darks, lifted highlights, white chalk accents, smudged soft edges.

## 9. Kostry promptů

Olejový key visual (Nano Banana, GPT Image; vložit stylovou kartu, příp. notan jako referenci):
```
An original oil painting of [SUBJECT AND PRODUCT, exact shape, colour and label as in the reference photo], [ACTION OR SITUATION] in [SETTING]. The painting itself is the artwork, photographed flat and evenly lit, [RATIO].

Composition: [FOCAL] on the [left/right] third; a simple value plan of three masses: [mostly dark / mostly light] ground, one strong light shape on [FOCAL], mid-tone [BACKGROUND ELEMENT].
Light: single warm light from [DIRECTION], cool bluish shadows lit by the sky; no rim light.
Palette: limited palette of [yellow ochre, cadmium red light, ultramarine, ivory black, titanium white], greyed mid-tones, saturated colour only near the focal point.
Technique: alla prima on [linen canvas / primed board] over a thin [burnt sienna] toned ground that shows between strokes; large flat bristle brushes; thick impasto in the highlights, thin transparent paint in the shadows; strokes follow the form.
Edges: hardest edges and strongest contrast only on [FOCAL]; soft and lost edges in the background; some loosely unfinished areas near the borders.
Era: in the tradition of [late 19th century plein air painting / Dutch Golden Age still life].

Keep the product shape, colours and label true to the reference. No photographic depth of field, no glossy digital rendering, no glow, no text, no signature, no frame.
```

Kvašová ilustrace na obal:
```
A hand-painted gouache illustration for a [PRODUCT] pack front, [RATIO], with a calm area for the logo at [POSITION].
Subject: [MOTIF], simplified into large flat shapes, [3 to 6 KEY ELEMENTS that must appear].
Technique: opaque matte gouache on cold-press paper; flat colour shapes with visible brush drag and slightly uneven edges; lights a little chalky; paper texture showing only in thin passages; no blending gradients.
Palette: only [N] colours: [COLOUR NAMES FROM THE BRAND], plus paper white.
Style: mid-century poster and book illustration, clear silhouettes, strong figure and ground.
Separate the [MAIN MOTIF] cleanly from the background so it can be cut out for other pack faces.
No text, no lettering, no gloss, no airbrush, no 3D shading, no vector-perfect outlines.
```

Riso plakátová textura:
```
A [two/three]-colour risograph print poster, [RATIO], showing [MOTIF] built from bold simple shapes.
Inks: only [fluorescent pink] and [blue] (and [yellow]); where they overlap they mix into a third colour.
Print character: visible coarse halftone and grain in the tonal areas, solid flat areas with slight ink unevenness, 1 to 2 mm misregistration between colour layers, a little smudging at the edges, uncoated warm off-white paper.
Keep a large empty area at [POSITION] for the headline, which will be set separately.
No full-colour gradients, no CMYK photo look, no digital noise, no glossy finish, no text.
```

## Typické AI chyby

- Filtr „painterly“ přes fotku: fotografická perspektiva, bokeh, perfektní anatomie, textura navrch.
- Všude stejný detail a stejně ostré hrany; ohnisko se neliší od pozadí.
- Lak, glow, voskové plochy, přesycené barvy, světlo ze všech stran.
- Tahy bez logiky tvaru, všude stejně velké.
- Textura plátna nebo papíru stejně silná všude, i přes hustou barvu.
- Kvaš nebo akvarel s krycí bílou a airbrush přechody; riso v plné barevnosti a s dokonalým soutiskem.
- Produkt na malbě jiný než skutečný (tvar, etiketa, barva).
- Série, kde se mění styl s každým motivem.

## Kontrolní seznam

1. Myšlenka: proč právě malba (vztah k produktu nebo poselství), ne jen styl.
2. Černobílý a rozmazaný náhled: dvě až tři čitelné hmoty, jedna převládá.
3. Ohnisko má nejtvrdší hranu a největší kontrast; jinde měkké a ztracené hrany.
4. Jeden hlavní zdroj světla, teplota světla a stínů se liší.
5. Paleta: tři až pět pigmentů, šedé střední tóny, sytost jen u ohniska.
6. Tah sleduje tvar, velikost tahů se mění, hustá barva ve světlech.
7. Médium sedí na své znaky (sekce 8), žádný míchaný jazyk.
8. Produkt pravdivý vůči fotce, logo a text se sázejí zvlášť, ne v obrazu.
9. Série: stylová karta a referenční obraz přiloženy, mění se jen motiv.
10. Zdroje zapsané (AI, sken, ruka), žádné jméno žijícího autora ve finálním promptu (jen převedený popis), licence a značení podle čl. 50 vyřešené.
11. Prohlédnuto ve 100 % i v cílové velikosti (obal 8 cm, billboard), ne jen náhled.

## Reference a kde hledat

- Malba: James Gurney, *Color and Light* a *Imaginative Realism*; blog Gurney Journey; Proko (hrany, notan); Draw Paint Academy; Will Kemp Art School.
- Sbírky k referencím (veřejná doména, CC0): The Met Open Access, Art Institute of Chicago, Rijksmuseum, Nationalmuseum Stockholm (Zorn, severský naturalismus), Wikimedia Commons. Pravidla výběru v `designing-visuals` (Imagery).
- Média a technika: Winsor & Newton a Jackson's (průvodci médii), univerzitní riso průvodce (Illinois, SAIC, MCAD), The Met Materials and Techniques (kresba, grafika).
- Značky a ilustrátoři: Creative Review, Creative Boom, It's Nice That; agentury Handsome Frank, Mendola, Début Art, Jelly London (portfolia podle média).
- AI: Google Imagen a Gemini prompt guide, Midjourney docs (Style Reference); náš skill `nano-banana-prompting`.
- Právo: text čl. 50 EU AI Act a finální pokyny Komise; US Copyright Office, Copyright and AI (copyright.gov/ai).

## Zdroje

- Řemeslo malby: Draw Paint Academy, Edges (https://drawpaintacademy.com/edges/)
- Art Studio Life, Edges in painting (https://artstudiolife.com/edges-in-painting/)
- Proko, The 4 Types of Edges (https://www.proko.com/course-lesson/the-4-types-of-edges-in-painting, jen z výpisu vyhledávání)
- Will Kemp Art School, Notan (https://willkempartschool.com/how-to-use-notan-design-to-create-compelling-compositions-in-your-paintings/)
- James Gurney, Three value study (https://gurneyjourney.blogspot.com/2008/06/three-value-study.html) a Color and Light (Andrews McMeel 2010)
- Draw Paint Academy, Zorn palette (https://drawpaintacademy.com/zorn-palette/); Natural Pigments, Modern Zorn palette (https://www.naturalpigments.com/new-zorn-palette.html)
- Royal Talens, Construction of an oil painting (https://www.royaltalens.com/blogs/oil-paint/layered-painting); Eclectic Light, Fat over lean (https://eclecticlight.co/2015/02/01/fat-over-lean-understanding-oil-paint/).
- Média: Jackson's, A Guide to Gouache (https://www.jacksonsart.com/de-de/a-guide-to-gouache); Winsor & Newton, Granulation (https://www.winsornewton.com/uk/discover/tips-and-techniques/for-water-colour/professional-water-colour-techniques-three-contributors-to-granulation)
- Illinois FAA, Riso print guide (https://web.faa.illinois.edu/app/uploads/sites/6/2021/05/riso_print_guide.pdf); Wikipedia Risograph (https://en.wikipedia.org/wiki/Risograph)
- Wikipedia Linocut (https://en.wikipedia.org/wiki/Linocut); The Met, Charcoal (https://www.metmuseum.org/about-the-met/Collection-Areas/drawings-and-prints/materials-and-techniques/drawing/charcoal).
- AI a prompty: Google, Gemini image prompting tips (https://blog.google/products/gemini/image-generation-prompting-tips/); Google Developers, How to prompt Gemini 2.5 Flash Image (https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/)
- Google, Imagen prompt guide (https://ai.google.dev/gemini-api/docs/imagen-prompt-guide); Midjourney, Style Reference (https://docs.midjourney.com/docs/style-reference)
- Creative Bloq, AI art is making digital artists embrace imperfections (https://creativebloq.com/art/digital-art/ai-art-is-making-digital-artists-embrace-imperfections-heres-how).
- Značky: Creative Review, Puresport ditches AI-generated product shots for oil paintings (https://www.creativereview.co.uk/puresport-oil-painting-campaign-amy-hunt-ai/)
- Creative Boom, How brands are using illustration in 2025 (https://www.creativeboom.com/insight/how-brands-are-using-illustration-to-tell-their-stories-in-2025/); Mendola, Best of 2024 Packaging (https://mendolaart.com/best-of-2024-packaging-promotion/).
- Právo a zadání: US Copyright Office, Copyright and AI Part 3 (pre-publication, 5/2025), přes Lowenstein Sandler (https://www.lowenstein.com/news-insights/publications/client-alerts/us-copyright-office-releases-long-awaited-report-on-generative-ai-training-and-copyright-law)
- EU AI Act čl. 50 (https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50); Andersen v. Stability AI (https://knowingmachines.org/knowing-legal-machines/legal-explainer/cases/andersen-v-stability-ai)
- Illustrators Australia, Commissioning guidelines (https://www.illustratorsaustralia.com/tips/commissioning-guidelines/); Handsome Frank, How to brief an illustrator (https://www.handsomefrank.com/insights/read/how-to-brief-an-illustrator).
- Většina zdrojů čtena jen přes výpis vyhledávání (fetch byl v cloudu blokovaný), ne v plném znění.
