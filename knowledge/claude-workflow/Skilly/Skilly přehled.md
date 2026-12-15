---
typ: know-how
tema: claude skilly, rozcestník a převzaté cizí skilly
zdroj: `.claude/skills/README.md` (master); výpisek Awesome LLM Apps 30. 11. 2026
jistota: vysoká (odkaz), střední (převzaté skilly)
aktualizovano: 2026-12-15
---
# Skilly: přehled

Seznam skillů, k čemu jsou a jak se spouští, je jen v `.claude/skills/README.md` (master jsou složky v `.claude/skills/`). Jak skilly stavět a testovat: `standards/skilly.md` a skill `making-skills`. Starý přehled k 20. 10. 2026 je v historii gitu, vaultová poučení o stavbě skillů v knowledge/_archiv/ (není v kopii).

## Převzaté skilly z awesome-llm-apps a jejich laťka
Z repa https://github.com/Shubhamsaboo/awesome-llm-apps (Apache-2.0, asi 146 tis. hvězd, složka `agent_skills/`, odkaz poslal Kuba 30. 11. 2026) jsme 30. 11. převzali tři skilly do `.claude/skills/` (zdroj a licence v jejich hlavičce): `first-reader` (simulovaní beta čtenáři: kde odpadnou, co si zapamatují), `thinking-out-loud` (krátké echo před velkou prací na dlouhou zprávu) a `project-graveyard` (proč umřely vedlejší projekty; první běh pouští Kuba sám, viz `knowledge/napady.md`).
- Laťka jejich skillů [praxe]: skripty místo generování, reference se zdroji, každé tvrzení ověřitelné, lokálně a bez sítě, otestované na reálných vstupech, ke každému spustitelný eval. Sedí na náš `making-skills`.
- Nepřevzato: `advisor-orchestrator-worker` (levní pracovníci paralelně, drahý poradce v rozhodujících bodech; princip máme ve `workflows/smycka-na-projektu.md`, implementace stojí na Gemini CLI a API klíčích), `scope-creep-detector`, `commit-archaeologist`, `dependency-doctor` (vývojářské), `self-improving-agent-skills` (appka nad Gemini a ADK, ne skill).
- Cizí skill: před převzetím přečíst SKILL.md i všechny skripty (běží s našimi právy), pak převzít přes `making-skills` s českými spouštěči a licencí v hlavičce, ne `npx skills add`.

*skill · jistota: střední · záznam z 2026-11-30, sloučeno z výpisku 15. 12. 2026*
