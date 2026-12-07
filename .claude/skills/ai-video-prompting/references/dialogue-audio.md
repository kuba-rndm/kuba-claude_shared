# Kling 3.0 Dialogue & Audio Reference

Kling 3.0 introduces native audio generation including dialogue, ambient sound, and voice tone control.

## Multi-Shot Generation

Kling 3.0 supports up to **6 shots** in a single output, creating mini-films with automatic transitions.

### Shot Structure

```
Shot 1: [SHOT TYPE] of [SUBJECT] [ACTION]. 
Shot 2: [TRANSITION] [NEW ANGLE] [CONTINUED ACTION].
Shot 3: [CLIMAX SHOT] [DRAMATIC MOMENT].
Shot 4: [RESOLUTION] [ENDING ACTION].
```

### Shot Labels
Always use explicit labels:
- `Shot 1:`, `Shot 2:`, etc.
- Describe framing, subject, and motion for each
- Keep consistent character descriptions across shots

### Transition Language
- `Cut to` - Hard cut
- `Immediately` - Fast cut
- `Meanwhile` - Parallel action
- `Continuing` - Same action, new angle

### Duration Recommendations
| Total Duration | Shots | Pacing |
|----------------|-------|--------|
| 5s | 2-3 | Fast cuts |
| 10s | 3-5 | Balanced |
| 15s | 4-6 | Cinematic |

---

## Dialogue System

### Character Definition (Critical)

**ALWAYS define characters with unique labels:**

```
[Character A: Black-suited Agent]
[Character B: Female Assistant]
```

**NEVER use:**
- Pronouns (he/she/they)
- Generic labels (the man, the woman)
- Changing names for same character

### Dialogue Format

```
[CHARACTER LABEL, VOICE DESCRIPTION]: "Dialogue text"
```

**Voice Descriptions:**
- Tone: `raspy`, `clear`, `deep`, `soft`, `sharp`
- Emotion: `angry`, `fearful`, `calm`, `excited`, `sad`
- Volume: `whispering`, `shouting`, `speaking softly`, `yelling`
- Quality: `trembling`, `steady`, `cracking`, `confident`

### Complete Dialogue Example

```
A tense interrogation room, cold LED lighting, security cameras blinking.

A detective in navy suit leans forward slowly.
[Character A: Lead Detective, controlled serious voice]: "Let's stop pretending."

Immediately, the suspect shifts in chair.
[Character B: Prime Suspect, sharp defensive voice]: "I already told you everything."

The detective slides a folder across table. Paper scraping sound.
[Lead Detective, calm but threatening]: "Then explain why your fingerprints are here."

The suspect's breathing quickens.
[Prime Suspect, voice trembling]: "That's impossible…"
```

---

## Audio Guidelines

### Ambient Sound
Include atmospheric sounds in scene description:

```
"Rain tapping softly on roof"
"Refrigerator hum fills silence"
"Distant traffic, occasional horn"
"Wind through trees, leaves rustling"
"Crowd murmur, glasses clinking"
```

### Sound Effects
Describe sounds with actions:

```
"Door slams shut. Metal echo."
"Glass shatters. Shards scatter."
"Footsteps approaching. Heels on marble."
"Car engine roars to life."
"Phone buzzes on wooden table."
```

### Music Cues
Reference mood/style:

```
"Low atmospheric suspense music hums"
"Soft piano chord enters quietly"
"Tension builds with rising pulse"
"Upbeat electronic rhythm kicks in"
```

---

## Multi-Character Dialogue Rules

### P1: Structured Naming
Characters must have unique, consistent labels.

✅ `[Character A: Black-suited Agent]` and `[Character B: Female Assistant]`
❌ `[Agent] says... Then, he says...`

### P2: Visual Anchoring
Bind dialogue to visible actions. Describe action first, then dialogue.

✅ `The detective slams hand on table. [Detective, angrily]: "Where is it?"`
❌ `[Detective]: "Where is it?" (no visual context)`

### P3: Voice Descriptions
Each character needs distinct voice qualities.

✅ `[Agent, raspy deep voice]` and `[Assistant, clear fearful voice]`
❌ `[Man] says...` `[Woman] says...`

### P4: Temporal Control
Use linking words to control sequence and rhythm.

✅ `Immediately, the other partner turns around.`
✅ `After a pause, she responds.`
❌ Direct back-to-back dialogue (may merge)

---

## Scene Types

### Kitchen Drama
```
Early morning in a suburban kitchen.
Coffee machine bubbling. Toast pops up.

A tired mother flips pancakes.
[Character A: Mom, fast urgent voice]: "Shoes on! We leave in five!"

From hallway, a whining child.
[Character B: Daughter, crying voice]: "I can't find my backpack!"

Older brother groans dramatically.
[Character C: Son, annoyed sarcastic]: "Because you never put it away."
```

### Action Scene
```
Night street. Rain falling. Neon reflections on wet asphalt.

Shot 1: Wide shot of figure sprinting through alley.

Shot 2: POV looking back, flashlight beams sweeping.

[Character A: Runner, panicked breathing]: Heavy gasps, no words.

Shot 3: Close-up of feet splashing through puddles.

Shot 4: Figure ducks behind dumpster. Breathing slows.
[Runner, whispered]: "They're gone... I think they're gone."
```

### Romantic Scene
```
Quiet park bench, late afternoon. Birds chirping. Wind through leaves.

Two people sit side by side, comfortable silence.

[Character A: Partner 1, warm nostalgic voice]: "Remember when we first came here?"

Gentle smile forms.
[Character B: Partner 2, soft tender voice]: "You were so nervous."

[Partner 1, laughing softly]: "I dropped the ring in the fountain."

They both laugh. Hands find each other.
```

---

## Language Support

Kling 3.0 supports multiple languages, accents, and code-switching:

```
[Character A, speaking in French with Parisian accent]: "C'est magnifique."
[Character B, responding in English with slight accent]: "It really is beautiful."
```

### Supported Features
- Multiple languages in same scene
- Regional accents
- Code-switching mid-sentence
- Emotional delivery across languages

---

## Tips for Best Results

### Character Consistency
1. Define all characters at scene start
2. Use exact same label throughout
3. Keep visual descriptions consistent

### Dialogue Pacing
1. Include action beats between lines
2. Use timing words (Immediately, Pause, After)
3. Don't stack 3+ lines without visual break

### Audio Quality
1. Match ambient sound to setting
2. Include subtle sound effects
3. Let music support, not overpower

### Multi-Shot Flow
1. Vary shot types (wide, medium, close)
2. Match cuts to dialogue beats
3. End on strong visual
