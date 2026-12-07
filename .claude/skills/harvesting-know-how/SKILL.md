---
name: harvesting-know-how
description: Harvests reusable know-how (prompts, skills, workflows, best practices, traps, research, ideas, finished outputs) from a Claude project, a single conversation and their artifacts, and saves it where every project can read it: straight into the kuba-claude git repo in Claude Code, or into the shared Vault inbox doc from a chat project. Use when Kuba says sesbírej, vytěž, sběr know-how, ulož poučení z projektu, co z toho stojí za uložení, lessons learned, harvest, "projdi projekt a artefakty a ulož to", or at the end of a long project or conversation.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Harvesting know-how

Pull everything reusable out of a project or conversation, including its artifacts, and store it once, in the right place, with provenance. Output to Kuba in Czech. Never use em or en dashes.

## Rules that matter most
1. **Conversations twice: a light map first, targeted transcripts last.** Skim the conversation list and summaries first to build a timeline and see which chat made which artifact. Then read the primary sources (skills, feedback docs, artifacts). Then open transcripts only at decisions and corrections. A summary is a lead, never a source.
2. **Try before you say you cannot.** Artifacts, canvases and assets are often readable (see `references/zdroje.md`). Never repeat an old "cannot read" claim without trying.
3. **Approved vs suggested.** "Kuba schválil" only with a quote or a clear agreement in the transcript or artifact. Otherwise "jen návrh Clauda" or "nevím".
4. **Never complete truncated text.** If you saw only the start of a sentence, open the source or paraphrase and say so. Quote Kuba verbatim where his words carry the rule.
5. **Reusable only, client data out.** No people's names, prices, contracts, addresses, internal numbers. Generalize ("u B2B klienta s komisí..."). Client artifact links only for [výstup], marked "patří klientovi".
   Exception, Kuba's own business data (his rates, price lists, offers and their amounts, hours, client reactions to offers): never into the know-how tabs, but into the Vault inbox tab **Zákulisí** (create it if missing), verbatim, one entry per topic with a heading `RRRR-MM-DD · <projekt> · <téma>` and source paths. The evening steward on the Mac moves it into the private repo prace; it never reaches kuba-claude. No passwords or seed phrases even there; personal identifiers belong in `osobni/`.
6. **Write in batches of 3 to 6 entries as you go**, never all at the end. Before each batch, re-read what changed in the target since your last write (other sessions write too).

## Workflow

Copy this checklist and tick it off:

```
- [ ] 1 Scope: project, one conversation, or both? Where will entries go (step 2)?
- [ ] 2 Target: Claude Code with kuba-claude attached → repo; otherwise → Vault inbox doc
- [ ] 3 Read the target map and what already exists (no duplicates)
- [ ] 4 Map pass: conversation list and summaries → timeline, chat → artifact links
- [ ] 5 Inventory sources, show the list (included / skipped and why)
- [ ] 6 Read primary sources in order, write entries in batches
- [ ] 7 Targeted transcript reads: decisions, Kuba's corrections, approvals
- [ ] 8 Check: dashes, client data, public links, truncated quotes
- [ ] 9 Save (autosync in the repo) and report
```

**1 Scope.** Project = instructions, knowledge files, its artifacts, its conversations. Conversation = the current chat (already in context) plus every artifact made or edited in it. If unclear, ask one clickable question.

**2 Target.**
- In Claude Code with `kuba-claude` attached: write directly into the repo following its `CLAUDE.md` ("Where things go"). Update an existing note instead of adding a contradicting one. Finish with `scripts/autosync.sh`.
- In a chat project: write to the Vault inbox doc ((soukromý artefakt)), into the tab named after the project (create it if missing). One section, newest first. The weekly routine moves it to git.

**3 Target map and duplicates.** Read `references/format.md` (entry format, types, git target map). In the repo, grep for the topic before writing. In the doc, scan your tab and the headings of other tabs. Duplicates are cheaper than gaps: if unsure, write and mark "možná duplicita s <title>".

**4 Map pass.** Conversation titles, dates and summaries only, no full transcripts yet. Output: a timeline (what happened when) and the artifact links each chat produced. This is how you find the project's artifacts, since artifact lists are not filterable by project.

**5 Inventory.** Sources are not only what sits in the project: include everything the project's docs, logs, prompts and chats point to (design files, Drive, Notion, Docs, artifacts, links). Grep the logs and prompts for file keys, URLs and tool names (figma.com, fileKey, docs.google, notion, artifact/) and add each hit. List every source with name, type, date, link and a decision (číst celé / jen odkaz / přeskočit, why). Say which artifacts you matched only by name and date. Show the inventory to Kuba before reading when he is present; when unattended, write it as the first entry.

**6 Read and write.** Order and how to read each source type: `references/zdroje.md`. Write entries per `references/format.md`.

**7 Targeted transcripts.** For every entry that claims approval, and every place the map shows a decision or a correction, open the transcript at that point (search inside the chat, read at its page_token). Kuba's short corrections ("meh", "hloupě přepsal", "ne takhle") are the best source of [past] and [best practice]. Do not read whole transcripts end to end: it burns context before the artifacts.

**8 Check.** Search everything you wrote for em and en dashes, client names, prices, people. Flag artifacts that are shared publicly. Fix typos in long entries.

**9 Report** in Czech, max 8 lines: entries by type, the 3 most valuable (one line each), what is risky (public links, ownership, open rules), what you could not read and why, what would make the next harvest easier. If context runs low, stop at a batch boundary and list what is left.

## References
| Task | File |
|---|---|
| Entry format, types, git target map, example entry | `references/format.md` |
| Source order, reading artifacts, canvases, comments, conversations | `references/zdroje.md` |
| Test inputs | `tests.md` |

## Gotchas
- First runs read mostly chat summaries and skipped the richest sources (skills, feedback docs, audits, creative profile); Kuba had to say "přečti ten dokument a artefakty". The fix is not "chats last" but "summaries are only a map": primary sources in full, transcripts at decisions.
- A conclusion copied from an old chat ("canvas images cannot be read") was false. Try it.
- Two harvests writing into one doc at once shifted revisions and created duplicates. One tab per project, re-read before each batch.
- Git target paths guessed without the repo tree overlapped (`knowledge/branding/` vs `standards/`). Use the map in `references/format.md`.
- Section choice was unclear (three sections or one). One section per tab, type is in the heading.
- A brand manual harvest read only the logs about a Figma file the project named in nearly every doc, plus its page list and comments; Kuba: "nezapomeň na figmu". Every file the sources point to goes into the inventory and gets read.
