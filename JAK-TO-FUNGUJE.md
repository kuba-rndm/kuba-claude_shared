# Jak to funguje

Technický popis originálu, ze kterého je tahle kopie, pro člověka, který neprogramuje. Totéž technicky s diagramem ke každé kapitole, nebo jako ilustrovaná pohádka o domě se skřítky (kyanotypie), je tady: https://skritek.kubanovak.cz (záložka Technicky nebo Pohádka se skřítky).

**Jedna věta:** Claude si mezi rozhovory nic nepamatuje, proto všechno, co má vědět, žije v textových souborech ve složkách s historií (git repa), a malé automaty (hooky) zařídí, že je na začátku přečte, během práce zapisuje a na konci uloží.

## Diagram

```mermaid
flowchart LR
  subgraph MAC["Mac: složka <workspace> (dům)"]
    KC["kuba-claude: systém<br/>CLAUDE.md = domácí řád (jádro)<br/>obory/ = stránky oborů<br/>memory/ = papírky<br/>knowledge/ = knihovna<br/>.claude/skills/ = dílna ve sklepě<br/>scripts/ = vrátný, pero, koště<br/>routines/ = kukačka"]
    CL["client-*: repo na klienta<br/>(krabice kamarádů)"]
    PRIV["dvě soukromá repa<br/>(krabice se zámkem)"]
  end
  subgraph R["Jeden rozhovor s Claudem"]
    S["Start: hook vypíše povinné čtení<br/>(zvoneček, vrátný)"] --> W["Práce: skilly, nástroje, čerstvý kritik<br/>(dílna, lupa)"]
    W --> L["Každá odpověď: hook hlídá LOG.md<br/>(skřítek s perem)"]
    L --> E["Konec: autosync, hledá tokeny a klíče, uloží, odešle<br/>(uklízeč s koštětem)"]
  end
  KC -- čte --> S
  L -- zapisuje --> KC
  E -- push --> GH["GitHub: soukromá repa s historií<br/>(trezor na obláčku)"]
  RT["Plánované úlohy: ráno plán,<br/>22:41 večerní správce (kukačka)"] -- spouští --> S
  W -- karty --> AP["claude.ai: appka fronta ke schválení, úkoly<br/>(stolek s kartičkami)"]
  GH -- páteční export --> SH["Sdílená kopie: tohle repo<br/>(kamarád ze sousedství: ty)"]
```

## Pohádka a skutečnost

| V pohádce | Ve skutečnosti | Ve tvé kopii |
|---|---|---|
| dům, schodiště uprostřed | složka `<workspace>`, odkud začíná každý rozhovor | stejná cesta ve skriptech, uprav si ji |
| krabice na dům | repo `kuba-claude`: pravidla, skilly, know-how, paměť | ano, bez soukromých věcí |
| krabice kamarádů | `client-*`, jedno repo na klienta | ne; kostra v `templates/client-repo/` |
| dvě krabice se zámkem | soukromá repa (osobní, pracovní: hodiny, ceny, smlouvy) | ne |
| domácí řád na lednici | `CLAUDE.md`: krátké jádro, které Claude čte vždy (základ a brzdy) | tvoje `CLAUDE.md` plus sdílené jádro `zaklad/jadro.md` |
| cedulky na dveřích dílen | `obory/`: jedna vstupní stránka na druh práce (design, texty, maily, projekty, úkoly, systém), Claude ji otevře před první akcí v oboru | ano, jako ukázka (bez stránky o penězích) |
| papírky | `memory/`: kdo je uživatel, projekty, kalibrace vkusu (vzorce a signály), log použití pravidel | šablona k vyplnění, vyplní ji onboarding |
| knihovna, krabice s nářadím | `knowledge/` (know-how se zdrojem a jistotou), `knowledge/z-praxe-apple-notes/` | ano |
| zvoneček, vrátný | hook SessionStart: `scripts/kontext-start.sh` připomene povinné čtení (jádro, `memory/ja.md`, tabulka vzorců) a stránky oborů | ano, běží jako hook spolu se `scripts/start-ctenare.py` (onboarding, aktualizace) |
| hodiny s kukačkou | plánované úlohy, většina zadání v `routines/` | zadání ano (ne všech), naplánovat si je musíš sám |
| dílna ve sklepě, skřítci specialisté | skilly: `.claude/skills/<název>/SKILL.md` + šablony a skripty | ano, nejcennější část |
| skřítka s lupou | čerstvý agent, který práci neviděl vznikat; `workflows/smycka-na-projektu.md` | ano |
| skřítek s perem, deník | `LOG.md` projektu, hook scripts/projekt-log.py (není v kopii) (zastaví odpověď, když se změnily soubory a deník ne, nejvýš jednou za 30 minut) | skript ne (počítá s autorovými složkami); `LOG.md` vede Claude podle jádra sám, kostra v `templates/project/` |
| Přestavbář, přesýpací hodiny | pravidlo v jádru: práce před systémem, nejvýš 2 hodiny ladění bez výsledku | ano, jako pravidlo |
| stolek s kartičkami | appka fronta ke schválení na claude.ai (artefakt s databází) | ne, jen popis |
| dopis ven z domu | nic ke klientovi ani ven bez výslovného ano v chatu | ano, pravidlo v `zaklad/jadro.md` |
| pošťák a schránka | sběrný dokument a nedělní úloha `routines/inbox-do-gitu.md` | zadání ano |
| holub | stálý rozhovor v cloudu, odkud se řídí z telefonu | ne |
| uklízeč s koštětem | hook SessionEnd `scripts/autosync.sh`: hledá tokeny a klíče, commit, push; pravidla přes PR | vypnuto, zapni až ve vlastní kopii |
| kronikář | večerní úloha `routines/vecerni-spravce.md` (22:41) a kontrola agentem bez historie | zadání ano |

## Po kapitolách

1. **Složky, které si pamatují (Představení).** Claude Code pracuje se soubory přímo v počítači. Co se nezapíše, zmizí, proto pravidla, paměť a deníky žijí v souborech a každé repo má kopii s historií na GitHubu.
2. **Začátek rozhovoru (Kapitola 1).** Hooky v `.claude/settings.json` se spouštějí samy: na startu připomenou povinné čtení, aby Claude nezačínal naslepo. Povinné je jen málo: krátké jádro `CLAUDE.md`, `memory/ja.md` a tabulka vzorců `memory/kalibrace.md`. Všechno ostatní si Claude otevře podle druhu práce přes stránku oboru v `obory/`; když potřebuje hodně podkladů najednou, přečte je za něj subagent (skill `brief-z-podkladu`) a vrátí krátký brief s pravidly doslova. Plánované úlohy ráno připraví plán dne (nejvýš pět věcí).
3. **Skilly (Kapitola 2).** Claude zná jen krátký popis každého skillu a celý návod si otevře, až když úkol sedí. Co se skill naučí, zapíše se do jeho souboru, takže to příště umí každý rozhovor.
4. **Projekty a kontrola (Kapitola 3).** Každý projekt má `LOG.md` se „Stav teď“ nahoře. Jeden Claude staví, čerstvý agent bez historie kontroluje; delší práce běží v kolech plán, tvůrce, kritik.
5. **Strop na ladění (Kapitola 4).** Systém je lákavější než práce. Pravidlo: klientská práce má přednost, agent po dvou hodinách bez výsledku končí.
6. **Schvalování a vstupy (Kapitola 5).** Co má člověk vidět, jde jako karta ke schválení. Každá výtka je signál; pravidlo vzniká až při druhém výskytu, jednou větou na jednom místě. Pravidla jsou silný default s důvodem, ne zákon: dvakrát týdně se hodnotí, která jdou nahoru a která dolů, podle ceny porušení, obecnosti a doloženosti (`workflows/zivotni-cyklus-pravidel.md`). Ven nic bez výslovného ano.
7. **Konec dne (Kapitola 6).** Autosync uloží a odešle, večerní správce projde den, doplní deníky a navrhne nové know-how ke schválení.

## Co si z toho vzít
Neber celý dům najednou. Nejvíc přinese v tomhle pořadí: skilly, které sedí na tvoji práci; krátké `CLAUDE.md` o tobě; `LOG.md` u projektů; teprve pak hooky a plánované úlohy. Co z toho sedí přímo na tebe, ti na konci onboardingu napíše tvůj Claude.
