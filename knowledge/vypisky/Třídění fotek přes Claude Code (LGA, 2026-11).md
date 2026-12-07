---
zdroj: Stanislav Petera, „Dvacet minut, dvacet dolarů“, Light Garden Academy, 26. 11. 2026, https://lga.cz/clanky/dvacet-minut-dvacet-dolaru/ (zároveň reklama na jejich kurzy AI pro fotografy)
jistota: nízká (tvrzení autora, nevyzkoušeno)
aktualizovano: 2026-11-27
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

## Jak to použít u mě
- **Rodinné fotky:** Pictures má 9 GB, v `~/ja` leží `K10 fotky výběr` a `fotky`. Stejný postup by šel použít na první hrubý výběr (duplicity, rozmazané, zavřené oči) a hotový výběr pak projdeš sám.
- **Pravidla:** jeho CLAUDE.md dělá totéž co naše nastavení (originály jen číst, vzorek dřív než celek, výzkum před úkolem). To potvrzuje, že náš přístup jde přenést i na jiné obory.
- **Lightroom MCP:** nástroj dostane vlastní poznámku, až ho vyzkoušíme na skutečných fotkách. Do té doby zůstává tady.

## Rozpory a otazníky
- „Dvacet minut“ nezahrnuje výzkum ani čekání na schválení.
- MCP servery jsou komunitní projekty bez ověření, před instalací zkontrolovat repozitář.
