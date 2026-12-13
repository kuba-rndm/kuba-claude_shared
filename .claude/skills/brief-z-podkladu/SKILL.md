---
name: brief-z-podkladu
description: Before work that needs many sources from Kuba's git (knowledge notes, references, calibration, traps, project history and decisions), a subagent reads them and returns a short brief for this task, with the rules that apply quoted verbatim and links to the rest, so the working session does not carry the reading. Per project the brief is saved and refreshed only when the project changes. Use when a task will need several notes or a whole domain, at the start of a project round, or when Kuba says "nastuduj podklady", "co k tomu máme", "brief z podkladů".
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Brief z podkladů

The working session should carry only what the task needs. This skill moves the reading to a subagent and keeps the result: a short brief with verbatim rules and a map of the rest.

## When
- Use it when the task will need several sources from the git: a whole domain (design, texts), project history, references, many traps. One or two known notes: just read them.
- Per project: if a saved brief exists (below) and the project has not changed since (no new decision, phase, calibration pattern or Kuba comment), read the saved brief and skip the subagent.
- Safeguards never move into a brief: they stay in the core `CLAUDE.md`.

## Steps
1. Find the project's log folder: the project's `LOG.md` in its folder (template `templates/project/LOG.md`). The saved brief lives next to its `LOG.md` as `brief-z-podkladu.md` (in `prace/<client>/` for shared client repos, never in a public repo). For a task with no project, do not save it.
2. If it exists, read its header (date, commits, sources). Refresh when `git -C . log --oneline <kuba-claude commit>..HEAD -- <its sources>` or `git -C <project repo> log --oneline <project commit>..HEAD` lists anything that touches the task (a new decision, phase, Kuba comment, calibration pattern, changed rule); otherwise read the saved brief and skip the subagent.
3. Otherwise start one subagent (Agent tool, general-purpose). Model: Sonnet for gathering and quoting; Opus when choosing what matters is itself the hard judgment (a new brand direction, a key offer). Give it the brief below, filled in.
4. Read the returned brief critically: does every rule carry a path and a line, is anything from the task's domain entry page missing? Fix gaps by reading the cited line yourself.
5. Save it (step 1) and work from it; open a linked source only when the task needs its detail. Line numbers into a LOG go stale as new entries land on top: quote the text, and before relying on a cited LOG line re-find it by its words.
6. Before acting on "Co je teď živě" in a saved brief, re-read the live artifact: the saved slot is a snapshot.

## Subagent brief (fill in the brackets)
```
Read-only. You prepare a working brief for a Claude session that will do this task: [task, goal, who decides, what done looks like].
Project: [name, repo path, LOG path]. Domain entry page: obory/[domain].md.
Read: the domain entry page and its key documents; memory/kalibrace.md (pattern table) and the signals in memory/kalibrace-signaly.md that match this task; the domain traps in knowledge/pasti/[file]; the project's CLAUDE.md, docs/decisions/, LOG.md "Stav teď" and the last entries; [any other sources the task names].
Return, in Czech, at most 450 words plus the map:
1. Co platí pro tenhle úkol: 3 to 8 rules, each QUOTED VERBATIM from its source with path:line. Never paraphrase a rule; precise rules (exact alignments, sizes, words Kuba used) matter most.
2. Pasti: traps that apply, verbatim with path:line.
3. Rozhodnuto v projektu: decisions and approved things that must not be reopened, with path.
4. Otevřené: what the sources do not answer, first of all whether Kuba's actual ask for this task is recorded (his words, where) or only paraphrased by a session.
5. Co je teď živě: read the live artifact or canvas named in the LOG or LINKS (read_artifact, list_files) and list its current version id and the boards with their state (approved, in work, variants); say if the LOG disagrees with what is live.
6. Mapa dál: one line per further source that may matter later (path, what is in it).
Do not give advice of your own and do not merge rules into new ones.
```

## Saved brief format
```
# Brief z podkladů: [project]
Datum: [YYYY-MM-DD] · commit kuba-claude: [short hash] · commit projektu: [short hash] · úkol: [one line]
Zdroje: [paths read]
[the six sections returned]
```

## Pilot (10. 12. 2026, skritek /novy/)
The brief found the precise rules verbatim (title left of the radius, cut-outs without background, one picture once per page), the approved decisions and the open question that mattered most: whether the task was tuning the approved version or a new direction. Long project logs and the signals file were searched with grep; that is fine.
