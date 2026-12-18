---
name: making-presentations
description: Builds any presentation for Kuba or his clients (exploration and direction choice, identity round, strategy or pitch, survey results, internal overview, workshop, offer) from reader and argument to an outline, built slides, a scored taste check, an automatic hygiene script and a clean export, and runs comment rounds on a live deck without missing a thread. Use for prezentace, prezka, deck, slidy, přehledová prezka, pitch, výběr směrů, výsledky průzkumu, zapracuj komentáře v decku, Claude Slides, export do PDF nebo PPTX. Offer decks built from numbers go on to building-offer-decks.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Making presentations

Presentations are Kuba's key output. The bar is a creative director's: the story decides, the work
is shown big and comparable, the basics are never his to comment on. Talk Czech to Kuba, slides in
the audience's language, no em or en dashes. Client rules and decisions in the client repo, and a
client's own brand system (eyebrows, separators, type), win over this skill.
The rules are strong defaults from real decks and research, not a script: when the deck's
context says otherwise, follow the context and say why in one line.

| Task | Read |
|---|---|
| Any new deck or a restructure | `references/narrative.md` (method, spine and pacing, outline per type, sync, pairs, outline checks) |
| Building slides | `references/layouts.md` (grid, type scale, rules for every slide, named layouts) |
| Tool, source in git, images, render, export | `references/pipeline.md` |
| Showing work, judging it, any comment round | `references/quality.md` (taste bar, pairs, ledger protocol) |
| Offer from confirmed numbers | skill `building-offer-decks` (this skill still owns steps 4 to 7) |
| Status facts for an overview deck | the client repo: `docs/stav.md` or `CLAUDE.md` Current phase, `docs/decisions/`, the project LOG |
| Charts | skill `dataviz` |

## Checklist (copy it into the work)
```
- [ ] 1 Pin down: type, mode, reader and decision, length, tool
- [ ] 2 Argument and outline (claim + what the reader decides, per slide) sent to Kuba
- [ ] 3 Source in git, built from named layouts
- [ ] 4 kontrola-slidu.py clean (+ nahled.py for offers)
- [ ] 5 Contact sheet looked at; fresh-agent scored critique; chain test
- [ ] 6 Comment round: ledger, propagation, audit agent
- [ ] 7 Export clean, version id logged, nothing sent without Kuba's yes
```

## 1. Pin the deck down (before any slide)
- **Type:** exploration and direction choice, identity first round, identity presentation of
  finished directions, strategy or pitch, survey results, internal overview, workshop, offer. A
  hybrid takes the spine of the type that carries the decision (strategy built on a survey:
  strategy spine, findings become its proof section). Offer from confirmed numbers: `building-offer-decks`.
- **Mode:** presented (someone talks over it) or read (sent, forwarded, read alone). Mode sets
  density and type size (`layouts.md` 1): presented body 28 to 32 px at 1920, read body 22 to
  24 px (20 the floor). A read deck answers the reader's questions without a speaker.
- **Reader and decision:** who opens it, in which tool, to decide what. One sentence.
- **Length:** sales or offer 12 to 15 visible slides; read decks 12 to 18; presented decks about
  1 slide per 1 to 2 minutes. Hidden archive slides do not count.
- **Tool:** decision table in `pipeline.md` 1 (Claude Slides artifact by default).

## 2. Story first (`narrative.md`)
- One-line argument of the whole deck, then the outline as a checklist to Kuba before building:
  one line per slide, headline as a claim plus what the reader decides or learns there. No layout
  until the headlines alone carry the argument (ghost deck).
- **Spine:** scene first, by slide 3 the answer and the ask (an exploration keeps the answer open
  and states the question and the comparison rule instead), every slide linked by "proto" or
  "jenže", one value turned per section, a breather after 3 to 5 dense slides, the peak late, the
  last visible slide is the decision (`narrative.md` 8). Run the outline checks (`narrative.md` 5).
- **Comparability:** every concept on the same applications, in the same order, on the same
  skeleton. Two different concepts never share a slide; variants of one thing (one interior, one
  application) go together on one slide with a caption of the difference.
- **Cut test:** for every slide, what is lost if it goes; nothing lost means cut or merge. No two
  slides answer the same question. An overview grid shows new things or a true summary, not a
  replay.
- **Decision slide** ("co dnes rozhodneme") when the deck asks for a choice: every decision as a
  numbered tile with its options, matching the questionnaire. A recommended answer only as a marked
  hypothesis and only if Kuba wants it in this deck (ask once; the kavárna slide showed options only).
- **Sync:** one list is the source for decisions, counts, numbering and names across deck,
  questionnaire, doc and mail; grep every output against it.
- Opening: short intro plus contents by sections, or starting points (3 to 6); a questionnaire
  link already on the intro when there is one. End: overview,
  links to the other outputs as buttons (the deck is the hub), "Archiv" with hidden slides. Never
  delete a rejected slide, hide it.

## 3. Build
- Source in git, the artifact is the published copy (`pipeline.md` 2). Read the Slides type's own
  instructions before the first build.
- Layouts only from `layouts.md`; a set alternates two or three of them on one grid.
- A slide Kuba built himself is the template for every slide of its kind: start from it, never a
  parallel layout of your own (`memory/kalibrace.md`, work on the given base; designové studio deck B).
- Kuba's live edits in the deck are never overwritten wholesale or ignored: keep them, align them to
  the other elements (a translate or nudge becomes margin, padding or grid), improving is allowed
  (`quality.md` C8).
- **Register:** the deck as a whole may be rich (dividers in the cover's style, motion, collage,
  full bleed); a slide that shows work stays neutral, white or brand paper, one typeface, so the
  work carries the colour.
- Images as large as the slide allows, true ratio, to the edges or bleed. Two big beat six small.
  Grids: equal heights, headings on one line, small number and caption under each, 5 to 10 px
  gaps. Images, AI routes and compositing: `pipeline.md` 4.
- Text: at most three short blocks; the audience's words, no ad phrases, no rhymes; the concept's
  theme in one or two places, not every line.
- Numbers only verified, one value per quantity everywhere, XY never goes out, models carry a
  visible label and a range.
- Eyebrow only as a section label, never above every heading (unless the client system has it).
- Cover minimal, on brand, says what the audience gets; 3 to 4 cover versions when it is new.
- Never the same visual twice; an illustration shows what is sold or decided.

## 4. Hygiene, automatic (run, do not eyeball)
```
python3 ~/.claude/skills/making-presentations/scripts/kontrola-slidu.py <slides_dir> [--render] [--obrazky map.json] [--povolit-tecku] [--nahled]
```
(`--render` needs Playwright, e.g. `~/.venvs/fve/bin/python`; `--ignoruj-obrazek REGEX` for an
illustration reused on purpose; exit 1 means fix first.)
It blocks on: missing nbsp after one-letter prepositions and between number and unit, straight or
English quotes, em or en dashes, middle dot separators, placeholders left in brackets
([POČET], [CENA], [vlož link]), duplicate images, and with `--render`
overflow, footer zone, distorted images, unequal grid heights and card headings. `--povolit-tecku`
only when the client's brand system uses the middle dot. Offer decks also run
`building-offer-decks/scripts/nahled.py` (slots, values, XY, local paths). Fix every KONTROLA line
before anyone sees the deck. Still by eye: alignment to one left edge, no invented text inside AI
images (read them at full size), public notes (nothing internal, `standards/vystupy-ke-klientovi.md`).

## 5. Taste check before showing (`quality.md` A)
Checks scale with the phase (Kuba, 16. 12.): an early working round is built, run through step 4,
looked at once and shown; the fresh-agent critique and the reader agents come before it goes out.
- Render every slide into a contact sheet (`building-offer-decks/scripts/nahled.py`, any deck, see
  `pipeline.md` 5) and look at all of it, not only new slides.
- Before it goes out: a fresh agent scores the rendered PNGs with the `designing-visuals`
  critique; below the bar, fix first.
- Chain test, theme overuse, optical balance of marks, range of an exploration (directions differ
  in idea, not colour), decent in someone else's interior: pass conditions in `quality.md` A.
- New visuals come as 3 to 5 near-finished options (`memory/kalibrace.md`), never one take;
  tuning an approved one is one version changed in place.
- First version for a client meeting is finished, not raw. Delivered decks get one round of fresh
  reader agents (`workflows/kontrola-agenty.md`).

## 6. Comment rounds (`quality.md` C)
- Read the live version first (never edit from a stale copy), then every thread (artifact, Docs,
  Figma) and write a ledger per round: thread, slide, ask, where changed, reply.
- Apply each change to every output that carries it (deck, Figma, doc, questionnaire, PDF).
- Before "hotovo" an audit subagent checks every ledger line against the live deck.
- Scale the round to the feedback: small notes fixed in place, "basic" gets new options. Never
  bring back a replaced weaker visual.
- Write each taste comment to `memory/kalibrace-signaly.md`.

## 7. Export and handover (`pipeline.md` 6)
- Out goes a clean copy without notes, or a PDF (fonts embedded, links clickable, hidden slides
  out, size sane for mail); PPTX when the client edits.
- Log the published version id in the project LOG after every publish.
- "Pracovní verze" and date on the cover until the open list is empty.
- Check the artifact's sharing before any link leaves; nothing goes outside without Kuba's yes.

## Offer builder in an app
This skill is the base of an offer-builder app: job data in,
an offer deck out. Keep the split: `scripts/kontrola-slidu.py` and the slot lint of
`building-offer-decks` are the blocking checks the app runs, the outline per type and the layouts are
its templates, the taste and comment rules stay with a person or a reviewer agent. Write the
interface once the app produces its first real offer.

## Gotchas
- Claude Slides drops SVG `scale` (use CSS keyframes) and block-level links (use inline `<a>`);
  a local headless render may show `/_blob` images blank: map them with `--obrazky`.
- A deck that lives only in the artifact has no history: mirror it into git before round two.
- Decisions drift between deck, questionnaire and run sheet (kavárna, 16. 12.): sync from one list.
- Missed comments come back as "zase jsi minul z minula": the audit agent is not optional.
- Research rules carry their mark ([důkaz], [praxe], [provisional]) in the references; a rule
  marked provisional that a real deck confirms or breaks gets its mark changed there, with the deck.
