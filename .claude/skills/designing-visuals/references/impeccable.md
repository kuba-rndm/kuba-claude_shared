# Impeccable: additions to designing-visuals

Distilled from impeccable by Paul Bakaus, Apache 2.0, github.com/pbakaus/impeccable, read 2026-11-28.

Only what SKILL.md does not already say. Where impeccable disagrees with SKILL.md, SKILL.md wins (contradictions listed at the end). Web-engineering detail (a11y code, performance, CLI, live browser tooling) is left out.

## Revision moves

Named moves Kuba can ask for ("udělej to bolder", "zklidni to", "zredukuj"). Each is scoped: touch only the named target, keep everything else literally unchanged.

- **Bolder.** Raise one named part to the conviction the rest already implies. Find what the neighbours do that the target opts out of (display type at full strength, the signature device, density, pacing) and bring it up in the system's own vocabulary. No new colour, face, radius, shadow or device; if the system cannot express it, ask and name the one addition. Make one decisive move completely, then quiet everything around it; if every element got louder, it got flatter. The target should read as a peak (a shift in density or pace), not more of the same. Reflex "more effects" is the opposite of bold.
- **Quieter.** First name the intensity sources: saturation, contrast extremes, too many heavy elements, motion, decoration, scale with no hierarchy. Then: desaturate, one weight step down (700 to 500), thinner or no rules, fewer effects, shorter motion distances (10 to 20 px), no bounce. Keep a few anchors at full strength; display stays at least 4x body (quiet through weight, ink and space, not by collapsing the scale). Quiet is not grayscale and not generic.
- **Distill.** Name the one job of the piece, then cut everything that does not serve it: anything said elsewhere, a heading that restates the intro, a second competing action, containers that only hold spacing. Targets: one or two brand colours plus neutrals, one family, three or four sizes, two or three weights, one primary action. Stop before mystery: never cut information the viewer needs to decide. List what was removed and why.
- **Polish.** Refinement, never a concealed redesign. If the concept is wrong, say so and propose a redesign or bolder instead of smuggling one in. Classify each drift before fixing: missing rule, one-off instead of the system's pattern, conceptual mismatch with sibling pieces, local defect; fix at the narrowest level that removes the cause. Bring the whole piece to one bar; never perfect one corner while the rest stays below it.
- **Delight.** One sentence: what the viewer should feel and why that feeling belongs to this brand. Then the smallest thing that delivers it (a rewarding detail, a line in the brand's own language, one material behaviour). Intensity proportional to frequency and consequence; it must still be pleasant on the hundredth view and never block or obscure the job. A neighbouring brand must not be able to use it unchanged.
- **Push (overdrive).** For the one extraordinary moment (a cinematic transition, a generative hero, a print finish). Propose two or three directions with trade-offs (cost, production risk, what it looks like) and get a pick before building. One such moment per piece; competing moments are noise. Never use it to mask weak fundamentals. Tests: show it to someone who has not seen it (do they react?), remove it (does anyone miss it?).
- **Typeset / Colorize / Layout passes.** Scoped single-axis passes inside the existing world: state the roles, intended contrast and constraints first, change only that axis, then verify with rendered evidence, not a bare "yes".

### When a direction is still open

- **Re-roll** in one of three registers, chosen by Kuba, never pre-selected by you: plain (fresh hand, same spread), safer (conventional grounded options measured against named competitors), bolder (foreign forms only, at full commitment). "Bolder" said while directions are on the table means this register, not the bolder move above.
- **Canon (standing exit).** Always offer, never recommend: the category standard played straight. If taken, ask for two or three peers it should sit beside, make their craft level the bar, execute at full fidelity without irony.
- After two re-rolls in a row, stop and ask what quality is missing.
- **Derive candidates from the audience's world, not the category.** First name the piece this category always ships and its predictable opposite: both are the rut. Then list seven concrete systems, artifacts, places or rituals the audience knows by heart (including its graphic traditions: notation, publications, timetables, field guides, identity programmes), each with why it fits and how it looks. Span at least three material families; the brief's literal metaphor gets at most one slot. Also ask: what would this be as a physical object, and what did its world look like before the web?
- **Losing options donate discipline, not clothes.** A rejected direction can give the winner a palette's total commitment, a grid's density courage, structural honesty; never its button style, display face or motif. Write each borrowing as a named line.
- **Options must differ at thumbnail size.** A variant only its caption can tell apart adds no choice. Variants two and three go further than the first, never tidier.
- **Equal fidelity between options,** each in its own grammar. A rough option next to a finished one is a rigged vote.

## Audit checklist additions

Run on the render, alongside SKILL.md's Critique passes.

- **Skeleton test:** strip the copy. Does the bare structure still say what this is and what matters? If it only works once words return, the boldness is in the text size, not the design.
- **Memory test:** someone sees only the first screen, page or face. What do they describe an hour later? If the honest answer is a mood, the concept has not committed.
- **Point at the subject:** a render that shows the world (atmosphere, material, period) and nothing of the client's actual subject fails however faithful it looks.
- **Read the mode back:** without a caption, can you say what kind of piece it is and what the viewer should do? If not, it is art direction without a surface.
- **Shouting check:** a second element competing with the lead at the same scale. Keep the strongest move, quiet the rest. Busy is louder, not bolder.
- **Ground temperature:** sample the ground colour from pixels and compare with the intended one. Drift goes toward warm cream on light grounds and blue-black slate on dark ones.
- **Type character:** compare the display lettering's compression, width, weight, contrast and terminals with the reference or brief. A face of a different character is wrong however well the layout matches.
- **Material:** flat vector or CSS where the idea promises paint, print, texture or a photograph is a miss regardless of placement. Faked physicality (bevels, embossing, CSS chalk or stamped metal) is the most reliable mark of machine-made work.
- **Undrawn surfaces:** the parts nobody designs ship with defaults. On web: text selection, caret, focus ring, link underline offset, scrollbar, figures in tables. In print and packs: barcode zone, legal block, page numbers, back panel, spine. Theme them from the system.
- **Options per decision point:** one primary action, one or two secondary; four or fewer visible choices at any decision point (working memory, Cowan 2001). Galleries and indexes: one decision per screen, not filter, sort and tags at once.
- **Icons:** one family, one stroke weight, drawn; never emoji or unicode glyphs standing in for an icon set.
- **Colour as the only code:** variants, states, data series and SKUs also differ by shape, label, position or lightness.
- **Every atom committed:** buttons, nav, form fields, tables and legal blocks rebuilt in the piece's own vocabulary. One stock component inside a committed system is a lapse.
- **Intended breaks declared:** a headline deliberately landing on one word is fine when rare; say which uneven breaks are intended so they are not "fixed".

## Critique procedure additions

- **Fresh critic, unanchored.** Run the critique in a fresh context with no build history; give it the brief, the reference and the renders, nothing of your narration. The critic first lists the reference's salient elements in its own words, then reads the brief. Your own judgment goes before any checklist or tool output, which anchors.
- **Evidence first.** Before scoring, confirm every render shows what its name claims: no blank or black regions, the right section, the top of the page, motion settled. An invalid render gets "recapture" and no verdict; a verdict on broken evidence launders the breakage.
- **Element matrix against an approved reference.** Each salient element is: match, adaptation (only with a cited reason: brief, Kuba's answer, accessibility, product truth), missing, contradicted, or added without approval. An uncited deviation is a defect. Three rows are mandatory: TYPE, MATERIAL, GROUND.
- **Four disposition words, derived not felt:** ship (no material fix left), fix (material fixes exist), rebuild (the focal element's material is contradicted, or contradiction is the piece rather than the exception), recapture (evidence invalid). Never answer a rebuild with a list of patches.
- **Output shape:** at most eight material fixes, ordered by impact, fidelity before craft, each one line tied to a check; plus a "ceiling" line (the world's native devices left unused: frame, depth, lettering, ornament density, motion) and one "keep" line naming what must not be diluted while fixing.
- **Severity P0 to P3:** P0 the piece fails its job (claim unreadable, wrong product, broken action), P1 a client or viewer would notice and object, P2 a stranger might notice, P3 polish. Unsure between two: "would the client call about it?" means at least P1. Keep P3s few.
- **Verdict pass after a fix batch.** Re-read the new renders and score each prior fix resolved, partial or unresolved. The builder's account of the edits is not evidence; a fix you cannot see is unresolved, positions moved but quality absent is partial. Name at most three regressions, start no new hunt. Partial or unresolved never recomputes to ship, and a ship covers the scored fixes only.
- **Stop when a round resolves nothing.** Unattended runs get one correction round; report what stays open instead of starting another.
- **Kuba's evidence outranks yours.** A screenshot or named mismatch from Kuba against a ship verdict triggers a fresh full review with his material as primary evidence, never an inline patch and self-certification.
- **Walk the primary action as two people:** a first-timer who reads every label literally, and a distracted one-thumb phone viewer. Report what broke for each, by element.
- **Questions after a critique** reference specific findings, two to four at most, each with two or three concrete options.

## Typography, colour, layout, motion, imagery rules not yet in the skill

### Typography
- **Training-data default faces need a reason no other face meets:** Fraunces, Playfair Display, Cormorant, Lora, Crimson, Newsreader, Syne, Space Grotesk, Space Mono, IBM Plex, Inter as display, DM Sans, DM Serif, Outfit, Plus Jakarta Sans, Instrument Sans. A subject association (books want a serif, tech wants a mono) is never that reason.
- Choose faces like objects from the subject's world. The system display face (Impact, Arial Black, the platform sans) is never the voice of an own-world piece; the closest installed font is a failure, not a fallback.
- Monospace only for code, data and measurement, never as a costume for "technical".
- Leading rises with measure: wider lines need more leading. Light text on dark: a touch more leading and tracking.
- Paragraph rhythm by space or by first-line indent, never both.
- Centred caps are not a centred word: mixed-case labels in buttons, badges and stamps sit low (x-height below cap centre). Judge optically at every size used.

### Colour
- **Pick a colour strategy before colours:** Restrained (tinted neutrals plus one accent), Committed (one saturated colour carries 30 to 60% of the surface), Full palette (three or four named roles), Drenched (the surface is the colour). Brand and campaign pieces have permission for the last three.
- **Light or dark from one sentence of physical scene** (who, where, under what light), never by category habit.
- Secondary text on a coloured field is a darker or lighter shade of that hue, never grey and never transparency.
- Ramps: reduce chroma toward white and black. Prefer explicit colours over stacked translucent overlays, whose contrast depends on what is behind.
- **AI rendition clusters,** besides cream plus terracotta: near-black with one neon accent and glowing edges; broadsheet hairlines with italic display serif and tiny tracked mono labels; flat saturated ink with black boxes, hard offset shadows and heavy condensed display. Test: if someone could guess the look from the category alone, or from category plus what you avoided, rework.
- Warm, bookish or child-facing subjects do not license cream: book cloth, thread, jackets and endpapers span the saturated spectrum. A pinned world pins the world, not its softest rendition.
- A brief's negative constraints (no hype, no gamification) rule out devices, not energy; "calm support" describes behaviour, not the surface's energy.

### Layout and world
- Group by proximity before adding containers or rules.
- **The world carries the parts, never absorbs them.** Nav set into a facade still reads as links, copy on a shutter as set text, the action on a plaque as plainly clickable. Fix a poster-like page by making its parts work where the world put them, never by retreating to a standard layout on the world's colour.
- **One object, seen once.** When the idea is an object (book, ticket, pack, facade), show it at one scale from one viewpoint in its real form (a book opens to two pages on one gutter). More content goes on its own surfaces or the next spread, never extra copies or impossible folds.
- Depth rule: one dominant move plus supporting material, type and spacing; the other regions hold still in that material at real reading size.
- Draw a print technique in its own technique: an engraved or pen-and-ink world is drawn as line, hatching carries tone, colour sits as a wash inside the lines. Flat fills under a thin outline read as clip-art.
- Background texture only from the subject's world: stripes or a grid need a real blueprint, map or measuring tool under them.

### Imagery and AI comps
- A comp prompt is short (150 to 300 words) and names only what the model cannot know: the surface, the brand by name, the viewer's job, real content in reading order, the frame (mark, nav, far edge). Leave sizes, positions and styling out unless pinned; a prompt that pins everything gets back a template.
- Anchor on pixels, not prose: pass a screenshot of the existing identity or the reference board as an image; words drift. Say what the reference contributes (palette, type, character) and what it must not (its own content).
- Generate variants from the direction in words, not from comp one as an input image; an image reference anchors the layout and collapses three comps into one.
- Self-check: a website comp that could hang as a poster, or reads as a photo with text on it, is not a comp. Regenerate.
- Anything painted, shaded, in perspective or textured ships as a raster asset; never fake it with gradients or many-point clip paths. Geometric masks approximating an organic edge read worse than no effect: cut the real image out.
- Keep provenance: every generated raster carries its exact prompt (sidecar or embedded), every sourced one its origin.
- Author demonstration material at full fidelity and label it as a concept; refusing a bold direction because demo content does not exist yet is timidity wearing honesty's clothes. Claims stay uninventable.

### Motion
- **Durations by consequence:** 100 to 150 ms immediate feedback, 150 to 300 ms state change, 300 to 500 ms layout, overlay or scene change, 500 to 800 ms one authored focal entrance. Exits faster than entrances.
- Confident arrivals decelerate: cubic-bezier(0.16, 1, 0.3, 1). Long feedback feels like latency.
- Choose the property by meaning: continuity (shared element morphs), focus (bounded blur), reveal (mask, crop), energy (colour, texture). One material idea carried through, not stacked techniques.
- Hover: the hovered element stays still and a child moves, so it never slides from under the pointer; preview reveals wait on enter only, leaving is instant.
- Cap the total stagger; a list staggers as a list, sections are not lists.
- Non-essential loops stop offscreen. Reduced motion removes distance; a shorter duration alone is not reduced.
- **Judge motion on frames, never one still:** before, first moving, middle, last moving, settled. Removal test: if cutting it loses only decoration, cut it.

## Named failure patterns

- **Template skeleton:** split hero (copy left, product right, badge row under it) or centred headline over a row of equal cards. It stays the template whatever world paints it.
- **Hero-metric template:** big number, small label, supporting stats, accent.
- **Identical card grid:** same-size cards of icon, heading, text as the structure. Cards inside cards always fail.
- **Ghost card:** 1 px border under a wide soft shadow. Declare elevation once, border or shadow.
- **Side-stripe box:** a coloured bar down one side of a rounded box. Use a full field, a tint or a label.
- **Glow halo:** zero-offset coloured shadow. Real shadows have offset and soft blur.
- **Hard offset shadow costume:** zero-blur block shadow outside a world that truly chose neobrutalism.
- **Decorative chrome:** sparklines, progress rings, glass panels, icon tiles standing in for content. The gap wearing chrome where an authored asset belongs.
- **Costume of the tool:** a terminal, cockpit or control-panel look borrowed from the audience's own instruments; on a working page it is a costume.
- **Picture of the world:** the page painted whole as a poster, cover or facade with no working parts.
- **Sticker on a template:** the world reduced to an accent on a neutral stock layout.
- **Grey screen plus one accent:** the category default without the category's polish; it is not restraint.
- **Generic quiet:** grey text on white, one sans at one weight, identical cards. Restraint still needs a point of view.
- **The tidier variant:** option two is option one cleaned up.
- **Default rendition prior:** warm subject, so cream, italic serif and lamplight; dark subject, so blue-black slate. Treat the first palette that comes to mind as spent.
- **Sketchy SVG:** doodle-style vector scenes and fake turbulence grain read as amateur; crisp geometry and diagrams are fine.
- **Patch list on a rejected piece:** repairs ordered against something that should be rebuilt; it launders the rejection.
- **Self-certified fix:** declaring a fix done from your own account instead of the new render.
- **Motion failure shapes** (video, animated posts, web): entrance replay on content already visible; crossfade dip (old plus new opacity below 0.95 or above 1.05, a brightness pulse); orphan linger (one layer outlasting the rest); end paint swap (the top item changes when transition layers vanish); shadow jumping on at the end or off at the start.

## Contradictions with SKILL.md (SKILL.md wins)

- Impeccable bans any kicker or eyebrow above a heading and section numbers unless the sequence carries information. SKILL.md allows mono labels and 01/02 as structure. Keep SKILL.md; cut a kicker that only restates its heading.
- Impeccable caps display at 6 rem and tracking at -0.04 em. SKILL.md: display 5 to 24 vw, tracking to -0.05 em (study data).
- Impeccable body measure 65 to 75 ch; SKILL.md 45 to 75. Impeccable's quieter uses a "10% accent" rule; SKILL.md accent under 5%.
- Impeccable motion reaches past transform and opacity (blur, backdrop, shadow); SKILL.md allows transform, opacity, clip-path only on web. Use the wider palette only for video and animated posts, or when the effect is the signature moment and stays smooth.
- Impeccable: light on dark may need one step more weight; SKILL.md: lighter weights on dark grounds. Keep SKILL.md for display, test body text by eye.
- Impeccable: card radii 12 to 16 px, pills for small controls. SKILL.md and Kuba's design system: square corners by default, no pills.
