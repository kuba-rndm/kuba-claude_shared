---
name: nano-banana-prompting
description: >
  Generate optimized prompts for Nano Banana Pro AI image generator (Gemini 3 Pro Image model).
  Use this skill whenever the user wants to create product photography prompts, lifestyle shots,
  packshots, or any visual content. Trigger on phrases like "nano banana prompt", "generate image
  prompt", "product photo prompt", "lifestyle shot prompt", "packshot", or when discussing AI
  image generation for marketing/PPC content. Also for stylized looks: illustration, painting,
  poster, character from a photo, a consistent style series; and for prop sheets, character
  turnarounds, model and design sheets (orthographic, exploded views, callouts).
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Nano Banana Pro Prompting

## How the model works

Nano Banana Pro is a reasoning model. It reads the prompt as a creative brief, not a tag list.
Write in full sentences. Describe the scene narratively. Earlier details carry more weight.

Do NOT use tag soups like `salmon, cutting board, park, 4k, realistic`.
DO write like you're briefing a photographer or art director.

## Prompt structure

Order matters. Put the most important thing first.

```
Subject + Action + Setting + Style + Composition/camera + Lighting/color + Constraints
```

1. Subject: who/what, with specific visual details (materials, colors, textures, age, clothing)
2. Action: what's happening, how elements interact
3. Setting: where, when, weather, environment details
4. Style: photorealistic / editorial / illustration / commercial, name the aesthetic
5. Composition/camera: shot type, angle, lens, depth of field, subject placement
6. Lighting/color: light direction, quality, color temperature, grading
7. Constraints: what to exclude, "No text, no watermark, no extra people"

## Rules

- Use positive framing. Say "empty street" not "no cars". Save negations for constraints only.
- Camera/lens specs trigger photorealism: "Shot on 35mm f/1.8" or "85mm lens, shallow depth of field".
- Living artists, photographers and DPs: fine in the brief and moodboard. Their names may go into a prompt only while exploring a direction (internal moodboard, a quick round). Final and client prompts never name them: translate into concrete description (medium, technique, light, palette, composition, proportions, texture, era) and attach our own approved exploration images as reference. "Don't copy 1:1" in a prompt is not enough, models follow it weakly. Dead masters may be named for technique. If a client wants a specific living artist's work, commission them (Kuba, 28. 11. 2026).
- Name specific film stocks, color grades, or DPs for mood: "Fujifilm color science", "muted teal tones", "soft natural window light, no fill".
- Describe textures and materials explicitly: "matte black ceramic" not just "dark mug".
- If results drift, simplify: split long sentences into short clauses separated by commas.
- One concept per prompt. Don't overload with competing ideas.
- Naming a shop, café or brand-like place makes the model letter its sign even with "no text" at the end; say the sign or awning is blank, or leave the place unnamed (28. 11. 2026, 7 of 28 style samples).
- Constraints go at the end: "No text, no watermark, no deformed hands, no heavy blur."

## Aspect ratios

1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9

Always specify in the prompt or settings.

## Templates

### Packshot

```
[Product with specific visual details] centered on [background].
[Angle] product shot, fills [%] of frame.
[Lighting setup], subtle shadow beneath product.
Sharp product details, readable label text.
[Aspect ratio].
No text overlay, no watermark.
```

### Lifestyle

```
[Subject with details] in [setting with 3-4 environment elements].
[Shot type], [depth of field], product clearly visible.
[Action, what's happening].
[Lighting], natural and authentic.
[Style] editorial, candid moment.
[Color grading] tones.
[Aspect ratio].
No watermark, no extra props.
```

### Hero shot

```
[Product] as hero element, [placement] with [contextual elements].
Dramatic [angle], product dominates frame.
[Lighting] with rim light separation.
Premium commercial photography.
[Texture and material details].
[Background description].
[Aspect ratio].
No text, no watermark.
```

### Wide cinematic

```
[Full scene description, subject, environment, people, background layers].
[Camera and lens, e.g. 35mm f/4], [depth of field description].
[Light direction and quality], [color grading, warm/cool split if needed].
[Film stock or described lighting for mood; a living DP's name only in exploration rounds].
Visible film grain, [specific optical qualities, bokeh, halation, flare].
[Aspect ratio].
No watermark, no text.
```

## Stylized looks (illustration, painting, poster, any non-photo style)

"Make it an illustration" lets the model pick the most average style (usually a watercolour wash over the photo). Lock the look in labelled blocks, in this order:

```
[One sentence: what the finished piece is + what to keep from the reference (identity, pose, key details)]

FORMAT LOCK
[Ratio], [background as a material, e.g. edge-to-edge warm paper], one standalone piece, [layout type].

SUBJECT
Built from [shape vocabulary, e.g. a few oversized asymmetric shapes], [proportion rules], [simplified parts, e.g. mitten hands], one oversized [SPECIFIC OBJECT] integrated into the pose.

STYLE
[Medium and technique words], [surface: grain, stippling, brush, print], [where effects apply, e.g. gradients only where shapes overlap].

FACE & EXPRESSION   (if people)
[How much face; where emotion comes from].

PALETTE
[5 to 6 colours with roles and hex]. [How flat or graded].

COMPOSITION
[Focus, negative space, balance].

NEGATIVE PROMPT
[Styles and failures to exclude].

[One guard line for the known failure of this look, e.g. "Keep the head and both hands in one consistent skin tone."]
```

- **Always name the hero object.** Left open, the model invents one (a book the person never held).
- **Palette as hex, 5 to 6 colours.** More breaks the look; hex keeps a series together.
- **Constraints by block:** what to build from beats what to avoid; the negative block catches the rest (glossy 3D, realistic skin, busy background, random objects).
- **A guard line per known failure** of the look, written as a positive instruction at the very end.
- **Series:** stay in the same conversation and attach the first approved image as the style reference; follow-ups change one thing at a time ("Replace the oversized object with [X]. Keep everything else exactly the same.").
- Generate 3 to 4 variants, pick one, check hands, shoes and objects that were not in the source.
- Kuba's colour bans still apply (`designing-visuals`): a warm off-white ground only with a clear, full palette, never with a rust or terracotta accent.

Before writing a stylized prompt, check the curated looks in `kuba-claude/knowledge/remeslo/smery/` and the gallery of 50 tested prompts `kuba-claude/knowledge/remeslo/galerie-ilustraci.md` (start from one if it fits, but always offer at least one new look too) and the medium note in `kuba-claude/knowledge/remeslo/` (painting, 3D, motion). A look Kuba approves goes back to `smery/` as a new file.

## Editing prompts (with reference image)

When editing an existing image, structure changes:

```
Keep [what stays the same] + Change [what to modify] + How [style/direction] + Constraints
```

- Be explicit about what must not change: "Keep the person's pose, outfit, and facial features unchanged."
- Describe the change with position, materials, and lighting match.
- Ask for lighting consistency: "Match shadow direction with existing light source."

## e-shop s výživou (bývalý zaměstnavatel) brand parameters

When generating for e-shop s výživou (bývalý zaměstnavatel), apply:

- Warm tones, green accents, soft natural light
- Hands holding/interacting with products
- Urban concrete, casual authentic, minimal props
- Golden hour or direct flash for lifestyle shots
- Clean white bg + hard shadow + geometric grids for packshots
- Never: black backgrounds, cliché milk splashes, sterile studio, wellness props, generic stock feel

## Output format

Output the prompt as a single block of text, ready to copy-paste. Below it, add one line with settings and one line with a practical tip if relevant.

```
PROMPT
---
Settings: [aspect ratio] | [lens]
Tip: [one sentence]
```

## Prop sheets and turnarounds
For multi-view design sheets (prop, character, vehicle, orthographic, exploded view, material callouts) read `references/prop-sheet.md` and follow it.
