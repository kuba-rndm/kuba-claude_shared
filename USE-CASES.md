# K čemu se tenhle systém používá

Skutečné úkoly z provozu jednoho designéra na volné noze, bez jmen a detailů. Ber je jako menu, co všechno se dá s Claudem a pár skilly dělat. Položky označené (nápad) jsou návrhy, které se v provozu zatím neověřily.

## Klientská práce
- **Rebranding od dotazníku po manuál:** dotazník pro klienta (hodnocení obrázků jedním kliknutím, vše na jednu obrazovku), výsledky jako infografika v jeho brandu, 3 až 5 směrů na plátně, deck výběru. Skilly `brand-studio`, `designing-visuals`, šablona `templates/client-repo/`.
- **Klient z FVE (soláry, nabíječky, celý ekosystém):** ze satelitu a fotek rozměry střechy, katastr, rozmístění panelů, slunce a výroba, izometrie domu a nabídkový deck. Skilly `measuring-from-images`, `looking-up-cadastre`, `packing-modules-on-area`, `modeling-sun-and-yield`, `drawing-isometric-illustrations`, `building-offer-decks`.
- **klient B:** navigace a tiskoviny (permanentky, obálky), varianty z palet značky; podklady drží v soukromém repu, ven jen poučení.
- **klient A:** úklid značky, web po verzích s vrstvou „zadání bloku“ přes design, polep auta z reálného tvaru vozu.
- **klient C:** široká explorace obalů (fotorealistické AI obaly v prostředí plus plochá editovatelná čela), série v jednom stylu.
- **Nabídka a nacenění:** struktura nabídky, varianty rozsahu, kontrola čísel dvěma nezávislými kontrolory. Skilly `kontrola-dokumentu`, `writing-copy`.
- **Text před odesláním:** simulovaní čtenáři řeknou, kde přestanou číst a co si zapamatují. Skill `first-reader`.
- **Druhý názor:** Gemini napíše vlastní verzi naslepo, pak iteruje na naší. Skill `gemini-oponent`.

## Vedení projektů
- **Log projektu, aby Claude navázal po pauze:** `LOG.md` se „Stav teď“ a hooky, které hlídají zápis. Skill `running-projects`.
- **Dlouhá smyčka tvůrce a kritika:** plán, čerstvý tvůrce, čerstvý kritik, kola do laťky (`workflows/smycka-na-projektu.md`).
- **Hřbitov projektů:** proč umřely vedlejší projekty v gitu a který oživit. Skill `project-graveyard`.
- **Zápis ze schůzky na úkoly a mail:** surové poznámky na rozhodnutí, otevřené otázky a koncept mailu.

## Papíry a peníze
- **Vyplnění formuláře nebo smlouvy:** hodnoty ze zdrojů, u každé odkud je, pak dva nezávislí kontroloři. Identifikátory (rodné číslo, účet) Claude do formuláře nepíše, dá je člověku k vložení.
- **Srovnání nabídek (pojištění, financování, dodavatelé):** tabulka proti zdroji, „není uvedeno“ až po hledání v celém dokumentu.
- **Hodiny a výkazy pro klienty:** večerní návrh z práce za den, člověk ráno schválí.
- (nápad) **Faktura z výkazu:** po schválení hodin rovnou koncept faktury ke kontrole.

## Systém, který se udržuje sám
- **Večerní správce:** projde konverzace dne, doplní logy, zapíše poučení do kalibrace a pastí, ze zmínek („to musím zařídit“) udělá úkoly a připomínky, uklidí rozbité odkazy.
- **Autosync:** konec session = kontrola tajemství, commit, push; změny pravidel jdou přes PR.
- **Sebevylepšování:** když Clauda opravíš podruhé, opraví pravidlo, skill nebo šablonu, ne jen výstup.
- **Sběr know-how:** z konverzace nebo projektu vytáhne postupy, prompty a pasti do `knowledge/`. Skill `harvesting-know-how`.
- **Záložky a výpisky:** odkazy z X, Threads a YouTube projde, shrne do `knowledge/vypisky/` a nejlepší dá na čtecí seznam.
- **Mapa v Obsidianu:** autor má skript, který z rep udělá síť rozcestníků (`_mapa/`) a Obsidian z ní graf. V kopii není, počítá s jeho složkami; řekni Claudovi, ať ti postaví podobný pro tvoje repa.
- **Časované připomínky:** „v 9:10 se mě zeptej, jestli jsem poslal X“; ptá se každá session.

## Osobní věci (bez detailů)
- **Hobby projekty:** fotokniha z analogových fotek (výběr a sazba po dvojstranách), ilustrovaná pohádka pro děti o tom, jak systém funguje, malé hry v prohlížeči.
- **Vkus:** dotazník z vlastních uložených obrázků a profil vkusu, ze kterého pak vycházejí vizuály.
- (nápad) **Jídelníček a nákup:** plán na týden podle toho, co je doma, a seznam do obchodu.
- (nápad) **Rozpočet domácnosti:** měsíční výpisy do jedné tabulky a jeden řádek „co se změnilo“.
