# Kling AI Model Comparison

Detailed capabilities and prompting strategies for each Kling model.

## Model Overview

| Model | Resolution | Duration | Best For | Complexity |
|-------|------------|----------|----------|------------|
| **1.6 Standard** | 720p-1080p | 5-10s | Simple scenes, Motion Brush | Low |
| **2.5 Turbo Pro** | 1080p | 5-10s | Speed, high volume | Low-Medium |
| **2.6** | 1080p | 5-10s | Detail, nuance | Medium-High |
| **3.0** | 1080p | up to 15s | Multi-shot, dialogue | High |
| **O1** | 1080p | 5-10s | Video editing, complexity | Very High |

---

## Kling 1.6 Standard

### Characteristics
- Most cost-effective option
- **Exclusive Motion Brush feature** for manual control
- Proven reliability with simple prompts
- Best for beginners

### Prompt Strategy
```
[SINGLE CLEAR SUBJECT] + [ONE PRIMARY ACTION] + [MINIMAL CONTEXT 2-3 elements] + [BASIC CAMERA + SIMPLE LIGHTING]
```

### Limits
- Max 3-4 elements
- One action only
- Simple camera movements
- 30-50 words

### Best For
- Simple product rotations
- Basic character animation
- Single-subject scenes
- When Motion Brush control needed

### Example Prompt
```
Camera: Static medium shot with slow push-in
Golden retriever sits on wooden porch, tail wagging gently,
afternoon sunlight, warm cozy atmosphere
```

### Motion Brush Workflow
1. Upload image
2. Write simple motion prompt: "Hair moves gently in breeze"
3. Use Motion Brush to select exact area
4. Draw motion path with cursor
5. Generate

---

## Kling 2.5 Turbo Pro

### Characteristics
- **Fastest generation** of all models
- Optimized for high-volume production
- Good quality at speed
- Best price/speed ratio

### Prompt Strategy
```
[CLEAR SUBJECT] + [SEQUENTIAL ACTION: First... then...] + [3-4 CONTEXT ELEMENTS] + [STRAIGHTFORWARD CAMERA]
```

### Limits
- Max 3-4 elements
- Simple sequential actions
- Single camera movements
- 40-60 words

### Best For
- Social media content at scale
- PPC ads needing quick turnaround
- Batch production
- Time-sensitive projects

### Example Prompt
```
Camera: Smooth tracking shot following from side
Young woman in athletic wear runs along city path,
first jogging steadily, then picking up pace,
morning light, urban park setting, energetic lifestyle vibe
```

### Speed Tips
- Keep elements minimal
- Use category terms ("modern office" not 10 items)
- Single camera movement
- Clear action sequences

---

## Kling 2.6

### Characteristics
- **Latest generation quality**
- Handles complexity that crashes older models
- Improved realism
- Nuanced expressions and micro-movements

### Prompt Strategy
```
[DETAILED SUBJECT] + [NUANCED ACTION] + [RICH CONTEXT 5-7 elements] + [COMPLEX LIGHTING + ATMOSPHERE]
```

### Capabilities
- 5-7 distinct elements
- Complex lighting setups
- Micro-expressions ("slight smile forming")
- Layered atmospheric effects

### Best For
- High-quality commercial content
- Cinematic shots
- Emotional scenes
- Complex environments

### Example Prompt
```
Camera: Slow dolly in with slight handheld movement
Elderly jazz musician in worn burgundy vest, weathered hands,
plays saxophone in smoky underground club, stage light creating
rim glow, scattered tables with silhouetted patrons,
exposed brick walls, vintage microphone stand,
warm amber wash with cool blue accent from bar area,
intimate, nostalgic, authentic jazz atmosphere
```

### Advanced Features
- Multi-step camera movements
- Environmental transitions (day to night)
- Subtle physics (steam, dust, reflections)
- Emotional micro-performances

---

## Kling 3.0

### Characteristics
- **Native multi-shot generation** (up to 6 shots)
- **Native audio** (dialogue, ambient, music)
- Character consistency across shots
- 15-second maximum duration

### Prompt Strategy
```
[SCENE SETTING] + [AMBIENT AUDIO]
[SHOT SEQUENCE with labels]
[DIALOGUE with character labels + voice descriptions]
```

### Capabilities
- 6 distinct shots in one generation
- Synchronized dialogue with lip movement
- Multiple languages and accents
- Character tracking across shots
- Complex narrative sequences

### Best For
- Mini-films
- Dialogue scenes
- Story sequences
- TV spots with speaking talent
- Narrative content

### Example Prompt
```
A quiet café at closing time. Rain patters against windows.
Last customer sits alone, coffee cold.

Shot 1: Wide establishing shot of empty café, chairs upturned on tables.

Shot 2: Medium shot of woman in blue coat, stirring cold coffee.

[Character A: Sara, tired reflective voice]: "I keep coming back here."

Shot 3: Close-up of her face, sadness in eyes.

Shot 4: Over-shoulder shot of barista approaching.
[Character B: Barista, gentle concerned voice]: "We're closing soon."

Shot 5: Two-shot, soft focus background.
[Sara, whispering]: "I know. I just... needed somewhere to be."

Shot 6: Wide shot as she stands, leaving coffee behind, walking toward rain-streaked door.
```

### Dialogue Rules
1. Define characters with unique labels
2. Include voice descriptions
3. Use timing words between dialogue
4. Anchor dialogue to visual actions

---

## Kling O1

### Characteristics
- **Video-to-video editing** capability
- Chain of Thought reasoning
- Handles most complexity
- Edit existing footage with text prompts

### Prompt Strategy (Video Editing)
```
[EXPLICIT ACTION VERB] + [SPECIFIC ELEMENT] + [DESIRED RESULT]
```

### Editing Capabilities
- Swap clothing/objects
- Add environmental effects
- Remove elements
- Restyle scenes
- Color grading changes

### Best For
- Post-production editing
- Style transfer
- Object replacement
- VFX additions
- Complex multi-step scenes

### Video Editing Examples
```
Swap the subject's blue button-down shirt for a burgundy turtleneck sweater.
```

```
Add gentle falling snow throughout the scene, with accumulated snow on surfaces.
```

```
Remove the traffic cone in background left, replace with clean pavement.
```

```
Change lighting from harsh daylight to warm golden hour, 
add lens flare from sun position upper right.
```

### Text-to-Video (O1)
When not editing, O1 handles complexity best:
- Multi-step camera movements
- Sequential actions
- Environmental changes
- Complex choreography

```
Start aerial view of mountain range at dawn,
descend through clouds to reveal climber on cliff face,
tracking shot following climbing motion,
transition to close-up of determined expression as summit comes into view
```

---

## Model Selection Guide

| Need | Choose |
|------|--------|
| Fastest generation | 2.5 Turbo Pro |
| Cheapest | 1.6 Standard |
| Best quality | 2.6 or 3.0 |
| Dialogue/speaking | 3.0 |
| Multi-shot narrative | 3.0 |
| Edit existing video | O1 |
| Complex prompts | O1 or 2.6 |
| Motion Brush control | 1.6 Standard |
| Social media volume | 2.5 Turbo Pro |
| TV commercials | 3.0 |
| Product shots | 2.6 |
| Simple animations | 1.6 Standard |

---

## Prompt Length by Model

| Model | TTV Words | I2V Words |
|-------|-----------|-----------|
| 1.6 Standard | 30-50 | 15-30 |
| 2.5 Turbo Pro | 40-60 | 20-35 |
| 2.6 | 60-100 | 25-40 |
| 3.0 | 80-150 | 30-50 |
| O1 | 50-100+ | 20-40 |

---

## Cross-Model Tips

1. **Always specify camera** - Every model needs camera direction
2. **Count elements** - Respect model limits
3. **End states for I2V** - Prevent 99% hangs on all models
4. **Test first** - Use shorter duration to verify prompt works
5. **Scale up** - Start simple, add complexity if model handles it
