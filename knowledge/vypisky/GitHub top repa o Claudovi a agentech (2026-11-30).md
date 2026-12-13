---
zdroj: GitHub search podle hvězd (gh CLI), README a SKILL.md vybraných rep, stav 30. 11. 2026
jistota: střední (popisy z rep, nic nespuštěno)
aktualizovano: 2026-11-30
---

# GitHub top repa o Claudovi a agentech: co z nich pro Kubu

## Souhrn

Prošel jsem hledání podle hvězd přes témata claude-code, claude, agent-skills, anthropic, ai-agents, mcp, prompt-engineering a fráze "awesome claude", "SKILL.md" (filtr: push za posledních 6 měsíců). Většina nejvíc hvězdičkových rep jsou vývojářské frameworky, proxy na tokeny a scrapery, pro brand práci nepoužitelné. Překvapivě velká část toho, co by se Kubovi hodilo, už v jeho repu je: humanizer (v `.claude/skills/writing-copy/references/anti-slop.md`), impeccable (v `.claude/skills/designing-visuals/references/impeccable.md`), taste-skill (ve `designing-visuals`), first-reader a thinking-out-loud (z Awesome LLM Apps). Nové a použitelné je málo: kreslení diagramů v jeho brandu (diagram-design), knihovna design systémů a creative-director skill z open-design, výzkum posledních 30 dní z Redditu a dalších zdrojů (last30days) a nápad nad grafem znalostí (graphify). Čísla hvězd jsou přesně z `gh`, některá jsou extrémně vysoká (rea 484 tis.), ověřit jejich smysl jsem nemohl. [důkaz: gh výstup, README] [hypotéza: relevance pro Kubu]

## Stojí za to

| Repo | Hvězdy | Poslední push | Co to je | Co z toho pro Kubu | Kdy se hodí |
|---|---|---|---|---|---|
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 75 907 | 2026-11-26 | skill, který kreslí diagramy jako jeden HTML + SVG soubor, 52 typů, onboarding podle webu nebo tokenů značky | diagramy ve stylu klientovy značky pro decky, brand systém, mapu zákazníka; filozofie "nejlepší tah je škrtat" (hustota 4 z 10, akcentní barva na 1 až 2 uzlech) | brand architektura, customer journey, strategické schéma do prezentace |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | 110 324 | 2026-11-30 | Apache 2.0 pracovní prostor pro design agenta, v repu 154 složek `design-systems/` a desítky skillů (brand-extract, design-brief, creative-director, brandkit, color-expert) | knihovna hotových design systémů jako reference, skill brand-extract (z webu vytáhne barvy, fonty, logo), creative-director (20 metod, hodnocení ve 3 osách podle Cannes a D&AD) | rešerše reference ke klientovi, audit konkurenčních webů, druhý hlas na koncept |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 77 905 | 2026-11-30 | skill, který hledá téma za posledních 30 dní na Redditu, HN, YouTube, X a dalších, řazeno podle reakcí lidí | rychlý "co si lidé o kategorii opravdu myslí" před workshopem nebo nabídkou; Reddit a HN fungují bez klíčů | rešerše kategorie, hlas zákazníka, příprava na schůzku s klientem |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 143 084 | 2026-11-30 | sada rolí (CEO, designér, reviewer, QA) pro Claude Code; skill `office-hours` s šesti vynucujícími otázkami, `design-consultation`, `design-review` | ne instalovat, ale převzít vzorec: skill, který před prací napadne zadání a uloží design doc, který čtou další skilly; README samo píše, že na testu 100 chyb gstack nezlepšil výsledek | nový vlastní produkt nebo nabídka, "stojí to za to?" před investicí času |
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 155 261 | 2026-11-28 | `/graphify` z kódu, dokumentů, PDF a obrázků udělá graf znalostí (`graph.html`, `GRAPH_REPORT.md`), hrany značené EXTRACTED nebo INFERRED | graf nad `kuba-claude` a klientskými repy by ukázal spojení mezi poznámkami; kód se parsuje lokálně, dokumenty jde přes model | až bude `_mapa` nestačit, zatím jen nápad |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 120 776 | 2026-11-30 | druhý agent si poznamenává, co se dělo, další session dostane krátký index a detaily si dotáhne sám (hooky, SQLite, Chroma) | princip "krátký index, detail na vyžádání" už Kuba dělá přes `_mapa` a LOG.md; nástroj sám by přidal skrytou databázi mimo git, proti jeho pravidlu "git must work alone" | jen jako inspirace, neinstalovat |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 101 657 | 2026-11-30 | otázka na jednu stránku odpovědi: závěr první, panely s tabulkami a diagramy, claimy s citací | překrývá `plan-stranka`; zajímavé je "konkluze první, každý panel jedna otázka, claimy s číslovaným zdrojem" | vylepšení `plan-stranka`, výzkumné zprávy pro klienta |
| [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | 85 655 | 2026-11-30 | agent, který ohodnotí nabídku práce 1 až 5 proti životopisu dřív, než na ni uděláš práci; člověk mačká odeslat | vzorec "skóre zakázky proti Kubovým kritériím, než napíše nabídku" (dobrý klient? rozsah? čas?) | příchozí poptávky, rozhodnutí kterou zakázku vzít |
| [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | 69 533 | 2026-11-30 | přehled funkcí Claude Code (subagenti, skilly, hooky, paměť, settings) s best practice soubory | kontrolní seznam proti jeho setupu, čte se jen kapitola, kterou řeší | audit setupu, když se něco rozbije |

## Konkrétní skilly a vzorce k převzetí

1. **diagram-design (cathrynlavery), onboarding značky do stylu diagramu.** Co dělá: při prvním použití se zeptá, zda přepsat výchozí tokeny (papír `#f5f5f5`, inkoust `#2d3142`, akcent `#bf4520`) podle webu, instalovaného skillu, složky nebo vložených tokenů; potom generuje HTML + SVG bez stínů. Proč sedí: Kuba dělá strategická schémata a brand architektury, a `designing-visuals` o diagramech nic neříká. Rozšíří: `designing-visuals` (nová reference o diagramech) a `plan-stranka` (stejná vizuální řeč). Riziko: repo má 52 typů a 200+ souborů, zkopírovat se má jen filozofie a pár typů (quadrant, swimlane, steps), ne celý balík; skill má vlastní marketplace a síťové volání (`PRIVACY.md`), před instalací přečíst. [důkaz: SKILL.md sekce 0 a 1] [praxe: nevyzkoušeno]
2. **open-design `brand-extract` a `creative-director`.** brand-extract jede přes prohlížeč na živém webu klienta a vytáhne barvy, fonty a logo do brand kitu; creative-director vede 5 fází od briefu k prezentaci a hodnotí návrh ve 3 osách. Proč sedí: audit stávající značky klienta na začátku brand projektu (`workflows/brand-projekt-faze.md`) a druhý hlas na koncept vedle `gemini-oponent`. Rozšíří: `brand-studio` (fáze diagnostiky), neparalelní k Gemini oponentovi. Riziko: skill je přebraný ("curated from @smixs"), kvalitu metod (SIT, TRIZ) neověřuji; open-design je celá aplikace s cloudem a platbou, brát jen jednotlivé SKILL.md ke čtení. [důkaz: SKILL.md, strom repa] [hypotéza: užitečnost]
3. **last30days: hlas zákazníka bez klíčů.** Spustit na kategorii klienta (např. "kolagen suplementy Reddit") a dostat citace s počtem upvotů. Proč sedí: `knowledge/branding` má metody, ale ne rychlý nástroj na reálný jazyk lidí; to je přesně surovina pro copy a positioning. Rozšíří: fázi diagnostiky v `brand-studio`. Riziko: skill chce nainstalovat Node a Python skripty a volitelně API klíče (X, OpenAI a další); proto nic nespouštět v klientském repu, nejdřív přečíst skripty, nikdy nevkládat klíče. Český trh Reddit pokrývá špatně (hypotéza). [důkaz: README, hlavička SKILL.md]
4. **gstack `office-hours`: skill, který napadne zadání.** Šest vynucujících otázek (poptávka, status quo, nejužší klín, pozorování, budoucnost) a výsledkem je dokument, který čtou další skilly. Proč sedí: Kuba má hodně nápadů na vlastní produkty (digitální produkty, brand soubory pro AI); dnes je brzdí `thinking-out-loud` a `project-graveyard`, ale chybí "je to hodné času" brána před stavbou. Rozšíří: `workflows/` o krátký workflow pro vlastní projekt (ne nový skill, jen 6 otázek v češtině). Riziko: je to startupový rámec, pro freelance produkt je nutné otázky přeložit do jeho reality; vzorec bez instalace. [důkaz: frontmatter office-hours] [hypotéza: použitelnost]
5. **career-ops: skóre zakázky.** Vzorec "ohodnoť poptávku 1 až 5 podle předem daných kritérií a řekni nevstupuj, než se rozepíše nabídka", s principem "člověk rozhoduje, agent nikdy neodešle". Rozšíří: standards/oceneni.md (není v kopii) nebo `workflows/kickoff.md` o krátký screening poptávky. Riziko: kritéria musí dát Kuba (čas, typ klienta, peníze); ne kopírovat nic z job-search části. [důkaz: README] [hypotéza]
6. **archify: konkluze první, jedna otázka na panel, claimy s číslem zdroje.** Drobné vylepšení `plan-stranka` a výstupů z rešerší pro klienty. Riziko: žádné, bere se jen princip. [důkaz: README]

Co už Kuba má a repa to potvrzují (nic nepřidávat): humanizer v4.0.0 (anti-slop už vstřebán, `.claude/skills/writing-copy/references/anti-slop.md`), impeccable (kritika a revizní tahy bolder/quieter už v `.claude/skills/designing-visuals/references/impeccable.md`; jejich pravidlo dvou izolovaných kritiků, A a B, je stejné jako jeho "fresh critic"), taste-skill (odkaz ve `designing-visuals`).

## Populární, ale pro nás ne

| Repo | Proč ne |
|---|---|
| morluto/rea (484 tis.), ruvnet/RuView, deepseek-harness | reverzní inženýrství a jiné nástroje bez vazby na brand práci |
| affaan-m/ECC (313 tis.) | 72 agentů a 328 skillů pro vývoj softwaru, přesný opak Kubova "jen osvědčené"; jediná zajímavost je AgentShield (skenování hooků a oprávnění), a to je bezpečnostní nástroj, ne něco k instalaci bez čtení |
| NousResearch/hermes-agent, paperclipai/paperclip, ruvnet/ruflo, oh-my-openagent, stablyai/orca, t3code, cc-switch | jiné agentní harnessy a správci agentů, Kuba má Claude Code a vlastní smyčky |
| n8n, dify, langchain, AutoGPT, RAGFlow, lobehub, open-webui | obecné platformy na workflow a RAG, pro jeho velikost práce zbytečná složitost |
| firecrawl, Scrapling, crawl4ai, browser-use, Agent-Reach | scrapování a čtení webu; Kuba má vestavěný prohlížeč a WebFetch |
| JuliusBrussee/caveman, rtk-ai/rtk, headroom, OmniRoute, free-claude-code | šetření tokenů a levné modely; jde proti jeho pravidlu, že kvalita je před stručností práce (brief pro subagenty zůstává úplný) |
| f/prompts.chat, x1xhlol/system-prompts, asgeirtj/system_prompts_leaks | sbírky promptů a uniklých system promptů; užitečné nanejvýš jako čtení, ne k převzetí |
| addyosmani/agent-skills, OpenSpec, learn-claude-code | inženýrský životní cyklus spec, plan, build, test; princip "malé atomické kroky" už má ve smyčce na projektu |
| ComposioHQ/awesome-claude-skills | seznam 1000+ skillů s reklamou na Composio, aktualizovaný naposled v září; sám se nevyplatí, k hledání bez kurace |
| heygen-com/hyperframes, OpenMontage | video z HTML a agentní video produkce; Kuba má `remotion-best-practices`, Kling a Seedance; vrátit se, až bude video zakázka |
| Understand-Anything, codegraph, deer-flow, Anthropic repa, Awesome LLM Apps, LongHorizon-Harness | kód-grafy a harnessy pro vývoj; Anthropic repa, Awesome LLM Apps a LongHorizon už má vlastní výpisky |
| garrytan/gstack (jako celek) | instalovat ne: jde o vývojářský balík a sám přiznává nulový zisk v benchmarku |

## Co jsem nečetl

- Neotevřel jsem README u rep z druhé poloviny seznamu (Anthropic repa, deepseek-harness, rea, ECC kromě úvodu, hermes, deer-flow kromě úvodu, OpenSpec jen úvod, Agent-Reach jen úvod). Verdikt "ne" u nich vychází z popisu a úvodu README. [hypotéza]
- U skillů jsem četl jen začátek SKILL.md: humanizer, last30days (jen hlavičku), taste-skill (hlavička a pravidla), diagram-design (sekce 0 až 1), gstack office-hours (jen hlavičku), open-design design-brief, creative-director a brand-extract (hlavičku), impeccable critique. Žádný skript jsem nespustil ani nenainstaloval.
- Kvalitu výstupů jsem nezkoušel, ani tvrzení z README (například "16 z 16 v slepém testu" u humanizeru). Čísla hvězd jsou nezávisle neověřená; u několika nových rep jsou čísla velmi vysoká (100 až 480 tis.) a nemám je jak ověřit, takže hvězdy berte jako signál zájmu, ne kvality.
- Nehledal jsem na Reddit, X ani v awesome-seznamech mimo GitHub, a nevyhledával jsem česky psané zdroje.
- Nezkoumal jsem licence a telemetrii všech rep. U diagram-design a last30days je před instalací nutné přečíst, co posílají po síti.
