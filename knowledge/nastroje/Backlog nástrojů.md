---
tema: Pravidla backlogu AI a design nástrojů a rešerše kandidátů
zdroj: projekt Second brain, claude/14 (10. a 11. 11. 2026); docs Krea; agregátory cen (říjen až listopad 2026); GitHub API a README rep Anthropicu (27. 11. 2026)
jistota: vysoká (pravidla, Kuba), střední (ceny a stav nástrojů)
aktualizovano: 2026-12-18
---

# Backlog nástrojů

Tabulka: Claude Doc "Backlog nástrojů", (soukromý artefakt) (Nástroj, Co řeší, Kategorie, Agent, Cena a licence, Stav, Hodnocení 1 až 5, Zdroj a jistota). Start 13 nástrojů z radarů 23. 10. až 8. 11. 2026.

## Pravidla
- Sáhnout, když se na reálné zakázce zasekneme. Ne do zásoby.
- Zkouška: jeden výstup, strop 2 h, cizí skill nejdřív přečíst a instalovat do workspace.
- Hodnocení 4 až 5 = poznámka do `knowledge/nastroje/`. 1 až 2 = Vyřazeno s důvodem.
- Radar a záložky přidávají nové nástroje do backlogu jako Nápad, ne rovnou do knowledge.

## Ontology Anything (prověřeno 18. 12. 2026)
- **Co:** Rust CLI a server, ze souborů (PDF, Office, tabulky, kód, chaty, média) dělá graf entit a vztahů se zdrojem u každého faktu; fakt od modelu drží jen s citací ve zdroji. Výpisek: `knowledge/vypisky/GitHub ontology-anything, výpisky (2026-12-18).md`.
- **Stav:** Nápad. Repo z 6. 12. 2026, první release 13. 12., jeden hlavní autor; čísla přesnosti jsou autorova. [hypotéza]
- **Proč zatím ne:** na Macu není Rust, Docker ani lokální model; binárku z čerstvého neprověřeného repa nespouštět s přístupem ke všem repům. Markdown (naše LOGy, poznámky) bez modelu nepřečte, s hostovaným modelem by šly texty ven, u NDA klientů nikdy.
- **Kdy sáhnout:** až budou souvislosti napříč projekty nebo klientské podklady opravdu brzdit práci. Test v izolovaném prostředí (cloud session nebo kontejner) na veřejných nebo vlastních necitlivých datech, s lokálním modelem, strop 2 h. Mezitím sledovat, jestli repo vydrží (releasy, issues, druhý přispěvatel).

## Krea MCP (rešerše 11. 11. 2026)
- **Co:** hostovaný MCP (https://api.krea.ai/mcp), 60+ obrazových a video modelů, 3D, upscale, preflight ceny. Jistota vysoká (docs).
- **Účtování:** OAuth čerpá jednotky workspace, API token zvláštní zůstatek. Free plán bez komerční licence a videa, video až od vyššího tarifu. Jistota střední (ceny se mění, ověřit před nákupem).
- **Pozor:** konektor z adresáře může být omezený (soubory, zůstatek), plné generování je na `api.krea.ai/mcp` jako vlastní konektor. Ověřit seznamem nástrojů po připojení.
- **Rizika:** stížnosti na platby po zrušení a spotřebu jednotek, free plán potichu přepíná na levnější modely, klientské podklady jdou třetí straně.
- **Navržený test:** agent Performance kreativa na reálné zakázce, 5 konceptů, Kubův tah a tip na vítěze nejdřív, strop 2 h. Metriky: čas od briefu k 5 použitelným vizuálům, spotřeba jednotek, kusy do koše.
- **Překryv:** Figma Weave a Higgsfield MCP. Krea = šíře modelů, statika, hledání looku; Higgsfield = video, kamera, konzistentní postavy. Netestovat víc než jeden naráz.

## skills.sh a find-skills (prověřeno 28. 11. 2026)
- **Co:** skills.sh je Vercelův veřejný adresář agent skillů s CLI `npx skills`. `find-skills` (repo `vercel-labs/skills`) je skill, který podle tématu spustí `npx skills find <dotaz>`, seřadí kandidáty podle instalací a hvězd a nabídne instalační příkazy. Jistota vysoká (repo a mirrory).
- **Realita vs. reel:** nejde o samovylepšujícího se Clauda, je to vyhledávač nad katalogem. Kvalitu skillů neposuzuje, jen popularitu. Jistota vysoká.
- **Rizika:** skill běží s plnými právy agenta. Snyk (ToxicSkills) našel 76 škodlivých payloadů ve 3 984 skillech z clawhub.ai a skills.sh, akademická studie 157 škodlivých z 98 380. Audity na skills.sh (Snyk, Socket, Gen) Trail of Bits obešel nepřímými instrukcemi. [důkaz] Jistota střední až vysoká (zdroje níž).
- **Verdikt pro nás:** neinstalovat. Automatická instalace cizích skillů jde proti pravidlu „cizí skill nejdřív přečíst“ a proti tomu, že tohle repo je master pro skilly a sdílí se do klientských sessions. Když se na zakázce zasekneme na konkrétním řemesle, stačí ručně `npx skills find <téma>` nebo web skills.sh, SKILL.md přečíst a dobré nápady převzít do vlastního skillu (`making-skills`). V Claude Code je navíc vestavěné doporučování skillů.
- **Zdroje:** https://skills.sh/vercel-labs/add-skill/find-skills, https://research.snyk.io/blog/agent-skills-threat-landscape/, https://arxiv.org/html/2602.06547v1, https://owasp.org/www-project-agentic-skills-top-10/

## Balíčky skillů od @blazek.design (prověřeno 28. 11. 2026)
- **Co:** tři Notion stránky (Design Skills, Anti-slop Skills, Grain Art) jako lead magnet na kurz Webdesigner 4.0. Seznamy GitHub repozitářů, žádné vlastní skilly. Jistota vysoká (stránky přečtené).
- **Design Skills:** emilkowalski/skills, ConardLi/garden-skills, elayadesign/ai-design-skills, MengTo/Skills, jakubkrehel/skills, Owl-Listener/designer-skills. Skoro vše web a UI engineering (GSAP, Three.js, Awwwards). Pro brand užitečné tam, kde identita žije v pohybu a na webu: živý prototyp konceptu (animace loga, motion principy), brand microsite, launch stránka, interaktivní manuál. Neučí, co má pohyb o značce říkat, a Awwwards styl bez konceptu je jen další slop. Kandidáti na zkoušku na zakázce: emilkowalski/skills (spring motion, polish) a Owl-Listener/designer-skills (`build-awwwards-quality-sites`, art direction webu). Opraveno po Kubově námitce 28. 11. 2026.
- **Anti-slop:** pbakaus/impeccable (23 příkazů na audit hierarchie, typografie, barev, kontrastu), Vinayak-Shukla-03/anti-ai-slop, Design Slop (Gaurav Tiwari), nexu-io/open-design (social-carousel), jeevanbavandla/instagram-carousel-skill. Sekce „proti AI textům“ se nenačetla. Naše `designing-visuals` a `brand-studio` review už slop pokrývají s daty, takže instalovat ne.
- **Kandidát:** `impeccable` jako Nápad: přečíst jeho příkazy auditu a nejlepší převzít do self-critique v `designing-visuals`, až budeme ladit vizuály na zakázce. Ne do zásoby.
- **Grain Art:** jediná hotová věc, prompt uložený v `knowledge/remeslo/smery/grain-art-plakat.md`.

## „Anthropic agent paper“ o kompakci kontextu (prověřeno 30. 11. 2026)
- **Co:** post se screenshotem „Harness Notes: Context Compaction, 50 Steps in a Flat Window“ (180 000 → 5 000 tokenů, šest částí, 20řádkový prompt pro Fable 5.2).
- **Verdikt:** není to Anthropic. Zdroj „Harness Notes“ ani čísla 180 000 a 5 000 jsem v Anthropic materiálech nenašel; nejbližší shoda 180 000 je výchozí práh v Pydantic AI. Myšlenky jsou ale skutečné a oficiální: kompakce na serveru (`compact_20260112`), context editing a memory tool (Anthropic uvádí +39 % s memory tool a context editingem), stav v souborech a progress soubor u dlouhých agentů. Jistota: vysoká, že nejde o Anthropic paper; čísla neověřená.
- **Pro nás:** nic instalovat. Stav na disk, checkpointy a replay log už máme v `templates/stav-behu.md` a `workflows/smycka-na-projektu.md`, Claude Code kompaktuje sám, skilly máme. „Malý model píše shrnutí“ je jediná nová věc a u nás nemá kde ušetřit.
- **Zdroje:** https://platform.claude.com/docs/en/build-with-claude/compaction , https://www.anthropic.com/news/context-management , https://anthropic.com/engineering/effective-context-engineering-for-ai-agents , https://pydantic.dev/docs/ai/harness/compaction/

## „JEV Agent Memory Architecture“ (prověřeno 30. 11. 2026)
- **Co:** FB post a „paper“ o pěti vrstvách paměti agenta (working, episodic, semantic, procedural, forgetting), 26 000 → 1 800 tokenů na dotaz, „Jev dělá rozhodnutí“.
- **Verdikt (opraveno 30. 11. po Kubově námitce):** Jev existuje. Je to „typed decision model“ firmy TypeSafe AI, vydaný 15. 9. 2026: nedostane prózu, ale stav a otázku s pevnými možnostmi a vrátí pravděpodobnosti možností; má rozhodovat drobná opakovaná rozhodnutí agenta (routing, povolit nástroj, klasifikace) místo volání velkého modelu. Latence 70 až 500 ms (většinou kolem 100 ms) uvádí výrobce, nezávisle neověřeno; první audity zpochybňují kalibraci pravděpodobností. Samotný „paper“ v postu je ale AI generovaný propagační obrázek (rozsypaný text) a údaj 26 000 → 1 800 tokenů nemá zdroj. Skutečné zdroje, na které se odvolává: rámec CoALA a paper Mem0 (arXiv 2504.19413: přes 90 % méně tokenů a 91 % nižší p95 latence proti vkládání celé historie na benchmarku LOCOMO). Jistota: střední až vysoká (produkt doložen víc zdroji, čísla výrobce).
- **Použití a cena (zjištěno 30. 11.):** API `POST https://api.typesafe.ai/v1/systemone`, vstup text nebo JSON stav plus typované otázky (vyber jednu z možností, ano/ne, skóre), výstup pravděpodobnosti. Cena kolem 0,042 USD za milion vstupních tokenů, výstup zdarma; free tier podle většiny zdrojů není (jen kredit přes Vercel AI Gateway), registrace prý chvílemi pozastavené. Obrázky od verze 1.14 v betě, nedoporučené pro produkci. Oficiální SDK nebo MCP server jsem nenašel. Typické použití: třídění ticketů a mailů, routing mezi modely, moderace, guardrails v agentech, vždy v páru s LLM.
- **Pro nás:** nic instalovat. Jev je stavební kámen pro vývojáře agentů v produkci (rychlá levná rozhodnutí ve velkém); my pracujeme v Claude Code a podobná rozhodnutí dělá model sám; v rámci předplatného nás jednotlivé volání nic nestojí, takže hlavní výhoda (cena a rychlost ve velkém objemu) u nás nehraje. Kandidát jen pro budoucí objemovou klasifikaci (stovky až tisíce položek: fotky, maily, ukázky), až taková úloha opravdu přijde; ruční stavění kolem něj teď by bylo ladění bez use casu. Vrstvy paměti už máme: pracovní = kontext session, epizodická = `LOG.md` a log v `osobni`, sémantická = `knowledge/` a `memory/`, procedurální = skilly, zapomínání = „prune instead of piling up“ a měsíční prořezávání ve večerním správci.
- **Zdroje:** https://flaviocopes.com/jev-pricing/ , https://www.requesty.ai/blog/typesafe-jev-explained , https://composio.dev/content/typesafe-jev-guide-and-best-practical-usecases , https://sgflyinghigherai.substack.com/p/jev-can-see-typesafes-new-release , https://www.techtarget.com/it-infrastructure/news/366650696/Jev-decision-model-touted-as-quicker-cheaper-LLM-alternative , https://flaviocopes.com/jev/ , https://arxiv.org/pdf/2609.33209 , https://arxiv.org/pdf/2609.32160 , https://arxiv.org/abs/2504.19413 , https://arxiv.org/pdf/2604.11364

## Paper „Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought“ (prověřeno 30. 11. 2026)
- **Co:** arXiv 2610.30755 (Bao a kol., 22. 10. 2026, preprint bez recenze). RAW-RAG = hrubá historie konverzací rozsekaná na kusy, vektorové vyhledávání a reranker, žádné shrnování ani extrakce faktů.
- **Ověřeno z abstraktu:** první v 6 ze 7 nastavení (LoCoMo, LongMemEval, MEME, MemoryAgentBench), o 0,13 až 5,53 bodu nad nejlepším agentním systémem (Mem0, MemOS, EverMemOS, Memora); vysvětlení: hrubá data mají lepší pokrytí důkazů a vztahů, i plný přístup k přetvořené paměti ztrácí proti hrubým záznamům. Graf ingestu BEAM-1M: 0,3 h proti 27 h (Memora) a 18,2 h. Komunitní reprodukce LoCoMo padla do intervalů spolehlivosti. Autoři omezují závěr na testované konverzační úlohy.
- **Jen z virálního postu, v plném textu neověřeno:** audit 460 000 zápisových rozhodnutí Mem0 (skutečné změny paměti pod 2 %), Mem0 bez update a delete přesnější (67,36 → 69,42 %), kousky po 256 tokenech.
- **Pro nás:** potvrzuje směr, který už máme: zdroje ukládat doslova a destilát mít zvlášť (`standards/podklady.md`, `standards/spoluprace-s-kubou.md` bod 16), hledat v hrubých záznamech (grep, mapa) a nenahrazovat je shrnutím. Pravidlo pro nás: shrnutí nikdy nemaže zdroj; když se zdroj zkracuje, originál zůstává v `podklady/` nebo v historii gitu. Nic neinstalovat.
- **Zdroje:** https://arxiv.org/abs/2610.30755 , https://huggingface.co/papers/2610.30755 , https://www.aimodeling.com/en/news/slug/naive-rag-beats-complex-agentic-memory

## Mole, čištění Macu (prověřeno 30. 11. 2026)
- **Co:** open source CLI `mo` (github.com/tw93/mole, GPL 3, aktivní, autor tw93): čištění cache a logů, odinstalace aplikací i se zbytky, analýza disku, údržba, monitoring. Kombinace CleanMyMac, AppCleaner a DaisyDisk zdarma.
- **Verdikt:** dává smysl, důvěryhodné (veřejný bezpečnostní audit, testy, `--dry-run` u všech mazacích příkazů, whitelist chráněných cest). Pustit jen na Macu (cloud session ho nespustí). Postup: `brew install mole`, pak `mo analyze` (co zabírá místo), `mo clean --dry-run` (co by smazal), teprve potom `mo clean`. Odinstalace a administrátorské kroky dělat ručně. Instalaci jako skill nebo plugin do Clauda nepotřebujeme.

## „Self-Calibrating Skill“ (prověřeno 30. 11. 2026)
- **Co:** virální post a lead magnet: skill, který po každém výstupu zjistí výsledek (proklik, odpověď, prodej), zapíše, co fungovalo a co ne, a přepíše si vlastní pravidla. Tvrzení „+23 % prokliků za jedno kolo“ je jedna anekdota bez vzorku.
- **Verdikt:** princip je správný a u nás už běží, jen se zpětnou vazbou od Kuby místo metrik: `memory/kalibrace.md`, `knowledge/pasti.md`, CLAUDE.md bod 4 (oprav příčinu ve skillu nebo pravidle) a změny skillů přes PR se stopou. To je ta „guardrail“ verze: skill se nepřepisuje sám potichu.
- **Rizika samoúpravy:** přeučení na šum (jedno kolo, malý vzorek), drift pravidel bez kontroly, metrika místo cíle (proklik na úkor značky).
- **Co by šlo přidat, až bude use case:** u výstupů s měřitelným výsledkem (kampaň, mail, nabídka) zapsat výsledek do `LOG.md` projektu a po aspoň třech datových bodech, ne po jednom, navrhnout úpravu skillu přes PR. Teď nestavět, nemáme vlastní kanál s metrikami.

## Anthropic repa na GitHubu (prověřeno 27. 11. 2026)
- **Co:** virální post o 7 repech, kde tým Anthropicu „dal na GitHub svá nastavení Claude Code“. Repa existují (README čtené přes GitHub API), slib je skoro prázdný: `claude-code-playground` má zatím jen README a sami píšou, že to není best practice. Jistota vysoká (repa), střední (doporučení, nic nevyzkoušeno).
- **Už máme nebo nepotřebujeme:** `skills` (oficiální skilly, vzor stavby pro `standards/skilly.md`), `claude-plugins-official` (odsud Figma a Slack, katalog přes SearchPlugins), `claude-quickstarts` (odsud vzor harnessu pro dlouhé běhy v `workflows/smycka-na-projektu.md`), `prompt-eng-interactive-tutorial` (pravidla máme v CLAUDE.md a `prompt-architect`), `launch-your-agent` (Managed Agent přes API; plánované úlohy na Macu dělají totéž bez API).
- **Kandidát:** `enterprise-search` z `knowledge-work-plugins`: jeden dotaz prohledá připojené nástroje (Gmail, Drive) a složí odpověď se zdroji; řeší mezeru z knowledge/claude-workflow/Cíl systému.md (není v kopii) (maily a Drive se neindexují). [hypotéza: na našich datech nevyzkoušeno]
- **Kandidát po částech:** ze `small-business` (44 skillů a router) neinstalovat celý (překrýval by úkoly a peníze), jen přečíst `proposal-builder` (nabídky), `invoice-chase` (upomínky faktur) a `contract-review` (smlouvy) a nápady vložit do našich postupů. `productivity` a `operations` ne, náš systém úkolů a logu dělá totéž.
- **Poučení:** virální seznamy přehánějí (ze sedmi rep tři už máme, jedno prázdné, dvě pro vývojáře). Před instalací ověřit obsah, ne jen název.
