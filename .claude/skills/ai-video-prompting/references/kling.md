# Kling Video Prompting Skill

Generate professional, reliable prompts for Kling AI video generation across all models and modes.

## When to Use This Skill

- User wants to generate AI video with Kling
- User needs text-to-video (TTV) or image-to-video (I2V) prompts
- User wants cinematic camera movements, dialogue scenes, or product shots
- User is frustrated with failed generations, 99% hangs, or morphing artifacts
- User wants to create multi-shot sequences or consistent characters

## Quick Reference

### The Universal 4-Part Formula

Every Kling prompt needs these components:

```
[SUBJECT] + [ACTION] + [CONTEXT] + [STYLE]
```

| Component | What It Does | Example |
|-----------|--------------|---------|
| **Subject** | WHO/WHAT with specific visual details | "35-year-old woman with shoulder-length auburn hair wearing emerald coat" |
| **Action** | WHAT HAPPENS with precise movement | "walking purposefully through fallen leaves, pacing steadily" |
| **Context** | WHERE with 3-5 environmental elements | "tree-lined urban park at golden hour, autumn leaves scattered on path" |
| **Style** | HOW WE SEE IT (camera + lighting + mood) | "smooth tracking shot from side, natural afternoon light, documentary realism" |

### Model-Specific Limits

| Model | Max Elements | Best For | Prompt Length |
|-------|--------------|----------|---------------|
| **1.6 Standard** | 3-4 | Simple scenes, Motion Brush | 30-50 words |
| **2.5 Turbo Pro** | 3-4 | Speed, high volume | 40-60 words |
| **2.6** | 5-7 | Complex detail, nuance | 60-100 words |
| **3.0** | 6+ shots | Multi-shot, dialogue, audio | 80-150 words |
| **O1** | 7+ | Video editing, complexity | 50-100+ words |

### Text-to-Video vs Image-to-Video

| Mode | What to Include | What to NEVER Include |
|------|-----------------|----------------------|
| **TTV** | Full scene: subject + action + environment + camera + lighting | N/A - describe everything |
| **I2V** | Motion only: what moves, how it moves, what stays static | Scene description (already in image!) |

---

## Prompt Templates by Use Case

### 1. Product Shot (E-commerce/Ads)

```
Camera: [CAMERA MOVEMENT]
[PRODUCT DESCRIPTION] [ACTION/ROTATION] in [MINIMAL ENVIRONMENT],
[LIGHTING DESCRIPTION], [STYLE/MOOD]
```

**Example:**
```
Camera: Slow 360-degree orbit shot
Luxury silver wristwatch rotates smoothly on matte black pedestal,
subtle reflections shifting on polished metal surfaces,
soft studio lighting with rim light accent, premium product commercial aesthetic
```

### 2. Lifestyle/Brand Content

```
Camera: [MOVEMENT TYPE] following from [POSITION]
[SUBJECT DESCRIPTION] [ACTION WITH EMOTION] in [ENVIRONMENT WITH 3-4 ELEMENTS],
[TIME OF DAY] [LIGHTING], [MOOD/STYLE]
```

**Example:**
```
Camera: Smooth tracking shot following from side at 8-foot distance
Young woman in flowing white sundress walks barefoot along shoreline,
waves gently lapping at her feet, golden sand beach at sunset,
warm backlight creating silhouette rim, carefree summer lifestyle aesthetic
```

### 3. Action/Dynamic Scene

```
Camera: [DYNAMIC CAMERA - tracking/POV/low-angle]
[SUBJECT IN MOTION] [EXPLOSIVE/FAST ACTION] in [HIGH-ENERGY ENVIRONMENT],
[MOTION-SPECIFIC DETAILS: blur, particles, physics],
[LIGHTING FOR DRAMA], [CINEMATIC STYLE]
```

**Example:**
```
Camera: Low-angle tracking shot, slight handheld shake
Professional skateboarder in red hoodie performs kickflip over concrete gap,
motion blur on spinning board, dust particles catching sunlight,
afternoon harsh shadows, urban sports documentary energy
```

### 4. Cinematic Dialogue (Kling 3.0)

```
[SCENE SETTING WITH ATMOSPHERE]
[AMBIENT SOUND DESCRIPTION]

[Character A: ROLE, VOICE DESCRIPTION]: "DIALOGUE"
[ACTION BETWEEN LINES]
[Character B: ROLE, VOICE DESCRIPTION]: "RESPONSE"
```

**Example:**
```
A dim kitchen late at night. Only the refrigerator hum fills the silence.
A plate is set down hard. Ceramic clinks sharply.

[Character A: Exhausted Partner, trembling frustrated voice]: "You never listen to me."

Immediately, the other partner turns around, eyes wide.
[Character B: Defensive Partner, shouting loudly]: "Because you never stop blaming!"

The exhausted partner exhales shakily.
[Exhausted Partner, voice cracking]: "I'm not blaming… I'm begging."
```

### 5. Multi-Shot Sequence (Kling 3.0)

```
Shot 1: [SHOT TYPE + FRAMING] of [SUBJECT] [ACTION]. [DURATION if needed]
Shot 2: [TRANSITION/CUT TO] [NEW ANGLE/FRAMING] [CONTINUED ACTION]
Shot 3: [CLIMAX SHOT] [DRAMATIC MOMENT]
...up to 6 shots
```

**Example:**
```
Shot 1: Wide establishing shot of rainy city street at night, neon reflections on wet pavement.

Shot 2: Medium tracking shot following a woman in a dark coat walking quickly, umbrella tilted against wind.

Shot 3: Close-up of her face, determination in her eyes, raindrops on her cheeks.

Shot 4: Low angle as she pushes through a heavy door into warm amber-lit interior.

Shot 5: Over-shoulder shot revealing a crowded jazz club, saxophone melody rising.

Shot 6: Her slight smile as she spots someone across the room.
```

### 6. Image-to-Video Animation

```
[SUBJECT FROM IMAGE] [SPECIFIC MOTION], [MOTION SPEED/QUALITY],
[WHAT STAYS STATIC], [OPTIONAL: subtle camera movement],
[END STATE: then settles/returns to stillness]
```

**Example:**
```
Subject's hair gently moves in soft breeze, strands flowing naturally to the right,
expression remains static, background completely still,
subtle slow push-in on face,
hair settles back into place after 3 seconds
```

---

## Camera Movement Vocabulary

### Movement Types
| Term | Effect | Best For |
|------|--------|----------|
| `tracking shot` | Camera follows subject | Action, walking scenes |
| `dolly in/push in` | Move closer to subject | Emotion, reveals |
| `dolly out/pull out` | Move away from subject | Context reveals |
| `pan left/right` | Horizontal rotation | Scanning environments |
| `tilt up/down` | Vertical rotation | Height reveals |
| `crane shot` | Vertical + horizontal | Epic establishing |
| `orbit/arc shot` | Circle around subject | Products, heroes |
| `static shot` | No movement | Dialogue, focus |
| `handheld` | Subtle shake | Documentary, tension |
| `POV` | First-person perspective | Immersion, action |

### Angles
| Term | Effect |
|------|--------|
| `low angle` | Subject appears powerful |
| `high angle` | Subject appears vulnerable |
| `eye level` | Neutral, natural |
| `bird's eye` | Overview, maps |
| `Dutch angle` | Unease, tension |

### Framing
| Term | Shows |
|------|-------|
| `extreme close-up` | Detail only (eyes, hands) |
| `close-up` | Face/head |
| `medium close-up` | Head + shoulders |
| `medium shot` | Waist up |
| `medium wide` | Knees up |
| `wide shot` | Full body + environment |
| `extreme wide` | Landscape dominant |

---

## Common Failures & Fixes

### 1. Generation Fails / Garbled Output
**Cause:** Too many elements (7+ objects)
**Fix:** Reduce to 3-5 elements, use category terms ("modern office" not "desk, chair, lamp, plant, window, bookshelf, rug")

### 2. Video Stuck at 99%
**Cause:** Open-ended motion with no endpoint
**Fix:** Add end state: "...then settles back into place" / "...returning to stillness" / "...holds final pose"

### 3. Morphing Hands/Faces
**Cause:** Vague spatial relationships
**Fix:** Use explicit positioning: "right hand gripping handle, fingers wrapped around" not "holding object"

### 4. Static Video (No Movement)
**Cause:** Missing camera direction
**Fix:** Always specify camera: "tracking shot following from side" not just describing scene

### 5. Wrong Style/Mood
**Cause:** Missing style keywords
**Fix:** Add explicit style: "cinematic film grain" / "clean commercial aesthetic" / "documentary realism"

---

## Negative Prompts (What to Avoid)

Include when available to prevent common AI artifacts:

```
Avoid: distorted faces, warped limbs, unrealistic proportions, 
blurry textures, morphing features, extra fingers, text artifacts,
oversaturated colors, unnatural skin smoothing
```

---

## Lighting Vocabulary

| Term | Mood |
|------|------|
| `golden hour` | Warm, romantic |
| `harsh midday` | Stark, energetic |
| `soft diffused` | Gentle, flattering |
| `rim light/backlight` | Dramatic, separation |
| `low key` | Moody, mysterious |
| `high key` | Bright, clean |
| `practical lights` | Realistic, ambient |
| `neon/colored gels` | Stylized, cyberpunk |

---

## Workflow Recommendations

### For e-shop s výživou (bývalý zaměstnavatel)-Style Content (Clean, Minimal, Swiss Design)

```
Camera: [Clean, stable movement - tracking or slow push]
[Subject in minimal black/white clothing] [Product interaction/lifestyle action]
in [clean, minimal environment - white studio OR urban street],
[bright, even lighting OR hard flash aesthetic],
clean composition, Swiss design minimalism, premium lifestyle brand
```

### For PPC/Social Ads

1. **Hook in first 2 seconds** - Start with action or face
2. **Keep elements minimal** - 3-4 max for fast processing
3. **Use 2.5 Turbo Pro** - Speed for volume
4. **5-6 second sweet spot** - Complete before attention drops

### For TV Spots

1. **Plan multi-shot sequence** - Use Kling 3.0
2. **Establish brand aesthetic early** - Shot 1 = mood setter
3. **Build to product reveal** - Save hero shot for climax
4. **Consider audio cues** - 3.0 supports native dialogue/sound

---

## Quick Prompt Generator

When user describes what they want, construct prompt using:

1. **Identify model** (default to 2.6 if unspecified)
2. **Determine mode** (TTV or I2V)
3. **Extract subject** + add specific details
4. **Define action** + motion quality
5. **Build context** (limit by model)
6. **Add camera** (always!)
7. **Set lighting + mood**
8. **Add safety** (end states for I2V, element limits)

---

## References

For deeper details, see:
- `camera-movements.md` - Full cinematography guide
- `model-comparison.md` - Detailed model capabilities
- `dialogue-audio.md` - Kling 3.0 audio/dialogue system
- `troubleshooting.md` - Extended failure fixes
