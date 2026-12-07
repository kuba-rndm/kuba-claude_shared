# Sources: order and how to read them

0. **Map pass (light, first)**: conversation titles, dates, summaries; timeline and chat → artifact links. No full transcripts yet.
1. **Skills built in the project**: SKILL.md, CHANGELOG, every reference in full. They already hold lessons from corrections.
2. **Working docs and artifacts**: feedback docs ("skills feedback"), logs and work notes, audits, profiles, final outputs. Read docs in full, not by outline. Compare versions (v1 raw vs edited): the difference shows what the tool cannot do.
3. **Comments**: long threads (5+ comments) and threads on key slides or decisions.
4. **Project instructions and knowledge files.** Include the project's own logs and state notes (decision logs, "state" and "addendum" notes): where two disagree, the newer one says which is right.
4b. **External files the sources point to**, often a Figma file (see the Figma section below): logs say why, the file shows what was kept, dropped and is still open. Read the file itself; a lesson taken only from a log about the file says so.
5. **Targeted transcripts (last)**: only at decisions, corrections and claimed approvals. Search by topic (prompt, skill, workflow, chyba, pravidlo, nápad, šablona, checklist, rozhodnutí, "meh", "ne takhle"), open the hit with read_conversation at its page_token. A summary is a lead; confirm approval in the transcript or the artifact.

## Artifacts
- List with the artifact tool (list_artifacts, paged; query by project or client name). Not filterable by project: match by name, date and links found in the project's conversations. Say which were guesses.
- Typed artifacts (Docs, Slides, Sheets): read with their own tools (Docs: read the tab node; large results go to a file, slice it with python).
- **Design canvases are readable** (tested 25. 11. 2026): `list_files`, then `read_file` with `paths` for `project/*.dc.html` (boards as HTML with inline styles) and `canvas.json` (board names, notes, order). Uploaded images: `list_assets`, `read_asset` (artifacts the user owns).
- To see a canvas: strip `<x-dc>`, `<helmet>` and scripts, render each board at its size in headless Chrome (Playwright), build a contact sheet (PIL), look at it. Google Fonts are blocked in the sandbox: layout and colours are right, line breaks are not.
- Hand-built HTML artifacts: read_artifact.
- Flag any artifact shared publicly.

## Figma (frequent, not always)
- Find file keys in logs, prompts and chats. `create_session`, then `get_metadata` without nodeId for the page list: names show versions (official, edits, archive, export).
- Never `get_metadata` on a whole big page. Dump texts with a read-only `use_figma` script (visible TEXT per frame, top to bottom, with node id) into a file and search it.
- Read in this order: sections named "replaced / archived / taken out <date>" (what was dropped and when), red notes under slides and owner markers (open points and reasons; check their date, notes go stale faster than slides), loose drafts next to the decks (alternatives not taken), the current decks against the log's last state.
- Comments: `get_comments` (often colleagues: generalize, no names).
- Screenshots (`get_screenshot`, maxDimension 800 to 1500) to check claims and see before/after; a few per call, the cloud MCP is rate-limited.
- Read only: never edit, move or rename anything in the file during a harvest.
- In the report say how deep you went (pages, sections, slides, screenshots).

## Single conversation
The transcript is in context: walk it from the start, mark every correction by Kuba, every approved output, every prompt that worked. Then read every artifact created or edited in it (above).

## When something cannot be read
Try once with the right tool, then list it under "co se nepovedlo přečíst" with the reason. Never write a lesson about something you did not read.
