# Prompt: dlouhá smyčka na projektu

Postup: `workflows/smycka-na-projektu.md`. Vyplň závorky a vlož ho do Claude Code v repu projektu nebo do claude.ai projektu. Stačí i jedna věta („pusť smyčku na claim pro X, doladit, 4 kola“) a Claude zbytek doplní z repa.

```
Run a long autonomous loop on this project. Do not ask me anything during the run; decide, log, continue. I am the last gate.

GOAL (verbatim, keep it unchanged in the state file): [co má vzniknout a k čemu]
BAR: [jak pozná, že je hotovo: doslovná slova zadavatele, benchmarky, cílové skóre čerstvých kritiků, např. 8/10 a nula blokujících nálezů]
MODE: [střílet = breadth, parallel creators, distinct directions, light audit | doladit = one output, full critic panel, fact register, script checks]
BUDGET: [max rounds, default 6 doladit / 3 střílet; or time]
SOURCES: [podklady v pořadí důležitosti; decided items not to reopen; open items]
OUTPUT: [kde a v jaké podobě; versions as copies, never overwrite the original]

How to run (per kuba-claude workflows/smycka-na-projektu.md):
1. Create runs/<YYYY-MM-DD>-<topic>/ with stav.md (kuba-claude templates/stav-behu.md), kritika.csv, rozhodnuti.md. If it exists, resume from stav.md.
2. Each round: plan from GOAL + verified state + failure evidence (not from chat memory) → one bounded step done by a fresh subagent creator (parallel creators who do not see each other in střílet) → audit by a fresh read-only critic (kuba-claude templates/prompts/critic-brief.md; panels and canary in workflows/kontrola-agenty.md) → only audited work goes to "verified"; rejected work goes to "failure evidence" with the reason → one row per critic in kritika.csv → last line "Další: pokračuj | hotovo | blokováno | otázka".
3. Stop when: the bar is met and verified by the latest audit; or the score plateaus (moves less than 0.5 for two rounds); or the same objection fails twice (do not try a third time, make it a question for me with your recommendation); or the budget runs out (clean up first). A blocked branch: log it and continue on another one.
4. Taste, strategy and anything going outside are mine: collect them as "Rozhodnutí pro Kubu" (max 3 to 6, each with your recommendation). If I send an instruction during the run (chat or pokyny.md in the run folder), the next round picks it up.
5. Final review by fresh critics who never saw the process (trust their score over the working panel). Morning report in Czech: verdict in the first sentence, score table by round, what the output left out or distorted against the sources, minority reports, decisions for me, link to the output. Then a line to the project LOG.md and to osobni/04 Log.
No new unverified facts or numbers (unknown = XY on a to-verify list). No em or en dashes in Czech text.
```
