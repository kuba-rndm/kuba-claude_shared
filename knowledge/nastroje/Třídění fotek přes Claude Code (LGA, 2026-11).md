---
zdroj: Stanislav Petera, „Dvacet minut, dvacet dolarů“, Light Garden Academy, 26. 11. 2026, https://lga.cz/clanky/dvacet-minut-dvacet-dolaru/ (zároveň reklama na jejich kurzy AI pro fotografy); ExifTool: fórum autora https://exiftool.org/forum/index.php?msg=21740, https://exiftool.org/forum/index.php?msg=49300, https://exiftool.org/forum/index.php?msg=31770 (13. 12. 2026)
aktualizovano: 2026-12-15
---

# Třídění fotek přes Claude Code

Fotograf nechá Claude Code v desktopové aplikaci (předplatné za 20 USD měsíčně, režim „This Computer“, Auto) vybrat a barevně srovnat fotky z focení. Programovat nemusí.

## Postup (čtyři zadání)
1. **Složka a pravidla:** CLAUDE.md, `kdo-jsem.md`, `fotky/`, `vystupy/`, `denik.md`. Sedm pravidel:
   - originály jen číst, výsledky ukládat do souborů;
   - nic neposílat ven;
   - každé číslo se zdrojem;
   - nejdřív ukázat vzorek;
   - fotky neposílat do chatu po jedné, ale napsat na ně lokální skript;
   - před každým novým úkolem nejdřív výzkum.
2. **Nástroje:** Claude sám nainstaluje Node, Python, exiftool, knihovny pro RAW, náhledy a měření ostrosti. Připojí MCP pro Lightroom Classic (kandidáti `4xiomdev/lightroom-classic-mcp`, `yopiesuryadi/lightroom-classic-mcp-server`, `synthet/lightroom-mcp`), u Capture One si napojení zjistí sám.
3. **Výzkum stylu:** projde web, sítě a portfolio fotografa a rozebere styl a barvy referencí. Navrhne tři cesty výběru a barvení s odhadem času a spotřeby limitu, uloží je do `fotky/vyzkum.md` a čeká na schválení.
4. **Schválení:** „Udělej to.“ Předtím zkopírovat katalog.

## Co tvrdí a co ne
- Svatba: z 5 124 snímků 46 hotových fotek, bez zásahu autora. Vkus prý „slušný profík“, ne autorův vlastní.
- Nezvládne vlastní styl, retuš s přirozenou pletí, odstranění aut a drátů. Na vlastní vkus je potřeba učit ho na dřívějších výběrech a nechat ho složit slepý test na půlce zakázky.
- Kolik fotek zvládne jeden limit, autor neříká.

## Použito

## Jak to použít u mě
- **Pravidla:** jeho CLAUDE.md dělá totéž co naše nastavení (originály jen číst, vzorek dřív než celek, výzkum před úkolem). To potvrzuje, že náš přístup jde přenést i na jiné obory.
- **Lightroom MCP:** nástroj dostane vlastní poznámku, až ho vyzkoušíme na skutečných fotkách. Do té doby zůstává tady.

## Rozpory a otazníky
- „Dvacet minut“ nezahrnuje výzkum ani čekání na schválení.
- MCP servery jsou komunitní projekty bez ověření, před instalací zkontrolovat repozitář.

## ExifTool: výběr fotek podle fotoaparátu (13. 12. 2026)
- `exiftool -if` filtruje fotky podle libovolného EXIF tagu, typicky `$Model` (který telefon nebo foťák fotil). [důkaz: odpověď autora ExifToolu na fóru]
- Porovnání je citlivé na velikost písmen; jistější je regulární výraz `-if '$model =~ /iphone 13/i'`. [důkaz]
- Kopie bez sahání na originály: přidat `-o <cílová složka>` a `-r` pro podsložky, nejdřív zkusit na malém vzorku. [praxe, nepotvrzeno ve zdroji]
- Nejdřív přehled: `exiftool -Model -r <složka> | sort | uniq -c` ukáže, jaká zařízení v archivu jsou.
- Kdy se hodí: vybrat fotky, které fotil jeden člověk na vlastní zařízení: jeden příkaz nad exportem z Fotek. ExifTool na Macu 13. 12. 2026 nebyl nainstalovaný.
