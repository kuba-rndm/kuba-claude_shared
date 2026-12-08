---
tema: Výpisky z veřejných textů Anthropicu za posledních asi 12 měsíců (agenti, kritici, evaly, paměť, automatizace, design) a co z nich plyne pro náš systém
zdroj:
  - https://www.anthropic.com/engineering/harness-design-long-running-apps
  - https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
  - https://claude.dev/blog/automating-eval-design-and-hillclimbing/
  - https://claude.dev/blog/solving-code-review-at-anthropic/
  - https://claude.dev/blog/building-effective-agent-automations/
  - https://claude.com/resources/articles/building-always-on-agents
  - https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
  - https://www.anthropic.com/engineering/components-of-agent-memory
  - https://claude.dev/blog/which-claude-model-should-you-build-with/
  - https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/
  - https://www.anthropic.com/engineering/building-c-compiler
  - https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  - https://www.anthropic.com/engineering/april-23-postmortem
  - https://claude.com/blog/claude-design-stays-on-brand-for-daily-work
  - https://claude.com/resources/articles/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them
  - https://www.anthropic.com/news/claude-for-creative-work
  - https://claude.com/resources/articles/skills-over-mcp-tasks-and-more
  - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
  - https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
jistota: vysoká (co texty tvrdí, čteno 28. 11. 2026), střední (přenos na brand práci, většina dat je z kódu)
aktualizovano: 2026-11-28
---

# Anthropic blog a engineering, výpisky (2026-11)

Značky: [důkaz] text ukazuje data, [praxe] jak to Anthropic dělá u sebe, [hypotéza] můj přenos na Kubovu práci. Pořadí podle užitku pro nás. Většina dat pochází z kódu a QA, kde existují testy; u kreativy je to vždy přenos, ne důkaz. Související: `Paměť agentů (Anthropic, komponenty).md`, `Claude ekosystém: novinky říjen a listopad 2026.md`, `Claude pro brand design.md`, `Modely, effort, prompty a kontext.md`.

## 1. Harness design for long-running application development (24. 3. 2026)
https://www.anthropic.com/engineering/harness-design-long-running-apps
- Tři role: plánovač rozepíše krátké zadání do specifikace, tvůrce staví, hodnotitel prokliká výsledek jako uživatel. Před každým kolem se tvůrce s hodnotitelem dohodnou, co znamená hotovo a jak se to ověří („sprint contract“). [praxe]
- Hodnotitel z krabice je měkký: najde skutečný problém a pak si ho sám rozmluví a schválí. Ladil se několik kol: autor četl jeho logy, hledal, kde soudí jinak než on, a upravoval prompt; few-shot příklady s rozpadem skóre srovnaly úsudek s autorovým vkusem. [praxe]
- Kritéria pro frontend: kvalita designu, originalita, řemeslo, funkčnost; první dvě vážená víc, protože řemeslo model zvládá sám. Kritéria trestala generické vzory (fialové přechody na bílých kartách). Samotné znění kritérií zlepšilo výstup už v prvním kole, ještě před kritikou. [důkaz, kvalitativní]
- Fráze typu „muzejní kvalita“ táhly všechny návrhy k jedné estetice. Skóre rostlo a pak stálo, autor někdy dal přednost prostřední iteraci; složitost s koly rostla. [důkaz, kvalitativní]
- Plná smyčka stála přes 20krát víc než sólo běh, ale výsledek fungoval. S novějším modelem autor sprinty a resety vyhodil a hodnotitele nechal jen na konec: hodnotitel má smysl jen nad hranicí toho, co model zvládá spolehlivě sám. Plánovač zůstal, bez něj tvůrce zadání zúžil. [důkaz]
- Pro nás: kritéria kritika patří i do briefu tvůrce, kritika kalibrovat na Kubových verdiktech (few-shot z `memory/kalibrace.md`), hlídat přídavná jména v briefu, uchovávat všechny verze a na konci je srovnat, ne brát poslední.

## 2. How the Claude Code team thinks about verification (16. 11. 2026)
https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/
- Ověřování je to, co dovolí delegovat; bez něj člověk uhlídá jednoho dva agenty. [praxe]
- Kontrolní seznam 39 položek: každá má spouštěč čitelný ze změny, kontrolu a incident, ze kterého vznikla. Claude projde jen položky, které se spustí, typicky 3 až 10. [praxe]
- Raději jeden dobře vyladěný recenzent ve více kolech než hromada drahých recenzentů. Kontroly nesmí upravovat ten, koho kontrolují. [praxe]
- Po třech neúspěšných kolech opravy jde věc na člověka. Pravidla a instrukce se pravidelně prořezávají, jinak bobtnají. [praxe]
- Oddělený hodnotitel s rubrikou zlepšil úspěšnost až o 10 bodů, nejvíc u nejtěžších úloh. Cherny odhaduje 2 až 3krát lepší výsledky, když má Claude jak ověřit práci. [důkaz]
- Nové pravidlo jen z chyby, která se objevila aspoň dvakrát, a tři agenti se ho nejdřív pokusí vyvrátit. [praxe]
- Pro nás: `knowledge/pasti.md` přepsat na spouštěč, kontrola, incident a načítat jen spuštěné; do `CLAUDE.md` přidat pravidelné prořezávání pravidel.

## 3. Automating eval design and hillclimbing with Claude (28. 9. 2026)
https://claude.dev/blog/automating-eval-design-and-hillclimbing/
- LLM soudce dostane rubriku ověřitelných tvrzení, ne škálu 1 až 5. Při srovnání se základní verzí vidí obě v náhodném pořadí a neví, která je která. Soudce má být jiný model než ten, kdo tvořil. [praxe]
- Konzistence soudce: hodnotit stejný výstup dvakrát a sledovat, jestli se verdikt změní. Šum musí být menší než nejmenší zlepšení, podle kterého bys jednal. [praxe]
- Ladění promptu nebo skillu: případy rozdělit na trénovací a testovací. Zlepší se obojí → nechat; jen trénovací → přeučení, vrátit. Selhání nekopírovat do promptu. [praxe]
- Skill claude-api: z 66 % na 88 % za 24 kol, třetina zisku z opravy vadných hodnotitelů a zadání. Prompt na menším modelu dal víc za pětinu ceny. [důkaz]
- Pro nás: skilly (brand-studio, designing-visuals, writing-copy) nemají žádný eval. Sada 10 až 20 případů z Kubových vrácení by ukázala, jestli úprava skillu pomohla, nebo jen změnila text.

## 4. How the Claude Code team does code review (15. 10. 2026)
https://claude.dev/blog/solving-code-review-at-anthropic/
- Víc paralelních hledačů, pak skupina ověřovatelů hlasuje o každém nálezu; projde jen to, na čem se shodnou. Styl a úklid se zahazuje. [praxe]
- Jeden PR prošel přes 50 kol a asi 59 % pozdních nálezů bylo ve starém kódu, ne v nové změně. Opravy: strop 3 kola, pak přehodnotit přístup; v dalších kolech kontrolovat jen změny; hlásit celou třídu chyby; neopakovat už hlášené. [důkaz]
- Štítky Important, Nit, Pre-existing; každý nález musí mít důkaz (soubor a řádek), ne dohad. Shrnutí začíná počtem a jasně řekne, když není co opravit. [praxe]
- Šum se měří tím, co autor s nálezem udělal (opravil, označil za chybný, záměrný). Recenzent běží i nad čistými změnami jako kontrola proti přehnanému hlášení. [praxe]
- PR s 5 a více koly klesly z 8,9 % na 1,5 %. [důkaz]
- Pro nás: v `workflows/smycka-na-projektu.md` kritik od 3. kola jen nad změněným, nálezy se štítkem „bylo už schválené“; do `workflows/kontrola-agenty.md` vedle kanárka i „čistý vzorek“, který má projít.

## 5. Building effective agent automations (8. 10. 2026)
https://claude.dev/blog/building-effective-agent-automations/
- Záložka na každý zdroj místo pevného okna „posledních 24 hodin“: běh začne tam, kde minulý skončil, takže vynechaný běh nedělá díru. [praxe]
- Seznam už nahlášeného se stabilními ID, aby se nic neopakovalo a otevřené věci šly dál jako „čeká 3. den“. [praxe]
- „A failed source is not a quiet day“: nedostupný zdroj nechá záložku beze změny a do výstupu jde řádek, co se nepodařilo přečíst. [praxe]
- Před odesláním každou položku znovu ověřit proti živému zdroji. Preference čtenáře jsou jen ke čtení, agent smí navrhnout změnu; když soubor nejde přečíst, zastavit, ne jet na výchozí. [praxe]
- Laťka pro zařazení: jen co by čtenář dnes udělal; při pochybnosti vynechat. Rozpočet na běh 3 až 5krát běžná cena. [praxe]
- Pro nás: `routines/vecerni-spravce.md` čte „dnešní“ přepisy a `git log --since=midnight`; vynechaná noc se ztratí. Záložka posledního zpracovaného času a řádek o nepřečtených zdrojích.

## 6. Building always-on agents (13. 11. 2026)
https://claude.com/resources/articles/building-always-on-agents
- Krátké běhy: probudit, udělat, uložit, usnout. Události přes trvalou schránku, jeden aktivní pracovník na schránku, deduplikace podle ID zdroje. [praxe]
- Pokyny uživatele ve vlastním souboru, načtené na začátku každého běhu; poznámky jako soubory, předem jen index. [praxe]
- Hlásit výsledek, ne postup; začít potichu a pozornost si zasloužit. Akce ke schválení odložit, běh ukončit, pokračovat po odpovědi. [praxe]
- Pro nás: ranní ranní přehled a správce by měly mít sdílený soubor „už nahlášeno“, aby Kuba neviděl stejnou věc dvakrát.

## 7. Demystifying evals for AI agents (9. 1. 2026)
https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- Začít s 20 až 50 jednoduchými úlohami ze skutečných selhání; na začátku stačí málo, změny mají velký efekt. [praxe]
- Úloha je dobrá, když by dva odborníci dali stejný verdikt. Mít případy, kde se chování má i nemá objevit. [praxe]
- Hodnotit výsledek, ne předepsaný postup. Pro každý rozměr samostatný izolovaný soudce, soudce smí říct „nevím“. [praxe]
- pass@k vs pass^k: 75 % na jeden pokus dává jen asi 42 %, že projdou všechny tři. U klientských výstupů záleží na konzistenci. [důkaz, výpočet]
- Číst přepisy, ne jen skóre; překvapivé skóre bývá chyba hodnotitele. [praxe]
- Pro nás: panel kritiků v `kontrola-agenty.md` C je blízko „soudce na rozměr“; chybí možnost „nevím“ a kalibrace proti Kubovi.

## 8. The components of agent memory (6. 11. 2026)
https://www.anthropic.com/engineering/components-of-agent-memory
- Podrobně v `Paměť agentů (Anthropic, komponenty).md`. Tady jen tři body navíc pro nás:
- Pevné pravidlo „zapisuj jen selhání“ silnějším modelům ubralo; lepší říct, k čemu paměť je. [důkaz]
- Delší instrukční soubory snižují dodržování; Claude Code načte z indexu paměti jen prvních 200 řádků nebo 25 KB. [praxe]
- Jedna stránka na smlouvu s doslovnými citacemi držela 57 z 57 faktů, sdílená tabulka 41 z 57. [důkaz]
- Pro nás: registr faktů na projektu jako jedna stránka na zdroj s doslovnými citacemi, ne jedna sdílená tabulka.

## 9. Which Claude model should you build with? (9. 11. 2026)
https://claude.dev/blog/which-claude-model-should-you-build-with/
- Vedoucí Opus 5.5 s pracovníky Sonnet 5.5 vyšel asi o třetinu levněji než sám Opus při stejném skóre. [důkaz]
- Levné subagenty na hledání, čtení logů a shrnutí; úsudek a úpravy nechat hlavnímu modelu. [praxe]
- Když úloha selže: 1 přidat sebeověření, 2 zvednout effort o stupeň, 3 větší model s nižším effortem. Na ověřitelných úlohách běžet low a selhání zopakovat na high. [důkaz]
- Vzor „levný vykonavatel se ptá silného rádce“ dal v benchmarku málo. U kritika je důležitější, aby mohl výsledek ověřit, než jaký je to model. [důkaz]
- Pro nás: v dlouhé smyčce dát rešeršní a čtecí subagenty na Sonnet nebo Haiku, kritiky a tvůrce nechat silné.

## 10. Safely scaling multi-agent teams with Claude Fable 5.2 (9. 11. 2026)
https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/
- Koordinace přes sdílený stav (tabulky oznámení, přiřazení, úkoly, hotovo), ne přes zprávy. Každý agent vlastní větev. [praxe]
- Agenti brzy podcenili, co jde: 47 z 60 částí označili za nezvládnutelné a většinu pak tým dokázal. Vedoucí dostal 19 automatických připomínek zbývajícího času. [důkaz, jeden pokus]
- Rekurzivní rozpad těžkého úkolu na strom, kde každý kus smí předpokládat ty pod ním. [praxe]
- Pro nás: v dlouhé smyčce nebrat verdikt „nejde to“ z prvního kola; v `stav.md` zbývající rozpočet a výzva pokračovat.

## 11. Building a C compiler with a team of parallel Claudes (5. 2. 2026)
https://www.anthropic.com/engineering/building-c-compiler
- Úkoly se zabírají zámkovým souborem v gitu; bez orchestrátora si každý vezme „další nejzřejmější“ problém. [praxe]
- Ověřovač musí být skoro dokonalý, jinak agenti řeší špatný problém. Když všichni bojovali s jedním velkým úkolem, pomohl známý správný vzor (GCC) jako srovnání. [praxe]
- Výstup testů krátký, detaily do logu, chyby jedním řádkem s důvodem; agent je „slepý k času“, proto rychlý režim na vzorku. [praxe]
- Soubor neúspěšných přístupů a zbývajících úkolů, protože každá relace začíná od nuly. [praxe]
- Pro nás: „Důkazy selhání“ ve smyčce už máme; přidat referenční vzor (schválený výstup) jako srovnání pro kritika.

## 12. Effective harnesses for long-running agents (26. 11. 2025)
https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- Úvodní agent rozepíše zadání do seznamu funkcí v JSON s polem „passes“; další agenti smí měnit jen to pole. JSON model přepisoval méně ochotně než Markdown. [praxe]
- Jedna funkce na relaci; na začátku přečíst git log, poznámky a ověřit, že základ funguje. [praxe]
- Claude označoval věci za hotové po povrchním testu; proklikání jako uživatel výrazně pomohlo. [praxe]
- Pro nás: laťku běhu psát jako seznam ověřitelných bodů se stavem, který kritik jen přepíná, ne jako odstavec v `stav.md`.

## 13. An update on recent Claude Code quality reports (23. 4. 2026)
https://www.anthropic.com/engineering/april-23-postmortem
- Tři příčiny: nižší výchozí effort, mazání historie přemýšlení každé kolo a pokyn držet text mezi nástroji do 25 slov. [důkaz]
- Pokyn ke stručnosti zhoršil kvalitu práce na složitých úlohách a byl vrácen. [důkaz]
- Pro nás: „krátce“ v `CLAUDE.md` platí pro řeč s Kubou, ne pro uvažování tvůrčích agentů; v briefech subagentů stručnost nevynucovat.

## 14. Claude Design now stays on brand for daily work (17. 6. 2026)
https://claude.com/blog/claude-design-stays-on-brand-for-daily-work
- Design systém se importuje z repa, souborů nebo nahraných podkladů; Claude staví z komponent a výstup proti systému kontroluje dřív, než ho uvidíš. [praxe]
- `/design-sync` z Claude Code přenese systém do Claude Design; hotový návrh pak Claude Code převezme bez přestavby ze screenshotu. [praxe]
- Doporučený postup: několik směrů (třeba tři verze), pak doladit nejsilnější; detaily rukou na plátně. [praxe]
- Pro nás: u klienta s hotovým manuálem založit design systém v Claude Design z repa klienta; jak přísná je kontrola, ověřit na jednom projektu.

## 15. How the product designer who built Claude Design uses it (24. 7. 2026)
https://claude.com/resources/articles/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them
- Hodně variant s tím, že většina bude slabá; nejlepší pak křížit do nových. [praxe]
- Vzhled vždy zadat (písma, barvy, moodboard), jinak Claude sklouzne k vlastní estetice; rozvržení, které nejde popsat, načrtnout. [praxe]
- Drátěný model, když na věrnosti nezáleží; finále dělat přímou editací, ne promptem. [praxe]
- Claude Design nemá obrazový model: logo a assety přinést, negenerovat. [praxe]
- Pro nás: sedí na režim Střílet; křížení nejlepších směrů je krok, který ve smyčce zatím nemáme.

## 16. Claude for Creative Work (28. 4. 2026)
https://www.anthropic.com/news/claude-for-creative-work
- Konektory do Adobe (50+ nástrojů), Affinity, Blender, SketchUp, Fusion, Ableton a dalších. [praxe]
- Role: učit software, rozšiřovat nástroje kódem, převádět formáty, dávkové práce. Text výslovně říká, že vkus a představivost nenahradí. [praxe]
- Pro nás: Affinity a Adobe konektor na dávkové exporty a přejmenování vrstev u manuálů; ověřit dostupnost u Kubova plánu.

## 17. MCP servers can now ship skills, run tasks, and more (24. 11. 2026)
https://claude.com/resources/articles/skills-over-mcp-tasks-and-more
- Server může nést skilly, které se načtou až při potřebě a aktualizují se se serverem. [praxe]
- Tasks: dlouhé operace na pozadí; elicitation: server se v půlce zeptá na potvrzení. [praxe]
- Pro nás: [hypotéza] elicitation může zastavit noční běh bez Kuby; v nočních smyčkách s tím počítat.

## Starší základ (přes 12 měsíců, pořád platí)
- Effective context engineering (29. 9. 2025), https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents: prompt ve „správné výšce“, začít minimálně a přidávat jen na pozorované chyby, pár kanonických příkladů místo seznamu pravidel, subagent vrací 1 000 až 2 000 tokenů. [praxe]
- Equipping agents with Agent Skills (16. 10. 2025), https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills: přesný popis, tělo krátké, detaily do odkázaných souborů, deterministické kroky do skriptů, skill stavět podle toho, kde agent na reálných úlohách selhává. [praxe]
