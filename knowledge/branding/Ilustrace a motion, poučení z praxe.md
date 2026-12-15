---
typ: know-how
zdroj: "Vault inbox, sber z projektu (zobecneno, bez klientskych dat)"
jistota: "u kazde polozky zvlast"
datum: 2026-11-25
tags: [know-how, sber]
aktualizovano: 2026-11-25
---
# Ilustrace a motion: poučení z praxe

Kresba objektů, ilustrace, animace a explainer video. Plné znění záznamů je ve Vault inboxu (soukromý artefakt). Jistota je u každé položky.

## Obecné ilustrace generovat stejným enginem jako zakázkové
- Obecné ilustrace do manuálu a modulů (typové objekty) nepsat ručně jako SVG, ale generovat stejným skriptem, který kreslí skutečné zakázky.
- Důvod: ruční generické kresby vyšly výrazně chudší než zakázkové; engine drží stejnou podrobnost a manuál pak ukazuje to, co zákazník opravdu dostane.
- Chybějící prvky dopsat do enginu, ne do jedné kresby.

Kuba si o přegenerování ze skillu a rozšíření skriptu řekl sám.

*best practice · jistota: vysoká · záznam z 2026-11-20*

## Přeliv fotky do výkresu jako hero nabídky
- Letecká fotka objektu ve stejném úhlu a měřítku přechází do technického výkresu s návrhem: vlevo dnešek, vpravo to, co přidáme.
- Vedle krátký nadpis a legenda se třemi stavy: co přidáme (plně), co je uvnitř nebo volitelné (čárkovaně), co už stojí (obrys).
- U každého řádku legendy mono poznámka „orientačně“ nebo „podle obhlídky“.
- Do patičky upozornění, že jde o koncept a bez souhlasu majitele se neukazuje.
- Efekt: zákazník pozná svůj objekt dřív, než začne číst čísla.

Kuba z šesti variant vybral izometrii jako systém a tenhle přeliv jako hero nabídky.

*best practice · jistota: střední · záznam z 2026-10-22*

## Charakter objektu: tvary napřed, pak klíčové prvky
Před kresbou skutečného objektu (kódem i AI) napsat z fotek:
1. Siluetu a hmoty: proporce, výšky, ustoupení, věže, tvar střech, co vystupuje.
2. Tři až šest věcí, podle kterých lidé objekt poznají. Každou nakreslit zjednodušeně, ale vždy; chybějící klíčový prvek je chyba jako špatné číslo.

Dál:
- Typy prvků ve skriptu jsou sada nástrojů, ne menu: co chybí, postavit z obecného tvaru.
- Nepřidávat nic, co na fotkách není; stěna bez fotky zůstává čistá.
- Po kresbě odškrtat seznam proti fotce řádek po řádku.
- Titulka nikdy jako holá hmota: sousedé, ulice, nebo aspoň podstavec.

Kuba: „když je tam výrazný balkon, chci tam balkon, nemusí být stejně velký ani propracovaný, ale musí tam být“.

*best practice · jistota: vysoká · záznam z 2026-11-05*

## Kinetic typo explainer: čisté střihy, dva řezy, lidský začátek
1. Žádné glitche, chvění, echa ani záblesky. Uvnitř slov čisté řezy (slovo rozříznuté jednou linkou, půlky přilétají z opačných stran), mezi scénami klidně dynamické přechody (push, wipe).
2. Jen dva řezy neutrálního groteskního písma (ExtraBold a Regular).
3. Pomalejší tempo, ale úder nechat.
4. Začít lidsky a známým (běžná věc, kterou divák zná), ne technickým detailem.
5. Barva jen tam, kde nese význam (lepší, horší).

Pozor: „čisté střihy“ Claude nejdřív pochopil jako žádné přechody vůbec. U stylových slov se zeptat nebo ukázat obě varianty.

Čtyři kola Kubova feedbacku, schváleno. Jeden projekt.

*best practice · jistota: střední · záznam z 2026-11-16*

## Charakter objektu v ilustraci: tvary, pak 3 až 6 klíčových prvků
- Při kreslení skutečné budovy nebo věci: nejdřív hlavní tvary a hmoty, pak 3 až 6 prvků, které dělají charakter (arkýř, portál, římsa i vlnitá, kolonáda, socha, věž). Vše zjednodušeně, ale nic podstatného nevynechat.
- Prvky jen ze vstupu: bez fotek čistá hmota, nikdy vymyšlené balkony, stromy nebo parter „pro živost“.
- Okolí (sousedé, ulice) patří do scény, aby objekt nevisel ve vzduchu.
- Schváleno (zčásti s Kubovým vstupem) a zapracováno do skillu. Přenositelné na jakoukoli technickou ilustraci (axonometrie, produkt, interiér).

*best practice · jistota: vysoká · záznam z 2026-11-06*

## Titulní ilustrace nikdy jako holá hmota
- Na titulu nesmí být izolovaný model bez kontextu (vypadal „divně“). Buď okolí, nebo záměrně „model na podstavci“ jako architektonický model.
- Pohled volit volně podle toho, odkud objekt lidé znají.
- Nikdy nezrcadlit: zrcadlená budova je jiná budova.

*best practice · jistota: vysoká · záznam z 2026-11-06*
