# Claude systém jednoho designéra: začni tady

Tohle je očištěná kopie živého systému pro práci s Claudem, který si postavil Kuba, designér a stratég na volné noze (značky, identita, komunikace). Ne hotový produkt, spíš dílna, ze které si vezmeš, co se ti hodí. Kopie se pravidelně přegenerovává z originálu, takže `git pull` stáhne novinky.

**Nejdřív si otevři `ONBOARDING.md`** a řekni svému Claudovi: „Projdi se mnou ONBOARDING.md.“ Zeptá se tě na pár věcí a doporučí, čím začít.

## Co tu je a co ne
- **Je:** skilly, pravidla spolupráce, knihovna know-how, postupy, šablony, rutiny a skripty, které systém udržují (úklid, sebevylepšování, zápisky a úkoly ze zmínek v konverzacích).
- **Není:** osobní paměť, deník, peníze, smlouvy, kontakty, klientská data. Klienti jsou popsaní oborem a úkolem („klient z FVE (soláry, nabíječky, celý ekosystém)“), ne jménem. Odkazy na soukromé artefakty a repa jsou nahrazené popisem.

> **Inspirace, ne šablona na klienta.** Skilly a ukázky vznikly na skutečných zakázkách. Používej je, ale ne 1:1: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál a vlastní řešení.

## Co je co (dům se skřítky)
- **Skilly** (`.claude/skills/`): skřítci s jednou specialitou. Claude si skill otevře sám, když úkol sedí na jeho popis. Nejcennější část, funguje i bez zbytku.
- **CLAUDE.md**: domácí řád, který Claude čte vždy. Tady je obecný vzor, přepiš si ho na sebe.
- **standards/**: laťka a pravidla spolupráce (jak mluvit, jak ověřovat fakta, jak nedělat polotovary). Soubor `spoluprace-s-kubou.md` je ukázka, jak vypadají pravidla psaná pro jednoho konkrétního člověka.
- **knowledge/**: knihovna know-how (branding, řemeslo, práce s Claudem). Každá poznámka říká, odkud je a jak moc se jí dá věřit.
- **workflows/** a **templates/**: postupy a kostry (fáze brand projektu, první schůzka, dlouhé smyčky agentů, kostra repa pro klienta).
- **routines/**, **scripts/**, **.claude/settings.json**: automatika, která systém drží při životě: večerní správce (doplní log, uklidí, zapíše poučení, z konverzací vytáhne úkoly a připomínky), autosync do gitu, hlídač logu projektu, kontrola odkazů, mapa.
- **memory/**: prázdná kostra, vyplň svým.
- **ukazky/**: ukázky výstupů skillu na střechy FVE (izometrie, obrázky z prezentace), bez značky klienta.

## Tři úrovně, jak začít
**1. Jen claude.ai (10 minut).** Vyber 2 až 3 skilly, třeba `writing-copy`, `brand-studio`, `prompt-architect`. Složku skillu zabal do zipu (složka na vrcholu zipu) a nahraj v Claude: Customize, Skills, plus, Upload. Pak normálně piš.

**2. Claude Code (desktop app nebo terminál).** Naklonuj repo a skilly, které chceš, nalinkuj do `~/.claude/skills/` (`ln -s <cesta>/.claude/skills/<skill> ~/.claude/skills/<skill>`). Po `git pull` máš nové verze. Chceš skill upravit po svém? Zkopíruj ho místo linku.

**3. Vlastní systém jako tenhle.** Jedno soukromé repo jako mozek: krátké `CLAUDE.md` (kdo jsi, jak má Claude mluvit, co nikdy nedělat), `memory/`, `knowledge/` a pár skillů. Klienty drž v oddělených repech (kostra `templates/client-repo/`), soukromé věci v dalším repu. Automatiku (rutiny, hooky) přidej až nakonec; skripty počítají se složkou `~/ja/git`, uprav si cesty.

## Tři rady, které ušetřily nejvíc času
1. Fakta oddělit od domněnek. Neznámé číslo piš jako XY, ne odhad.
2. Ať si Claude výstup zkontroluje sám, než ti ho ukáže (render, čísla, odkazy).
3. Když tě něco štve podruhé, neopravuj jen výsledek, oprav pravidlo nebo skill.

Licence: převzaté skilly first-reader, thinking-out-loud a project-graveyard jsou Apache-2.0 (LICENSE ve složce). Zbytek je pro tebe k použití a úpravě, ne k dalšímu sdílení ani přeprodeji.
