---
typ: know-how
tema: agentní běh, kritici, prompt, noční stavba
zdroj: vlastní (prompt pro noční běh na klientském brand manuálu, zobecněno); ověřeno na nočních bězích food klienta 22. 10., 6., 9. a 10. 11. 2026 (logy, plán a log 1.2, evaluace, experiment „z 8 na 12“)
jistota: střední (čtyři běhy jednoho klienta, jiný klient zatím ne)
aktualizovano: 2026-11-26
---
# Agentní běh s kritiky (šablona promptu)

Aktuální kostra smyčky (kola, ověřený stav, kdy skončit): `workflows/smycka-na-projektu.md` a prompt `templates/prompts/dlouha-smycka.md`. Tahle poznámka drží podrobné praktiky z nočních běhů.

Zobecněná kostra promptu pro dlouhý běh bez dozoru (přes noc), kde agent staví větší výstup a sám si ho nechává oponovat. Klientská specifika jsou vynechaná, plné znění je ve Vault inboxu) (záznam 9. 11. 2026, Brand manual 1.2, noční běh).

## Kostra
1. **Role a režim:** jeden agent jako tým (stratég, art director, copy) a zároveň orchestrátor panelu kritiků. Běží bez autora, na nic se neptá: rozhodne a každé rozhodnutí zaloguje (co, proč, alternativa). Výjimka: žádné nevratné kroky (mazání cizí práce, přepis starších verzí).
2. **Laťka:** doslovná citace zadavatele, jak má výsledek vypadat, plus benchmarky. Výstup má být důkazem sám sebe (dodržuje pravidla, která uvádí).
3. **Výstup:** přesně kde a v jaké podobě. Dvě verze: A = iterace stávajícího, B = volnější vlastní verze na stejném základu.
4. **Co je rozhodnuto (neotvírat)** a **co je otevřené**: dva oddělené seznamy.
5. **Fáze 1, rešerše:** podklady v pořadí důležitosti, historie verzí (co se zkoušelo, co padlo a proč). Vlastní poznámky do souboru v projektu jako paměť (rozhodnutí, otevřené body, fakta se zdrojem a jistotou), návrat k nim na začátku každé fáze a po každém kole kritiky.
6. **Fáze 2, plán a kritici:** plán do dokumentu před stavbou. Kritici jsou samostatní subagenti, jen čtou, needitují. Pevný formát výstupu: skóre 1 až 10, nejvýš 8 oprav seřazených podle dopadu, verdikt na jeden řádek.
7. **Fáze 3, stavba a iterace:** nejdřív A, pak B. Aspoň 3 kola kritiky, mezi koly opravy, konflikty kritiků se rozhodují proti laťce a logují. Po 1. kole posílat kritiky zpět se zachovaným kontextem, ne zakládat nové. Po každém kole automatická kontrola skriptem plus vlastní kontrola screenshotů změněných částí. Log: tabulka kritik × kolo × skóre a jedna věta, co se změnilo.
8. **Fáze 4, finální hodnocení:** noví kritici, kteří neznají proces. Slepé srovnání A a B, pak znovu s podklady (co výstup vynechal nebo zkreslil), anonymní bodování každý sám, pak diskuse a doporučení.

## Pravidla pro kritiky a kulaté stoly
- Persony insiderů a čtenářů si agent staví sám až po rešerši, z toho, co podklady o těch lidech ukazují. V promptu dostane jen rámec.
- Experti: každý ukotvený referencemi (mezi dvěma jmény), doostřit po rešerši.
- Zpětná vazba čtenářů se nikdy neaplikuje přímo: jde k expertům, ti každý bod označí ACCEPT, REJECT nebo MODIFY, aplikuje se jen to, co projde většinou.
- Kulatý stůl, aby se to nezprůměrovalo: každý nejdřív nezávislou pozici, aniž vidí ostatní. Pak nejvýš jedna až dvě výměny, pozice se hájí důkazy z podkladů. Neshody se zapisují jako menšinové zprávy, neuhlazují se. Spory o vkus rozhoduje laťka a podklady, ne hlasování. Limit 300 slov na příspěvek.
- Testeři použitelnosti: konkrétní role s konkrétními úkoly, výstup: zvládnu sám, zvládnu s dotazy, nezvládnu, plus co chybí.

## Pracovní pravidla
- Nikdy nepřepisovat originál, každá nová verze je kopie.
- Žádná nová neověřená fakta, čísla ani tvrzení. Co nemá zdroj, jde na seznam k ověření.
- Když něco selže (font, obrázek, limit API): zalogovat a jet dál.
- Technické poznámky k nástroji dát do promptu předem (ušetří hodiny).
- Na konci aktualizovat soubor s poznámkami, aby další běh mohl navázat.

## Co se v praxi osvědčilo (čtyři noční běhy, případ: e-shop s výživou (bývalý zaměstnavatel))
- [praxe] **Rešeršní běh:** zdroje rozdělit do proudů (A až F: dokumenty projektu, Figma, poznámky, web, sociální sítě, rešerše), subagenty paralelně jen na čtení, těžké zdroje s nástrojem, který subagent nemá, číst sám. Výstupy průběžně do pracovních souborů, ne až na konci. Výsledek: surový kotlík po sekcích, syntéza a na konci nezávislá kontrola faktů proti zdrojům.
- [praxe] **Log jako tabulka:** čas / zdroj / co jsem prošel / co z toho plyne. Blokery (timeout, limit API, chybějící povolení) se zapíšou a běh jede dál; na konci seznam, co zůstalo nedočtené. Kuba ráno vidí, co přečteno a co ne.
- [praxe] **Tabulka čtení zdrojů:** zdroj / jak čten (celý, osnova, vyhledávání, jen nadpisy) / jistota. Poctivě říká, co se neotevřelo.
- [praxe] **Log rozhodnutí bez autora:** rozhodnutí / proč / alternativa, kterou jsem nevzal. Plus seznam „odmítnuto v kole N, s důvodem“. Opravy logu jako nový řádek, ne přepis.
- [praxe] **Čerství kritici jsou přísnější:** pracovní panel s personami dal na konci 8 až 9, pět nových kritiků bez znalosti procesu 7 až 8. Věřit číslu čerstvých. Pracovní panel slouží k opravám, ne k verdiktu.
- [praxe] **Kritici se shodnou na tom samém jako první:** u manuálu, který hlásá fakta, to byla neověřená fakta. Proto před stavbou nejdřív registr faktů a seznam k ověření, pak teprve layout.
- [praxe] **Persony skutečných lidí** (zadavatel, majitel) postavené z poznámek jsou užitečné, ale v logu je psát jako „(persona)“. Kde persona tvrdí něco, co skutečný člověk neřekl, nechat to otevřené pro něj.
- [praxe] **Vnější oponent jiným modelem** (Gemini, jen text, dvě kola): tabulka „řekl / verdikt (pravda, férové, odmítnuto, špatně pochopil) / co se udělalo“. Našel jazykové chyby (americká slova v britské verzi) a regulatorní rizika, ale navrhl i korporátní tón a porušení pravidel značky. Jeho opravy kontrolovat jako tvorbu.
- [praxe] **Paralelní tvůrci, kteří se nevidí:** tři verze od tří tvůrců, pak opravy od lídra. Dává opravdu různé verze místo variací.
- [praxe] **Závěrečná kontrola skriptem:** zakázaná slova, dlouhé pomlčky, rovné uvozovky, konkrétní známé špatné číslo, text mimo rámy, číslování. Jedno číslo „nula nálezů“ do logu.
- [praxe] **Výstup ráno:** jeden dokument s verdiktem v první větě, tabulkou skóre, A proti B, co výstup vynechal nebo zkreslil proti podkladům, menšinové zprávy, doporučení v pár bodech, otevřené body s vlastníkem a „rozhodnutí pro Kubu“ (nejvýš tři až šest).
- [praxe] Doporučení „nezačínat další verzi, další změna až po 30 dnech používání“ se nedodrželo, verze běžely dál. [hypotéza] Noční běh produkuje verze levně, takže brzdu musí nastavit Kuba, ne prompt.

## Stav
Ověřeno na jednom klientovi ve čtyřech bězích. Na jiném typu výstupu zatím ne. Souvisí: [[Red team prompt]], [[Šest otázek před psaním promptu]].
