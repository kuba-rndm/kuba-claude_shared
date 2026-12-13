---
tema: Životní cyklus pravidel, pastí a vzorců: co se loguje, jak se dvakrát týdně hodnotí, kdy jde pravidlo nahoru a kdy dolů
zdroj: Kuba, 10. 12. 2026: „logovat použití a výsledky a ty pravidelně vyhodnocovat … jen málo z toho je důležitého a 100% pravdivého“
jistota: střední (nový postup, vyhodnotit po měsíci)
aktualizovano: 2026-12-10
---

# Životní cyklus pravidel

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Cíl: sbírat hodně, ale nahoře držet jen to opravdu zásadní (odhad 5 až 10 % všech pravidel, pastí a vzorců). Zbytek zůstává dohledatelný v `knowledge/`, pastech a na stránkách oborů.

## Proč ne podle počtu
Četnost není důležitost. Povýšené pravidlo se začne dodržovat, výtky ustanou a vypadá to, že už není potřeba; nebo naopak roste, protože se o něm víc píše (sebenaplňující proroctví). Počty jsou jen jeden důkaz, rozhoduje úsudek nad třemi známkami.

## Úrovně (orientace, ne prahy)
1. **signál** (`memory/kalibrace-signaly.md`, LOG, past v `knowledge/pasti/`)
2. **seznam** (řádek v tabulce vzorců `memory/kalibrace.md` nebo v `knowledge/pasti.md`)
3. **pravidlo oboru** (věta na stránce oboru nebo v jejím klíčovém dokumentu)
4. **princip oboru** (sekce Principles na vstupní stránce v `obory/`)
5. **jádro** (`CLAUDE.md`; brzdy v Safeguards se nehodnotí, platí vždy)

Kubova představa „1 signál, 2 seznam, 3 až 5 obor, 10 hlavní pravidla oboru, 50 jádro“ je hrubé měřítko, kolik důkazů se u které úrovně čeká, ne automat.

## Log použití (lehký, přežije špatný týden)
Jeden řádek do `memory/pravidla-pouziti.md`, nejnovější nahoře, když:
- pravidlo viditelně změnilo, co session udělala (řídila se jím a pomohlo, nebo překáželo a přepsala ho),
- Kuba něco okomentoval a pravidlo to mělo pokrýt (porušeno, nebo chybělo).

Formát: `datum · pravidlo (soubor a krátké jméno) · co se stalo · výsledek: pomohlo | porušeno a vadilo | porušeno, nikdo si nevšiml | překáželo | chybělo`. Nikdo nezapsal = nevadí: review bere i signály, LOGy a přepisy, ze kterých si řádky doplní.

## Review (pondělí a čtvrtek, večerní správce)
1. Projdi nové řádky logu, signály a výtky od minulého review.
2. U každého dotčeného pravidla tři známky:
   - **cena porušení**: co se stane, když se poruší (vysoká: ven, peníze, ztracená práce, Kuba opakuje výtku; nízká: kosmetika),
   - **obecnost**: jeden projekt, obor, všude,
   - **doloženost**: jeden výskyt, opakovaně, výsledek iterace nebo studie (`[důkaz]`, `[praxe]`, `[hypotéza]`).
3. Rozhodni: nahoru o úroveň, nechat, dolů o úroveň, sloučit, smazat. Nahoru jen s vysokou cenou nebo širokou obecností, ne jen s počtem. Dolů: nic ho za poslední měsíc nespustilo a cena porušení je nízká, nebo je ve dvou místech zároveň. „Porušeno, nikdo si nevšiml“ opakovaně = kandidát dolů.
4. Zapiš do `LOG.md` systému jeden blok: co šlo nahoru, dolů, proč (jedna věta na pravidlo). Změna jádra, `standards/` nebo `.claude/` přes PR (CLAUDE.md, How to work 7).
5. Jednou měsíčně (první neděle, krok 5a správce) se podívá na celek: kolik pravidel je na úrovni 4 a 5 a jestli to pořád odpovídá zhruba 5 až 10 %.

## Hranice
- Brzdy (Safeguards) se nepovyšují ani nesnižují review; mění je jen Kuba.
- Pravidlo se nepíše dvakrát: povýšení znamená přesun a nahrazení, ne kopii (CLAUDE.md, Autonomy 5).
- Review je úsudek, ne účetnictví: když na nic nedojde, napiš „beze změny“ a jdi dál.
