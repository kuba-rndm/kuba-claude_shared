---
tema: Figma přes use_figma u velkého decku
zdroj: Vault inbox, sběr 25. 11. 2026 (Branding, ověřeno v práci 9. až 25. 11. 2026); noční běhy manuálu food klienta 6. až 11. 11. 2026
jistota: vysoká (bod 7 střední)
aktualizovano: 2026-11-26
---

# Figma přes use_figma: velký deck

Základ je v `nastroje-a-prostredi.md` (Figma MCP), tady doplňky.
1. Nový text vždy navázat na proměnnou fontu: `setRangeBoundVariable(start, end, 'fontFamily', v)` po segmentech z `getStyledTextSegments(['fontName'])`, po změně `characters` znovu.
2. Smíšené řezy editovat rozsahem (vložit, pak smazat), přepsání `characters` ztratí formát. Po dávce kontrola: 0 nenavázaných rozsahů.
3. U+2028 vypadá jako dvojitá mezera, v regexu `String.fromCharCode(8232)`.
4. `upload_assets` vrátil 403: obrázky z hashů v souboru, nebo `exportAsync` do PNG a `figma.createImage(bytes)` a přiřadit na node ve stejném volání.
5. Ořez: `scaleMode` CROP s `imageTransform`. Packshot na bílé na šedou dlaždici: Multiply.
6. Skript, který spadne, nezapíše nic. Opravit a pustit znovu.
7. Firemní fonty skript nenačte. Klonovat a přesouvat takové nody šlo, starší obsah mezi stránkami ne (logy si odporují, ozkoušet).
8. Po vložení nebo smazání slidu skriptem přečíslovat vrstvy, patičky, odkazy (`hyperlink {type:'NODE'}`) a poznámky, ověřit počet.
9. Velkou stránku číst skriptem po rámech do souboru, ne `get_metadata`. Screenshoty jen na ověření.
10. Rate limit: dávkovat editace do větších skriptů, kritiči se screenshoty ho vyčerpají.
11. Noční nebo autonomní práce: nikdy needitovat existující stránky, každá verze je nová stránka nebo pojmenovaná sekce vedle (a souřadnice zapsat do logu). Ráno je vidět, co je nové, a nic se neztratí. (praxe, food klient)
12. Firemní font, který skript neumí editovat: stavět v záskokovém fontu (Inter) přes proměnnou fontu, v reportu napsat, že je potřeba přepnout, a po přepnutí zkontrolovat zalomení velkých nadpisů. Kusy sázené v needitovatelném fontu vypsat jako „přepsat nebo vyměnit“. (praxe)
13. Čtení starého souboru s mnoha verzemi: všechny texty skriptem, jen pár klíčových slidů okem, staré stránky jen přes log rozhodnutí. Co se neotevřelo, zapsat do tabulky čtení zdrojů. (praxe)
