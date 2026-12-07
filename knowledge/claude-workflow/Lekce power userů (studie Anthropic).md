---
tema: Co dělají nejlepší uživatelé Clauda jinak, ověřeno proti dvěma studiím Anthropicu
zdroj: Anthropic "Agentic coding and persistent returns to expertise" (16. 6. 2026, https://www.anthropic.com/research/claude-code-expertise); Anthropic Institute "How employment is changing at Anthropic" (16. 10. 2026, https://anthropic.com/research/employment-at-anthropic); podnět YouTube video (prodejce kurzu a skillů); projekt Second brain, claude/16 (22. 11. 2026)
jistota: vysoká (co studie říkají), střední (přenos na Kubu)
aktualizovano: 2026-11-26
---

# Lekce power userů (studie Anthropic)

## Studie 1: Agentic coding and persistent returns to expertise (červen 2026) [důkaz]
Asi 400 000 sessions Claude Code od asi 235 000 lidí, 10/2025 až 4/2026.
- **Expertíza** = model ji hodnotí na 5bodové škále podle tří signálů: jak přesně zadáváš, co chceš ověřit, jestli opravuješ ty Clauda, nebo on tebe. Ne titul.
- **Ověřený úspěch:** novic 15 %, středně pokročilý a výš 28 až 33 %. Většina zisku je mezi novicem a středně pokročilým.
- **Kdo rozhoduje:** lidi dělají asi 70 % plánovacích a asi 20 % prováděcích rozhodnutí.
- **Po problému:** novici vzdají v 19 %, ostatní v 5 až 7 %. Ověřený úspěch po problému: novic 4 %, expert 15 %.
- **Profese:** manažeři mírně nad softwarovými inženýry; autoři varují, že to může být měřením.
- **Výstup na prompt:** novic asi 600 slov a 5 akcí, expert asi 3 200 slov a 12 akcí.
- **Limity:** observační, štítky dělal model z přepisů, neví se, jestli výstup někdo použil. Studie nedoporučuje, jen popisuje.

## Studie 2: How employment is changing at Anthropic (říjen 2026) [důkaz]
- Agenti řízení zaměstnanci odpracovali v srpnu 2026 6x víc hodin než lidi.
- 80 % času session agent čeká na člověka. Lidská pozornost je úzké hrdlo.
- Řízení agentů ("meta-work") z 10 na 22 % interaktivních sessions; stálé instrukce z pár set na 8 500.
- Čas na meetingách +20 % za rok. Nábor: méně juniorů, hodnotí se úsudek a samostatnost.

## Ve videu, neověřeno [hypotéza]
Strategická část práce z 20 na 90 %, 27 % práce by bez Clauda nevzniklo, rada mazat CLAUDE.md každých 6 měsíců. Primární zdroj jsem nenašel.

## Co z toho plyne pro Kubu [praxe]
1. **Zadání ve 4 částech:** celý úkol (ne kroky), proč, 2 až 3 mantinely s důvodem, jak vypadá hotovo (pass/fail). Kuba rozhoduje co, Claude jak. Bez capslocku a "MUSÍŠ". Jistota vysoká.
2. **Špatný výstup = zpětná vazba na zadání.** Upravit původní zprávu místo opravné smyčky; nevím proč, zeptat se Clauda. Pak 2 až 3 varianty, pak vyšší effort. Model neměnit uprostřed vlákna, radši předávací prompt. Jistota střední až vysoká.
3. **Kuba je úzké hrdlo.** Odpověď shora: co potřebuje jeho rozhodnutí, hotovo ano/ne, jak k tomu došel ve 3 větách, co selhalo. Vizuál místo zdi textu. Jistota vysoká na problém, střední na řešení.
4. **Seznam "nikdy se k tomu nedostanu"** projít jednou za 2 týdny, ale jen věci vedoucí k výstupu pro klienta nebo portfolio (riziko: ladíš místo děláš).
5. **Rozhodnutí tam, kde je Claude vidí:** poznámky ze schůzek do repa klienta.
6. **Štíhlý setup:** pravidelně řezat duplicity, zastaralá pravidla, nepoužívané skilly.
