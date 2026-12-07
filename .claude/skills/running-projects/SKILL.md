---
name: running-projects
description: Runs any of Kuba's projects (client, book, podcast, product, side project, house) from raw ideas and notes to finished outputs, decides which document is created when, and keeps a project log so work survives a full context window. Use after a meeting, when Kuba pastes notes or ideas, asks for zápis, next steps, roadmapa, log, podklad ke schůzce, "co teď", "kde jsme skončili", "pokračuj", "v jaké jsme fázi", "jaký dokument na to", or when a topic moves from exploration to a tool, text, product or print. Not for setting up a new Claude project (zakladani-projektu) or a one-off prompt (prompt-architect).
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Running projects

Takes a topic from a raw note to something that exists and is used. Creates the fewest documents that do the job. Output in Czech, no em or en dashes.

## Quality bar (before anything else)
- Pick the mode first, by project phase and the problem: exploring (fast, many, raw, widely different ideas, no polishing) or delivering (few, finished, checked). Unsure: start fast, say it is a quick round, switch on his reaction. If `kuba-claude/memory/kalibrace.md` is available, it overrides this default.
- Understand the goal first: what the output is for, who decides, what should happen after, how Kuba will judge it done. One clickable question only if a missing piece changes the result; otherwise state your assumption and go.
- When delivering: finished work, not a sketch or a description of options. Check it yourself before showing (against the brief, decisions, brand rules, craft: read it, render it, recount numbers). Never hand Kuba a check you can do.
- Make craft calls yourself and say why in one line; leave taste and strategy to Kuba. Every comment from him is a lesson about the bar: fix the output and the cause (rule, skill, decision), so it never comes back.
- Avoid useless rounds (errors you could have caught, polishing when he wanted breadth). Style rules come after content and craft.
- Long or looping work (overnight, "keep going until it is good", many rounds): run it as a loop per `kuba-claude/workflows/smycka-na-projektu.md` (prompt `templates/prompts/dlouha-smycka.md`). Each round: plan from the goal, verified state and failure evidence; one bounded step by a fresh subagent; audit by a fresh read-only critic; only audited work counts as done. Stop on bar met, score plateau, the same objection failing twice, or the budget. Collect Kuba's decisions instead of asking.

## House rules
- One home per thing (table below). Link, never copy. Exception: the meeting file is a frozen record of that day, Zápis is the live state and wins. Update the existing document, never create a new version of it.
- New project or a new problem: search `kuba-claude/knowledge/napady.md` and `knowledge/` for ideas that fit and offer the best one or two in one line before you start (an untried idea is only a proposal).
- Before work read the project folder: `CLAUDE.md`, `LOG.md`, `docs/decisions/`, `open-questions.md`, `LINKS.md`, the last file in `docs/schuzky/` and Zápis. Zápis unreachable: say so and work from the repo. No repo yet: put the meeting file in the reply and offer `workflows/novy-klient.md` for a client, `templates/project/` for anything else.
- `workflows/`, `standards/`, `knowledge/` paths are in the `kuba-claude` repo.
- Conclusions are not decisions. Something is `accepted` only when Kuba or the decider said so. Otherwise `proposed` or an open question.
- Nothing goes outside without Kuba's yes. A doc shared by link counts as outside: ask once per meeting, the yes covers that meeting. Not sure if it is shared: treat it as shared.
- Prices and hours never go to a repo or a document for someone else unless Kuba says so.
- No system without a real use: template, skill or app comes after one approved direction and at least one real case.

## Where things live
| Thing | Home | When it is created |
|---|---|---|
| Memory for Claude: context, decisions, reasons, rejected options, current state | `LOG.md` in the project folder | at the start of the project, then at every decision |
| Dated record of a meeting, quotes | `docs/schuzky/YYYY-MM-DD.md` | after each meeting or call |
| Living record: next steps, topics, roadmap, backlog, phrase bank | one Docs document "Zápis" | after the first meeting, then updated |
| Scope, terms, money | one Docs document (client: "Spolupráce", own project: plan with time and budget) | once someone commits time or money |
| Meeting material | one deck, plus a document only if it must be read without Kuba | before a meeting where something is shown or decided |
| Visual exploration | one canvas or artifact per question | topic stage 1 |
| Prototype (web, app, print) | artifact plus source in the project folder | topic stage 2 |
| Lasting decision | `docs/decisions/nnnn-*.md` (`standards/decisions.md`) | the moment it is confirmed |
| Unknown | `open-questions.md` | when found, removed when answered |
| Rules for use | `DESIGN.md`, design system, manual | topic stage 3, after approval |
| Reusable output: template, skill, workflow, app, print data | project folder or account, linked in `LINKS.md` | topic stage 4 |
| General lesson | `kuba-claude/knowledge/`, trap in `pasti.md`, no client data | topic stage 5 |

## Adapting to the project
A client project uses all homes. An own project starts with only `CLAUDE.md` and `LOG.md`; another document appears when its trigger in the table happens. "Client" below means whoever the thing is for: reader, listener, customer, family. Stages stay the same, only the output changes:

| Project | Prototype | Rules | Tool or output |
|---|---|---|---|
| Client brand | one real piece | manual, design system | templates, skills, web, print |
| Book | one finished chapter | outline, voice, sources | manuscript, book |
| Podcast | one pilot episode | format, episode script | episode workflow, show |
| Product, side project | smallest usable version | what it does and does not | product |
| House | study, one solved room | brief, standards, budget | documentation, build plan |

Real-world work with law, safety or money (house, contracts) needs a professional; write who, do not decide it.

## Log
`LOG.md` is how the next context window knows what this one knew. A client repo that is shared with the client keeps its log in `prace/<client>/LOG.md`, never in the shared repo. Each entry also gets one line in `osobni/`. A project without its own repo keeps its log in `osobni/` (own and side projects: games, photo book, website) or `prace/<client>/LOG.md` (a client without a repo); it moves into the repo once there is one. Template: `templates/project/LOG.md`. In `~/ja/git` the path is never guessed: `python3 kuba-claude/scripts/projekt-log.py <project|path> --zaloz` prints it or creates the log from the template; run it at the first step of any session that changes the project.
- **Read:** first thing in a session and after context was summarised. Trust the log and files over the summary; if they disagree, check the source and log the correction.
- **Write immediately** after: a decision or rejection (with the reason), a correction from Kuba, a finding that changes the plan, something published or sent, a failure and its fix, a topic change. Do not wait for the end, the window can run out without warning.
- **Entry:** context, Kuba's words when they matter, decision and who made it, why, what was rejected and why, what was done and verified, what follows. Skip empty fields. 3 to 8 lines. Reason unknown: write "neuvedeno", never invent one.
- **Append only.** Newest on top, corrections are new entries. Only "Stav teď" is overwritten, at every write.
- **Split:** the log holds everything that mattered, small decisions too. A lasting decision also gets a file in `docs/decisions/` and the log links it. Next steps live in Zápis (or in "Stav teď" when there is no Zápis). Over 300 lines: move the oldest to `docs/log/YYYY-MM.md`.
- **Leave out:** chatter, step-by-step work, prices, personal data. Internal, never shared.
- No folder for the project yet: ask once where, meanwhile put the entry in the reply.

## After a meeting or pasted notes
Do all of this without being asked (only a shared document and a push need a yes):
```
- [ ] Meeting file: conclusions, next steps (owner, date or "bez termínu"), topics, quotes
- [ ] Quotes: phrases verbatim, separate section, author only if known
- [ ] Log entry
- [ ] Decisions and open questions updated, contradictions with older decisions named
- [ ] Zápis updated (shared: ask first)
- [ ] Documents that now disagree (Spolupráce, deck, brief) listed for Kuba
- [ ] Reply: next steps, what is decided, max 3 questions, those that block a next step; the rest to open questions
```
- Never paste raw notes. Keep the meaning, mark unclear items `[ověřit]`, do not expand an abbreviation or number by guessing.
- Quotes: keep colloquial wording. Fix only typos, keep spoken forms ("tejden", "sme"). Quotes table: phrase, author, suggested use. Pick phrases that could become a claim, heading, name, rule or an argument. Suggested use goes in its own column and is labelled a suggestion.
- A later message from Kuba that clarifies the notes updates all of these places.

## Topic stages
One row per topic in Zápis: topic, stage, what we know, next step with owner, target output.

| Stage | Meaning | Gate to the next one |
|---|---|---|
| 0 Námět | noted | owner and next step exist |
| 1 Explorace | variants, references, sketches, Kuba's seeds first | Kuba picks one direction |
| 2 Prototyp | one real piece, shown to the person it is for | they or Kuba confirm it |
| 3 Pravidla | short rules, design system or a process description | used on one real case |
| 4 Nástroj | template, skill, workflow, web, mini app, print data | someone else used it without Kuba |
| 5 Provoz | in use, reviewed, lesson written | |

Outputs made early (a design system before approval) stay marked as working. A direct order for a tool before the gate: say it once, name the missing case, then let Kuba decide. Bundled requests: split into topics first. Stages not recorded: propose them, do not count by guessing.

Not every topic goes to 5. A website or print job may skip stage 3. Stage 0 may have an owner or be parked. Max 3 topics in stages 1 to 3 at once: if there are more, say so.

## Choosing the output
| Need | Output |
|---|---|
| same document filled again and again by people | template |
| same document assembled from inputs by Claude | skill (`making-skills`), test on one real case first |
| client or visitor plays, calculates, answers | mini app or web page |
| steps and handovers between people | workflow, then automate single steps |
| someone must read or edit text | Docs document |
| something is presented | deck |
| goes to print | print data with a checklist: dimensions, bleed, colour, fonts, proof, and dates counted back from the delivery |

Scope check, confirmation gate and time log: `workflows/prace-na-zakazce.md`. For brand phases and gates use `workflows/brand-projekt-faze.md`. They cover the brand as a whole, stages cover one topic.

## Before a meeting
Last Zápis, log, open questions and topics in stages 1 to 2 decide the agenda. Update the one deck, hide old slides instead of deleting. Answer: what we show, what must be decided, who decides.
A first meeting with a new client uses `workflows/kickoff.md` (prep, questionnaire, agenda, questions, what to write after).

## Answering "co teď" and "kde jsme skončili"
Max 5 short lines, the rest only on request: the one topic to push, owner, next step, deadline, what is blocked and by whom.

## End of session
If the project has a status note in `kuba-claude/memory/projekty/`, update its stage and next step (no internal client data). Update "Stav teď" and `LINKS.md`, name uncommitted changes, commit. Push by the rule in the project `CLAUDE.md`; unclear: ask.

## Gotchas
- A heading like "na čem jsme se shodli" overstated notes that only recorded opinions. Use "závěry z poznámek" unless agreement is explicit.
- "1,5" in notes was a version number, not an effort estimate. Ask, do not interpret.
- Roadmap lived in two documents and the deck said a third thing. Zápis holds the roadmap, Spolupráce only scope and terms.
- Smoothing quotes removed the voice. Keep colloquial forms.
