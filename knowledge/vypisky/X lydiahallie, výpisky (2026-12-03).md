---
zdroj: x.com/lydiahallie (46 položek na profilu, 22. 9. až 3. 12. 2026, čteny texty postů ve výpisu profilu, videa nepřehraná); talk „Rethinking Claude Code Best Practices“ https://www.youtube.com/watch?v=vlfCjWuv4es (17 min, přečten celý přepis)
jistota: střední (autorka je z týmu Claude Code v Anthropicu; čísla jsou její tvrzení, funkce se mění po verzích, před nasazením ověřit v dokumentaci)
aktualizovano: 2026-12-03
---

# X @lydiahallie (Lydia Hallie, Claude Code, Anthropic), výpisky

## Co z toho pro Kubu
- **Auto-compact 400k se zavádí jako výchozí** u většiny 1M modelů (post 2. 12.). Celé 1M okno se vrací přes `/autocompact 1m` nebo `/config`. Dnes jsi 700k strop odebral: stojí za kontrolu, jestli ti nový default okno znovu nezkrátil. https://x.com/lydiahallie/status/2127937350835806672
- **Idle compaction** (post 14. 10.): dlouho nečinná session se před vypršením cache (asi 1 h) sama shrne, výchozí práh 200k; vypíná `"idleCompaction": false`. Možná příčina ztracených souvislostí [hypotéza]. https://x.com/lydiahallie/status/2110484840256819380
- **Stop hook musí končit kódem 2**, s kódem 1 Claude skončí, i když kontrola neprošla (post 13. 11. a talk). Projít `kuba-claude/scripts/` a hooky.
- **`/doctor prompt-audit`** (dřív `/checkup prompt-audit`): najde v CLAUDE.md a skillech pokyny, které novější modely nepotřebují nebo si odporují.

## Talk: co se mění v best practices (přepis)
- CLAUDE.md: jen to, co Claude nevidí v kódu. VELKÁ varování a „IMPORTANT!“ u dnešních modelů škodí.
- Auto mode jako výchozí. Podle jejich srpnové studie lidé zachytili jasně nebezpečný příkaz asi ve 14 %, auto mode blokoval 89 % [tvrzení, studii jsem neotevřel].
- Co nejde vzít zpátky (mazání necommitnutého, čtení klíče), patří do deny pravidel; pro vedlejší účinky skriptů sandbox nebo cloud session.
- Ověření: v zadání říct, co znamená „hotovo“, rozdělit na úkoly s vlastní kontrolou, chtít skutečný výstup; co musí proběhnout vždy, dát do hooků.
- Review dělá jiná, čerstvá session; nálezy znovu ověřují další agenti; člověk podle rizika (texty bez člověka, běžná změna 1, riziková 2).
- Cílový stav: jedna řídicí session (silný model, nepíše kód), vlákna na práci (Opus 5.5).

## Ostatní z profilu
- Artefakty mají osobní i sdílené úložiště a ve výchozím stavu konektory toho, kdo je otevře (25. 11.).
- Claude Ship (beta): review PR, opravy a schválení podle politiky týmu (23. 11.).
- Mods: TypeScript funkce nad událostmi Claude Code, i vlastní vzhledy desktopu (1. až 15. 10. a 14. až 15. 11.).
- Dynamic workflows i pro asi 10 subagentů: JavaScript soubor, `agent()`, `pipeline()`, `parallel()`, uložit jako `/jméno` (28. 10.).
- Subagenti s konkrétním effortem (7. 10.); Haiku 5.5 s `/autocompact 100k` na API (7. 10.).
- Přepnutí effortu na Opus 5.5 uprostřed session neruší prompt cache (22. 9., neplatí na Bedrock a Vertex).
- `/storage` v desktopu ukáže místo na disku a smaže neaktivní úkoly a worktrees (4. 11.).
- Claude changelog na claude.com/changelog (3. 12.).

## Kam dál (návrh)
`knowledge/claude-workflow/Modely, effort, prompty a kontext.md` (kompakce, hooky), večerní správce (prompt-audit jednou za měsíc).
