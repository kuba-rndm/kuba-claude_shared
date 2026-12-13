---
zdroj: Vault inbox, záložka Dílna (sběr 26. 11. 2026): Duo chat 20. 10. 2026, dokument Minutka 21. 10. 2026
jistota: střední (jeden projekt, zastavený po výběru art direction)
aktualizovano: 2026-11-29
---

# Vlastní appka s Claude Code (vibecoding)

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Postup z návrhu iOS appky pro nové zařízení. Prompt s designovými skilly: `../templates/prompts/claude-code-design-skills.md`. Pasti (gesto jako hlavní ovládání, UI bez skillů): `../knowledge/pasti.md`.

## 1. Nejdřív rešerše API, pak brainstorm [praxe]
U nového hardwaru nebo platformy dohledat, co zařízení a SDK opravdu umí (API, stavy, simulátor, mladé obaly pro Expo a Flutter), se zdroji. Směry pak stojí na faktech a u každého je vidět, co ověřit na skutečném kusu (třeba co neumí simulátor).

## 2. Roadmapa s branami [praxe, struktura návrh Clauda]
- Fáze 0 design: opravit pozice, 5 art direction a výběr jedné, všechny obrazovky včetně prázdných a chybových stavů.
- Fáze 1 obsah a základ v nativním kódu. Fáze 2 backend a AI. Fáze 3 platby a zvuky. Pak „později“.
- Každou fázi uzavírá brána, bez ní se nepokračuje. Do Xcode až po výběru art direction.
- Backlog jako tabulka: oblast · položka · fáze · priorita (Must, Should, Could).
- Otevřené otázky zvlášť (název, cena, licence zvuků, kdo napíše obsah).

## 2b. Rozsah a riziková místa dřív než funkce [praxe z reportu /insights 29. 11. 2026]
U každé větší stavby (appka, hra, web s logikou, skript nad tisíci soubory) nejdřív 5 odrážek rozsahu (co ano, co ne) a 3 největší technická rizika. Na každé riziko nejmenší důkaz, že funguje (jeden sprite se vykreslí, deduplikace na vzorku 50 fotek se statistikou velikosti skupin), výsledek ukázat, teprve pak stavět celé. Případy: hra ztratila čas na SVG, které Vite vložil do kódu a Phaser je nepřečetl (černý svět); deduplikace fotek slepila 183 snímků do jedné falešné skupiny.

## 3. Kostra build promptu pro Claude Code [praxe]
Pořadí sekcí:
1. WHAT IT IS: co appka dělá ve třech bodech, free vs. Pro.
2. REFERENCES: oficiální dokumentace a hlavičky SDK jako zdroj pravdy, repo třetí strany jen na tvar API, screenshoty z plátna na layout.
3. LANGUAGE: UI, kód i obsah anglicky, stringy lokalizovatelné.
4. UI TEXT: přesné stringy; mají přednost před českými popisky ve screenshotech.
5. DATA MODEL, pak funkční sekce.
6. DESIGN SKILLS a DESIGN DIRECTION (barvy jen jako sémantické role se světlou a tmavou variantou).
7. Postup po krocích: po každém kroku appku spustit v simulátoru a říct, co funguje a co neověřil. Nevymýšlet API, která nejsou v SDK.

K promptu seznam, co přiložit (screenshoty, fonty a jejich licence, zvuky, odkazy) a co nikam nedávat (API klíč).

## 4. Slabá místa, než se to pustí ven [hypotéza, návrh Clauda]
1. API klíč nikdy v appce, vždy backend proxy, jinak AI účet pálí každý, kdo appku rozbalí.
2. Úzké hrdlo je obsah, ne kód (desítky receptů musí někdo napsat vlastními slovy, nepřepisovat cizí weby).
3. Každé AI volání stojí peníze, cena předplatného je musí pokrýt (spočítat po prvním testu).
4. App Store za pár dní je nereálný kvůli schvalování; cíl je TestFlight a demo.
5. První dny bez AI a plateb, dokud se neověří, že hlavní interakce chytá.
