---
name: "designing-visuals"
description: "Visual craft for brand work in any medium: typography, colour, layout, imagery, motion and a scored self-critique, so posters, packs, posts, decks, boards and websites look designed, not generated. Use before building or changing any web page, landing, hub, dashboard or UI: it holds the calm or rich register choice and the web pre-flight gate (directions first, one screen, image sizing, render at 1440, 1024 and 390 with a check script)."
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Designing visuals

The execution layer. `brand-studio` decides what the brand says and what the idea is; this skill makes the thing look made by a good studio. If the strategy or the idea sentence is missing, get it from `brand-studio` first, or write it in one line and state it.

Respond in the user's language (Czech by default). Never use the em dash character.

Rules here come from a 2026 study of 247 award gallery sites (Awwwards, One Page Love; MIT licensed taste-skill by Leonxlnx) plus Kuba's own decisions. Numbers in brackets are "top sites vs weak sites". They describe the web but hold for any flat composition: a poster, a pack front and a slide are screens too.

## Quality bar
Kuba's bar for work is `kuba-claude/standards/kvalita-prace.md`: pick explore or deliver by phase, understand the goal, check delivered work concretely before showing, offer one variant as your own pick, learn from every comment. Long or looping work runs per `kuba-claude/workflows/smycka-na-projektu.md`.

## Pick the register first (calm or rich)

The award-site numbers below (37 images, bigger type, fill the page) describe **showcase** work. They are wrong for the other half of Kuba's work. Decide which one this is before anything else:

| | Calm | Rich |
|---|---|---|
| What | page for strangers (git, pohádka hub, onboarding), Kuba's own tools and dashboards, forms, questionnaires | brand showcase, client campaign site, portfolio, one-reader presentation (an application site) |
| Looks like | Apple: one screen on a MacBook, one action, few words, one visual, lots of air, compact block centred on big monitors | editorial, collage, moving parts, many real pictures, content to the edges |
| System | Kuba × Claude design system for his own things (white, Inter, no mono, no caps, the wheel); the client's brand otherwise | the brand's system plus the rules below |
| Failure | "pushni design" read as more content, collage, more cards | thin, empty page with good manners |

Unsure: calm for anything a stranger opens first; rich only when the brief is to impress.

## Web pages: pre-flight (gate before showing anything)

Seven checks, each one a mistake that already cost a round (9. 12. 2026, skritek and git pages). Do them in order; a "no" stops the build.

1. **Directions before code.** New page or new section: 3 clearly different directions on a Design canvas first, build only the chosen one, even when a parent session's brief says "build". Exception: a direction is already approved and this is a tuning round (`standards/spoluprace-s-kubou.md` point 1).
2. **Kuba's words decide the form.** Write one sentence of the form he described and check the render against it ("separate objects with labels around" is a callout drawing, not a node graph with lines; "figures around the link" are cut-outs without background, not framed thumbnails). An ambiguous word (bento, mapa, koláž): show both readings or ask once.
3. **One screen at real heights** (calm register): whole page in 1440 × 790 and 1280 × 720; no inner scroll areas, ever: the page scrolls, not a box inside it.
4. **Images:** never set width and height that change the ratio (use one dimension, `aspect-ratio` or `object-fit: cover` with a chosen crop); figures and characters as cut-outs standing on the ground, no frame, card or border unless asked; **each picture once per page** (no repeat in hero and card); source at least 1.5× the shown size.
5. **Attached things stay attached.** A mark that belongs to a word (the wheel after the title, an icon before a label, a caption under a picture) sits at word-space distance from it and moves with it at every width; measure the gap.
6. **Render at 1440, 1024 and 390** (resize_window, reload), run `kuba-claude/scripts/web-preflight.js` in the browser (javascript_tool) at each width and fix every fail line: stretched or blurry images, the same image twice, inner scroll, horizontal scroll, more than 4 left edges, more than 5 font sizes or sizes closer than 1.15×, no heading or action on the first screen.
7. **Look as Kuba would:** screenshot at 1440, then the one-second test and "would Apple ship this?". "It renders without overflow" is not a design check.

## The run

0. **Where it lives: a Claude Design canvas, always.** Explorations and visual options go into an artifact made from the Design type (Artifact tool `action: "quickstart"` with `intent: "design"`, then create from the `type_url` it names), one artboard per option at the real format. Never a plain HTML artifact because it is faster to write. Plain HTML only when quickstart shows no Design type, and say so in one line. When you brief a subagent for visual work, write this into its brief; a brief that says "publish an artifact" produced plain pages twice (klient A car wrap, klient C, 2. 12. 2026). Photoreal mockups (Figma `generate_image`, Gemini via `nano-banana`) come after Kuba approves a layout.
1. **Collect the real stuff.** Format and size, the idea sentence, the brand's fixed rules (palette, type, logo), and above all what imagery truly exists. Do not plan around pictures you do not have.
2. **Write the words first.** Headline, one supporting line, the full content. Design follows copy, not the other way round.
3. **Set the system** (type, colour, grid) as named roles before placing anything.
4. **Compose** one dominant thing per screen, page or face.
5. **Render, look, critique, fix.** Up to three rounds (see Critique). Never show a visual you have not looked at.

## House rules

- **Substance before restraint** (rich register; calm pages get substance from one strong visual and one sentence, not from more blocks). Removing clichés is half the job. A page without tells and without content is empty with good manners. In blind tests a richer page with some tells beat a clean thin one every time. Fill with: bigger type, whole fields of colour, real pictures, complete information.
- **One dominant element per screen.** Squint: the composition should reduce to two or three masses of clearly different size.
- **One spacing unit and scale.** Unit 8 (4 for type and small details), steps at least 25% apart. Web: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192 px; print: multiples of the body leading. Every gap on the render is a scale value; 13, 18 and 22 px side by side is a defect. Depth on composition, grids, Gestalt and proportion: `kuba-claude/knowledge/remeslo/kompozice-a-layout.md`.
- **The idea reaches the last pixel.** Back of pack, footer, pricing, the last slide. A great first screen followed by stock blocks is the most common failure at every quality level.
- **Mono labels, index numbers (01/02) and thin rules are allowed** in client and brand work (Kuba's own design system Kuba × Claude bans mono and caps; thin rules stay) and are more common on top sites (mono 44% vs 24%, numbering 38% vs 21%), but only as structure (data, sequence, a real grid), never as decoration. Three or more tiny tracked uppercase captions scattered around is a tell (16% vs 57%). An eyebrow (thin rule plus caps plus wide tracking) above every heading is a tell; one per piece at most, and only when it says something the heading does not.
- **These are defaults; an established brand wins.** When the brand already has a system (manual, brand kit, decided type, palette, grid, motion, `docs/decisions/`), follow it exactly, even where it breaks a rule here (a "banned" colour, a face on the AI-default list, centred layouts). Do not quietly "fix" it. At most: flag the places worth improving in one line each with the reason, and when it helps, show a variant next to the on-brand version, clearly labelled, never instead of it. The defaults fill only what the brand does not decide. Kuba's own artifacts, dashboards and pages about his system are a brand too: the design system Kuba × Claude ((soukromý artefakt), `project/README.md`: white, Inter 700 titles, the wheel after the title, no mono, caps, pills or coloured text).
- **Directed moves.** Bolder, quieter, distill, polish, delight, push: each touches only the named target and leaves everything else unchanged; what each one changes is in `references/impeccable.md` (also open direction rounds, audit additions and named failure patterns).
- **Diagrams** (positioning map, brand architecture, journey, swimlane, steps, pyramid): read `references/diagrams.md` first; client tokens only, accent on 1 to 2 elements, max 9 nodes.
- **Other media.** Before motion, 3D, painting or another medium in depth, read its note in `kuba-claude/knowledge/remeslo/`; for a ready look start from `knowledge/remeslo/smery/` and the gallery `knowledge/remeslo/galerie-ilustraci.md`.
- **Curated looks are a pool, not a menu.** When offering directions, at most half come from `smery/` or the gallery; always add at least one new direction derived from the brief and the client's material (Kuba, 30. 11. 2026).

## Typography

**Scale: few sizes, far apart.** Strong work uses two or three sizes with nothing between; five is the ceiling. Nine sizes that are almost the same reads as mush.

| Role | Web (clamp) | Print / slide guide |
|---|---|---|
| small (captions, legal) | 13 to 14 px | 6 to 8 pt |
| body | 17 to 19 px | 8 to 11 pt |
| lead (supporting line) | 20 to 26 px | 1.4x body |
| head (section) | 32 to 64 px | 3x body |
| display | set by the composition: 5 to 24 vw | 6x body or more |

- Display at least **4x body** (top sites median 4.7, weak 4.0). Strong work pushes the extremes: largest type on top sites 8.4 vw median, weak 5.0 vw.
- **Big type does not need to be bold.** Half of the strong heroes are regular weight. Hierarchy by scale, not weight. When in doubt: bigger before bolder.
- **Display setting:** leading 0.85 to 1.05, tracking -0.02 to -0.05 em (tighter as it grows for faces without optical sizes; faces with a display optical size follow their own tracking table; all caps 0 to +0.03 em, leading about 0.9), balanced line breaks, authored breaks (no orphan word, no split phrase), optical left alignment (pull round or diagonal first letters left by about 0.05 em). Align optically, not by bounding boxes: measure from cap height and baseline, round and pointed shapes overshoot about 1 to 3%, logos and irregular marks centre on their visual mass. Check descender and accent collisions below leading 1.0, especially with Czech diacritics.
- **Text setting:** measure 45 to 75 characters, leading 1.45 to 1.6 on screen (print 1.2 to 1.45; wider measure needs more, larger size less), never justified, never centred beyond three lines. Secondary text is the same face in a softer ink, not lighter weight, not under 13 px / 7 pt (brand and web work; dense app UI follows the platform type scale). Text blocks, pairing models, typeface kinds, free libraries and foundries: `knowledge/remeslo/typografie.md`.
- **One family or two**, each with one job, never swapped, never two faces in one headline. A third of strong sites use one family. Italic only for titles and real emphasis. No third face for labels.
- Deeper type decisions (choosing a brand face, pairing, Czech typesetting, manuals): `kuba-claude/knowledge/remeslo/typografie.md`.
- **AI-default faces** (Fraunces, Playfair, Cormorant, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, DM Sans, DM Serif, Outfit, Plus Jakarta, Instrument Sans and Serif, Lora, Crimson, Inter as display) need a reason no other face meets; a subject association (books want a serif, tech wants a mono) is not one.
- **Details:** tabular figures for prices, tables and dates; real quotes, apostrophes and ellipsis (Czech „uvozovky“); no hyphenation in headings; space above a heading at least twice the space below; nothing changes weight on hover.
- **One hierarchy recipe everywhere** (bold or full-colour heading over grey body, on every block) is a tell; build hierarchy from scale, position and fields, and vary it between sections.
- Never: text shadow, outline stroke or gradient fill on type. One word of a headline styled differently (italic, colour, pill) is a tell.

## Colour

Name the roles before colouring: **ground, surface** (one tone step from ground), **ink, muted, accent, accent-ink**, plus **fields** if sections change colour. Every colour in the work is one of these. A raw hex in one component is a second palette starting.

- **Pick a strategy before colours:** restrained (the default below), committed (one saturated colour on 30 to 60% of the surface, as fields), full palette (three or four roles) or drenched. Choose light or dark from one sentence of physical scene (who, where, what light), never by category.
- **Proportion:** ground 70 to 90%, ink for text and maybe one inverted section, **accent under 5%** of any screen, on the action and at most one other recurring thing. The accent is not for headlines, icons or bullets. A headline is ink.
- **Colour from the client's material**: product, pack, street, landscape, building. Never an invented palette.
- **Fields** (a section changing the whole ground) are the strongest colour move and replace dividers, cards and decoration at once. Fields meet edge to edge, each has its own ink, neighbours differ in lightness not only hue. Top sites change ground between sections more often.
- **Surfaces by tone, not lines or shadows.** One tone step is enough; no panel inside a panel. A 4 px or thicker bar is a graphic element; a 1 px box around everything is not.
- **Dark grounds:** a deep tinted tone, soft light ink (not #fff on #000 unless that is the idea), lighter weights, depth from a lighter surface, never glow.
- **Contrast:** body 4.5:1, display 3:1. Check text over photographs by eye.
- **Neutral buttons are normal** (52% of sites). A coloured button is a choice.
- **Banned families:** violet or indigo gradients (first wave AI look); **cream ground plus terracotta, rust or clay accent** (the 2026 AI house look: 1 site in 246 had a terracotta button). Warmth comes from a low-chroma stone or putty ground, a deep green, brown or oxblood ink, photographs, or one full warm field used flat and with conviction. Warmth is not beige. Other AI clusters: near-black with one neon and a glow; hairlines with italic display serif and tiny tracked mono; flat saturated ink with black boxes and hard offset shadows. If the look can be guessed from the category alone, rework.
- Gradients: only a neutral scrim behind text on a photo (22% vs 52% use gradient fills; gradient text 2% vs 13%).

## Layout

- **Tight margins, content to the edges** (rich register). On web 16 to 32 px; the centred 1200 px box is the frame of stock pages. Calm pages are the exception: a compact block centred horizontally and vertically, so a 1920 or 2560 monitor shows the same composition with more air, never stretched blocks. On print, margins as a fixed proportion of the short edge. One pair of margins and one grid for the whole piece; never draw the grid.
- **Derive the grid before placing anything:** margins as a share of the short edge, columns from the narrowest content that must work (a 45 to 75 character column, the smallest image), gutter one body line or one scale step; in multi-column print, field heights in whole body lines on one baseline grid.
- **Anchor lines.** Pick two or three vertical lines (a third across, 42%, the midpoint) and hang every text block from them. Six different left edges means nothing was decided.
- **Proximity by ratio:** the gap between groups is at least twice the largest gap inside any group (practice, on Kubovy's relative-distance law). Inner never exceeds outer: padding inside a container is no larger than the space around it. Add a box, rule or field only where spacing alone cannot separate groups.
- **Long-form print** (book, report, manual) starts margins from Van de Graaf (inner:top:outer:bottom 2:3:4:6); posters, packs and web keep tight margins.
- **Format families:** A-sizes keep one composition and change scale (√2); every other ratio (1:1, 4:5, 9:16, 16:9, pack faces) is recomposed from the same roles (dominant, anchor corner, void, reading order). In 9:16 keep text and logo out of the top 14%, bottom 35% and 6% each side (Meta figures, check in Ads Manager).
- **Golden ratio and thirds are not evidence;** never justify a layout with them. A single centred element sits slightly above the geometric centre (about 2 to 5% of the height).
- **Text-heavy pages are built for layer-cake scanning:** informative subheads every few paragraphs, the first words of paragraphs and bullets carry the meaning. A wall of text that forces an F-pattern is a defect.
- **Off-centre beats centred.** A centred statement with media below is the weak sites' signature (7% vs 24%). Centre only as a decision: one axis, wide empty flanks, one element. Alternatives: text in the left third and body far right on one baseline; two short texts at opposite ends of one line; text docked in corners with the middle given to the picture; long copy as rows (heading left third, body right two thirds).
- **Empty space is placed**, not left over. Decide where the void is and keep it clean. Gap between sections clearly larger than any gap inside one. When it looks empty, make the main thing bigger or cut, do not add.
- **Filled because empty:** tags, chips, stat numbers, mini cards and footers added to occupy space are slop even when each looks neat; every element must carry content the reader needs.
- **A series is one system:** posts, slides or ads in one set share grid, type roles, palette and image treatment; vary the arrangement, never the brand. Each post looking like a different brand is a tell.
- **Vary the arrangement.** Write one word per section or page (split, list, full-bleed, statement, grid, table, strip). The same word twice in a row or three times total is the template showing. Repetition only for real archives (menu, schedule, work index). Alternate dense and empty, image and type, light and dark.
- **Break the system once,** on purpose: one centred line, one inverted section, one image at a different scale. The exception makes the rule visible.
- **Endings are designed scenes:** the name at full width, the opening inverted, one quiet line, the one contact fact as a headline. Link-column footers only ever appeared as criticism.
- **Navigation is small furniture:** wordmark, three to five text links, one action, no bar or pill. Never on top of content.
- **The phone is a second composition:** own crops, own line breaks, one dominant thing on the first screen, 16 to 20 px margins, 44 px touch targets.
- **First screen says what it is and offers the action.** The best sites often forget this; do not copy that.
- **Short is fine.** A quarter of strong sites are one or two screens. Every section must carry a claim; cut the ones that do not.

## Imagery

**Strong work shows, weak work tells:** median 37 images on top pages vs 5 on weak ones; one piece of media covers half or more of the first screen on 68% of top sites vs 48% of weak.

Order of preference:

1. **The client's own** pictures: product, place, people, work. Ordinary photos of the real thing beat beautiful photos of something else.
2. **Generated**, if an image tool exists: write the prompt as a photographer's brief (subject, angle, light, background, ratio, "no text"). Make the hero first and match the rest to its light. For product truth follow `brand-studio` (no fake proof).
3. **Real pictures of the client's world from open collections**: Wikimedia Commons, Openverse, the Met, Art Institute of Chicago, national archives. Search the subject inventory, not the category: the street in old postcards, a map of the district, the material up close, the trade in engravings, a museum object of its kind. Only licences allowing commercial use (public domain, CC0, CC BY, CC BY-SA), credited. Honest means nobody could take it for the client's own product, room, dish or team.
4. **Draw the subject itself**, when no honest picture exists (see below).
5. **Type and colour alone**, done on purpose: one statement at 10 to 14 vw, numerals at display size, a full field, a two-field split. Pure typographic sites score as well as the average (7.5 vs 7.2).

**Cropping and placing:** a small set of ratios (for example 4:5, 16:10, 1:1) and nothing else; go large (full width or half width full height beats six small ones); crop with intent: subject clearly centred (static, frontal) or clearly off-centre against the text side, never slightly off, a sideways face or object looking into the frame with room in front; let images touch edges; square corners (73% of sites) unless the motif says otherwise, one radius for all if rounded; no frames, shadows or device mock-ups; at most one overlap per screen. Never distort: the rendered ratio equals the file's ratio or the crop is deliberate (`object-fit: cover`). Each picture appears once per page. Characters, figures and objects that stand in the layout are cut-outs on the page ground, not thumbnails in boxes; three framed thumbnails in a row is the stock card grid.

**One treatment for every image:** untouched (default), all greyscale, multiply onto a flat field, or darkened for a dark ground. Not treatments: colour washes, duotone overlays, blur, fake grain, vignettes, tilted polaroids. Never generic filler backgrounds (dot grids, squares, crosses, graph paper) used only to fill a ground; a pattern must come from the client's material.

**Text over photos:** only on a calm region; otherwise move the text. The only allowed overlay is a neutral scrim (black or ink, 40 to 55%) over the text area.

**Showing software:** a real fragment of the interface at true size with believable content, cropped to the point. Grey bars instead of text are worse than no image. No laptop frames.

**Drawing the subject** (when nothing honest can be photographed or found):
- Draw the client's own things (the three legs of the stool, the enamel sign, the stove pipe, the street plan), not decoration. If you cannot say what it depicts, cut it.
- One graphic language for everything: flat filled shapes, one stroke weight or none, one curve vocabulary, real palette colours at full strength, never grey.
- **Three levels of detail:** big shapes that read at a glance, middle shapes that describe (handle, window frame, step), small details that reward a second look (maker's mark, house number, chipped tile, a bird on the roof). Light as flat tone steps, not gradients. Simple drawings were called "basic" every time.
- Too-perfect generic illustration (even lines, stock proportions, no hand or point of view) reads as generated; give the drawing one deliberate quirk of the hand or the material. Painted or printed looks: `knowledge/remeslo/malba-a-tradicni-media.md`.
- Draw large and let the motif return at other scales.
- Say plainly that drawings stand in for photography when someone could take them as real.
- Never: gradient 3D blobs, isometric clip art, people-at-laptops line art, floating abstract shapes, icons in squares.

## Motion (web, video, animated posts)

A web page that does not move reads as a mock-up; one that moves everything reads as a template.

- **One signature moment**, chosen by subject: masked headline rising, image opening like a shutter from 1.12 scale, giant wordmark scaling with scroll, pinned heading with items passing, text index with image preview on hover (portfolios), slow crossfade of 3 to 4 photos (restaurants, places), colour by chapter, curtain footer. If the move says nothing about the subject, cut it.
- **Section entrances choreographed per section**, in reading order, staggered 60 to 90 ms, rising 16 to 32 px, once. A list arrives row by row, a picture opens from a mask, a figure counts once.
- **Feedback under the hand:** press, hover, menus opening from where clicked.
- **One moving picture** (a muted loop with a poster frame, or a slow drift on a large photo).
- **Durations by consequence:** 100 to 150 ms feedback, 150 to 300 ms state change, 300 to 500 ms layout or scene change, 500 to 800 ms one authored entrance; exits faster than entrances; arrivals decelerate (cubic-bezier(0.16, 1, 0.3, 1) is the energetic default; calm or luxury brands use softer curves). Curves, springs, stagger and tempo per brand personality: `knowledge/remeslo/motion.md` 3a to 3j. Depth for brand motion, video and logo animation: `knowledge/remeslo/motion.md`.
- Reduced motion means fewer and gentler, not none: the reduced state is the finished state (exact rule: `kuba-claude/knowledge/remeslo/motion.md` §6). Animate transform, opacity, clip-path only. No scroll hijacking, no custom cursor, no smooth-scroll library.
- Tells: the same fade-up on every block, a dozen staggered hero entrances, hover lift on every card, bounce easing (unless bounce is the brand's deliberate behaviour), pulsing dots, shimmering text, rotating badges, reveals that fail and leave blank bands.

## Copy on the visual

- Headline: about 5 words, about 32 characters, **two lines or fewer at every size**. Shapes that work: the name, what it is with one specific word, a claim a competitor could not sign, an instruction verb-first, the place or the moment.
- Avoid: the mad-lib ("The AI-powered platform for modern teams"), the tricolon ("Fast. Simple. Secure."), the correction ("not just X"), "reimagined", "Welcome to", "Meet", unasked questions, "Name: description" headlines, the keyword row with separators ("Slovo · slovo · slovo").
- Buttons named for what they do, never "Get started" or "Learn more".
- Proof is never invented: no logos, quotes, star rows or "10,000+ teams" that are not real.

## Critique (run on the render, never on the code or your intentions)

Look at the actual image at full size and at phone size. Do each pass separately:

1. **One second:** glance away. One answer (a word, an image, an object)? "A website" or "a poster" means no focal point.
2. **Squint:** two or three masses of clearly different size?
3. **Cover the logo:** could this belong to a competitor? Then the idea is missing. Does the idea reach the last section, the back, the footer?
4. **Edges:** count the distinct left edges. Two or three, reused.
5. **Space:** related close, unrelated far; any hole (accidental) vs rest (decided)? Measure at least five gaps against the scale and the 2x proximity ratio.
6. **Type:** display at least 3 to 4x body? More than five sizes? Orphans? Measure over 75?
7. **Colour:** name the proportions. Is the accent in more than two places?
8. **Images:** enough real pictures, doing a job, shared ratios, one light, one treatment? Any grey box or fake screen?
9. **Sameness:** one word per section. Repeats?
10. **Phone / small size:** its own composition, or the big one squeezed?
11. **Fullness:** is each screen a composed poster, or a narrow column with dead ground? Could it pass for a wireframe?
12. **Substance:** is all the requested information there, readable, with a real action on the first screen?
13. **Collisions:** anything over a headline or button, anything off the edge?
14. **Competitor and live thing:** does the idea survive the nearest competitor's name? What can people do or see differently each time?
15. **Skeleton and memory:** strip the copy, does the structure still say what this is? What would someone describe an hour after one look? A mood means the concept has not committed. Flat vector where the idea promises paint, print or texture, faked physicality (bevels, embossing), or a ground drifting toward cream or slate is a material miss.
16. **Balance:** flip the render horizontally and vertically. If a flipped version tips, or one quadrant holds all the mass with no counterweight (a void, a small dense element, a colour), fix it.
17. **Reading order:** on the blurred render number where the eye goes 1, 2, 3. It must match the intended order (for example image, headline, action), with exactly one element at 1.

**Score like a juror** (1 to 10 each): design 40%, usability 30%, creativity 20%, content 10%. Real Awwwards Sites of the Day land around 7.5 to 8.0. If your first score of your own work is 9, score it again as someone who did not make it.

**Caps** (override the arithmetic):
- headline over two lines, decorative gradient, shadow on a resting element, scattered tiny tracked captions: overall max 6.5
- could belong to a competitor: creativity max 6
- fewer than four real pictures where pictures belong: design max 6.5
- any placeholder (grey box, lorem, "image here"): content max 5
- two or more mostly empty screens, or small grey running text: design max 6.5
- a requested section missing or reduced to a few words: content max 6
- anything covering a headline: usability max 6

**Write it down:**
```
ROUND n
Seen in one second:
Idea (one sentence):
Live thing:
Layout word per section:
Scores: design _ · usability _ · creativity _ · content _ → overall _
Caps applied:
Top three problems, most visible first, each with where it shows and the fix:
```
Name problems like a designer to a colleague ("the paragraph starts 40 px left of the headline edge"), never "could be more polished".

Critique from a fresh context with no build history. After fixes, score each earlier problem resolved, partial or unresolved from the new render; your account of the edit is not evidence, and partial never counts as done.

**Fix in this order** (later steps cannot rescue earlier ones): idea, hierarchy, composition, typography, imagery, colour, detail, motion. When removing something leaves a gap, close it or enlarge what remains; never refill with an ornament.

**Stop** after three rounds, or earlier when no problem a stranger would notice remains. If still under 7.5, say so with the remaining problems. Do not round up.

## Gotchas

- "Warm it up" is not a fix: cream plus terracotta is the AI default. Take warmth from the material or a real photo.
- Removing ornaments without adding substance produces a thin page that loses to a busy one.
- Simple vector drawings read as "basic". Three levels of detail or no drawing.
- A random direction that does not suit the subject was the commonest cause of a weak result. Choose by the subject inventory, not by what is familiar.