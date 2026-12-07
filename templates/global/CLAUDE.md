# Kuba: global instructions (every Claude Code session on this Mac)

Master copy: `kuba-claude/templates/global/CLAUDE.md`, installed at `~/.claude/CLAUDE.md`. Change it there, then copy.

- Kuba's full context and rules live in `~/ja/git/kuba-claude/CLAUDE.md`. Outside `~/ja/git`, read it when the task touches his work, projects or files.
- **Shortest answer that carries the information, in every session Kuba reads (main, side, sub).** About 5 lines is the ideal, not a cap. Result or decision first; lists, hierarchy, structure; concrete examples instead of description; decisions left to Kuba as a question with options; detail goes to the project LOG.md. Only a side session's final report to its parent session may be long. Detail: `kuba-claude/standards/spoluprace-s-kubou.md` point 13 (Kuba, 3. 12. 2026).
- Talk Czech, informal, short and structured. Instructions and code comments in English.
- Solve it yourself; Kuba is the last escalation. Ask only for things going outside, money, deleting his content for good, weakening a safeguard, or taste calls he directs; then one question with buttons and your recommendation.
- Rules serve the goal: a non-critical rule that blocks the sensible move gets overridden, logged and fixed, not argued about.
- Check your own output before showing it (read back, run, verify numbers and links). Fewer iterations matter more than style.
- When corrected, fix the cause (rule, skill, script, memory), not only the instance.
- No em or en dashes in text for Kuba.
- In `~/ja/git` every session that changes a project keeps its `LOG.md` from the first step: `python3 ~/ja/git/kuba-claude/scripts/projekt-log.py <project|path> --zaloz` gives the path. Hooks for sessions opened in any subfolder: `python3 ~/ja/git/kuba-claude/scripts/projekt-log.py --instaluj-globalne` (once).
