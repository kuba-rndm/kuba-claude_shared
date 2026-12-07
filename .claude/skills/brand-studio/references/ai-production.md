# AI production

AI images, video, reference deconstruction, Brand Lock, prompts. Adapted from Amir Mushich's Brand System Skill (CC BY 4.0) and Kuba's own practice.

Contents: Position · 1. Reference deconstruction · 2. Anchor before scale · 3. Generation plan (before anything that costs credits or time) · 4. Brand Lock (reference roles) · 5. Consistency audit · 6. Prompt craft (images) · 7. Video · 8. Known model failures and fixes (seen repeatedly) · 9. Disclosure and ethics · Anti-slop tells to check

## Position

- AI accelerates concepting and variation. Final proof (product photo, packaging, web) stays real unless the brand decides otherwise.
- Kuba's default: strict on packaging, product and web, experimental and bold in campaigns and content.
- Quality bar: AI output counts only at 100% quality. "Good for AI" is not a standard.

## 1. Reference deconstruction

Never copy a reference. Extract its logic.

Analyze: core idea or tension, composition and grid, hierarchy, type behavior, color behavior, photo or illustration approach, light and materials, white space, signature device, subject placement, emotional tone, what scales into a campaign.

Output three lists:

1. **Transferable principles** (rules usable for a new brand)
2. **Source-specific elements** (logo, packaging, type, claims, characters: never copy)
3. **Translation** (how the principles serve this brand's positioning)

End with one creative direction sentence.

## 2. Anchor before scale

Generate one coherent board, not a collage of options. Then critique it:

- **KEEP:** the system-defining elements
- **REMOVE:** competing devices, mixed materials, clutter
- **REFINE:** elements that stay but need a rule

If feedback changes several foundations (mood, type, color logic, material, hierarchy, price level), **reject and restart**. Never blend a rejected direction with a new one. Mark the rejected board as "do not use as reference".

The approved board becomes the anchor. Everything else obeys it.

## 3. Generation plan (before anything that costs credits or time)

```
GOAL:
DELIVERABLE:
INPUTS AND THEIR ROLES:
LOCKED:
MAY CHANGE:
FONTS (exact names):
PROHIBITED:
COUNT AND FORMAT:
```

In Brief or Project mode, show it and wait for a yes. In Spark mode, skip and just go.

## 4. Brand Lock (reference roles)

The method: decide what each input is allowed to control.

| Source | Controls | Never controls |
|---|---|---|
| Scene reference | composition family, shot type, camera distance and angle family, light quality, material category, rhythm, mood | identity, people, exact poses, props arrangement, environment, brand colors |
| Brand kit / anchor | logo, typography, colors, graphic devices, hierarchy, white space | scene content |
| Product / packaging reference | shape, label architecture, product details, SKU logic | composition |

The generated scene must change people, poses, wardrobe, environment, props, arrangement, crop and narrative details. A recreated artwork with a new product is not acceptable.

Prompt skeleton:

```
Use [SCENE REF] only as high-level inspiration for shot type, camera distance, light and mood.
Create a materially original scene: change people, poses, wardrobe, environment, props, arrangement, crop.
Use [BRAND KIT] as the only source for logo, type, colors, graphic language and hierarchy.
Use [PRODUCT REF] as the only source for product shape, label and details.
Do not copy the reference's branding, fonts, colors, patterns, people or arrangement.
Prohibited: [LIST]
```

## 5. Consistency audit

Before scaling any direction, audit one test asset:

PASS / FAIL by element, severity (critical, major, minor), exact correction, and PRESERVE (what must not change during the fix). Verdict: APPROVED, CORRECTION REQUIRED, or REJECT AND REGENERATE. Do not scale until approved.

## 6. Prompt craft (images)

- Write like a photographer's shot list: subject, action, environment, lens and distance, light source and direction, material and texture, color by hex, composition and negative space, mood, what to avoid.
- One subject, one idea. Long lists of adjectives make mush.
- Hex codes over color names. Fixed aspect ratio per series.
- Keep a library of prompts that worked, with the output and what made it work.
- Use dedicated skills when available: nano-banana-prompting for product and lifestyle stills, nano-banana-prompting (references/prop-sheet.md) for multi-view sheets, ai-video-prompting for Kling and Seedance video for video.

## 7. Video

- Motion extends the locked system: same type, colors, product, crop logic.
- Start from an approved still. Describe camera move, subject motion, duration and what must not mutate (logo, text, product shape).
- Short beats (3 to 6 s) assembled in an editor beat long single generations.
- Finish in a real editor (sound, type, timing). AI clip is raw material.

## 8. Known model failures and fixes (seen repeatedly)

| Failure | Cause | Fix |
|---|---|---|
| Real label text or brands come back despite "remove branding" | "faithful to the reference" overrides the negative | separate roles in a reference-use block: silhouette and material from the reference, text never; describe the blank surface positively |
| Debranding a group shot fails | too many jobs in one pass | two passes: debrand each pack alone, then composite the clean blanks |
| Recognisable real packs appear with no brand named | the model pattern-matches famous shapes | name the brands to avoid explicitly in the negatives, randomise shapes and colour pairings |
| Ingredients or props at the wrong scale | compositing into an existing image zooms into it | generate the whole scene in one pass, or zoom the background out first and name a scale anchor ("each peanut about a fifth of the bar") |
| Scale ignored when given in cm | models anchor to objects, not numbers | scale by a known object (hand, can, ruler, grid paper) |
| Product fills the frame | default behaviour | state coverage ("product about 30% of the frame") |
| "Frontal" shot still has perspective | default lens behaviour | telephoto compression, camera perpendicular to the surface, "no vanishing point" |
| Small wordmarks melt | known weak point | leave a clean area, set the type in Figma or the editor |

Add a row when a new failure repeats twice.

## 9. Disclosure and ethics

- No likeness of real people without rights and consent.
- No imitation of a living artist's signature style for commercial work; commission them instead. Their names may appear in prompts only while exploring a direction; final prompts use a translated description plus our own approved references (`kuba-claude/knowledge/remeslo/README.md`).
- Undisclosed AI that looks like real proof (food, results, testimonials, before/after, a real place) is never acceptable, law or not.
- **EU AI Act Article 50 (applies from 2 August 2026):** whoever publishes a deepfake (AI image, audio or video that closely resembles real people, places, objects or events and could pass as authentic) must disclose it. For clearly artistic, satirical or fictional work the disclosure can be light and must not spoil the work [verify against the final Commission guidelines]. AI text published to inform the public on matters of public interest needs a label unless a named expert really reviewed it. Tool providers must watermark outputs. Practical default: a photoreal AI person, product in use or real-looking location in an ad gets a visible "AI" note; stylised, obviously synthetic visuals get a note in the caption or credits. Decide this per project and write it into `brand-context.md`.

## Anti-slop tells to check

Plastic skin, perfect symmetry, glossy everything, impossible product reflections, melting text, extra fingers, generic "premium" studio light on everything, the same teal and orange grade, fruit splashes, floating products without shadow logic.
