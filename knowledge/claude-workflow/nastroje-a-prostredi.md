---
tema: Technické limity a postupy prostředí Claude (síť, artefakty, Figma MCP, render, minulé chaty, RÚIAN)
zdroj: Vault inbox (FVE klient 2. až 20. 11., Branding 3. až 16. 11. 2026), vlastní zkušenost
jistota: vysoká, ale stárne rychle (stav 11/2026)
aktualizovano: 2026-12-04
---

# Nástroje a prostředí

## Síť ze shellu
- Overpass API ani Nominatim ze shellu nejdou (reset, 403), i když je Kuba povolí: allowlist proxy to neodráží. Obchvat: Claude připraví Overpass QL, Kuba ho pustí na overpass-turbo.eu a pošle JSON.
- Stahování assetů curlem (Figma, mapy) blokované. WebFetch často projde, kde curl ne.

## RÚIAN: obrys budovy
- `https://ags.cuzk.gov.cz/arcgis/rest/services/RUIAN/MapServer/3/query` (vrstva 3 = StavebniObjekt), dotaz obálkou `geometry=minLon,minLat,maxLon,maxLat&geometryType=esriGeometryEnvelope&inSR=4326`, `outSR=5514` pro metry.
- Přes WebFetch, ne curl. Ve WebFetch promptu chtít "raw, unrounded" souřadnice. Spolehlivější je po prvním dotazu dotáhnout geometrii přes `objectIds`.
- GPS a ohnisko z dronu: EXIF a XMP (`drone-dji:`).

## Artefakty
- Obrázky z typovaných artefaktů (Slides, Design, canvas) nejdou přečíst ani zkopírovat (readable false, copy_asset odmítne). Přenáší se jen text a kód. Hned říct a požádat o export.
- Odkaz na artefakt vede vždy na nejnovější verzi, starší stav nejde otevřít. Před ruční úpravou udělat v1 duplikát.
- Ilustrace držet jako skript a jeho parametry.

## Figma MCP
1. `get_metadata` vždy s konkrétním nodeId, celá stránka se ořízne. Velkou stránku načíst jednou do souboru a hledat regexem.
2. Screenshoty přes `get_screenshot` s `enableBase64Response` a `maxDimension` 400 až 800.
3. U dlouhých smyček uložit builder funkci jako skrytý textový node, v dalších voláních ji jen zrekonstruovat a poslat data.
4. Tenké linky a křížky přes `figma.createNodeFromSvg()`, pak `fills=[]`.
5. Škálování na reálné míry přes `node.rescale()`, předtím `rotation=0`.
6. Export vektoru (logo) jen přes `use_figma` a `exportAsync({format:'SVG_STRING'})`.
7. Vlastní fonty API nenačte, při editaci přepnout na Inter.

## Render animace do MP4
- Animace jako canvas modul (scéna + zvuk přes Web Audio), HTML přehrávač na requestAnimationFrame.
- Render: Playwright s headless Chrome, snímky `canvas.toDataURL` do ffmpeg (image2pipe, mjpeg, 30 fps), zvuk offline do PCM, mux AAC 192k a `-shortest`.
- Fonty jako base64 woff2, před renderem `document.fonts.load`. Lokální HTTP server místo `file://` (CORS).
- Kontrola: kontaktní arch snímků (PIL), ne jeden screenshot.

## Minulé chaty
- `read_conversation` vrací u dlouhých chatů jen stránku. Na konkrétní místo přes `conversation_search` s `within_conversation_id`, pak čtení od vráceného `page_token`.
- Zpětný odhad hodin z chatů: časové značky nestačí (čekání, práce mimo Clauda). Kombinovat s odhadem podle výstupů a nechat potvrdit.

## Pinterest (ověřeno 4. 12. 2026)
- V adresáři konektorů Pinterest není. Oficiální server `api.pinterest.com/mcp` je jen ohlášený s registrací na upozornění, zaměřený na reklamy ([stránka Pinterestu](https://developers.pinterest.com/about-pinterest-mcp/)). [důkaz]

