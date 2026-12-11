# Nano Banana Prop Sheet Prompting

## What this is for

Design sheets are multi-view reference documents used in concept art, industrial design,
game dev, and animation. One sheet, multiple angles of the same subject, consistent style.

Three subject types this covers:

- **Prop sheet** — objects, tools, gear, artifacts (watch, knife, backpack, lamp)
- **Character sheet** — full-body turnarounds with face close-up and expression set
- **Vehicle/environment sheet** — vehicles, weapons, architecture pieces with technical views

## How Nano Banana Pro handles sheets

Pro uses deep reasoning — it reads the brief and plans the layout before rendering.
Sheets work best when you tell it explicitly that this is a design sheet, what views to
include, and that all views must stay consistent. For prop sheets, some tag-style phrasing
is acceptable (the output IS a technical document) — but still write in clear clauses, not
random tag soup.

Key rules for sheets specifically:

- Name the layout type first ("Prop sheet of...", "Character turnaround of...", "Design sheet showing...")
- Explicitly list views — "front, side, back, top" (4-view is standard for props; add ¾ for characters)
- State "consistent proportions and lighting across all views" — otherwise views drift
- Neutral background for sheets — white, off-white, light gray, or subtle grid
- Aspect ratio: **3:2 or 16:9** for horizontal sheets, **4:5 or 1:1** if only 2–3 views
- Text labels work in Pro — you can ask for callouts like "FRONT", "MATERIAL: brass"

## Core prompt structure

```
[Sheet type] of [subject with specific details].
[Views — list them explicitly].
[Optional additions — exploded view, material breakdown, close-up, color palette].
[Style — see style presets below].
[Lighting + background].
[Layout — design sheet layout, annotations, callouts].
[Aspect ratio].
[Short constraint line — optional].
```

## Views by subject type

### Prop sheet
- **Standard 4-view**: front, side, back, top
- **Optional add-ons**: ¾ perspective hero view, exploded view, cross-section, detailed material breakdown, scale reference, detail close-ups
- Use exploded view for anything with internal mechanism (watches, tools, electronics, weapons)

### Character turnaround
- **Standard 3-view**: front, side (profile), back — all in T-pose or A-pose
- **Optional add-ons**: ¾ view, face close-up (front + profile), expression sheet (neutral/happy/angry/surprised), costume detail, color palette, height chart with head units
- Always state: "neutral pose, arms slightly out from body, same height across all views"

### Vehicle / weapon / environment prop
- **Standard 4-view**: front, side, back, top (+ ¾ hero)
- **Optional add-ons**: interior cutaway, mechanical detail, scale figure next to subject, callouts for parts

## Style presets

Pick ONE — mixing styles causes the model to drift.

### A. Painterly concept art (handcrafted, cinematic)
For pitch decks, mood sheets, artistic portfolios.
```
Slightly stylized realistic rendering, painterly textures, imperfect handcrafted feel,
cinematic lighting, soft warm light and subtle shadows, 3D concept art style,
warm color grading, subtle grain.
```

### B. Clean 3D product viz (polished, commercial)
For product development, client presentations, portfolio of industrial design work.
```
High-end 3D product render, Octane/Cycles quality, studio lighting with soft key and
fill, crisp material definition, slight ambient occlusion, neutral color grading,
photographic realism.
```

### C. Technical blueprint (schematic, engineering)
For engineering documentation, technical communication, industrial design schematics.
```
Technical blueprint schematic, white linework on dark blue background, thin precise
outlines, dimension lines, measurement callouts, hatching for materials, drafting
table aesthetic, no shading, orthographic projection.
```

### D. Photographic product study (real-world reference)
For product redesign references, real-product comparison sheets.
```
Photographic product study, shot on Phase One 80mm lens, hard studio flash with
reflector fill, pure white seamless background, true color reproduction, no stylization,
editorial product photography.
```

### E. Stylized IP reference
For game design, animation, character-driven brand work. Specify the reference.
```
Stylized in the visual language of [Arcane / Studio Ghibli / Moebius / Pixar /
Borderlands cel-shading / Horizon Zero Dawn concept art] — consistent line weight,
[reference-appropriate color palette], [brush style if painterly].
```

### F. Minimal line drawing (icon / pictogram)
For instruction manuals, icon sets, clean identity work.
```
Minimal line drawing, uniform 2pt stroke weight, black on white, flat no shading,
technical illustration style, clean geometric forms, isometric or orthographic
projection only.
```

## Background and lighting for sheets

- **Neutral studio background** — clean white, off-white, or warm cream — never competing color
- **Subtle grid or graph paper background** — optional, reads as "technical doc"
- **Consistent lighting across views** — soft key from upper-left is default, same angle for every view
- **No harsh rim lights** on sheets — they break the flat technical read

## Templates

### Prop sheet (single object)

```
Prop sheet of [object with material, era, specific details].
Multiple orthographic views: front, side, back, top.
[Optional: exploded view showing internal components, detailed material breakdown,
detail close-up of specific feature].
[STYLE BLOCK from presets above].
Clean neutral background, studio setup, high detail.
Design sheet layout, annotations and callouts, consistent proportions across views.
[Aspect ratio].
[Short constraint line].
```

### Character turnaround

```
Character design sheet of [character — age, build, hair, clothing specifics, accessories].
Three-view orthographic turnaround: front view, side profile, back view.
Neutral A-pose, arms slightly out, consistent height and proportions across all views.
[Optional: close-up of face front and profile, expression sheet with 4 emotions,
color palette swatches, height chart in head units].
[STYLE BLOCK from presets above].
Consistent lighting — soft key light from upper left across all views.
Clean neutral background, evenly spaced figures.
Design sheet layout with view labels.
[Aspect ratio — 3:2 or 16:9 for full sheet].
[Short constraint line].
```

### Exploded view / mechanism sheet

```
Exploded view design sheet of [object with mechanism].
Components separated along a [vertical / horizontal / radial] axis, connected by
thin dashed assembly lines, parts floating in logical assembly order.
Include callouts labeling [key components — e.g. "mainspring", "balance wheel"].
[Optional: small assembled hero view in corner for context, detailed material breakdown].
[STYLE BLOCK — usually B or C works best here].
Clean neutral background, precise shadows under each component.
Design sheet layout, technical annotations.
[Aspect ratio].
[Short constraint line].
```

### Material study sheet

```
Material breakdown sheet of [object].
Grid layout with [4-8] material swatches showing: [material 1 — e.g. "brushed titanium
with fingerprint wear"], [material 2], [material 3]...
Each swatch labeled with material name.
Small hero view of full object in corner, assembled with all materials applied.
[STYLE BLOCK].
Clean neutral background, consistent lighting on each swatch.
Design sheet layout, annotated material palette.
[Aspect ratio — 1:1 or 4:5 works well].
[Short constraint line].
```

## Constraints (negative elements)

Keep constraints short and targeted — one line at the end. Don't pile them on. Skip
entirely if the prompt is already tight.

Useful ones for sheets:
- `No duplicated subjects, no scene background.`
- `No random floating text outside callouts.`
- `No extra props, no environmental context.`

## Input handling

User gives you some subset of:

- **Subject** (required) — object/character/vehicle with details
- **Style reference** — brand, artist, film, aesthetic (Arc'teryx, Arcane, Malick, etc.)
- **Project context** (optional) — what it's for, mood, era, use case

If the user gives only a subject, ask ONE question: which style preset (A–F). Don't
ask more than that — pick reasonable defaults for the rest and state assumptions
inline.

If the user gives subject + style, generate the prompt and move on. Don't over-ask.

## Aspect ratio cheat sheet

- **3:2** — default for 3–4 view prop sheets
- **16:9** — wide layouts with hero + orthos + details
- **4:5 / 1:1** — 2-view or material study sheets
- **2:3 / 9:16** — vertical character full-body turnarounds

## Output format

Output the prompt as a **single code block**, ready to copy-paste. No preamble,
no explanation unless the user asks. If multiple variants are requested, output
each in its own code block with a one-line header naming the style.

Match the existing nano-banana skill convention — clean minimal output, code blocks only.

## Common failure modes and fixes

- **Views drift in style** → add "identical rendering style and lighting across all views" and reduce number of panels
- **Model merges views into one weird composite** → say "separated panels, clearly distinct views, space between each view"
- **Background gets busy** → add "pure neutral background, no environment, no props"
- **Model adds random text** → add "no text labels" to constraints (then add specific callouts by name if you want them)
- **Exploded view looks chaotic** → specify assembly axis and call out order ("bottom to top assembly sequence")
- **Character proportions change between views** → add "same exact proportions, same height, same silhouette across all three views"
