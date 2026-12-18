# Design and visuals

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Entry page: principles first, then the few documents that cover the topic, then further sources. Read the principles, then only what the task needs; for a larger job run the skill `brief-z-podkladu`.

## Principles
- **Register first.** A page for strangers, a hub or onboarding is calm (like Apple: one MacBook screen, one action, little text, one visual). A presentation for one reader, a brand showcase or a client page is rich (slides, motion, collage, editorial, infographics, in the client's brand). Never plain tables or a plain scrolling page where Kuba expects an experience.
- **Directions by context.** While searching for a direction (new visual, web, app, PDF, UI): 3 to 5 clearly different, nearly finished versions side by side on a Claude Design canvas, even when the brief says "build". While tuning an approved version: work the comment into that version, no new directions; when Kuba or the brief asks for options on specific points, give 2 to 3 variants of those points inside the approved style. Scale boldness to the feedback: an alignment or size note is fixed in place; "basic", "lame" or dissatisfaction gets more experiments, two new directions and more things challenged. A comment about one part (typography, layout) points to where the problem is, but check the rest too.
- **Push past the genre cliché.** At least half of an exploration's directions come from outside the task's genre (technical drawing, receipt, manual, real objects). Before showing, ask of each: does it look like an existing book or brand of the field?
- **Real anchors.** Ask for or find real references in the first round and say what to take from each (colour, rhythm, material, type) and what not. A direction "like brand X" is built from real screenshots, never from memory. Characters and objects in Kuba's briefs are cut-outs without background or frame.
- **Separators.** The middle dot (·) is not a default separator in layouts (it reads as AI slop): default to a slash, a line, or plain spacing, hierarchy and alignment; use a dot only where it truly fits.
- **Iterating:** inside a chosen art direction change only detail, composition and layout; a new style only when he asks. A bold direction is seasoning, not the whole build; a dashboard he likes keeps its look (redesign means information design). Before removing any visual element from something he likes, list what disappears.
- **Format:** design that will be iterated and commented in parts is a Claude Design file; artifacts for Kuba himself follow his design system (`obory/artefakty-a-prehledy.md`).
- **Swiss grid with photos** (calendars, photobooks, posters, decks, any project): one modular grid, few photos per page in deliberately varied sizes and positions that snap to it, type as image; never one composition repeated on every page. Read `knowledge/remeslo/svycarsky-grid-fotokniha.md` and Kuba's reference board `knowledge/remeslo/reference/swiss-plakaty-inspo-2026-12-16.webp` before the first layout (Kuba, 16. 12. 2026: "chci to po tobě v každém projektu").
- **Crops that change the ratio** (a photo or screenshot made square, portrait, a band): compare each with the full original before showing; no faces, heads, kids or the key action cut, set the crop position per image or pick a box that fits the image (Kuba, 16. 12. 2026, calendar and klient z FVE slides).
- **Checks before showing:** web pages and UI render at 1440, 1024 and 390 px and pass the web pre-flight from the skill `designing-visuals` (`scripts/web-preflight.js`); Claude Design canvases with fixed boards render each changed board at its own size and get checked for text overflow, contrast and internal notes left on client boards. Either way, look at the render against the brief and calibration, not only that it renders.
- **Print and production:** before any print or physical job, open the note for it and run its checklist: print data (profile, bleed, safe margin, PDF/X, varnish, foil, die lines) `knowledge/remeslo/tisk-a-predtisk.md`; technique, paper, laser, CNC, wraps, mounting, 3D print `knowledge/remeslo/tiskove-techniky-a-materialy.md`; type size by viewing distance and how much a format holds (billboard, flyer, menus, signage) `knowledge/remeslo/velikost-a-mnozstvi-informaci.md`; packaging `knowledge/remeslo/obalove-materialy.md` §6 and §13. The printer's own template and spec override the defaults.

## Key documents
| Document | Summary |
|---|---|
| skill `designing-visuals` | visual craft for any medium: register choice, 7-point web pre-flight, image rules, scored self-critique |
| skill `brand-studio` | strategy, positioning, naming, identity, art direction, manuals, review of creative work |
| `memory/kalibrace.md` | patterns of what Kuba wants per situation (must-read); signals with quotes in `memory/kalibrace-signaly.md` |
| `knowledge/pasti/vizual-a-znacka.md` | traps that already cost time in visuals, identity, decks, AI images, UI |
| `knowledge/remeslo/README.md` | craft library per medium (layout, typography, photo, illustration, motion, 3D, packaging) and art directions in `smery/` |

## Further sources
| Source | When | Recommendation |
|---|---|---|
| `knowledge/remeslo/kompozice-a-layout.md`, `typografie.md`, `pomery-a-hierarchie.md` | layout and type decisions | read the one section that fits |
| `memory/vkus.md` | taste profile from his boards and bookmarks | for a new direction or an unknown taste call |
| `knowledge/reference/README.md` | portfolios, case studies, AI design tools | when looking for references |
| `knowledge/branding/README.md` | brand science, identity craft, workshops | any brand task, then only the notes it points to |
| `workflows/brand-projekt-faze.md` | phases of a brand project | at the start of a brand project |
| `standards/spoluprace-s-kubou.md` points 2, 3, 6 | genre words, unexplained approval, small systems | when a taste word or approval is unclear |
| skills `nano-banana-prompting`, `ai-video-prompting` | AI image and video prompts | when generating images or video |
| `workflows/figma-manual.md`, `workflows/ai-mockup-v-perspektive.md` | Figma manuals, mockups in perspective | for those specific jobs |
