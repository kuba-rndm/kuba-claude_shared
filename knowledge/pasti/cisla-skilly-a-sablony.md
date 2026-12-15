---
tema: Pasti: Čísla, měření, skilly a šablony
zdroj: knowledge/pasti.md (rozděleno 30. 11. 2026 po testu knowledgebase), původní zdroje u řádků
jistota: podle řádků
aktualizovano: 2026-12-15
---

# Pasti: Čísla, měření, skilly a šablony

Čti, když úkol spadá sem (výpočty, rozměry, skilly na měření, slunce a rozmístění (i klientský strecha-fve), šablony se sloty). Obecné pasti jsou v `../pasti.md` (povinné). Formát řádku: co se pokazilo → pravidlo (zdroj, datum). Nové na konec.

- Claude ladil parametry, dokud počty neseděly se screenshotem z cizího nástroje, a jedno nastavení z něj vyčetl špatně → rozdíl proti cizímu výstupu vysvětluj pravidly ze zdroje (návod, norma), ne laděním čísel. Když rozdíl zůstává, zeptej se na nastavení nástroje. (klient, 20. 11. 2026)
- Kvůli jednomu sporně změřenému rozměru se přeškáloval celý model, i když ostatní data seděla → sporný rozměr ověř proti ostatním (musí se sečíst), vypiš tabulku rozdílů s hypotézou. Nikdy neškáluj celek kvůli jedné hodnotě. Nejasné ruční poznámky vypiš a zeptej se. (klient, 4. 11. 2026)
- Natvrdo hodnota z prvního případu v šabloně (výkon, adresy, text o spotřebě) prosákla do výstupu jiné zakázky → v šablonách jen sloty `{{SLOT}}`, hodnoty z aktuálních dat, před publikací kontrola nevyplněných slotů a nesedících čísel. (klient i Branding, 5. 11. 2026)
- Skill se pořád ptal na povolení příkazů, protože dělal `cd` do své složky a řetězil příkazy → skript volat celou cestou, jeden příkaz na volání, soubory zakázky v pracovní složce, do složky skillu nikdy nezapisovat. (klient, 5. 11. 2026)
- Skill kreslil na titulní slide pořád stejnou šablonovou budovu z předchozí zakázky → každý vizuál reálné věci porovnat se zdrojovými fotkami, když šablona nesedí, říct to a kreslit na míru. (Branding, 5. 11. 2026)
- Klientský skill se upravoval v claude.ai sessions a dvě verze se do repa nikdy nedostaly; další zakázka pak běžela na starší kopii z účtu a Kuba musel připomínat, co už skill uměl (editor rozložení, varianty, pravidla orientace) → master skillu je repo: každá úprava nejdřív do repa a CHANGELOGu, hned z něj `.skill` na účet a úkol pro Kubu na nahrání; session nad repem čte skill z repa, ne z nainstalovaného pluginu. (klient z FVE, 20. a 26. 11. 2026)
- Skripty `strecha-fve` (rovna.py a další) na Macu se systémovým Pythonem 3.9 spadly na f-stringu z 3.12 a pip nezná `--break-system-packages` → spouštět je přes `~/.venvs/fve/bin/python` (brew Python 3.12, shapely, numpy, Pillow, Playwright s Chromiem); chybí-li, vytvořit ho dřív než první skript. (klient z FVE, 4. 12. 2026)
- U ploché střechy RD rozhodly o počtu panelů drobné prostupy (18 proti 40 na stejné ploše), ne plocha → u poptávky na plochou střechu dávat rozsah se scénáři a první otázku na zaměření: každý prostup s polohou a výškou. (klient z FVE, 4. 12. 2026)
- Skript vybral uspořádání podle toho, které dá víc kusů, a porušil odborné pravidlo (o orientaci rozhoduje světová strana, ne počet); chytil to technik klienta → když o volbě rozhoduje odborné nebo fyzikální pravidlo, nemaximalizovat snadno počitatelnou metriku; pravidlo od odborníka zapsat do skillu jako „pravidlo, ne odhad“ i s chybou, kterou opravuje; klíčový vstup (sever) číst z každého výkresu zvlášť; bez něj výstup řekne „neznámý“ a volí člověk. (klient, 5. 11. 2026, vysoká)
