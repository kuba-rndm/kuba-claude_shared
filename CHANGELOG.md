# Co je nového

Každý pátek nový export z originálu. Nejnovější nahoře.

## 2026-12-18

Skill na prezentace dozrál a systém automatizací prošel auditem (16. až 18. 12.).

**Prezentace**
- **`making-presentations` už není v ladění.** Nová kostra příběhu: scéna, do 3. slidu odpověď a co od čtenáře chceš, slidy spojené přes „proto“ nebo „jenže“, oddech po 3 až 5 hutných slidech, poslední viditelný slide je rozhodnutí. Nejdřív „ghost deck“ (jen nadpisy nesou argument), pak teprve layout (`.claude/skills/making-presentations/SKILL.md`, `references/narrative.md`).
- **Layouty a typografie podle výzkumu:** mřížka, škála písma (prezentovaný text 28 až 32 px, čtený 22 až 24 px na 1920), pravidla pro každý slide, pojmenované layouty; pravidla z výzkumu nesou značku [důkaz], [praxe] nebo [provisional] (`references/layouts.md`).
- **Nové typy:** prezentace hotových směrů identity, hybrid (strategie postavená na průzkumu) bere kostru typu, který nese rozhodnutí; přehledový hub slide a stavový deck (`references/narrative.md`, `references/pipeline.md`).
- Screenshoty v decku se berou od horního okraje na plnou šířku, ořezává se jen spodek.

**Systém a skripty**
- **Autosync nesahá na rozpracovanou PR větev.** Když jiná session přepne sdílenou složku na svou feature větev, autosync nic necommitne (dřív jí rozdělanou práci zabalil do „session notes“) (`scripts/autosync.sh`, past v `knowledge/pasti/system-a-nastroje.md`).
- **Audit automatizací:** méně plánovaných úloh, ranní přípravu dělá hlavní session dne sama, `scripts/pripominky.py den-start` vypíše úlohy na dnes; dva radary sloučené na dva běhy týdně (`routines/README.md`, `templates/denni-session.md`).
- Úlohy v prohlížeči (záložky z X a IG) spouští hlavní session dne, ne plánovač (`routines/strycek-zalozky.md`).
- Odpovědi z dotazníků, které potřebují kontext projektu, jdou do session, která projekt vede, ne do levné Sonnet session.
- Kontrola odkazů dekóduje všechny URL escapes (`scripts/kontrola-odkazu.py`); Stop hook už nebere čtení souboru s přesměrováním do /dev/null jako zápis (`scripts/projekt-log.py`).
- Inventář Claude věcí mimo git ukazuje stav každé lokální plánované úlohy (`scripts/claude-inventar.py`).
- Automatické rendery běží headless a mimo klíčenku; computer use se před invazivní akcí zeptá místo zákazu.

**Knowledge**
- Výpisky a reference z týdne: AI design nástroje a postupy, inspirace, švýcarský grid ve fotoknize (`knowledge/reference/`, `knowledge/remeslo/svycarsky-grid-fotokniha.md`, `knowledge/vypisky/`).

- **upravené (23):** `.claude/skills/making-presentations/SKILL.md`, `.claude/skills/making-presentations/references/layouts.md`, `.claude/skills/making-presentations/references/narrative.md`, `.claude/skills/making-presentations/references/pipeline.md`, `.claude/skills/making-presentations/tests.md`, `README.md`, `SOUBORY.txt`, `knowledge/nastroje/Backlog nástrojů.md`, `knowledge/pasti/system-a-nastroje.md`, `knowledge/reference/README.md`, `knowledge/reference/ai-design-nastroje-a-postupy.md`, `knowledge/reference/inspirace-a-zajimavosti.md` a dalších 11
- **nové (5):** `knowledge/remeslo/reference/swiss-plakaty-inspo-2026-12-16.webp`, `knowledge/vypisky/GitHub ontology-anything, výpisky (2026-12-18).md`, `knowledge/vypisky/X OdinLovis, výpisky (2026-12-17).md`, `knowledge/vypisky/profily-ke-sledovani.md`, `scripts/blokuj-prohlizece.py`

## 2026-12-16

- **upravené (16):** `.claude/skills/README.md`, `.claude/skills/brand-studio/SKILL.md`, `.claude/skills/brief-z-podkladu/SKILL.md`, `.claude/skills/building-offer-decks/scripts/nahled.py`, `.claude/skills/drawing-isometric-illustrations/scripts/png.py`, `.claude/skills/zakladani-projektu/SKILL.md`, `LEHKA-CESTA.md`, `PRO-CLAUDA.md`, `README.md`, `SOUBORY.txt`, `knowledge/remeslo/README.md`, `knowledge/remeslo/tisk-a-predtisk.md` a dalších 4
- **nové (32):** `.claude/skills/making-presentations/SKILL.md`, `.claude/skills/making-presentations/references/layouts.md`, `.claude/skills/making-presentations/references/narrative.md`, `.claude/skills/making-presentations/references/pipeline.md`, `.claude/skills/making-presentations/references/quality.md`, `.claude/skills/making-presentations/scripts/fixtures/img/foto-1.svg`, `.claude/skills/making-presentations/scripts/fixtures/img/foto-2.svg`, `.claude/skills/making-presentations/scripts/fixtures/img/jiny.svg`, `.claude/skills/making-presentations/scripts/fixtures/render/cisty.html`, `.claude/skills/making-presentations/scripts/fixtures/render/deformace.html`, `.claude/skills/making-presentations/scripts/fixtures/render/mimo.html`, `.claude/skills/making-presentations/scripts/fixtures/render/mrizka-nadpisy.html` a dalších 20

## 2026-12-15

Úklid po auditu celého systému (15. 12.): méně duplicit, jasnější pravidla, spolehlivější rutiny.

- **Pravidla na jednom místě.** `standards/spoluprace-s-kubou.md` drží jen body, které nemá jiná stránka; ostatní jsou jednořádkové odkazy na vlastníka (jádro, `obory/`). Stejně se sjednotilo pravidlo o penězích v projektech (`standards/penize-v-projektech.md`), umístění LOGů (`obory/system-a-sessions.md`, Logs) a datová cesta artefaktů.
- **Pravidla bez příběhů.** Data a historky incidentů se z pravidel přesunuly do signálů (`memory/kalibrace-signaly.md`); pravidlo je jedna věta s důvodem.
- **Předávání session.** Velká konverzace se předává jen čerstvou session s briefem, nikdy forkem.
- **Skilly.** Jedna politika: skilly se čtou z repa přes symlink v ~/.claude/skills, nic se nenahrává na claude.ai (`.claude/skills/README.md`, skill `making-skills` krok 6).
- **Hooky.** Globální SessionEnd autosync pro všechna repa ve složce s gity; templates/git-root/ zúžený na to, co patří do kořene.
- **Kontrola rozcestníku** (scripts/check-registry.sh) hlásí denní rutiny, které přes 2 dny nezapsaly lístek, rozbité řádky v registru projektů a skilly bez symlinku.
- **Večerní správce** (`routines/vecerni-spravce.md`) má kroky očíslované 1 až 23 bez duplicit.
- **Knowledge.** Každá složka má README s řádkem na poznámku, duplicitní poznámky sloučené, zastaralé přehledy zkrácené na odkaz.
- **Brand projekt** (`workflows/brand-projekt-faze.md`): brána strategie je po hypotézové schůzce, ne po workshopu.
- **Šablona klientského repa** nezakládá LOG v repu (LOG žije v soukromých poznámkách).

- **upravené (96):** `.claude/skills/README.md`, `.claude/skills/brand-studio/SKILL.md`, `.claude/skills/brief-z-podkladu/SKILL.md`, `.claude/skills/designing-visuals/SKILL.md`, `.claude/skills/harvesting-know-how/SKILL.md`, `.claude/skills/harvesting-know-how/references/format.md`, `.claude/skills/making-skills/SKILL.md`, `.claude/skills/running-projects/SKILL.md`, `ONBOARDING.md`, `README.md`, `SOUBORY.txt`, `knowledge/README.md` a dalších 84
- **odebrané (25):** knowledge/claude-workflow/Artefakty a nástroje, technické poznatky.md, knowledge/claude-workflow/Skilly/Stavba a testování skillů, poučení.md, knowledge/nastroje/AI prompty/Prompt audit design manuálu.md, knowledge/nastroje/AI prompty/Prompt brief pro Critica.md, knowledge/nastroje/AI prompty/Prompt kreativní profil z projektu.md, knowledge/nastroje/AI prompty/Prompt skill z pilotu.md, knowledge/nastroje/AI prompty/Prompt triáž skill feedbacku.md, knowledge/prace/Nabídky a decky, pravidla a struktury.md, knowledge/prace/Pasti z AI práce na zakázkách.md, knowledge/prace/Workflow zakázky s AI, postupy a checklisty.md, knowledge/vypisky/Anthropic repa na GitHubu (2026-11).md, knowledge/vypisky/Awesome LLM Apps, agent skills (2026-11-30).md a dalších 13
- **nové (11):** `knowledge/claude-workflow/README.md`, `knowledge/claude-workflow/Skilly/README.md`, `knowledge/nastroje/AI prompty/README.md`, `knowledge/nastroje/Design/README.md`, `knowledge/nastroje/Motion/README.md`, `knowledge/nastroje/Obsidian/README.md`, `knowledge/nastroje/README.md`, `knowledge/pasti/README.md`, `knowledge/prace/README.md`, `knowledge/prace/Reference kampaní/README.md`, `knowledge/uceni/README.md`
- **přesunuté (2):** `knowledge/nastroje/Obsidian/Obsidian repa od kepana (2026-11-30).md`, `knowledge/nastroje/Třídění fotek přes Claude Code (LGA, 2026-11).md`

## 2026-12-13

**Tahle aktualizace mění rozložení souborů.** Jádro pravidel se přesunulo do `zaklad/jadro.md`, tvoje `CLAUDE.md`, `memory/` a `obory/` jsou od teď jen tvoje a aktualizace na ně nesahají. Stáhni ji novým skriptem, který tvoje úpravy převede: `git fetch origin && git show origin/main:scripts/start-ctenare.py | python3 - stahni` (s vlastním repem místo origin upstream). Exporty jsou od teď podepsané.

- **upravené (77):** `.claude/settings.json`, `.claude/skills/README.md`, `.claude/skills/brand-studio/SKILL.md`, `.claude/skills/brand-studio/references/brand-audit.md`, `.claude/skills/brief-z-podkladu/SKILL.md`, `.claude/skills/harvesting-know-how/references/format.md`, `.claude/skills/project-graveyard/SKILL.md`, `.claude/skills/running-projects/SKILL.md`, `.gitignore`, `CLAUDE.md`, `JAK-TO-FUNGUJE.md`, `LEHKA-CESTA.md` a dalších 65
- **nové (51):** `.claude/skills/building-offer-decks/SKILL.md`, `.claude/skills/building-offer-decks/scripts/nahled.py`, `.claude/skills/building-offer-decks/tests/test_nahled.py`, `.claude/skills/building-offer-decks/tests/ukazka/deck.json`, `.claude/skills/building-offer-decks/tests/ukazka/slides/dalsi-krok.html`, `.claude/skills/building-offer-decks/tests/ukazka/slides/navrh.html`, `.claude/skills/building-offer-decks/tests/ukazka/slides/titul.html`, `.claude/skills/drawing-isometric-illustrations/SKILL.md`, `.claude/skills/drawing-isometric-illustrations/scripts/scena.py`, `.claude/skills/drawing-isometric-illustrations/tests/scena_priklad.json`, `.claude/skills/looking-up-cadastre/SKILL.md`, `.claude/skills/looking-up-cadastre/tests/ruian_priklad.json` a dalších 39
- **přesunuté (9):** `.claude/skills/drawing-isometric-illustrations/scripts/geom3d.py`, `.claude/skills/drawing-isometric-illustrations/scripts/png.py`, `.claude/skills/drawing-isometric-illustrations/tests/test_geom3d.py`, `.claude/skills/looking-up-cadastre/scripts/ruian.py`, `.claude/skills/measuring-from-images/scripts/exif.py`, `.claude/skills/measuring-from-images/scripts/meritko.py`, `.claude/skills/measuring-from-images/scripts/satelit.py`, `.claude/skills/modeling-sun-and-yield/scripts/pvgis.py`, `.claude/skills/modeling-sun-and-yield/scripts/stin_rok.py`
- **odebrané (88):** .claude/skills/strecha-fve/SKILL.md, .claude/skills/strecha-fve/assets/canvas/Detail.dc.html, .claude/skills/strecha-fve/assets/canvas/Main.dc.html, .claude/skills/strecha-fve/assets/canvas/Pudorys.dc.html, .claude/skills/strecha-fve/assets/canvas/Vyroba.dc.html, .claude/skills/strecha-fve/assets/canvas/Zakladni.dc.html, .claude/skills/strecha-fve/assets/k2/README.md, .claude/skills/strecha-fve/assets/nabidka-podrobna/deck.json, .claude/skills/strecha-fve/assets/nabidka-podrobna/slides/bilance.html, .claude/skills/strecha-fve/assets/nabidka-podrobna/slides/cena.html, .claude/skills/strecha-fve/assets/nabidka-podrobna/slides/cover.html, .claude/skills/strecha-fve/assets/nabidka-podrobna/slides/dalsi.html a dalších 76

## 2026-12-11

- **upravené (2):** `ONBOARDING.md`, `README.md`

**Opravy po testu onboardingu**
- Onboarding se na začátku zeptá, co děláš, jak AI používáš, jaký máš tarif a jestli pracuješ v týmu pod NDA, a podle toho mluví a doporučuje (`ONBOARDING.md`).
- Zpětná vazba jde poslat i bez GitHubu: na webu tlačítko „Poslat mailem“.
- README říká předem, co se při otevření složky spustí a které skilly sahají ven.
- Rozcestník `PRO-CLAUDA.md` má přímé odkazy na všechny soubory skillů (u střech jich část chyběla).

- **upravené (12):** `.claude/skills/kontrola-dokumentu/references/briefy.md`, `ONBOARDING.md`, `PRO-CLAUDA.md`, `README.md`, `ZPETNA-VAZBA.md`, `"knowledge/claude-workflow/Claude Code dokumentace, v\303\275pisky (2026-11).md"`, `knowledge/reference/ai-design-nastroje-a-postupy.md`, `knowledge/reference/inspirace-a-zajimavosti.md`, `knowledge/reference/poznatky.md`, `obory/system-a-sessions.md`, templates/git-root/README.md, templates/global/CLAUDE.md

## 2026-12-10

**Přestavba instrukcí: krátké jádro a stránky oborů.**
- `CLAUDE.md` je nově krátké jádro (základ a brzdy). Povinné čtení je jen jádro, `memory/ja.md` a tabulka vzorců `memory/kalibrace.md`; zbytek si Claude otevírá podle druhu práce.
- `obory/`: jedna vstupní stránka na obor (design, texty, maily, projekty, úkoly a kalendář, artefakty, systém). Jsou to autorovy stránky jako ukázka tvaru, přepiš si je na svoje obory.
- Pravidla jsou silný default s důvodem, ne zákon; brzdy (nic ven, peníze, mazání) platí vždy. Pravidlo vzniká až při druhém výskytu a pravidelně se hodnotí, jestli jde nahoru nebo dolů: `workflows/zivotni-cyklus-pravidel.md`.
- Nový skill `brief-z-podkladu`: když úkol potřebuje hodně poznámek, přečte je subagent a vrátí krátký brief s pravidly doslova.
- Paměť: nové kostry `memory/kalibrace-signaly.md` (jednotlivé výtky), `memory/pravidla-pouziti.md` (kdy pravidlo pomohlo nebo překáželo), `memory/vkus.md`, `memory/glosar.md`.
- Hook na startu teď připomene povinné čtení a stránky oborů (`scripts/kontext-start.sh`, čte jen tuhle složku).
- Onboarding se nedívá do připojených nástrojů (kalendář, Drive, jiná repa), dokud to neodsouhlasíš.

**Řemeslo tisku a výroby** (`knowledge/remeslo/`): tisková data a předtisk, tiskové techniky a materiály, velikost písma a množství informací podle vzdálenosti a formátu.

- **upravené (59):** `.claude/agents/README.md`, `.claude/settings.json`, `.claude/skills/README.md`, `.claude/skills/ai-video-prompting/SKILL.md`, `.claude/skills/brand-studio/SKILL.md`, `.claude/skills/brand-studio/references/ai-production.md`, `.claude/skills/brief-z-podkladu/SKILL.md`, `.claude/skills/designing-visuals/SKILL.md`, `.claude/skills/nano-banana-prompting/SKILL.md`, `.claude/skills/plan-stranka/SKILL.md`, `.claude/skills/project-graveyard/SKILL.md`, `.claude/skills/running-projects/SKILL.md` a dalších 47
- **nové (7):** `knowledge/remeslo/tisk-a-predtisk.md`, `knowledge/remeslo/tiskove-techniky-a-materialy.md`, `knowledge/remeslo/velikost-a-mnozstvi-informaci.md`, `memory/glosar.md`, `memory/kalibrace-signaly.md`, `memory/pravidla-pouziti.md`, `memory/vkus.md`

- **upravené (7):** `README.md`, `SOUBORY.txt`, `knowledge/vypisky/README.md`, `routines/README.md`, `routines/vecerni-spravce.md`, `scripts/kontext-start.sh`, `workflows/git-root-router.md`
- **nové (10):** `"knowledge/vypisky/X JaroslavBeck, SOUL.md a v\303\275pisky (2026-12-10).md"`, `obory/README.md`, `obory/artefakty-a-prehledy.md`, `obory/design.md`, `obory/maily-a-zpravy.md`, `obory/projekty-a-klienti.md`, `obory/system-a-sessions.md`, `obory/texty.md`, `obory/ukoly-kalendar-pripominky.md`, `workflows/zivotni-cyklus-pravidel.md`

- **Přestavba instrukcí:** `CLAUDE.md` je teď krátké jádro (základy, brzdy, jak pracovat) a vše ostatní se čte na požádání. Podle auditu a srovnání před/po (dva nezávislí kontroloři) jsem vrátil pár omylem vypadlých pravidel a opravil visící odkazy.
- **Stránky oborů `obory/`:** každý obor (design, texty, mail, projekty, peníze, úkoly, artefakty, systém) má vstupní stránku se zásadami a krátkým výčtem dokumentů; před první akcí v oboru se otevře ta jeho a start hook na to připomene.
- **Pravidla jsou silný default s důvodem, ne absolutno:** nekritické pravidlo, které blokuje rozumný krok, se přebije, zapíše a opraví; brzdy (ven jen s výslovným ano, peníze, mazání) platí vždy. K tomu příklady „špatně / správně“ přímo v jádru.
- **Jak pravidlo vzniká a stárne:** první výskyt je signál, pravidlo až u druhého (jedna věta, jedno místo, nahradí starší); `workflows/zivotni-cyklus-pravidel.md` dvakrát týdně posoudí pravidla podle důsledku porušení a důkazů, nespouštěná sjíždějí níž.
- **Skill `brief-z-podkladu`:** před prací nad mnoha zdroji čte podklady podřízený agent a vrátí krátký brief s pravidly doslova a odkazy; ukládá se per projekt a obnovuje podle změn v gitu.
- **Globální hooky:** log projektu a připomínky fungují z každé podsložky; stop hook počítá i LOG zapsaný shellem a ignoruje soubory, které session jen četla nebo spustila; hlídač kontextu upozorní ve 500 až 800 tis. tokenů.
- **Navazující sessions:** boční session si follow-up spustí sama a jen to oznámí; kopírovatelný prompt zbývá jen pro hlavní session dne.
- **Designová knihovna:** webová pre-flight brána a volba klidného nebo bohatého rejstříku ve skillu `designing-visuals`, plus kontrolní skript `scripts/web-preflight.js`.
- **Zeptat se, jak schůzka dopadla:** připomínku z libovolné session hlídá správce, aby žádná nezapadla.
- **Odkazy a texty:** odkazy jako karta nebo pojmenovaný odkaz, SMS texty v bloku kódu; kontrola odkazů umí `soubor.md:24`.
- **Past:** konektor Disku ořezává dlouhé buňky tabulek; HTTPS certifikát na GitHub Pages se po změně domény musí přidat znovu.

- **upravené (35):** `.claude/settings.json`, `.claude/skills/README.md`, `.claude/skills/brand-studio/SKILL.md`, `.claude/skills/designing-visuals/SKILL.md`, `.claude/skills/designing-visuals/references/diagrams.md`, `.claude/skills/designing-visuals/references/impeccable.md`, `.claude/skills/running-projects/SKILL.md`, `.claude/skills/writing-copy/SKILL.md`, `CLAUDE.md`, `LEHKA-CESTA.md`, `PRO-CLAUDA.md`, `README.md` a dalších 23
- **nové (3):** `.claude/skills/brief-z-podkladu/SKILL.md`, `scripts/web-preflight.js`, `workflows/sber-a-pripominani.md`

## 2026-12-09

- **Otázky mimo Clauda:** ChatGPT a Gemini se teď ptají obyčejným textem s očíslovanými možnostmi a doporučením, odpovídá se číslem; klikací otázky jen v Claudovi (v ChatGPT mizely).

- **upravené (4):** `LEHKA-CESTA.md`, `ONBOARDING.md`, `PRO-CLAUDA.md`, `ZPETNA-VAZBA.md`

- **Lehká cesta pro jakoukoli AI:** `LEHKA-CESTA.md` je celý onboarding v jednom textu k vložení (ChatGPT, Gemini, Claude), bez prohlížení webu a bez souborů, po malých krocích se shrnutím po každém kroku, takže jde pokračovat zítra nebo v novém chatu, když dojdou limity.

- **upravené (6):** `CLAUDE.md`, `ONBOARDING.md`, `PRO-CLAUDA.md`, `README.md`, `SOUBORY.txt`, `knowledge/pasti.md`
- **nové (1):** `LEHKA-CESTA.md`

- **Postav si vlastní pískoviště:** README a ONBOARDING teď říkají, že si stavíš vlastní, okoukáváš moje stavby a půjčuješ si lopatky a hračky; výchozí je „vezmi, co se hodí“, ne kopírovat celé.
- **Onboarding podle zkušenosti:** bez žargonu pro lidi bez gitu, krátký krok bezpečnosti u čtení odkazem, hned rychlá ukázka na tvém textu, v Coworku volba složky s md soubory nebo Claude Docs a hotový blok do instrukcí projektu, v Claude Code nejdřív porovnání s tvými skilly.
- **Úklid kopie:** pryč osobní šablony denní a mobilní session, cizí PDF a jedna poznámka z vedení týmu; `scripts/kontrola-odkazu.py` už nepadá bez souboru výjimek; start hook v kopii nemá osobní pravidla v povinném čtení.

- **upravené (9):** `.claude/skills/README.md`, `JAK-TO-FUNGUJE.md`, `ONBOARDING.md`, `PRO-CLAUDA.md`, `README.md`, `SOUBORY.txt`, `ZPETNA-VAZBA.md`, `scripts/kontext-start.sh`, `scripts/kontrola-odkazu.py`
- **odebrané (4):** `knowledge/branding/zdroje/Pastier, 4 brand fundamentals (Bold Brno 2023).pdf`, knowledge/z-praxe-apple-notes/vedeni-kreativniho-tymu.md, templates/denni-session.md, templates/mobil-session.md

- **Pískoviště místo „systému“:** `README.md` a `ONBOARDING.md` přepsané. Onboarding má tři kroky: bezpečnost a sdílení, asi 5 věcí, k čemu ti repo bude, a k tomu dokument s přehledem, co a jak převzít, s odškrtáváním, nakonec spolu nastavíte rozsah a preference.
- **Cesta pro Cowork bez GitHubu:** místo logů v gitu pár dokumentů (Claude Docs), které vidí všechny projekty, plus krátká poznámka u každého projektu (`ONBOARDING.md`, How to implement).
- **Bez tlačení:** kontrola aktualizací je ve výchozím stavu vypnutá; pro novinky si sáhneš sám („co je nového u Kuby“).
- **Startovní balíček pro samotný chat zrušen** (`startovni-balicek/`), zipy skillů ti složí tvůj Claude.
- **Skilly, know-how a rutiny jsou vidět na webu** (git.kubanovak.cz, najeď na položky); čísla se počítají z exportu.

- **upravené (14):** `.github/ISSUE_TEMPLATE/config.yml`, `CLAUDE.md`, `ONBOARDING.md`, `README.md`, `ZPETNA-VAZBA.md`, `knowledge/pasti/vizual-a-znacka.md`, `knowledge/reference/ai-design-nastroje-a-postupy.md`, `knowledge/remeslo/README.md`, `knowledge/remeslo/kompozice-a-layout.md`, `knowledge/remeslo/typografie.md`, `routines/vecerni-spravce.md`, scripts/pripominky.py a dalších 2
- **odebrané (9):** `PRO-CLAUDA.md`, `SOUBORY.txt`, startovni-balicek/README.md, startovni-balicek/brand-studio.zip, startovni-balicek/first-reader.zip, startovni-balicek/instrukce-projektu.md, startovni-balicek/prompt-architect.zip, startovni-balicek/thinking-out-loud.zip, startovni-balicek/writing-copy.zip
- **nové (1):** `knowledge/remeslo/pomery-a-hierarchie.md`

## 2026-12-08

- **upravené (3):** `.claude/settings.json`, `CLAUDE.md`, `scripts/kontext-start.sh`
- **nové (1):** `.gitignore`
- **odebrané (2):** `PRO-CLAUDA.md`, `SOUBORY.txt`

- **odebrané (2):** `PRO-CLAUDA.md`, `SOUBORY.txt`

- **upravené (5):** `CLAUDE.md`, `ONBOARDING.md`, `README.md`, `scripts/autosync.sh`, templates/denni-session.md

- **upravené (1):** `CLAUDE.md`

- **nové (11):** `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/posudek.yml`, `.github/ISSUE_TEMPLATE/skill.yml`, `.github/ISSUE_TEMPLATE/zpetna-vazba.yml`, startovni-balicek/README.md, startovni-balicek/brand-studio.zip, startovni-balicek/first-reader.zip, startovni-balicek/instrukce-projektu.md, startovni-balicek/prompt-architect.zip, startovni-balicek/thinking-out-loud.zip, startovni-balicek/writing-copy.zip
- **upravené (6):** `CLAUDE.md`, `JAK-TO-FUNGUJE.md`, `ONBOARDING.md`, `README.md`, `ZPETNA-VAZBA.md`, templates/mobil-session.md

- **upravené (4):** `README.md`, `routines/vecerni-spravce.md`, templates/denni-session.md, `workflows/zmena-struktury.md`

- **upravené (4):** .claude/skills/strecha-fve/assets/nabidka/slides/cena.html, `knowledge/nastroje/Motion/Remotion skills.md`, `knowledge/remeslo/3d.md`, `"knowledge/vypisky/X sledovan\303\255 design\303\251\305\231i, p\305\231ehled (2026-11-30).md"`
- **odebrané (1):** `knowledge/nastroje/Obsidian/Obsidian markdown cheatsheet.md`

- **upravené (6):** `USE-CASES.md`, `knowledge/branding/README.md`, `knowledge/pasti.md`, `knowledge/pasti/texty-nabidky-a-dokumenty.md`, `workflows/kickoff.md`, `workflows/start-spoluprace.md`

- **upravené (38):** `.claude/skills/designing-visuals/SKILL.md`, `.claude/skills/zakladani-projektu/SKILL.md`, `USE-CASES.md`, `knowledge/README.md`, `knowledge/branding/Pastier, 4 brand fundamentals R.I.T.I. (Bold Brno 2023).md`, `"knowledge/branding/Workshop osobn\303\255 zna\304\215ky: proces a cvi\304\215en\303\255.md"`, `"knowledge/branding/Zna\304\215ka a identita, pou\304\215en\303\255 z praxe.md"`, `knowledge/branding/cviceni-brand-exploration.md`, `knowledge/branding/hrave-postavickove-identity.md`, `knowledge/branding/nabidky-a-prezentace.md`, `"knowledge/claude-workflow/Anthropic blog a engineering, v\303\275pisky (2026-11).md"`, `knowledge/claude-workflow/Modely, effort, prompty a kontext.md` a dalších 26

- **nové (1):** .claude/skills/strecha-fve/assets/k2/README.md
- **odebrané (8):** .claude/skills/strecha-fve/assets/k2/basicrail-vlnity-plech.json, .claude/skills/strecha-fve/assets/k2/d-dome-6-xpress.json, .claude/skills/strecha-fve/assets/k2/falc-svorky.json, .claude/skills/strecha-fve/assets/k2/obecne.json, .claude/skills/strecha-fve/assets/k2/s-dome-6-xpress.json, .claude/skills/strecha-fve/assets/k2/singlerail-splicefoot.json, .claude/skills/strecha-fve/assets/k2/singlerail-stresni-hak.json, .claude/skills/strecha-fve/assets/k2/stokrouby.json
- **upravené (16):** `JAK-TO-FUNGUJE.md`, `KONTAKT.md`, `"knowledge/claude-workflow/claude.ai n\303\241pov\304\233da a novinky, v\303\275pisky (2026-11).md"`, `knowledge/pasti.md`, `knowledge/pasti/system-a-nastroje.md`, `knowledge/reference/inspirace-a-zajimavosti.md`, `knowledge/remeslo/ai-znaky-v-prispevcich.md`, `knowledge/uceni/Lessons learned Claude.md`, `knowledge/z-praxe-apple-notes/README.md`, `routines/vecerni-spravce.md`, `standards/spoluprace-s-kubou.md`, templates/denni-session.md a dalších 4

- **upravené (44):** `.claude/skills/ai-video-prompting/references/kling.md`, `.claude/skills/brand-studio/SKILL.md`, `.claude/skills/brand-studio/tests.md`, `.claude/skills/harvesting-know-how/SKILL.md`, `.claude/skills/nano-banana-prompting/SKILL.md`, `.claude/skills/zakladani-projektu/SKILL.md`, `USE-CASES.md`, `knowledge/branding/Pastier, 4 brand fundamentals R.I.T.I. (Bold Brno 2023).md`, `knowledge/branding/README.md`, `knowledge/branding/brand-manual.md`, `knowledge/branding/brand-soubory-pro-ai.md`, `knowledge/branding/claimy-a-regulace.md` a dalších 32
- **nové (1):** `knowledge/branding/znacka-jako-duvera.md`
- **odebrané (1):** routines/dashboard-rozvoje.md

Mimořádný export (do pátku 11. 12. jdou novinky průběžně, pak zase jednou týdně).

**Jak systém funguje, jako pohádka i technicky**
- Ilustrovaná pohádka o domě se skřítky (kyanotypie) a stejné kapitoly technicky s diagramem, přepínač nahoře: odkaz v `README.md`, sekce „Co je co“.
- `JAK-TO-FUNGUJE.md`: diagram zapojení (složky, hooky, skilly, rutiny), tabulka pohádka, skutečnost a co z toho máš ve své kopii.

**Onboarding**
- Na začátku se Claude zeptá, jestli si chceš přečíst, o čem to je (pohádka, technicky, nebo teď ne); na konci napíše pár řádků „Co z domu platí pro tebe“ podle tvých odpovědí (`ONBOARDING.md`, krok 0 a závěr).
- Ať nečekáš: dotazník a stránky, které onboarding na konci potřebuje, začne Claude chystat na pozadí už během otázek (`ONBOARDING.md`, „Keep the user from waiting“).

**Práce na projektech**
- Smyčka tvůrce a kritika doplněná o poučení z ostrých běhů: ladit jen schválený směr, rubrika ANO/NE, po třech kolech bez pohybu návrh místo dalšího kola, závěr vždy čerstvý kritik (`workflows/smycka-na-projektu.md`).
- Anti-slop v copy: krátké úderné věty ano, „X, ne Y“ jen se skutečným důvodem, neškrtat naslepo (`.claude/skills/writing-copy/references/anti-slop.md`, `knowledge/remeslo/ai-znaky-v-prispevcich.md`).
- Gemini jako oponent jde výchozím kanálem přes prohlížeč (`.claude/skills/gemini-oponent/SKILL.md`).

**Know-how**
- Knihovna referencí rozšířená: videa o Claude Design, portfolia, postupy s AI nástroji a souhrn poznatků (`knowledge/reference/`).
- Kontext a modely: vyhodnocení, jestli se vyplatí menší okno kontextu (`knowledge/claude-workflow/Modely, effort, prompty a kontext.md`).
- Nová past: hromadné třídění fotek patří do subagenta, hlavní rozhovor dostane jen výsledek (`knowledge/pasti/system-a-nastroje.md`).

- **upravené (18):** `.claude/skills/gemini-oponent/SKILL.md`, `.claude/skills/writing-copy/references/anti-slop.md`, `CLAUDE.md`, `ONBOARDING.md`, `README.md`, `knowledge/claude-workflow/Modely, effort, prompty a kontext.md`, `knowledge/reference/ai-design-nastroje-a-postupy.md`, `knowledge/reference/claude-design-videa.md`, `knowledge/reference/portfolia-a-profily.md`, `knowledge/reference/poznatky.md`, `knowledge/remeslo/ai-znaky-v-prispevcich.md`, `knowledge/z-praxe-apple-notes/good-enough.md` a dalších 6
- **nové (1):** `JAK-TO-FUNGUJE.md`

## 2026-12-07

- **upravené (11):** `.claude/skills/writing-copy/references/anti-slop.md`, `knowledge/README.md`, `knowledge/branding/ai-v-brandingu.md`, `knowledge/branding/brand-soubory-pro-ai.md`, `knowledge/pasti/system-a-nastroje.md`, `knowledge/remeslo/README.md`, `knowledge/remeslo/motion.md`, `knowledge/remeslo/svycarsky-grid-fotokniha.md`, `knowledge/vypisky/README.md`, `routines/strycek-zalozky.md`, templates/denni-session.md
- **nové (7):** `knowledge/reference/README.md`, `knowledge/reference/ai-design-nastroje-a-postupy.md`, `knowledge/reference/claude-design-videa.md`, `knowledge/reference/inspirace-a-zajimavosti.md`, `knowledge/reference/portfolia-a-profily.md`, `knowledge/reference/poznatky.md`, `knowledge/remeslo/ai-znaky-v-prispevcich.md`

- **upravené (2):** `CLAUDE.md`, `scripts/start-ctenare.py`

- **upravené (1):** `routines/vecerni-spravce.md`

- **upravené (5):** `CLAUDE.md`, `ONBOARDING.md`, `README.md`, `ZPETNA-VAZBA.md`, `scripts/start-ctenare.py`
- **nové (1):** `KONTAKT.md`

- **upravené (4):** `CLAUDE.md`, `ONBOARDING.md`, `README.md`, `scripts/start-ctenare.py`
- **nové (1):** `ZPETNA-VAZBA.md`

- **upravené (1):** `scripts/start-ctenare.py`

- **upravené (1):** `README.md`

- **upravené (3):** `ONBOARDING.md`, `onboarding/dotaznik.html`, `onboarding/vzhled/README.md`

- **upravené (3):** `ONBOARDING.md`, `onboarding/vlastni-vzhled.html`, `onboarding/vzhled/README.md`

- **upravené (5):** `ONBOARDING.md`, `onboarding/dotaznik.html`, `onboarding/dotaznik.js`, `onboarding/vlastni-vzhled.html`, `onboarding/vzhled/README.md`

- **upravené (4):** `ONBOARDING.md`, `knowledge/pasti.md`, `memory/ja.md`, `onboarding/dotaznik.html`

- **upravené (7):** `ONBOARDING.md`, `memory/ja.md`, `onboarding/dotaznik.html`, `onboarding/vzhled/README.md`, `onboarding/vzhled/vykres.css`, `routines/vecerni-spravce.md`, templates/denni-session.md
- **nové (3):** `onboarding/dotaznik.css`, `onboarding/dotaznik.js`, `onboarding/vlastni-vzhled.html`

- **upravené (5):** `CLAUDE.md`, `ONBOARDING.md`, `README.md`, `memory/ja.md`, `scripts/start-ctenare.py`
- **nové (6):** `onboarding/dotaznik.html`, `onboarding/vzhled/README.md`, `onboarding/vzhled/cisty.css`, `onboarding/vzhled/vychozi.css`, `onboarding/vzhled/vykres.css`, `onboarding/vzhled/zvyraznovac.css`

- **upravené (1):** `routines/README.md`

- **upravené (3):** `README.md`, `scripts/kontrola-odkazu.py`, scripts/mapa.py

- **upravené (29):** .claude/skills/strecha-fve/SKILL.md, .claude/skills/strecha-fve/assets/canvas/Vyroba.dc.html, .claude/skills/strecha-fve/assets/nabidka/slides/navrh.html, .claude/skills/strecha-fve/assets/nabidka/slides/vyroba.html, .claude/skills/strecha-fve/references/nabidka-rozsirena-rd.md, .claude/skills/strecha-fve/references/nabidka-slidy.md, .claude/skills/strecha-fve/references/pravidla.md, .claude/skills/strecha-fve/references/rovna.md, .claude/skills/strecha-fve/references/zakazka.md, .claude/skills/strecha-fve/scripts/bilance.py, .claude/skills/strecha-fve/scripts/model_rd.py, .claude/skills/strecha-fve/scripts/plan_rovna.py a dalších 17
- **nové (3):** .claude/skills/strecha-fve/scripts/pvgis.py, .claude/skills/strecha-fve/scripts/stin_rok.py, .claude/skills/strecha-fve/scripts/vynos.py

- **upravené (18):** `.claude/settings.json`, `CLAUDE.md`, `ONBOARDING.md`, `README.md`, `knowledge/branding/cviceni-brand-exploration.md`, `knowledge/branding/nabidky-a-prezentace.md`, `knowledge/claude-workflow/Modely, effort, prompty a kontext.md`, `knowledge/pasti.md`, `knowledge/pasti/system-a-nastroje.md`, `routines/README.md`, `standards/spoluprace-s-kubou.md`, templates/denni-session.md a dalších 6
- **nové (3):** `USE-CASES.md`, scripts/mapa.py, `scripts/start-ctenare.py`

