---
tema: Kickoff, první schůzka s novým klientem (příprava, dotazník, agenda, otázky, zápis)
zdroj: syntéza z knowledge/branding/workshopy.md, diagnostika-a-vyzkum.md, nabidky-a-prezentace.md (otázky pro majitele, FVE klient 10/2026), workflows/start-spoluprace.md, standards/oceneni.md, skill zakladani-projektu (intake)
jistota: střední (otázky pro majitele a start bez workshopu Kuba použil; agenda a dotazník jsou návrh Clauda, po prvním použití přepsat)
aktualizovano: 2026-11-30
---

# Kickoff: první schůzka s novým klientem

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

První schůzka je před nabídkou. Nejde o workshop (explorační workshop jako kickoff Kuba dělat nechce, `start-spoluprace.md`), ale o rozhovor, ze kterého jde postavit brief a nacenění. Kickoff po podpisu (pracovní session s hypotézami) řeší `start-spoluprace.md`.

## Cíl schůzky
Odejít s tím, co rozhoduje o nabídce a o první fázi:
1. skutečný problém za zadáním (jejich slovy a Kubova hypotéza vedle),
2. kdo rozhoduje a kolik lidí do toho mluví,
3. rozpětí rozpočtu a termín,
4. co ze stávajících aktiv držet, co rozvíjet, co pustit,
5. domluvený další krok s datem (obvykle nabídka do X dnů).

## Kde výstupy žijí
- Klientské repo ještě není: všechno do `prace/<klient>/` (příprava, zápis, `LOG.md`, kostra briefu), dokud repo nevznikne podle `novy-klient.md`. Pak klientské věci přesunout přes `scripts/presun.py`, interní (rozpočet, Kubův dojem, vyjednávání) zůstanou v `prace`.
- Repo už je: `brief.md`, `open-questions.md`, `docs/decisions/`, `docs/schuzky/` v klientském repu; rozpočet a ceny jen v `prace/<klient>/docs/ceny.md` (`../standards/penize-v-projektech.md`).

## Příprava 1 až 2 dny předem (Claude, zhruba 1 až 2 h)
Desk research, každý nález označený [web], [od Kuby], [hypotéza]. Hlas zákazníka z diskusí a recenzí za 30 dní: `../knowledge/branding/hlas-zakaznika.md`. Nejdřív globální zdroje a kategorie, čeština pro lokální kontext.
- **Web a nabídka:** co prodávají, komu, jakými slovy, ceny pokud jsou veřejné, claimy (ověřit proti `../knowledge/branding/claimy-a-regulace.md`).
- **Sociální sítě:** formáty, co funguje (dosah, komentáře), hlas, frekvence.
- **Konkurence:** 3 až 6 hráčů, inventura podle `../knowledge/branding/diagnostika-a-vyzkum.md` (jména, loga, web, claimy, ceny).
- **Kódy kategorie:** barvy, slova, obrazy, které dělají všichni (kandidáti na to, čemu se vyhnout), a co je volné.
- **Recenze:** Google, Heureka, Firmy.cz, oborové weby: jak zákazníci popisují situaci a problém (kandidáti na category entry points), opakované stížnosti.
- **Výstup přípravy:** jedna strana: 3 až 5 pozorování, 2 až 3 hypotézy problému, mezery a rozpory, 10 až 15 kandidátních otázek (níže) se zvýrazněnými pěti nejdůležitějšími. Přečíst `../knowledge/napady.md`, jestli něco nesedí.
- Co web blokuje nebo se nepodařilo načíst, říct nahlas, nedomýšlet.

## Krátký dotazník předem (volitelný, 10 minut pro klienta)
Poslat 2 až 3 dny předem, jen se souhlasem Kuby (jde ven). Pět otázek, ne víc:
1. Co vás přimělo ozvat se teď?
2. Jak poznáte za rok, že to fungovalo?
3. Kdo kromě vás o výsledku rozhoduje nebo do něj mluví?
4. Tři věci, které na značce (nebo firmě) nechcete ztratit.
5. Jaké podklady máte (manuál, loga, fotky, průzkumy, data o prodejích)?

Při víc rozhodovatelích: každý vyplní sám. Rozpory mezi odpověďmi jsou agenda schůzky (`../knowledge/branding/workshopy.md`, protokol bod 1).

## Agenda 60 až 90 minut
| Čas | Blok | Poznámka |
|---|---|---|
| 5 min | úvod, cíl schůzky, co bude dál | říct, že po schůzce přijde shrnutí a nabídka |
| 15 až 20 min | byznys a cíle | nechat mluvit je, Kuba se ptá |
| 15 až 20 min | zákazníci a situace | ptát se na konkrétní poslední případy, ne na obecné názory |
| 10 min | konkurence a kategorie | ukázat 2 až 3 pozorování z přípravy jako otázku, ne verdikt |
| 10 min | stávající aktiva | držet, rozvíjet, pustit |
| 10 min | rozhodování, rozpočet, termín | rozpočet jednou otázkou (../standards/oceneni.md (není v kopii)) |
| 5 min | shrnutí a další krok | co pošlou, co pošle Kuba, datum |

Na videohovoru se dobře rozhoduje, hůř generuje (`workshopy.md`, Brucks a Levav 2022): otevřené otázky na vize radši písemně předem.

## Kandidátní otázky (vybrat 10 až 15, z toho 5 hlavních)
Ke každé otázce vědět, co z odpovědi postavíme: jádro, důkaz, ideální zákazník, tonalita, architektura značek, rozsah, cena.

**Byznys a cíle**
- Co se musí stát, aby za rok řekli, že to stálo za to? (cíl, metrika)
- Odkud dnes chodí peníze a odkud mají chodit za tři roky? (priorita segmentů, architektura)
- Proč teď? Co se změnilo? (skutečný problém za zadáním)

**Zákazníci a situace**
- Kdo je zákazník, kterého byste chtěli naklonovat, a proč? (ideální zákazník)
- Popište posledního zákazníka, který vás vybral: co řešil, s kým vás srovnával, co rozhodlo? (category entry points, JTBD podle `diagnostika-a-vyzkum.md`)
- Kdy zákazník odejde nebo nekoupí, a co vám pak řekne? (bariéry, důkaz)

**Konkurence a kategorie**
- S kým vás zákazníci nejčastěji pletou nebo srovnávají? (rozlišení)
- Co v oboru dělají všichni a vy byste to dělat nechtěli? (kódy kategorie, zákazy)

**Stávající aktiva: držet, rozvíjet, pustit**
- Co by zákazníkům chybělo, kdyby to zmizelo zítra (barva, jméno, věta, člověk, místo)? (distinktivní aktiva; jejich úsudek ověřit, marketéři přeceňují slávu, `diagnostika-a-vyzkum.md`)
- Co vás na vlastní značce štve nebo za co se stydíte? (co pustit)

**Rozhodovatelé a rozpočet**
- Kdo řekne konečné ano, a kdo může projekt zastavit? (decider)
- S jakým rozpětím rozpočtu počítáte? Stačí řád.

**Termín**
- Je datum, které nejde posunout (otevření, veletrh, sezóna)? (fázování, výrobní podklady s nejdelší lhůtou napřed)
- Kolik času týdně můžete dát na schvalování? (realističnost plánu)

**Otázky pro majitele (inspirativní, převzato z `../knowledge/branding/nabidky-a-prezentace.md`, střední: formát schválen)**
- Zadání (Kubova slova): otázek jen 5 a lepší, trochu inspirativní, „wow nad tímhle jsem se nezamýšlel“, ne „nechal to udělat Claude“, a zároveň reálně pomůžou při stavbě, pozicování a tonalitě.
- Ke každé otázce napsat, co z odpovědi postaví (jádro, důkaz, ideální zákazník, tonalita, architektura značek).
- Funguje: připravit 10 kandidátů, klient vybere 5.
- Příklad, který prošel: „Představ si, že firma za deset let skončí jako ty, po kterých dnes přebíráte zákazníky. Co by jim nejvíc chybělo?“
- Nefunguje: otázka postavená na dvou cizích značkách zní jako líné AI srovnání.
- Když klient dřív vybíral mezi směry (pitch): zeptat se, co přesně rozhodlo, a zapsat to do rozhodnutí (`nabidky-a-prezentace.md`, doporučený směr není verdikt).

## Co si říct poslat po schůzce
Checklist podkladů (vzor: artefakt v `nabidky-a-prezentace.md`, Vzory výstupů):
- manuál, loga a písma ve zdrojových souborech, fotky a videa s právy,
- stávající nabídky, ceníky, prezentace, texty webu,
- data: prodeje po segmentech, zdroje poptávek, recenze, průzkumy, analytika,
- kontakty na 3 až 5 zákazníků k rozhovoru (8 až 12 na segment, pokud bude výzkum, `diagnostika-a-vyzkum.md`),
- jméno decidera do smlouvy.

## Hned po schůzce (týž den)
Postup skillu `running-projects`, část After a meeting. Navíc u první schůzky:
1. **Zápis** `docs/schuzky/YYYY-MM-DD.md` (bez repa v `prace/<klient>/docs/schuzky/`): závěry, citace doslova, další kroky s vlastníkem a datem.
2. **Kostra `brief.md`** (z `../templates/client-repo/`): cíl a metrika, problém jejich slovy a hypotéza, publika v pořadí, rozsah a co mimo, decider, termín, aktiva držet / rozvíjet / pustit. Neznámé jako XY.
3. **`open-questions.md`:** co zůstalo, s vlastníkem.
4. **`docs/decisions/`:** jen co klient výslovně řekl (`accepted`), zbytek `proposed`.
5. **`prace/<klient>/docs/ceny.md`:** rozpočet a vše o penězích, nikdy do klientského repa ani `kuba-claude`.
6. **`LOG.md`** projektu a řádek do `memory/projekty.md`.
7. Úkoly a termíny Kubovi (úkolník, kalendář) podle `CLAUDE.md`.
8. Další krok: nabídka podle `start-spoluprace.md` a ../standards/oceneni.md (není v kopii); claude.ai projekt podle skillu `zakladani-projektu`; repo podle `novy-klient.md`, až je jasné, že se jede.
