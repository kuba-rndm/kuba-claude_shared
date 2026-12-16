---
tema: Podklady pro obecný skill na prezentace (vzory, pravidla, opakované opravy napříč projekty)
zdroj: rešerše 15. 12. 2026 přes client-fve-klient, prace (klient C, klient A, kavárna (klient), osobní projekt, NDA klient) a kuba-claude; komentáře v artefaktech klient z FVE (26. 11. 2026); memory/kalibrace-signaly.md
jistota: vysoká (citace a počty výskytů), střední (odvozená pravidla), nízká (návrhy k rozporům)
aktualizovano: 2026-12-15
---

# Prezentace: podklady pro obecný skill

Sběr toho, co Kuba u prezentací opakovaně opravoval a co fungovalo. Slouží jako zdroj pro skill `making-presentations`. Skill bere z téhle poznámky pravidla; citace a počty zůstávají tady. Ceny ani čísla zakázek tu nejsou.

## Hlavní zjištění
1. Skoro všechny komentáře jsou o stejných pěti věcech: **obrázky moc malé nebo zdeformované, slide přeplácaný, chybí pravidelný grid a zarovnání, typografické chyby, čísla nesedí napříč výstupy.** To je základní hygiena, kterou má Claude dělat sám („to bys mohl dělat automaticky takovýhle basics“, kavárna (klient) 14. 12.).
2. První verze na schůzku bývá málo hotová (klient z FVE 26. 11.: asi 45 komentářů za dvě hodiny; RD deck „moc základní“).
3. Jediný existující skill (`building-offer-decks`) pokrývá nabídkový deck z dat. Chybí typologie decků (explorace a výběr směrů, strategie a pitch, výsledky průzkumu, interní přehled, workshop, sebeprezentace) a rozlišení „prezentuje se v sále“ vs. „posílá se a čte se sám“.
4. Pravidla jsou rozházená na šesti místech a místy si odporují (sekce Rozpory).

## Pravidla s počtem nezávislých výskytů
| # | Pravidlo | Výskyty | Odkud |
|---|---|---|---|
| 1 | Obrázky co největší, na spad nebo do krajů, v přesném poměru, nikdy deformované | 7 | klient C 4×, klient A 2×, NDA klient |
| 2 | Méně textu a méně variant na slide; výsledky max top 5, nakonec model výsledku | 6 | NDA klient 3×, klient C, klient z FVE 2× |
| 3 | Čísla jen ověřená, součty sedí, jedna hodnota v celém decku, docu i mailu; XY nikdy ven | 6 | klient A 4×, klient C, klient z FVE (0011) |
| 4 | Pravidelný grid: stejná výška ukázek, nadpisy v jedné linii, malé číslo a popisek pod obrázkem | 5 | klient C 3×, kavárna (klient), NDA klient |
| 5 | Texty bez rýmů a reklamních frází, konkrétně, slovníkem publika | 5 | NDA klient 2×, klient C 2×, klient z FVE |
| 6 | Na konec přehledový slide (co se nevešlo, všechny varianty, výstava) | 4 | klient C 2×, klient A, NDA klient |
| 7 | Deck je rozcestník: odkazy na dotazník, doc a složku jako tlačítko | 4 | klient C, klient A 2×, NDA klient |
| 8 | Nezahazovat: vyřazené slidy skryté na konci za slide „Archiv“ | 3 | klient z FVE 2×, running-projects |
| 9 | Nevracet slabší vizuál; zamítnuté věci odstranit všude | 4 | klient C 3×, osobní projekt |
| 10 | Explorace nese barvu, slide zůstává neutrální (bílá, jedno písmo, opakovatelná kostra konceptu) | 3 | klient C, klient A, NDA klient |
| 11 | Úvod: obsah jen po sekcích s prokliky, nebo slide s východisky (3 až 6 principů); předěly mezi sekcemi | 4 | klient C, NDA klient 2×, klient z FVE |
| 12 | Titulka minimal a v brandu, 3 až 4 verze na výběr; nadpis říká, co klient získá | 4 | klient A, klient C, NDA klient, klient z FVE |
| 13 | Základní typografie: české uvozovky, nezlomitelné mezery, sirotci a vdovy, interpunkce | 3 | klient z FVE (výslovně „global pravidla pro všechny projekty“), kavárna (klient) (středové tečky), typografie.md |
| 14 | Žádný stejný vizuál dvakrát; obrázek musí ukazovat to, co se prodává | 3 | klient z FVE 2×, klient C |
| 15 | Poznámky jsou veřejné s odkazem; ven čistá kopie bez poznámek nebo PDF | 3 | klient z FVE (0012), klient A, standards/vystupy-ke-klientovi.md |
| 16 | Komentáře zapracovat ve všech výstupech (deck, doc, Figma, PDF), ne jen v jednom | 3 | kavárna (klient) 2×, osobní projekt |
| 17 | Délka 12 až 15 viditelných slidů u prodejního decku, slučovat podobné bloky | 2 | klient z FVE 2× |
| 18 | Diagram jako tok zleva doprava | 3 | klient z FVE 3× |
| 19 | Odhad a model vidět na slidu štítkem nebo barvou, rozpětí místo středu | 2 | klient z FVE 2× |

## Kubova slova (výběr)
- „přijdou mi meh ty layouty slidů a že jsou trochu moc barevné … uklidit na bílou … vždycky stejný první slide, vlevo mockup … vpravo popis konceptu … maximalizuj zároveň velikost těch obrázků“ (klient C, 2. 12.)
- „tohle má být pravidelný grid s malým číslem a popiskem pod obrázkem vždycky“ (klient C, 2. 12.)
- „zarovnej ty nadpisy k sobě a nad to vycentruj ty ukázky, to bys mohl dělat automaticky takovýhle basics“ (kavárna (klient), 14. 12.)
- „očekávám, že to zpracováváš poctivě a rozpisuješ na všechny místa“ (kavárna (klient), 14. 12.)
- „přijde mi to moc dlouhé/hutní, spousta tabulek a vlastně podobných bloků … optimum by mělo být 12-15 slidů (skiplé nepočítám)“ (klient z FVE, 26. 11.)
- „slidy nezahazuj, ale dej je skiplé úplně nakonec za nějaký slide archiv“ (klient z FVE, 26. 11.)
- „vyřeš ty sirotky … nemůžeš to dát do nějakých global pravidel pro všechny projekty hlídat základní typověci, používat správný symboly (uvozovky atd.), formátování, mezery, interpunkci a právě sirotky a vdovy“ (klient z FVE, 26. 11.)
- „nech to kratší … ukazuj max top 5, nakonec sekci/slide, kde … namodeluješ ten výsledek“ (NDA klient, 3. 12.)
- „trochu přeplácané … alespoň 5 různých variant, které budou minimal“ (NDA klient, 3. 12.)
- „hrozně ošklivá, udělej to minimalistický … jen v rohu tečka a název prezky, dole v rozích doplňkový info ala micrographics … zkus si 4 verze“ (klient A, titulka, 3. 12.)
- „2 auta per slide maximálně velký … na závěr jeden slide, kde budou všechny verze vedle sebe“ (klient A, 3. 12.)
- „bílé pozadí může dávat smysl někde, kde je hodně info … ale na spoustě slidů bych to dal normálně bez pozadí, když tak zvýrazni nadpisy“ (klient z FVE, 26. 11.)
- „máme to 2× stejný vizuál“, „děláš nabídku na nabíječky a do ilustrace ji nedáš“ (klient z FVE, 26. 11.)
- „co je tohle za shitty vizuál, dyť jsme tu měli ten hezkej minimalistickej … vrať to“ (klient C, 2. 12.)

## Vývoj mezi verzemi
- **klient C** (15 až 33 slidů, desítky verzí za dva dny): barevné slidy na koncept → bílá s jednou kostrou; opakovaně poměry obrázků, pořadí (dotazník dopředu), gridy, vymyšlené texty na AI obalech.
- **klient A** (v77 až v95): titulka ve 4 verzích, předěly ve stylu titulky, odkazy na konci, výstava jako 18 malých dlaždic; pořád dokola srovnávání částek mezi deckem, dokumentem a mailem.
- **NDA klient** (18 až 25 slidů): slide s principy na začátek, přehled nevešlého na konec, „jeden koncept, jedna art direction fotek“, varianty vedle sebe s popiskem rozdílu.
- **osobní projekt PDF** (v2 až v6): od stavebnice bloků (art director 6/10) k jedné mřížce a fotce na spad.
- **klient z FVE** (nabídkové decky): 12 až 15 slidů, archiv skrytých, štítky MODEL, veřejné poznámky jako incident (rozhodnutí 0012).

## Struktury, které fungovaly
- **Nabídka (klient z FVE):** kdo jsme a co navrhujeme, váš objekt, bilance, technika a peníze, co bude dál. Závěr s konkrétním člověkem a kontaktem.
- **Explorace a výběr směrů (klient C, NDA klient):** úvod a obsah po sekcích, východiska, každý koncept stejnou kostrou (mockup vlevo, koncept a proč vpravo), pak velké ukázky, předěl „experimentální část“, nakonec grid všeho a odkaz na dotazník.
- **Výsledky průzkumu (NDA klient):** top 5 jako obraz v brandu, ne dashboard; na konci modelovaný výsledek.
- **Pro výbor nebo komisi:** dokument přeposlatelný bez prodejce, odpovídá na obavy („Na co se výbory ptají“), varianty ve dvou sloupcích, doporučená první.

## Rozpory k vyřešení (návrh)
| Rozpor | Kde | Návrh |
|---|---|---|
| Poznámky řečníka: veřejné, nic interního × „sources, verify items, internal examples live in speaker notes“ | `standards/vystupy-ke-klientovi.md`, `building-offer-decks` × `brand-studio` 4b | platí standard; brand-studio 4b opravit |
| Velikost písma: 6× a 3× body (web) × 24 až 28 a 36 až 44 pt (sál) × aspoň 24 px na 1920 | `designing-visuals` × `pomery-a-hierarchie.md` × `brand-manual.md` | rozlišit deck do sálu a deck ke čtení, dvě výchozí škály ve skillu |
| Eyebrow nad každým datovým nadpisem × eyebrow je AI tell, max jeden | `vystupy-ke-klientovi.md` × `designing-visuals` | eyebrow jen jako štítek sekce, ne na každém slidu |
| Bohatý rejstřík (slidy, animace, koláž) × bílá a opakovatelná kostra | `memory/kalibrace.md` × klient C 2. 12. | bohatá forma decku jako celku, neutrální slide tam, kde se ukazuje práce |
| Dvě sady person recenzentů | `workflows/kontrola-agenty.md` × `building-offer-decks` | jedna sada ve workflow, skilly odkazují |

## Mezery (co zatím nikde není)
- Typologie decků a kostra příběhu pro každý typ.
- Knihovna pojmenovaných layoutů slidu s pravidly.
- Rozhodnutí nástroje: Claude Slides, HTML, Figma, Google Slides, pptx, PDF.
- Postup a checklist PDF exportu (fonty, odkazy, poznámky pryč, velikost).
- Grafy na slidu: odkaz na skill `dataviz`.
- Animovaný nebo živý deck.

## Kde žijí pravidla dnes
`.claude/skills/building-offer-decks/`, `.claude/skills/designing-visuals/`, `.claude/skills/brand-studio/` (4b), `standards/vystupy-ke-klientovi.md`, `workflows/kontrola-agenty.md`, `workflows/figma-manual.md`, `knowledge/branding/nabidky-a-prezentace.md`, `knowledge/remeslo/kompozice-a-layout.md`, `pomery-a-hierarchie.md`, `typografie.md`, `knowledge/pasti/vizual-a-znacka.md`, `knowledge/z-praxe-apple-notes/nabidky-pitche-a-feedback.md`, v klient z FVE `docs/prezentace.md` a brandkit/layouty.md (není v kopii).

## Prezentace k dalšímu čtení (claude.ai artefakty)
Odkazy jsou v prace/claude-inventar.md (není v kopii). klient z FVE: Nabíjení SVJ (nejvíc komentářů), FVE RD, dodavatel (vzor popisků s linkami). klient C výběr z explorace. klient A představení studia. kavárna (klient) (41 slidů). Komentáře v klient C, klient A a kavárna (klient) zatím nečtené přímo, jen přes LOG a kalibraci.
