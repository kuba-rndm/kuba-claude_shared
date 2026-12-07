---
zdroj: https://github.com/Shubhamsaboo/awesome-llm-apps (Apache-2.0, cca 146 tis. hvězd, poslední push 29. 11. 2026), složka agent_skills; přečtené SKILL.md u first-reader, thinking-out-loud, project-graveyard, advisor-orchestrator-worker, README skillů. Odkaz poslal Kuba z Facebooku 30. 11. 2026.
jistota: střední (popis z repa, nic z toho jsme nespustili; skripty jsme nečetli)
aktualizovano: 2026-11-30
---

# Awesome LLM Apps: co z toho pro nás

Repo je hlavně sbírka vývojářských šablon (RAG, agenti, hlasoví agenti, MCP). Pro Kubovu práci je zajímavá jen složka `agent_skills/` (8 skillů). Jejich laťka [praxe]: skripty místo generování, reference se zdroji, každé tvrzení ověřitelné, lokálně a bez sítě, otestované na reálných vstupech, ke každému spustitelný eval. To sedí na náš `making-skills`.

## Stojí za to

**first-reader** (beta čtenáři pro text) [nejvíc pro nás]
- Simuluje skutečné čtenáře: brána „otevřu to vůbec?“ (skim), čtení po odstavcích bez možnosti dívat se dopředu (skript pouští text po kouscích, čtenář u každého zapíše ručičku od +2 „čtu dál“ po -2 „končím“ a kde odpadl), test „co si pamatuje druhý den“ a „důvěra v autora“.
- Dva čtenáři: vstřícný a skeptický, s životem a trpělivostí; dají se pak vyptávat („zeptej se S, co by ji přesvědčilo“). Nepřepisuje, jen řekne, co se čtenáři stalo. Hlavní agent text před čtením neotevře, aby nebyl „kontaminovaný“.
- Krátký text pod 150 slov: jen první reakce, zastavil by scroll, co by převyprávěl.

**thinking-out-loud** (dlouhé chaotické zprávy)
- Na dlouhý „výlev“ (hlasový diktát, obraty uprostřed) nic nedělá, nejdřív vrátí krátké echo: cíl, zamčená rozhodnutí, otevřené otázky, co uživatel otočil, odložené odbočky. Vlastní domněnky modelu odděleně od uživatelových slov.
- Myšlenka [praxe autora]: doplňující otázky ověřují jen to, o čem model pochybuje; echo ověřuje i to, čemu věří, a čte se rozpoznáním (opravit tři řádky je levnější než předělat výstup).
- Pro nás: Kubovy dlouhé zprávy před velkým krokem (`standards/spoluprace-s-kubou.md` body 16 a 26). Napětí s „v chatu stručně“: echo jen u dlouhé zprávy, kde špatný výklad stojí práci.

**project-graveyard** (hřbitov projektů)
- Lokální skript projde repa, z historie gitu určí, proč projekt umřel (zeď u plateb, přebil ho nový projekt, hotové a nevydané), najde osobní vzorce a vybere jeden k oživení. Když uživatel zakládá nový projekt, zkontroluje, jestli už podobný neleží na hřbitově.
- Pro nás: Kubova slabina je dotahování a vedlejších projektů je hodně (hry, minitools, appky). Jednorázově pustit nad `~/ja/git` a starými složkami.

## Spíš ne
- **advisor-orchestrator-worker**: levní pracovníci paralelně, drahý poradce jen v rozhodujících bodech, ověřovací brány. Princip už máme (`workflows/smycka-na-projektu.md`, effort podle kroku); implementace stojí na Gemini CLI a API klíčích.
- scope-creep-detector, commit-archaeologist, dependency-doctor: vývojářské.
- self-improving-agent-skills: optimalizace skillů přes Gemini a ADK, backend a frontend appka, ne skill.

## Instalace (až bude potřeba)
- `npx skills add <url složky>` nebo ručně zkopírovat složku do `~/.claude/skills/`. Před instalací přečíst SKILL.md i všechny skripty (autoři to sami doporučují; skill běží s našimi právy). Lepší cesta pro nás: převzít do `kuba-claude/.claude/skills/` přes `making-skills`, s českými spouštěči a licencí Apache-2.0 v hlavičce.
