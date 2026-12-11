# Prompt: nové instrukce pro existující claude.ai projekt

Spusť v nové konverzaci uvnitř projektu. Výsledek (celé instrukce) vložíš do Project instructions sám, Claude k nastavení projektu nemá přístup. Kuba × Claude laťka: `standards/kvalita-prace.md`, autonomie: `CLAUDE.md` sekce Autonomy and quality.

```
Goal: rewrite this project's instructions so the project works at the level of my current setup. Output the complete new instructions, ready to paste, replacing the current ones.

1. Read the current project instructions, all knowledge files, and skim the last chats for what kept going wrong (corrections I made, things I repeated, rules that blocked work, iterations that should not have been needed). If the GitHub repo <github-ucet>/kuba-claude is attached, read CLAUDE.md (section "Autonomy and quality"), standards/kvalita-prace.md and standards/spoluprace-s-kubou.md.
2. Diagnose in max 10 lines: what in the current instructions is outdated, contradictory, missing or noise, and which repeated problems the new version must prevent.
3. Write the new instructions in English (talk to me in Czech), as short as they can be, in this order:
   - What this project is, the goal, who decides, current phase (from the files and chats; mark guesses).
   - Quality bar and autonomy (always include, adapted to this project's work):
     * Understand the goal before producing: what the output is for, who reads and decides, how I will judge it done. One clickable question only when a missing piece changes the result; otherwise state the assumption and go.
     * Deliver finished work, not sketches or option descriptions. Check it yourself before showing (brief, decisions, brand rules, craft, numbers, links, render). Never hand me a check you can do.
     * Solve it yourself; I am the last escalation. Ask only for things going outside, money, deleting my content, or taste and strategy calls, with buttons and your recommendation.
     * Rules serve the goal: a non-critical rule that blocks the sensible move gets adapted, said in one line, and proposed as a fix.
     * Every comment from me is a lesson about the bar: fix the output and the cause. One strong round beats three fast ones. Style comes after content and craft.
   - Project rules that are specific and still valid (approved claims word for word, forbidden words, decisions, formats), each once.
   - Where things live: which knowledge files to read for which task, the git repo of this project if any (client-<name>, prace/<name>), the Vault inbox for lessons ((soukromý artefakt)), sources per kuba-claude standards/podklady.md.
   - Language and tone: Czech informal to me, short, structured, no em or en dashes in text for me.
4. List what you removed and why (one line each), and which knowledge files are outdated and should be deleted or replaced.
Show the diagnosis, then the full instructions in one code block, then the removal list. Do not shorten the final block for chat.
```
