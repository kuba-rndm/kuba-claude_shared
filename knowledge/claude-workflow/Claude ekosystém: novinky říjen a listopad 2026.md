---
typ: nastroj
datum: 2026-11-09
zdroj: https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation, https://claude.com/resources/articles/claude-duet, https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md, https://platform.claude.com/docs/en/release-notes/overview, https://www.anthropic.com/research/redesigning-source-control
jistota: vysoka (fakta), nizka (dopady na moji praci)
puvod: radary 2026-10-23, 2026-10-30, 2026-11-06
aktualizovano: 2026-11-09
---
# Claude ekosystém: novinky říjen a listopad 2026

## Skilly jsou otevřený standard (22. 10.)
- Anthropic daroval Agent Skills nadaci Agentic AI Foundation (Linux Foundation), včetně agentskills.io. Podle oznámení 70+ platforem (ChatGPT, Cursor, Copilot, VS Code). Technicky se zatím nic nemění.
- Pro mě: investice do skillů není zamčená v jednom produktu. Psát skilly čistě podle standardu, hlídat jedinečné názvy.
- Hypotéza (nízká až střední): přijdou pravidla pro bezpečnou instalaci cizích skillů.

## Claude Duet (21. 10., research preview)
- Samostatná appka: ranní brief, hlídání připojených aplikací, plnění úkolů na vlastním virtuálním stroji. Přebírá paměť, skilly a konektory. Před odesláním, platbou, podpisem a mazáním žádá schválení. Waitlist, začíná US Pro a Max.
- Pro mě: vzor „agent navrhne, já schválím", srovnání pro agenta Strážce a provoz. Dostupnost v ČR nevím.

## Claude Code (2.1.296 až 2.1.318)
- Subagenti: fork subagenti ve výchozím stavu, běh na pozadí, `CLAUDE_CODE_SUBAGENT_EFFORT`, model per workflow. Opravy MCP u subagentů a hooků.
- Bezpečnost: `permissions.blockWritesOutsideWorkingDirectories`, kontrola před odesláním e-mailu účtu do sítě, přísnější sandbox (`rm` v bypass režimu zamítnuto).
- Opraveno ztrácení skillů synchronizovaných z claude.ai (týká se mých skillů).
- Kolize názvů skillů se nabízí jako `<složka>:<název>`.

## API
- Verze 2026-10-21, nové hlavní verze SDK s breaking changes, licence Apache 2.0.
- Message threads (beta, 2. 11.): konverzace se drží na serveru, posílají se jen nové zprávy. Thread vyprší 5 minut po posledním požadavku.
- Textový vodoznak (3. 11.) u výstupů vybraných modelů na uvedených platformách. Jak je viditelný, jsem neověřil. Před dodáním textu klientovi zjistit.
- Fast mode u Opus 4.8 končí 30. 11. 2026.

## Lidská brána podle záměru (Anthropic, Scion, 13. 10.)
- Fakt: merge změn denně z asi 2 500 (květen) na přes 30 000 (září). Lidé revidují podle záměru a hlavně agentovi říkají „ne" při porušení mantinelů.
- Hypotéza (moje, nízká): u kreativních agentů škáluje schvalování podle briefu a mantinelů líp než kontrola každého výstupu. Neplatí slepě: kreativa nemá automatické testy.

## Na vědomí, ne důvod stavět (H2)
Většina z toho je údržba. Učit se tu není co, stavět kvůli tomu nic nového.
