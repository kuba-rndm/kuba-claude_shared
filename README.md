# Kubovo pískoviště: začni tady

Tohle je moje pískoviště. Je v něm něco postaveného a nějaké nářadí: jak pracuju s Claudem jako designér a stratég na volné noze (značky, identita, komunikace). Postav si vlastní pískoviště na svojí zahradě. Okoukávej moje stavby, půjč si lopatky a hračky, které se ti hodí, a vlastní stavěj, bourej a přestavuj, jak chceš. Kdykoli se můžeš podívat, co jsem zrovna postavil a jaké mám nové hračky. A neboj, mně nic neukradneš ani nerozbiješ: co si vezmeš, je jen tvoje.

**Co v něm je:** 24 skillů, 124 poznámek know-how (branding, řemeslo, práce s Claudem, zakázky), 19 postupů a 4 rutiny, které systém udržují. Přehled je i na https://git.kubanovak.cz (najeď na položky).

**Jak začít (nemusíš nic klonovat):**
1. **Dej svému Claudovi odkaz.** Zkopíruj text z https://git.kubanovak.cz a vlož ho do Coworku nebo Claude Code (nebo mu rovnou napiš „Projdi se mnou onboarding podle https://raw.githubusercontent.com/kuba-rndm/kuba-claude_shared/main/PRO-CLAUDA.md“). Text vede na `PRO-CLAUDA.md`, rozcestník s přímými odkazy na každý soubor: Claude s přístupem na web si repo přečte sám (samotný odkaz na repo nestačí, GitHub složky automatickému čtení nepustí).
2. **ChatGPT, Gemini nebo ti dochází limity?** Vlož svému AI jen jeden text: `LEHKA-CESTA.md` (https://raw.githubusercontent.com/kuba-rndm/kuba-claude_shared/main/LEHKA-CESTA.md). Nepotřebuje prohlížení ani soubory a jde po malých krocích se shrnutím.
3. **Nedaří se přístup ke GitHubu?** Stáhni ZIP (https://github.com/kuba-rndm/kuba-claude_shared/archive/refs/heads/main.zip, bez účtu) a přilož ho ke stejnému textu.
4. **Claude Code:** `git clone https://github.com/kuba-rndm/kuba-claude_shared`, otevři složku a vlož stejný text. Než složku otevřeš: `.claude/settings.json` spouští při startu dva skripty (`scripts/start-ctenare.py`: onboarding a, jen když si je zapneš, aktualizace; `scripts/kontext-start.sh`: vypíše, co si Claude přečte). Můžeš si je nejdřív projít.

Claude repo projde s tebou: nejdřív bezpečnost a co se sdílí, pak asi 5 věcí, k čemu ti bude, a nakonec spolu nastavíte, kolik toho převzít a jak s tebou má mluvit a dělat dokumenty. Celý přehled, co a jak můžeš převzít, ti založí jako dokument s odškrtáváním. Jak to vede, je v `ONBOARDING.md`.

Podle toho, kde jsi:
- **Cowork, bez GitHubu:** skilly ti Claude složí do zipů k nahrání, pravidla dá do instrukcí a paměť a logy převede do pár dokumentů (Claude Docs), které vidí všechny tvoje projekty.
- **Máš vlastní repo a systém:** udělá posudek a konkrétní kusy převede do tvého repa (po tvém ano).
- **Máš GitHub, systém zatím ne:** nabídne ti vlastní soukromé repo z kostry (CLAUDE.md, memory, vybrané skilly) a tohle repo jako `upstream`, ze kterého si kdykoli sáhneš pro novinky.

**Nic se neposílá ven.** Repo zpracovává jen tvůj Claude. Zpětnou vazbu vybíráš a posíláš sám, jen když chceš: Claude se na konci onboardingu zeptá, jak se ti procházel (začátečníkovi po pár dnech připraví krátký dotazník na míru, pokročilému nabídne, co může autorovi předat jeho vlastní Claude), a když to sedí, jednou nabídne kontakt na autora, víc nic. Výjimka: některé skilly samy sahají ven, když je spustíš (`gemini-oponent` pošle zadání do Gemini, `modeling-sun-and-yield` se ptá služby EU na výrobu z polohy, `looking-up-cadastre` katastru na půdorys budovy).

**Tvoje kopie je soukromá.** Onboarding zapisuje tvůj profil do `memory/`; když si repo kopíruješ nebo forkuješ, drž ho jako soukromé.

**Zpětná vazba a vlastní hračky.** Co fungovalo a co ne, mi napiš přes mini dotazník https://git.kubanovak.cz/zpetna-vazba, bez GitHubu z něj pošleš mail, s GitHubem jako issue (`ZPETNA-VAZBA.md`). Máš skill nebo postup, který ti funguje? Pošli ho jako issue se šablonou Skill nebo workflow, nebo pull request z forku (soubory do nové složky `prispevky/<tvoje-jméno>/`). Co převezmu, bude v dalším exportu s odkazem na tebe. Do sdíleného repa přímo nepushuj.

Co se s tím dá dělat: `USE-CASES.md`.

## Co tu je a co ne
- **Je:** skilly, pravidla spolupráce, knihovna know-how, postupy, šablony, rutiny a skripty, které systém udržují (úklid, sebevylepšování, zápisky a úkoly ze zmínek v konverzacích).
- **Není:** osobní paměť, deník, peníze, smlouvy, kontakty, klientská data. Klienti jsou popsaní oborem a úkolem („klient z FVE (soláry, nabíječky, celý ekosystém)“), ne jménem. Odkazy na soukromé artefakty a repa jsou nahrazené popisem.

> **Inspirace, ne šablona na klienta.** Skilly a ukázky vznikly na skutečných zakázkách. Používej je, ale ne 1:1: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál a vlastní řešení.

## Co je co (dům se skřítky)
Celý systém technicky, s diagramem ke každé kapitole, nebo jako ilustrovaná pohádka v kyanotypii: https://skritek.kubanovak.cz/technicky/ a https://skritek.kubanovak.cz. Technický popis s diagramem je i tady v repu: `JAK-TO-FUNGUJE.md`.

- **Skilly** (`.claude/skills/`): skřítci s jednou specialitou. Claude si skill otevře sám, když úkol sedí na jeho popis. Nejcennější část, funguje i bez zbytku.
- **CLAUDE.md** a **zaklad/jadro.md**: domácí řád, který Claude čte vždy. `CLAUDE.md` je tvoje (kdo jsi, jak mluvit, vlastní pravidla), jádro se základem a brzdami se s aktualizací obnoví samo. Nové verze ukázek oborů a paměti chodí do `zaklad/vzory/`.
- **obory/**: jedna vstupní stránka na druh práce (design, texty, maily, projekty, úkoly, systém). Claude ji otevře před první akcí v oboru, takže jádro zůstane krátké. Jsou to moje stránky jako ukázka, přepiš si je na svoje obory.
- **standards/**: laťka a pravidla spolupráce (jak mluvit, jak ověřovat fakta, jak nedělat polotovary). Soubor `spoluprace-s-kubou.md` je ukázka, jak vypadají pravidla psaná pro jednoho konkrétního člověka.
- **knowledge/**: knihovna know-how (branding, řemeslo, práce s Claudem). Každá poznámka říká, odkud je a jak moc se jí dá věřit.
- **workflows/** a **templates/**: postupy a kostry (fáze brand projektu, první schůzka, dlouhé smyčky agentů, kostra repa pro klienta).
- **routines/**, **scripts/**, **.claude/settings.json**: automatika, která systém drží při životě: večerní správce (doplní log, uklidí, zapíše poučení, z konverzací vytáhne úkoly a připomínky), autosync do gitu a kontrola odkazů. Hlídač logu projektu, hlídač struktury a mapa běží jen u autora (počítají s jeho složkami), log projektu si vedeš ručně podle `templates/project/LOG.md`.
- **memory/**: prázdná kostra, vyplní se při onboardingu.
- **onboarding/**: dotazník „jak spolu pracovat“ a čtyři vzhledy stránek (`vzhled/`), které Claude používá pro dashboardy a dokumenty.
- Mapa rep: autor má skript, který z rep udělá síť rozcestníků a Obsidian z ní graf jako okno do gitu. V kopii není (počítá s jeho složkami); Claude ti podobný postaví na požádání.
- **.github/**: šablony issue pro zpětnou vazbu, posudek a sdílení skillů.

## Jak vypadá moje pískoviště teď
Originál se každý pátek přegeneruje z toho, co jsem se za týden naučil; co je nového, je nahoře v `CHANGELOG.md`. Nic se ti samo nemění. Kdykoli chceš, řekni Claudovi „co je nového u Kuby“ (v Claude Code `python3 scripts/start-ctenare.py stahni`, s vlastním repem `git fetch upstream`) a vyber si, co si vezmeš. Kontrolu při startu session si můžeš zapnout: `python3 scripts/start-ctenare.py nastav tydne|mesicne|vypnout`.

Svoje úpravy dělej v `CLAUDE.md`, `memory/` a `obory/`: aktualizace na ně nesahají (přesuny a přejmenování přes `scripts/presun.py`, ať se nerozbijí odkazy). Aktualizace jsou podepsané a změny kódu (`.claude/`, `scripts/`) ti Claude ukáže, než je stáhne. Chceš vlastní repo s vlastní historií? Udělej si soukromou kopii a originál přidej jako `upstream` (`git remote add upstream https://github.com/kuba-rndm/kuba-claude_shared`).

## Tři rady, které ušetřily nejvíc času
1. Fakta oddělit od domněnek. Neznámé číslo piš jako XY, ne odhad.
2. Ať si Claude výstup zkontroluje sám, než ti ho ukáže (render, čísla, odkazy).
3. Když tě něco štve podruhé, neopravuj jen výsledek, oprav pravidlo nebo skill.

Licence: převzaté skilly first-reader, thinking-out-loud a project-graveyard jsou Apache-2.0 (LICENSE ve složce). Zbytek můžeš používat a upravovat pro sebe, svůj tým a přátele, klidně i při placené práci. Nesmíš to přeprodávat ani prodávat dál jako svůj produkt.
