# Diagrams

Adapted from cathrynlavery/diagram-design (MIT), commit 795eec47fd376e5dda0b9e056a49520060cd2f13. Rules quoted as the source states them are marked (source); everything else is adapted to Kuba's house rules in `SKILL.md`, which win on conflict.

Contents: Draw or not · Restraint rules · Tokens from the client's brand · Types: positioning quadrant, scenario matrix, brand architecture tree, customer journey, swimlane, steps, pyramid and funnel · Build · Self-check · Left out on purpose

## Draw or not

Ask first (source): *would the reader learn more from this than from a well-written paragraph?* If no, do not draw.

- A list of things: table or bullets. If a 3-column table says the same, pick the table (source).
- Attribute-only before/after: table.
- One-shape "diagram": write the sentence.
- Data with real numbers (shares, budgets, trends): a chart, follow the `dataviz` skill if installed, not this file.
- Two types seem useful: pick the dominant axis, never two layout grammars in one figure.
- Over budget (below): split into an overview plus a detail diagram.
- **"A map" or "how it works" for strangers is usually not a node graph.** If Kuba describes separate objects with labels around them, draw exactly that: a few pictured objects (or one drawing) with short callout labels beside them, no connecting lines unless a flow must be read. Circles plus many lines is the default rendition of "system" and reads as clutter (skritek hub, 9. 12. 2026). Pick the form from his words, not from this file's type list.

Before drawing, state the plan in one line: type, output size, and what the budget forces out. In Kuba's sessions do not wait for a reply unless the type choice changes the argument; put the line in the report.

## Restraint rules

These are the source's rules, kept verbatim in substance:

- "The highest-quality move is usually deletion." Every node is a distinct idea; two nodes that always travel together are one node. Every connection carries information; if layout already shows the relationship, remove the line (source).
- **Target density 4/10.** Above 9 nodes it is probably two diagrams (source).
- **Accent on 1 to 2 focal elements per diagram, max.** "If you're tempted to accent 4 things, you haven't decided what's focal yet." Everything else is ink, muted or soft (source).
- **Budget per diagram:** max 9 nodes, 12 arrows, 2 accent elements, 2 annotation callouts (source).
- **No shadows.** "Shadows are out. Borders are in." Box radius 6 to 10 px or none; no `rounded-2xl` (source).
- **Not identical boxes for every node** (erases hierarchy); max 2 node widths per figure.
- **No 3 equal summary cards** under a diagram; vary widths (for example `1.1fr 1fr 0.9fr`), 1 px hairline, no shadow (source).
- **Legend** as a horizontal strip at the bottom, never floating inside the diagram, covering every mark type used and nothing extra (source).
- **Connectors orthogonal only:** right-angle elbows with radius 8 (6 in tight layouts); a straight line only when both ends share x or y. Diagonals fail. Draw connectors before boxes (source).
- **Arrow labels** max 14 characters, on an opaque background-coloured mask with a 6 to 10 px gap from the stroke; never vertical `writing-mode` text (source).
- **No overlaps:** parallel routes at least 12 px apart; several connectors on one box edge each get their own attach point, at least 12 px apart; no connector passing behind a box it does not attach to (source).
- **Every fact visible in the static frame.** No hover or click-to-reveal panels: PNG, print and embeds only capture the default frame (source).
- **4 px grid** for node positions, sizes, gaps and padding. Node sizes from 80, 96, 112, 120, 128, 140, 144, 160, 180, 200, 240, 320; gaps 20, 24, 32, 40, 48; padding 8, 12, 16 (source).
- **Honest geometry:** time spacing, funnel widths and set sizes follow the real values; never fake equal spacing for looks (source, repeated across types).

## Tokens from the client's brand

Never ship the source's default skin (or any default) into client work. Map the brand onto six roles before drawing:

| Role | Take it from | Rule |
|---|---|---|
| `paper` | the brand's ground (site body, manual, deck background) | the ground the diagram will sit on, not a new one |
| `ink` | body text colour | 4.5:1 on paper |
| `muted` | secondary text colour, or ink at lower strength | 4.5:1 when used as text; default arrow colour |
| `rule` | the brand's hairline, or ink at about 12% | decorative, never the only carrier of meaning |
| `accent` | the brand's single action or signature colour | one hue only; 4.5:1 if it ever labels text, 3:1 for strokes |
| `accent-tint` | accent at 4 to 10% over paper | fill behind the focal node only |

- Brand ships 6+ colours: pick paper, ink, accent; the rest become muted variants or are left out. "No rainbow palette" (source).
- Brand accent too light to read on paper: darken the same hue until it clears 4.5:1, and say so (the source does exactly this with its own tangerine).
- Translucent fills are measured after compositing over paper; text inside a tinted box is checked against the tint, not the paper (source).
- **Type:** the brand's own families, exact names and weights, verified in the render (`getComputedStyle`), fallbacks disclosed. Node names in the brand text face; numbers, codes and axis words may use the brand mono if it has one. No third family added for the diagram.
- **Size floor:** compute the scale from viewBox to final output (slide 1920 px wide, A4 at 300 dpi, doc column). The smallest label must render at 13 px or more on screen, 7 pt or more in print. If it does not fit, cut the words, never shrink the type.
- Client diagrams use client tokens; Kuba's own artifacts use the Kuba × Claude design system (`obory/artefakty-a-prehledy.md`).
- No brand decided yet (early strategy work): neutral ink on a plain ground plus one accent, and label the figure as unbranded.

## Types

Load only the section you need. Budgets are the source's per-type limits.

### Positioning quadrant (brand vs competitors, prioritisation)

- 2x2, axes as a 1 px ink cross through the centre; dots `r=4` with labels 8 to 10 px away, never crossing an axis.
- **Axis labels: one word at each arrow tip**, beyond the tip, never on the line or at the midpoint; no arrow glyphs, no parentheses, no "HIGH / LOW" (source).
- Axes must be real trade-offs a buyer feels; two correlated axes (price and quality) put everyone on a diagonal and say nothing.
- Accent on one dot: the client, or the empty space it should take (a dashed target marker).
- Max 12 items. Positions are judgement unless sourced: say so in a footnote ([hypotéza] or the data source).
- Mistakes (source): four quadrants filled in different colours; items sitting on an axis line; missing axis names.

### Scenario or territory matrix (four named options)

The source's "consultant" variant: axes hold a range, cells hold named options, not dots.

- Double-ended axis arrows, 1.2 px ink; axis cross passes between the four cells.
- Each cell: name (16 px, 600) plus 1 to 3 lines of description; corner tag `01 · WORD-A / WORD-B` using the exact axis words (source).
- Exactly one focal cell (accent tint plus accent stroke). None makes it a template, two kill the signal (source).
- Use for brand territories, strategic options, futures. Not when position inside a cell matters (use the quadrant).
- Mistakes: unnamed cells in a finished figure; corner tags that disagree with the axes; 3x3 or 2x3 grids (different diagram).

### Brand architecture tree

- Root at top (masterbrand), children below; or left to right when names are long.
- Orthogonal bus: parent drops a short vertical, a horizontal bus joins siblings, each child drops into its top edge (source).
- Max depth 4, max 5 per level (source). Nodes 120 to 180 px wide, 40 to 52 px high, max 2 widths.
- Show the relationship type (branded house, endorsed, sub-brand, house of brands) by node treatment or a small tag, explained once in the legend; not by four colours.
- Accent on one node: the root or the critical leaf, never both (source).
- Mistakes (source): 5+ levels on one page (split); skipped levels; diagonal connectors.

### Customer journey

- The sentiment curve is load-bearing: if you cannot name a feeling for every stage, use Steps or a timeline instead (source).
- One persona per map; max 6 stages, max 3 content rows (actions, touchpoints, one optional row such as owner or brand moment) (source).
- Sentiment as five named ordinal levels, never a numeric score, never emoji (source).
- Accent on the trough stage (dot plus incoming segment) and its pain marker; max 2 pain markers, only on the trough (source).
- Row labels horizontal in the left margin. For brand work add the row where the brand shows up; an empty cell there is the finding.
- Mistakes (source): pain markers on every stage; two personas overlaid; used for a system flow with no human in it.

### Swimlane (who does what, handoffs)

- One lane per actor or team, labelled in the left margin; 1 px hairline dividers; max 5 lanes (source).
- Each step sits in exactly one lane (one owner). A lane with one step is fine.
- Handoffs crossing lanes are the important edges; accent on the handoff with the most latency or risk (source).
- Reorder steps so flow runs mostly straight; arrows snaking back and forth is a defect (source).
- When the point is what the customer sees vs what stays hidden, it is a service blueprint, not a swimlane.

### Steps (method, process, "how we work")

- 3 to 7 stages on one rail, left to right; fewer is a list, more needs grouping (source).
- Exactly one focal stage (the decision or the transformation); its number, rail segment, marker and title form one accent unit (source).
- Two-digit numbers (01, 02) as structure. Title plus max two lines of description, each line max 26 characters; rewrite rather than shrink (source).
- No arrows between adjacent stages: the rail already says "next". No rainbow stage colours; segments alternate two tones of ink (source).
- Icons optional and only from one coherent set; otherwise none at all (source). Kuba's rule applies: no icons in squares, no decorative icons.
- Not for dated events, branches, handoffs or loops.

### Pyramid and funnel

- Pyramid (point up): apex is the rarest or most important. Funnel (point down): narrow end is conversion. Never mix on one figure (source).
- 4 to 6 layers, equal height 56 to 72 px; funnel widths proportional to real counts when data exists (source).
- Name centred in each layer; drop-off figures as side annotations (source).
- Accent on one layer only: apex, conversion layer or bottleneck; never the base (source).
- Brand pyramids (essence, values, attributes) are a convention, not evidence; use one only when the client already thinks in it, and keep each layer to a short phrase.

Other source types worth knowing by name: Venn (2 to 3 circles, one focal intersection), timeline (honest time spacing), service blueprint, Wardley map. Draw them with the same rules.

## Build

- One self-contained `.html`: embedded CSS, inline `<svg>`, no external images; fonts only from the brand's allowed source (source).
- **Theme-safe:** colours as CSS custom properties on `:root`, redefined under `prefers-color-scheme: dark` and `[data-theme]` like every artifact; SVG marks use classes (`fill: var(--ink)`), not raw hex. For PNG, Figma or print, resolve the variables to hex at export.
- Dark variant: swap paper and ink, keep the same opacities, brighten the accent slightly to keep contrast (source).
- Responsive: SVG inside a wrapper with `overflow-x: auto`, SVG `min-width` equal to the viewBox width, so a phone scrolls the figure, not the page (source).
- Accessible figure: `role="img"`, `aria-labelledby` pointing to `<title>` (first child, 60 characters or fewer) and `<desc>` (one sentence about the content, not the geometry) (source).
- Draw order: background, connectors, label masks, nodes, labels.
- Size by destination: slide 16:9, doc column, A4 landscape, social square. Set the viewBox from it before drawing, then check the size floor.

## Self-check (on the render, never on the code)

1. Would a table or paragraph do the same job? Then delete the diagram.
2. Remove test (source): can any node, arrow or label go? Can two nodes merge?
3. Accent on 2 or fewer elements? Name which and why.
4. Within the type's budget and the 9 node / 12 arrow ceiling?
5. Every connector orthogonal, labels masked with a gap, no shared attach points, nothing passing behind a box?
6. Look at the render at 100% (source list): clipped or overlapping text; a label away from its connector; a connector ending in empty space; uneven gaps between peers; a dense cluster next to an empty band; anything cut at the edge; text too small. Name at least one defect or say why each does not apply. Fix by restructuring (flow direction, regrouping, shorter labels) before nudging coordinates; re-render at most twice.
7. Brand: only the six roles, exact brand faces confirmed in the render, contrast checked on tints.
8. Honest geometry: spacing and sizes match the real values; judgement positions are labelled as judgement.
9. Static frame carries every fact; dark mode and phone width checked.

## Left out on purpose

- **The default skin and fonts** (Instrument Serif, Geist, warm off-white paper, burnt-tangerine accent): Instrument Serif is on Kuba's AI-default list and a warm cream ground with a rust accent is the 2026 AI look; client tokens replace them.
- **"Paper is warm-neutral, not pure white"** and "keep the serif title even if the brand is all sans": both override the client's brand, against "an established brand wins".
- **9 px sublabels and 7 to 8 px tracked eyebrows** as fixed sizes: replaced by the render-size floor (13 px / 7 pt).
- **The other 45 types** (architecture, sequence, ER, Gantt, data-platform and engineering types), imports from draw.io, Mermaid, Excalidraw, PlantUML, motion, sketchy and terminal variants: not brand or strategy work.
- **Scripts** (`self_check.py`, `verify_geometry.py`, export helpers) and the profile system: not installed or run; the checks are written out above as a manual list.
- **The first-run style-guide gate and URL onboarding:** brand tokens come from the client repo (`DESIGN.md`, `brand-context.md`) or the brand audit (`brand-studio/references/brand-audit.md`), not from a per-skill profile.
- **Bar, line, scatter and other data charts:** belong to the `dataviz` skill.
