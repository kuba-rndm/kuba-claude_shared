# Prompt: export podkladů z claude.ai projektu do gitu

Pravidlo: `standards/podklady.md`. Spusť v nové konverzaci uvnitř claude.ai projektu (knowledgebase z Claude Code vidět není). Na konci dostaneš odkaz na Claude Doc: pošli ho do Claude Code session nad `<workspace>` s větou "ulož podklady z exportu <projekt>".

```
Goal: make my git repo independent of this project. List every source this project has, and copy the main, still relevant text sources in full into one Claude Doc, so a Claude Code session can save them to git.

1. Inventory. List every file in this project's knowledge, plus every artifact and doc the instructions, files or recent chats point to. For each: name, type (kotlík, log, kontext, research, syntéza, zadání, manuál, výstup, jiné), date if known, size roughly, and a decision:
   - "celé": main and still relevant text (context, strategy, research, kotlík, log, brief, working rules). Text formats only (md, txt, text of a doc or artifact).
   - "jen odkaz": interactive artifacts, Figma, binaries (PDF, images, .ai, zip), anything too large to copy.
   - "výtah": outdated, iterative or superseded text (older versions, drafts, plans, evaluations). Do not copy; read it and extract.
   - "přeskočit": exact duplicates and pure visual outputs. Say why in five words.
   Be strict: with ~100 files expect about 10 to 25 "celé".
2. Create ONE Claude Doc titled "Export podkladů: <project name> (<today>)". Section 1: the inventory as a table (Zdroj | Typ | Datum | Rozhodnutí | Proč). Then one section per "celé" source: heading `## <exact file name>`, a line `typ: … · datum: … · zdroj: project knowledge|artifact <link>`, then the full text VERBATIM. Do not summarize, shorten, translate or fix anything. If a file is longer than you can copy, copy it in parts across consecutive sections and say so.
2b. After the full-text sections add `## Výtah ze starších podkladů` with three subsections: `### Stále platí` (still relevant, not in the "celé" sources), `### Výslovně zamítnuto nebo zakázáno` (rejected directions and explicit don'ts, who and when), `### Zajímavé detaily` (nuances, reasoning, numbers with source). Each line ends with its source in brackets.
3. Kotlíky, brainstorms and AI research: add the line "Kotlík: zdroj inspirace, ne pravdy." under their heading.
4. Mark anything with internal numbers, prices, people or contracts as "interní" in the inventory (it will go to the private repo, not the one shared with the client). Never copy passwords or access data; write "vynecháno: přístupy".
5. End with the doc link and three lines: how many sources, how many copied in full, what you were unsure about.
Talk to me in Czech, no em or en dashes.
```

Po uložení: zdroje z exportu jdou do `prace/<klient>/podklady/` (interní, kotlíky) nebo `client-<klient>/podklady/` (smí vidět klient), soupis do `podklady/README.md`, export doc do soupisu jako zdroj.
