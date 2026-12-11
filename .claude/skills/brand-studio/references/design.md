# Design

Identity, typography, color, layout, packaging, guidelines, DESIGN.md.

Contents: Identity as a system · Typography rules of thumb · Composition and proportion · Packaging · Guidelines people actually use · DESIGN.md (for AI tools and code) · Patterns from big-brand systems · Anti-slop checklist (visual) · Working in Figma or code

## Identity as a system

An identity is a small set of rules that produce many outputs, not a logo plus a palette. Lock these, in this order:

1. **One core idea** the visuals express (from strategy).
2. **One signature device** (a shape, a frame, a crop, a lettering behavior, a material). Only one. Brands that have three devices have none.
3. **Typography system:** max two families, exact names, roles (display, text, mono or caption). Free fonts named precisely (Google Fonts or open licenses) unless the client licenses a retail face.
4. **Color logic:** not a list of swatches but a rule (90/10, black and white plus one functional accent, color per SKU only, material color only).
5. **Image rule:** what is photographed, how, and what is never shown.
6. **Layout grid and hierarchy:** where the headline lives, where the product lives, how much empty space.
7. **Do's and don'ts:** the five most likely mistakes.

Guidelines scale with stage and with who applies them (see `context.md`): one page for a founder, 5 to 10 pages plus templates for a small team, a full system only for many teams. Expand only when a real use case demands it.

**Find the most-seen artifact and derive from it.** Every category has one: the pack front (FMCG), the homepage and product UI (SaaS), the proposal and the van (B2B services), the shop window and menu (hospitality), the profile and case studies (personal brands). Its hierarchy sets the rules for everything else.

## Typography rules of thumb

- Hierarchy through scale first (weight only as a second step), not through many styles. A 2x or 3x jump between levels reads as intentional.
- Tight leading on display, comfortable leading on text. Tracking slightly negative on large sizes, slightly positive on small caps.
- Check Czech diacritics (ř, ů, ě, č) before choosing any face. Many trendy display fonts fail here.
- One font in many weights can carry a whole brand ("menu in one font" confidence).

Free families worth knowing by role (verify diacritics): grotesk (Inter, Geist, Hanken Grotesk, Schibsted Grotesk, Archivo), condensed display (Anton, Archivo Narrow, Big Shoulders), serif (Fraunces, Newsreader, Instrument Serif, EB Garamond), mono (JetBrains Mono, IBM Plex Mono, Space Mono), warm humanist (Bricolage Grotesque, DM Sans). Fraunces, Newsreader, Instrument Serif, Space Mono, IBM Plex and DM Sans (plus Inter as display) are also AI defaults: pick them only with a reason no other face meets (list in `designing-visuals`).

## Composition and proportion

Kuba wants taste expressed as rules that can be handed over. Use explicit ratios:

- Thirds or golden section for placing the focal point.
- Half split (subject one side, type the other) as a reusable key visual mechanism.
- Margins as a fixed proportion of the short edge (for example 1/12).
- Product shown 1:1 or at a stated scale when honesty about size matters.
- White space is a decision, not leftover. Name how much (for example 40% of the surface).

## Packaging

- Front of pack carries: brand, what it is, one differentiator, variant. Everything else goes to the back.
- Differentiate product types by material and finish before color (paper vs frosted vs white with label).
- Show the real content when possible (window, 1:1 photo, honest ingredient list short enough for the front).
- Always mark AI or mockup renders as concepts. Never claim dielines, print specs or production readiness without a real file.
- Build a variant system: what changes per SKU (one color, one image, one word), what never changes.

## Guidelines people actually use

A spec page can be correct and still useless: a logo page full of clear-space diagrams told the person making a reel in CapCut nothing. Write each page for the person who opens it.

- **Ask per page: who opens this, in which tool, to do what?** Then write the answer they need: where, how big, which colour, which file. Numbers from the kit, shown on the real format (post, story, landscape, A4, pack), not in a table.
- **Lead with the decision, not the spec.** "Mostly, no logo." or "Bottom left. Black or white. Nothing else." beats a page of variants. Usage by level (social, product, promo, brand) often answers more than construction drawings.
- **Nevers as pictures.** Show the 5 most likely mistakes as small wrong examples, one line each.
- **Rules into tools.** Brand kit, locked templates and exported asset packs for the tools people use; the manual explains, the template enforces. Name the owner who refreshes templates and the link where files live ([verify] if unknown).
- **Tiered approval.** Say which outputs are self-serve, which need a brand check, which a legal check.
- **Construction specs go to the back** (or to DESIGN.md) for designers and printers.

## DESIGN.md (for AI tools and code)

When an identity is approved and will be used by AI agents (Claude Code, Stitch, Cursor, image tools), write a `DESIGN.md` using the Google Labs format: YAML front matter with tokens plus markdown rationale.

Tokens: `name`, `colors`, `typography` (fontFamily, fontSize, fontWeight, lineHeight, letterSpacing), `rounded`, `spacing`, `components`.

Sections, in this order when present: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts.

Add custom sections for brand needs (Voice, Photography, Signature Device): unknown sections are allowed by the spec.

Validate with `npx @google/design.md lint DESIGN.md` when a shell is available. Template in `templates/DESIGN.md`.

DESIGN.md captures the rules, not the soul. Keep the "why" in prose next to every token, otherwise agents produce correct but dead output.

Writing rules that agents actually follow (tested by others on Stripe, Linear, Vercel):
- Taste lives in prose. Most of the difference between outputs comes from sentences like "where the accent may appear", not from tokens.
- Always write explicit Don'ts. Without them output drifts to the model's default taste fast.
- Procedural over adjectives: "multiples of 4px", "one filled button per view", not "airy".
- Mark only 2 or 3 rules as non-negotiable.
- Add an **Iteration Guide** (how to extend without breaking) and **Known Gaps** (what this file does not cover, so the agent does not guess).

## Patterns from big-brand systems

Distilled from 86 DESIGN.md analyses of big sites (Apple, Nike, Wired, Ferrari, IBM, Notion, Oura, Linear, Stripe, Claude, Dell 1996, Nintendo 2001 and others). Use as decision patterns, never as a look to copy.

1. **One accent, one job.** The accent is punctuation, used once per view or only on actions.
2. **Decorative colors never carry structure.** Sticker colors live in illustration, tiles, dots. Never on buttons or surfaces.
3. **Hierarchy by scale, not weight.** Strong brands keep display at 300 to 500. When in doubt, bigger before bolder.
4. **The signature is a nerdy micro-detail.** 17px body instead of 16, 0.16px tracking, tabular figures on prices.
5. **Corners are brand.** 0px (print, precision), pill only, or 8px never pill. Max two button shapes, each with a context.
6. **Depth from content.** No card shadows; photography, surface change or a hairline carry depth. A shadow, if any, belongs to the product only.
7. **Warm canvas, not pure white; deep ink, not pure black.** Pure values read as generic.
8. **Surface change is the divider.** Alternate bands instead of lines; full-bleed photos as dividers.
9. **Show the real product,** not an illustration of it.
10. **Closed palettes.** One color per product line, nothing outside the set.
11. **One primary action per view.** Works for posters and packaging too.
12. **Era and constraint as identity.** What looks "wrong" by current standards can be the signature. Function at the core (Dell's phone number as navigation).

Quick start on a client project: generate a DESIGN.md from their current site (designmd.supply or designmd.me) as a 5 minute audit. To study a reference: `npx getdesign@latest add <brand>`.

## Anti-slop checklist (visual)

Reject or flag when you see:

- purple to blue gradients, glassmorphism and soft glow by default
- generic 3D blobs, floating devices, isometric illustrations with no reason
- every element centered, cards inside cards, rounded everything
- stock photo smiles, fake diversity grids, "team high-fiving"
- fruit splash, liquid swirls, sparkles as decoration
- three graphic devices competing
- fonts that are default for the tool (Inter everywhere with no decision)

A good test from Impeccable: the viewer should ask "how was this made?", not "which AI made this?".

## Ready by default (small and casual briefs)

Small briefs get the same finish as big ones, just fewer artifacts. For a sign, label, invite or post:

- One display face with character chosen for the subject (handwritten for a kid's stand, a grotesk for a studio, a serif for a bakery if the client world asks), checked for diacritics, plus at most one supporting face.
- Colour from the product or material, one accent, a warm ground rather than pure white.
- One signature drawn element (a lemon half, a stamp, a squiggle) as a vector, used at hero size once and small elsewhere. Playful elements: two or three, never scattered decoration.
- Hierarchy for the distance it is read from: signage has one line readable at 3 m (100 px+ on A4), the rest clearly smaller.
- Build on the real format (A4, A3, 1080x1350, label size) so it exports and prints as it is.

## Working in Figma or code

- In Figma, build boards with real type and real images, not placeholders, before showing.
- Figma font family names are exact and case-sensitive. A wrong name (lowercase, a typo) silently resets every style to Regular. After any font switch, check that headline weights survived.
- If the brand font is not available to the connector, build on a stand-in bound to one font variable, so the whole file switches in one place.
- Native Figma comments are not readable through the connector. For feedback on a file, use Dev Mode annotations or a text layer convention ("@claude ..."), then process all of them in one pass.
- For web and HTML artifacts, use the brand's tokens and the frontend-design skill when available.
- Render, look, fix, then show. Never show a board you have not looked at.
