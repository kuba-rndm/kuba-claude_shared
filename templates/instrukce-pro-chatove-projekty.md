# Řádek do instrukcí chatových projektů

Vlož do instrukcí každého Claude projektu (claude.ai chat). Nahrazuje dřívější řádek o Vault inboxu.

```
# Shared knowledge (kuba-claude)
- At the start, read what you need from the GitHub repo <github-ucet>/kuba-claude (attached to this project): CLAUDE.md first, then only the notes it points to for the task (knowledge/, standards/, workflows/, templates/prompts/).
- Anything worth keeping beyond this project (a prompt that worked, a lesson, a trap, a best practice, an idea, a skill change) goes as a new H3 at the top of the right section of the Vault inbox doc ((soukromý artefakt)), titled "RRRR-MM-DD · <project> · <title> [type]", with Co, Kontext, Jistota, Cíl v gitu. A weekly routine moves it into the repo. No client data in the inbox: generalize the lesson.
- In Claude Code you can write to the repo directly instead: commit, then run scripts/autosync.sh.
- For a full sweep of a project or conversation use the skill harvesting-know-how (it writes into this project's own tab of the Vault inbox).
```

Jak připojit repo k chatovému projektu: v projektu Files → + → GitHub → <github-ucet>/kuba-claude, vyber složky (stačí CLAUDE.md, knowledge, standards, workflows, templates). Obsah se synchronizuje z GitHubu, ne naživo (jistota střední).
