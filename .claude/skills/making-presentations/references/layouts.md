# Layouts

Named layouts, the grid they sit on and the type scale. Read before building slides (SKILL.md
step 3). What the slides say and in which order is `narrative.md`.

Contents
1. Grid and type scale
2. Rules for every slide
3. Layout table (core, then extended)
4. Anti-patterns

Marks: [důkaz] = study, cited in section 4 sources; [praxe] = practitioner convention or Kuba's
real decks; [hypotéza] = derived, not yet confirmed on a live deck.

## 1. Grid and type scale

1920 × 1080 unless the client system says otherwise.
- **Margins:** 128 px left and right, 112 px top, 160 px bottom; footer line 64 px from the bottom
  (source and date of numbers, slide number). Nothing but the footer sits in the bottom zone.
  Content area 1664 × 808 px. Text stays inside the margins; images may bleed. [praxe]
- **Columns:** 12, gutter 32 px (column about 109 px); dense read decks may use 24 px. Every
  block starts and ends on a column edge, so layouts in one deck share their edges. [praxe]
- **Vertical rhythm:** 8 px unit; between blocks 32 to 56 px (multiples of 8). Order top down:
  eyebrow (only as a section label), headline, lead, content. [praxe]
- **Type scale** (px at 1920; presented = someone talks over it, read = sent and read alone):

| Level | Presented | Read |
|---|---|---|
| Headline | 64 to 72 (Statement up to 120) | 48 to 56 |
| Lead | 36 to 40 | 28 to 32 |
| Body | 28 to 32 | 22 to 24 (20 the floor) |
| Caption | 22 to 24 | 16 to 18 |
| Footer | 18 to 20 | 14 to 16 |

  Nothing the audience must read under 24 px when presented. A 1920 slide on a laptop shows at
  about 0.7×, so 20 px read body is about 14 px on screen: hence 22 to 24. [praxe; the laptop
  factor is hypotéza]
- **Line height:** headlines 1.05 to 1.15, body 1.35 to 1.5. **Line length:** body 45 to 75
  characters, two text columns 40 to 50. [praxe, Bringhurst; screen studies mixed]

## 2. Rules for every slide

- **Headline is a claim** in one sentence, max 2 lines, about 70 characters, never a topic label
  ("Typografie" says nothing; "Jeden grotesk nese všechno od cedule po menu" does). Better
  comprehension of complex content with a sentence headline plus visual evidence than with
  topic plus bullets [důkaz, Garner and Alley 2013; weaker for simple facts]. A client system with
  short headings wins; then the claim goes into the lead.
- **Three readable levels:** headline (claim), one-line lead (because), captions that make sense
  alone. A reader skimming only headlines gets the argument (`narrative.md` 5, check 3).
- **Label next to its thing:** captions, numbers and legends sit next to what they explain, not in a
  separate column or a legend far away; callouts as numbered dots on the image [důkaz, Mayer
  spatial contiguity].
- **One accent per slide:** one highlight colour on the one thing the reader must see [důkaz, Mayer
  signaling, smaller effect]. No decoration that carries nothing: giant quote marks, an icon per
  bullet, the theme motif on every slide [důkaz, Mayer coherence].
- **At most about 4 items** per list, tile row or set of points; group 9 values into 3 × 3
  [důkaz, Cowan 2001 working memory about 4 chunks; still debated].
- **Images:** true ratio, never distorted or a cropped logo; one ratio per grid: 16:9 full, 3:2
  half width, 4:5 portraits and packs, 1:1 grid tiles. As large as the slide allows; two big beat
  six small.
- **Gaps:** 5 to 10 px in grids of 6 or more thumbnails, 24 to 32 px for 2 to 4 images, 32 to 48 px
  between a before and after pair.

## 3. Layout table

A set alternates two or three layouts on one grid. A slide Kuba built himself is the template for
its kind and wins over this table (SKILL.md step 3).

### Core
| Name | Use | Rules |
|---|---|---|
| Cover | first slide | minimal, brand colour or white, title in a corner or centre, micro info 20 to 24 px in the corners on the margin; says what the reader gets; 3 to 4 versions when new |
| Contents | decks over about 8 slides, every read deck | 3 to 6 sections, number large in mono, label 40 to 48 px, one line each; on later dividers the current section marked |
| Divider | section start | styled like the cover; section name and its claim in one line |
| Statement | one claim, the nut graf (narrative 1) | 72 to 120 px, max 12 words, 1 to 3 lines, at most one line of support, lots of space |
| Text + image | explain with a picture | text 5 to 6 cols (760 to 880 px, about 50 to 60 characters) in read decks, 600 to 680 px presented; image right to the edge; max 3 short paragraphs |
| Concept | one concept in exploration | mockup 7 to 8 cols left, large; right 4 to 5 cols: concept, max 3 key elements, why it works; same skeleton for every concept |
| Full bleed | showing work | one image over the whole slide, caption small in a corner off the focal area, scrim only when contrast is under 4.5:1 |
| Pair | two big samples | two images, same ratio and height, gap 16 to 32 px, captions on one baseline |
| Grid | overview, variants | regular grid, equal heights, one ratio, small number + caption under each, headings on one line |
| Two columns | variants, comparison | recommended first; no middle option for decision makers |
| Data | one number or chart | headline is the consequence; axes labelled directly, no legend for 3 series or fewer; footer says model or measurement; charts: skill `dataviz` |
| Big number | one metric that carries a claim | number 240 to 400 px, label max 8 words at 40 px, at most 3 numbers of equal size, source in the footer |
| Process | steps, flow, timeline | left to right, max 6 steps, date or number mono 24 px, step 32 px, current step in brand colour; labels in slide text, not inside the image |
| Concerns | reader's questions | 3 to 4 tiles, question as heading, short answer |
| Decision | "co dnes rozhodneme" | numbered tiles, 3 to 5, each with image of the options, letters or numbers matching the questionnaire, question 40 px, options 28 px |
| Product | one product of a portfolio | claim left, a pill with name, status and link under it, up to 6 points right; below the sentence card (1.6fr) next to one screen (1fr), same height; hub variant two screens (Kuba's slide, designové studio deck B) |
| Links | hub, "co máme hotové" | one main output per area, not every document (brand: the deck and the design file with variants and templates); generic outputs by type, a missing type named as missing, plus one folder with the real ones; Drive or GitHub before artifacts; what lives inside an app is not linked again; short label each (klient z FVE overview, 18. 12.) |
| Closing | last visible slide | the decision or next step with a date, a real person and contact; designed, not "Děkuji" |
| Archive | after the end | "Archiv" divider, hidden slides behind it |

### Extended (use when the deck needs it)
| Name | Use | Rules |
|---|---|---|
| Quote | the client's or customers' own words ("co zaznělo", survey) | 56 to 80 px, max 3 lines of about 35 characters, name and role 24 px under it; real words only, never invented |
| Before / after | redesign, audit, old vs new logo | 6 + 6 cols, same crop and ratio, labels "Dřív" and "Teď" above, the one change named in the headline; no arrow text, the reader closes the gap |
| Comparison table | options against criteria | max 4 columns × 6 rows, recommended column first and marked, no cell over 2 lines, presented rows 28 px or more |
| Moodboard | atmosphere of a direction, never comparison | 8 to 12 images on grid modules of 1, 2 or 4 cells, one label per board, no caption per image |
| Plan with callouts | interior, floor plan, pack detail | image 8 to 9 cols, numbered dots 48 px on the image, legend in the other 3 to 4 cols in the same order |
| Case study | proof from past work | left 4 cols: client, task, result in 3 short lines and one big result number; right 8 cols hero image |
| People | pitch team, closing | portraits 4:5, same crop, 3 to 6, name 32 px, role 24 px |
| Breather | pause after a dense run, before the decision | brand colour or one photo, one phrase at most 96 px, no support text; about one per 8 to 10 slides, a Divider can do the job |
| Section summary | end of a long section | headline = the section's conclusion, max 3 points or 3 thumbnails, nothing new |

Deck outlines per type: `narrative.md` 2.

## 4. Anti-patterns
- Topic headline plus bullet list where a claim plus a picture would do [důkaz, Garner and Alley].
- Caption, legend or label far from its object [důkaz, Mayer spatial contiguity].
- Decoration that carries nothing; more than one accent colour per slide [důkaz, Mayer coherence
  and signaling; transfer from teaching to pitching is hypotéza].
- Text lines over 75 characters, or columns under about 35 [praxe].
- Mixed ratios and uneven gaps in a grid (`kontrola-slidu.py --render` catches heights).
- A layout invented next to one Kuba built [praxe, designové studio deck B].

Sources: Garner and Alley 2013, Int. J. Eng. Educ. (https://pure.psu.edu/en/publications/how-the-design-of-presentation-slides-affects-audience-comprehens/);
Alley et al., ASEE 2011 (https://peer.asee.org/assertion-evidence-slides-appear-to-lead-to-better-comprehension-and-recall-of-more-complex-concepts.pdf);
Mayer, research-based principles (https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf);
Cowan 2001, Behav. Brain Sci. (https://pubmed.ncbi.nlm.nih.gov/11515286/);
line length (https://en.wikipedia.org/wiki/Line_length); Google Slides predefined layouts
(https://developers.google.com/apps-script/reference/slides/predefined-layout). Researched 18. 12. 2026.
