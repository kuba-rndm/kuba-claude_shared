# Claude systém jednoho designéra: začni tady

Tohle je očištěná kopie živého systému pro práci s Claudem, který si postavil Kuba, designér a stratég na volné noze (značky, identita, komunikace). Ne hotový produkt, spíš dílna, ze které si vezmeš, co se ti hodí. Kopie se pravidelně přegenerovává z originálu, takže `git pull` stáhne novinky.

**Jak začít:** naklonuj repo z GitHubu (`git clone https://github.com/kuba-rndm/kuba-claude_shared`) a otevři složku v Claude Code (desktop app nebo terminál). Claude při první session sám spustí `ONBOARDING.md` ve třech krocích: shrne, jak tě chápe z toho, co o tobě ví, doptá se na pár věcí klikacími odpověďmi a dá ti 3minutový dotazník, jak spolu pracovat (shrnutí, formát výstupů, otázky, rytmus a vzhled stránek). Pak doporučí, čím začít. Jde to i bez Claude Code: připoj repo z GitHubu k projektu na claude.ai, nebo nahraj složku jako archiv; Claude onboarding začne sám podle `CLAUDE.md`. Nejdřív se zeptá, kolik toho chceš: jen pár skillů, práce v projektech na claude.ai, nebo celý systém.

**Bez GitHubu, jen chat na claude.ai?** Startovní balíček na https://git.kubanovak.cz: 5 skillů v zipu k nahrání a krátký text do instrukcí projektu. Totéž je tady ve složce `startovni-balicek/`.

**Nic se neposílá ven.** Repo zpracovává jen tvůj Claude. Zpětnou vazbu na konci vybíráš a posíláš sám.

**Zpětná vazba, prosím.** Ať jsi s Claudem na začátku, nebo dál než já, napiš mi, co fungovalo a co ne. Začátečníka se Claude zeptá po týdnu (2 minuty), kdo je dál, hned po onboardingu vybere, co chce sdílet (posudek, workflow, skilly, zápisky). Bez GitHubu přes mini dotazník https://git.kubanovak.cz/zpetna-vazba, s GitHubem jako issue. Jak na to: `ZPETNA-VAZBA.md`.

**Jsi dál než já? Pošli svoje.** Skilly, workflow a pravidla, která ti fungují, beru rád: issue se šablonou Skill nebo workflow, nebo pull request z forku do `prispevky/`. Co převezmu, bude v dalším exportu s odkazem na tebe.

**Do sdíleného repa přímo nepushuj** (příspěvky přes issue nebo PR, viz výše). Svoje úpravy dělej ve vlastní kopii nebo forku. Aktualizace stahuje `scripts/start-ctenare.py` a přijme jen pravidelné exporty; cizí commity ukáže a nestáhne.

Co se s tím dá dělat: `USE-CASES.md`.

## Co tu je a co ne
- **Je:** skilly, pravidla spolupráce, knihovna know-how, postupy, šablony, rutiny a skripty, které systém udržují (úklid, sebevylepšování, zápisky a úkoly ze zmínek v konverzacích).
- **Není:** osobní paměť, deník, peníze, smlouvy, kontakty, klientská data. Klienti jsou popsaní oborem a úkolem („klient z FVE (soláry, nabíječky, celý ekosystém)“), ne jménem. Odkazy na soukromé artefakty a repa jsou nahrazené popisem.

> **Inspirace, ne šablona na klienta.** Skilly a ukázky vznikly na skutečných zakázkách. Používej je, ale ne 1:1: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál a vlastní řešení.

## Co je co (dům se skřítky)
Celý systém technicky, s diagramem ke každé kapitole (asi 8 minut čtení), nebo jako ilustrovaná pohádka v kyanotypii (asi 11 minut): https://skritek.kubanovak.cz (přepínač Technicky a Pohádka se skřítky nahoře). Technický popis s diagramem je i tady v repu: `JAK-TO-FUNGUJE.md`.

- **Skilly** (`.claude/skills/`): skřítci s jednou specialitou. Claude si skill otevře sám, když úkol sedí na jeho popis. Nejcennější část, funguje i bez zbytku.
- **CLAUDE.md**: domácí řád, který Claude čte vždy. Tady je obecný vzor, přepiš si ho na sebe.
- **standards/**: laťka a pravidla spolupráce (jak mluvit, jak ověřovat fakta, jak nedělat polotovary). Soubor `spoluprace-s-kubou.md` je ukázka, jak vypadají pravidla psaná pro jednoho konkrétního člověka.
- **knowledge/**: knihovna know-how (branding, řemeslo, práce s Claudem). Každá poznámka říká, odkud je a jak moc se jí dá věřit.
- **workflows/** a **templates/**: postupy a kostry (fáze brand projektu, první schůzka, dlouhé smyčky agentů, kostra repa pro klienta).
- **routines/**, **scripts/**, **.claude/settings.json**: automatika, která systém drží při životě: večerní správce (doplní log, uklidí, zapíše poučení, z konverzací vytáhne úkoly a připomínky), autosync do gitu, hlídač logu projektu, kontrola odkazů, mapa.
- **memory/**: prázdná kostra, vyplní se při onboardingu.
- **onboarding/**: dotazník „jak spolu pracovat“ a čtyři vzhledy stránek (`vzhled/`), které Claude používá pro dashboardy a dokumenty.
- **_mapa/** a `scripts/mapa.py`: mapa všech tvých rep; otevři složku s repy v Obsidianu a máš graf jako okno do gitu.
- **startovni-balicek/**: hotové zipy pěti skillů pro claude.ai a text do instrukcí projektu; přegenerují se s každým exportem.
- **.github/**: šablony issue pro zpětnou vazbu, posudek a sdílení skillů.
- **ukazky/**: ukázky výstupů skillu na střechy FVE (izometrie, obrázky z prezentace), bez značky klienta.

## Aktualizace každý týden
Originál se každý pátek přegeneruje z toho, co jsme se za týden naučili; co je nového, je nahoře v `CHANGELOG.md`. Claude při startu session zkontroluje novou verzi podle tvého rytmu a nabídne ji stáhnout (nic nestáhne bez tvého ano):
- týdně (výchozí, v pondělí uvidíš páteční export): `python3 scripts/start-ctenare.py nastav tydne`
- měsíčně: `python3 scripts/start-ctenare.py nastav mesicne`
- vůbec: `python3 scripts/start-ctenare.py nastav vypnout`

Své úpravy dělej klidně přímo v souborech; při konfliktu se aktualizace zastaví a Claude ti pomůže je sloučit. Chceš vlastní repo s vlastní historií? Udělej si fork nebo kopii a originál přidej jako `upstream` (`git remote add upstream https://github.com/kuba-rndm/kuba-claude_shared`), aktualizace pak jdou odtud.

## Tři úrovně, jak začít
**1. Jen claude.ai (10 minut).** Vezmi hotové zipy ze `startovni-balicek/` (nebo z https://git.kubanovak.cz): `writing-copy`, `brand-studio`, `prompt-architect`, `first-reader`, `thinking-out-loud`. Nahraj v Claude: Customize, Skills, plus, Upload. Do instrukcí projektu vlož `startovni-balicek/instrukce-projektu.md`. Jiný skill zabal do zipu sám (složka na vrcholu zipu). Máš GitHub účet? Repo jde k projektu na claude.ai přidat i přímo z GitHubu.

**2. Claude Code (desktop app nebo terminál).** Naklonuj repo z GitHubu a skilly, které chceš, nalinkuj do `~/.claude/skills/` (`ln -s <cesta>/.claude/skills/<skill> ~/.claude/skills/<skill>`). Po `git pull` máš nové verze. Chceš skill upravit po svém? Zkopíruj ho místo linku.

**3. Vlastní systém jako tenhle.** Jedno soukromé repo jako mozek: krátké `CLAUDE.md` (kdo jsi, jak má Claude mluvit, co nikdy nedělat), `memory/`, `knowledge/` a pár skillů. Klienty drž v oddělených repech (kostra `templates/client-repo/`), soukromé věci v dalším repu. Automatiku (rutiny, hooky) přidej až nakonec; skripty počítají se složkou `~/ja/git`, uprav si cesty.

## Tři rady, které ušetřily nejvíc času
1. Fakta oddělit od domněnek. Neznámé číslo piš jako XY, ne odhad.
2. Ať si Claude výstup zkontroluje sám, než ti ho ukáže (render, čísla, odkazy).
3. Když tě něco štve podruhé, neopravuj jen výsledek, oprav pravidlo nebo skill.

Licence: převzaté skilly first-reader, thinking-out-loud a project-graveyard jsou Apache-2.0 (LICENSE ve složce). Zbytek je pro tebe k použití a úpravě, ne k dalšímu sdílení ani přeprodeji.
