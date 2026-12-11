---
typ: know-how
zdroj: "Vault inbox, sber z projektu (zobecneno, bez klientskych dat)"
jistota: "u kazde polozky zvlast"
datum: 2026-11-25
tags: [know-how, sber]
aktualizovano: 2026-11-25
---
# Artefakty a nástroje: technické poznatky

Chování artefaktů Claude, Figma MCP, formáty, export, síť. Platí k datu záznamu, nástroje se mění. Plné znění záznamů je ve Vault inboxu). Jistota je u každé položky.

## Claude si umí prohlédnout vlastní Design canvasy
Vyzkoušený postup (vyvrací dřívější závěr, že bitmapy z canvasů nejdou přečíst):
1. list_files a read_file s paths stáhne artboardy (project/*.dc.html, čisté HTML s inline styly) a canvas.json (názvy boardů, poznámky, pořadí).
2. list_assets a read_asset vrátí nahrané obrázky (JPG, PNG, SVG) u artefaktů, které uživatel vlastní.
3. Lokálně v Chrome přes Playwright: odstranit <x-dc>, <helmet> a skripty, vykreslit každý board v jeho rozměru, složit kontaktní arch a prohlédnout.

Omezení: Google Fonts jsou ze sandboxu blokované, písmo padne na náhradní; rozložení a barvy sedí, zalomení textu ne. Použití: kontrola vlastních výstupů, sběr do vaultu, audit staré práce.

*poznatek · jistota: vysoká · záznam z 2026-11-25*

## Artefakty Slides a Design odmítají soubory ze skriptu
- Soubory pro artefakty typu Slides a Design musí být zapsané nástrojem Write nebo Edit. Soubor vygenerovaný skriptem publikace odmítne.
- Obrázky se nahrávají jako assety artefaktu. Soubory ze složky skillu (např. logo) nejdou nahrát přímo, nejdřív je zkopírovat do pracovní složky.
- SVG kresby vždy průhledné, bez pozadí. PNG pro decky ve dvojnásobném rozlišení a bez boxu kolem kresby.
- Fonty z Google Fonts při offline renderu spadnou na Arial, to je v pořádku.

Stav k listopadu 2026, opakovaně ověřeno při publikaci decků a canvasů.

*poznatek · jistota: vysoká · záznam z 2026-11-05*

## Obrázky ve vlastních artefaktech jdou přečíst, zdroj kreseb přesto držet jako SVG
Původní tvrzení (obrázky vložené do canvasů a decků nejdou přečíst ani přenést) bylo opraveno:
- Obrázky v artefaktech, které vlastní Kuba, jdou přečíst přes list_assets a read_asset (vrátí i JPG a PNG).
- Artboardy Design canvasů jsou HTML soubory (read_file s paths).
- Pravidlo držet zdroj kreseb (skript, scéna, parametry, SVG v design systému) platí dál, ale kvůli úpravám, ne kvůli čtení.

Pozn.: v dřívějších konverzacích (do poloviny listopadu 2026) se čtení obrázků z decku a canvasu nedařilo a obchvat přes screenshoty v prohlížeči Kuba označil za plýtvání. Chování nástrojů se mění, ověřit aktuální stav.

*poznatek · jistota: střední · záznam z 2026-11-20*

## Dlouhé chaty číst hledáním uvnitř, ne listováním
- read_conversation vrací u dlouhých chatů jen jednu stránku.
- Na konkrétní místo se dostaneš přes conversation_search s within_conversation_id a pak čtením od vráceného page_token.
- Zpětný odhad hodin z chatů: časové značky nestačí (nerozliší čekání a práci mimo Clauda). Kombinovat je s odhadem podle hotových výstupů a nechat potvrdit.

Vlastní zkušenost, dvakrát.

*poznatek · jistota: vysoká · záznam z 2026-11-05*

## Google Slides lámou českou diakritiku v písmu Lato
- Pptx s písmem Lato po nahrání do Google Slides zobrazí ř, ě, ů v náhradním patkovém písmu. Ve všech tloušťkách, i při ručním výběru písma.
- Carlito (odvozené z Lata, je v Google Fonts) češtinu zvládne, chybí mu řez Black. Ověřil Kuba přímo v Google Slides.
- U pptx pro Google Slides nastavit jazyk textu na češtinu.

Hypotéza příčiny (nízká jistota): u textu označeného en-US načtou Slides jen základní sadu znaků.

*poznatek · jistota: vysoká · záznam z 2026-11-04*

## A4 na výšku jako pptx s vlastní velikostí stránky
- Typ Slides v Claude umí jen formát na šířku.
- Dokument A4 na výšku s upravitelným textem jde dodat jako pptx s vlastní velikostí stránky (skript přes pptxgenjs). Google Slides ji po nahrání drží.
- K tomu bílá Docs verze s textem 1:1 na úpravy a tisk.

Použito na dvou nabídkách, formát zvolil Kuba.

*poznatek · jistota: střední · záznam z 2026-11-04*

## RÚIAN: obrys budovy z ČÚZK přes WebFetch
- Endpoint: `https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/MapServer/3/query` (vrstva 3 = StavebniObjekt).
- Dotaz obálkou: `geometry=minLon,minLat,maxLon,maxLat&geometryType=esriGeometryEnvelope&inSR=4326`, `outSR=5514` pro metry.
- Ze shellu (curl) to blokuje proxy, přes WebFetch to jde.
- Ve WebFetch promptu chtít „raw, unrounded“ souřadnice, jinak je zkrátí. Spolehlivější je po prvním dotazu dotáhnout geometrii přes objectIds.
- WebFetch velká data shrnuje: zúžit dotaz na jeden objekt, snížit přesnost (maxAllowableOffset) a v promptu říct, že jde o numerická data k vypsání doslova po řádcích.
- GPS a ohniskovou vzdálenost z dronu číst z EXIF a XMP (drone-dji:).

Opakovaně funkční.

*poznatek · jistota: vysoká · záznam z 2026-11-04*

## Mapová API jsou ze shellu blokovaná
- Z pracovního prostředí nejdou Overpass API ani Nominatim (reset spojení, 403), i když je Kuba povolí ve svém nastavení. Allowlist proxy to neodráží.
- Obchvat: Claude připraví Overpass QL dotaz, Kuba ho pustí na overpass-turbo.eu a pošle JSON export.
- Natural Earth je na měřítko města moc hrubá.

Ověřeno dvakrát, stav k listopadu 2026.

*poznatek · jistota: vysoká · záznam z 2026-11-02*

## Pipeline pro render animace do MP4
- Animace jako canvas modul (scéna + zvuk přes Web Audio), HTML přehrávač na requestAnimationFrame.
- Render přes Playwright s headless Chrome (`/usr/bin/google-chrome`, Playwright v `/opt/npm-tools/node_modules/playwright`).
- Snímky canvas.toDataURL do ffmpeg (image2pipe, mjpeg, 30 fps), zvuk offline vyrenderovaný do PCM, mux s AAC 192k a `-shortest`.
- Fonty vložit jako base64 woff2 a před renderem počkat na document.fonts.load.
- Lokální HTTP server místo file:// (CORS).
- Kontrola: kontaktní arch snímků přes PIL, ne jen jeden screenshot.

Technické zjištění Clauda, ověřené opakovaně (tři videa). Platí pro toto prostředí, cesty se mohou změnit.

*poznatek · jistota: vysoká · záznam z 2026-11-16*

## Figma MCP: co funguje
1. `get_metadata` vždy s konkrétním nodeId, celá stránka se ořízne; velkou stránku načíst jednou do souboru a hledat v ní regexem.
2. Screenshoty přes `get_screenshot` s `enableBase64Response` a `maxDimension` 400 až 800; stahování assetů curlem je blokované.
3. U dlouhých smyček uložit builder funkci jako skrytý textový node a v dalších voláních ji jen zrekonstruovat a poslat data (šetří kontext).
4. Tenké linky a křížky přes `figma.createNodeFromSvg()`, pak `fills=[]`.
5. Škálování renderů na reálné míry přes `node.rescale()`, předtím `rotation=0`.
6. Export vektoru (logo) jen přes `use_figma` a `exportAsync({format:'SVG_STRING'})`, ne screenshotem.
7. Vlastní fonty API nenačte, při editaci přepnout na Inter.

Vyzkoušeno v práci (technické zjištění Clauda); může zastarat s novými verzemi MCP.

*poznatek · jistota: vysoká · záznam z 2026-11-03*

## SVG ze skriptů a assety skillu: technické pasti
- SVG z vlastních skriptů musí mít `xmlns`, `width` a `height`. Jinak převod do PNG selže: vyrenderuje XML jako text, nebo vznikne obrázek 10 000 px a PIL spadne na decompression bomb.
- Soubory ze složky skillu (logo, obrázky) nejdou nahrát jako asset artefaktu přímo. Nejdřív je zkopírovat do pracovní složky.
- Šablony jednoho skillu musí brát písmo z jednoho zdroje (deck a canvas měly různá písma).

Technická zjištění Clauda. První dva body jsou zapracované, sjednocení písma čeká na Kubovo rozhodnutí.

*poznatek · jistota: vysoká · záznam z 2026-11-05*
