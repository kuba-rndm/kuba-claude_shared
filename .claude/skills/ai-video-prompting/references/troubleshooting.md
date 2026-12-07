# Kling AI Troubleshooting Guide

Common failures, their causes, and detailed fixes.

## Generation Failures

### Symptom: Generation Fails Completely
Video never starts or crashes early.

**Cause 1: Element Overload**
Too many distinct objects/subjects in prompt.

*Diagnosis:* Count nouns in prompt. More than 7 = overload.

*Fix:*
```
❌ "Living room with gray sectional couch, glass coffee table, 
flat-screen TV, bookshelf, three plants, area rug, floor lamp, 
side table, artwork, curtains, and fireplace"

✅ "Minimalist living room with gray couch and large window, 
natural light, clean modern aesthetic"
```

**Cause 2: Conflicting Instructions**
Contradictory camera or action commands.

*Diagnosis:* Check for opposing directions.

*Fix:*
```
❌ "Camera pushes in while pulling back"
❌ "Subject runs forward while walking backward"

✅ "Camera starts wide, then pushes in slowly"
✅ "Subject walks forward, pauses, then turns"
```

**Cause 3: Model Mismatch**
Prompt complexity exceeds model capability.

*Diagnosis:* Complex prompt + simple model.

*Fix:* Use higher-tier model or simplify prompt.

---

## 99% Hang

### Symptom: Progress Stuck at 99%
Video processes but never completes.

**Cause: Missing End State**
Open-ended motion with no conclusion.

*Diagnosis:* Check for motions without endpoints.

*Fix: Add explicit endings*
```
❌ "Hair moves in the wind"
✅ "Hair gently moves in breeze, then settles back into place"

❌ "Water ripples across surface"
✅ "Water ripples spread outward, then gentle waves calm to stillness"

❌ "Curtains billow in breeze"
✅ "Curtains billow inward, then fall back against window frame"
```

**End State Vocabulary:**
- `then settles into position`
- `returning to stillness`
- `coming to rest`
- `motion gradually slowing to stop`
- `holds final pose`
- `freezes in place`

**Additional Fixes:**
- Reduce duration (5s instead of 10s)
- Generate during off-peak hours
- Lower resolution if available

---

## Visual Artifacts

### Symptom: Morphing Faces/Hands
Features distort, multiply, or melt.

**Cause: Vague Spatial Relationships**
AI doesn't understand how objects relate.

*Diagnosis:* Check for unclear object interactions.

*Fix: Use explicit spatial language*
```
❌ "Person drinking from glass"
✅ "Person lifts glass toward face, glass rim positioned near lips, 
visible liquid inside glass, head tilted back slightly"

❌ "Person typing on keyboard"
✅ "Hands positioned on keyboard, fingers moving across keys, 
camera focused on overall hand position rather than individual finger detail"
```

**Spatial Vocabulary:**
- `positioned near`
- `making contact with`
- `touching surface of`
- `gripping handle with`
- `fingers wrapped around`
- `resting on top of`

**Hand-Specific Strategies:**
1. Avoid extreme close-ups of fingers
2. Use medium shots for hand actions
3. Keep hands slightly out of focus when possible
4. Prefer static hand positions over complex movements
5. Limit finger articulation (gripping > typing)

### Symptom: Objects Passing Through Each Other
Physics breaks, objects overlap impossibly.

**Cause: Missing collision/contact descriptions**

*Fix:*
```
❌ "Ball flies toward dog"
✅ "Ball traveling through air toward dog's open mouth, 
dog's head tracking ball movement, moment before contact"

❌ "Hands working with clay"
✅ "Hands pressing into clay surface, fingers creating indentations, 
clay deforming under pressure"
```

---

## Camera Issues

### Symptom: Static/Boring Video
No camera movement despite prompt.

**Cause: Missing camera specification**

*Fix: Always include explicit camera*
```
❌ "Woman walks through park"
✅ "Camera: tracking shot following from side at 6-foot distance
Woman walks through tree-lined park..."
```

### Symptom: Wrong Camera Angle
AI interprets differently than intended.

**Cause: Ambiguous camera language**

*Fix: Be ultra-specific*
```
❌ "Camera follows subject"
✅ "Camera tracks from subject's right side, maintaining medium shot, 
moving parallel to walking direction"
```

### Symptom: Jerky/Unstable Movement
Camera motion feels rough.

**Cause: Missing smoothness qualifiers**

*Fix:*
```
❌ "Camera moves around subject"
✅ "Smooth, steady orbit around subject, maintaining consistent distance"

❌ "Push in on face"
✅ "Gentle, slow dolly in toward face, buttery smooth motion"
```

---

## Style/Quality Issues

### Symptom: Generic/Bland Results
Output lacks intended style.

**Cause: Missing style keywords**

*Fix: Add explicit style references*
```
❌ "Person in office"
✅ "Person in office, corporate commercial aesthetic, 
clean composition, professional lighting, premium brand feel"

Style Keywords to Include:
- Aesthetic: "cinematic", "documentary", "commercial", "artistic"
- Feel: "premium", "gritty", "dreamy", "energetic"
- Reference: "film noir style", "music video aesthetic", "90s VHS look"
```

### Symptom: Wrong Color/Lighting
Output doesn't match lighting intent.

**Cause: Vague or missing lighting description**

*Fix:*
```
❌ "Good lighting"
✅ "Golden hour backlight creating warm rim on subject, 
fill light from reflector camera-left, long shadows on ground"

❌ "Dark mood"
✅ "Low-key lighting, single harsh overhead source, 
deep shadows obscuring half of face, film noir contrast"
```

### Symptom: Oversaturated/Unnatural Colors
AI applies too much color correction.

*Fix: Add naturalism keywords*
```
✅ "Natural color grading, realistic skin tones, 
no artificial saturation, documentary color science"
```

---

## Image-to-Video Specific

### Symptom: AI Changes Source Image
Elements from image get modified.

**Cause: Describing what's already in image**

*Fix: Only describe motion*
```
❌ "Woman with dark hair in blue dress in garden with flowers..."
(All this is already visible in image)

✅ "Subject turns head slowly to left, slight smile forming, 
hair moves gently, dress fabric shifts with movement, 
background remains completely static"
```

### Symptom: Wrong Element Animates
Background moves instead of subject.

**Cause: Unclear motion targeting**

*Fix: Specify what moves AND what stays still*
```
✅ "Subject's hair gently waves in breeze, 
face and body remain completely static, 
background frozen in place, 
only hair movement"
```

---

## Content Filter Issues

### Symptom: Prompt Rejected
Content filter blocks generation.

**Cause: Trigger words (often innocent)**

Common triggers:
- Body terms: "shirtless", "bare", "exposed"
- Contact words: "touching", "embracing" (in certain contexts)
- Setting + subject combinations

*Fix: Reword strategically*
```
❌ "Shirtless man running on beach"
✅ "Athletic man in running shorts jogging along shoreline"

❌ "Woman in bedroom"
✅ "Woman in cozy interior with soft morning light"
```

---

## Performance Issues

### Symptom: Very Slow Generation
Takes hours instead of minutes.

**Causes & Fixes:**

1. **High complexity** → Simplify prompt
2. **Peak hours** → Generate off-peak (late night/early morning)
3. **Maximum settings** → Lower resolution/duration for testing
4. **Server issues** → Wait and retry

### Symptom: Credits Wasted on Failures

**Prevention Checklist:**
1. ☐ Count elements (stay under model limit)
2. ☐ Camera specified
3. ☐ End state for I2V motions
4. ☐ No conflicting instructions
5. ☐ Appropriate model for complexity
6. ☐ Test with shorter duration first

---

## Quick Diagnostic

| Symptom | Likely Cause | Quick Fix |
|---------|--------------|-----------|
| Fails completely | Element overload | Reduce to 4 elements |
| Stuck at 99% | No end state | Add "then settles" |
| Morphing faces | Vague spatial | Add explicit positioning |
| Static video | No camera | Add "Camera: [movement]" |
| Wrong style | Missing keywords | Add style descriptors |
| Filter block | Trigger words | Reword innocently |
| Image changes | Describing image | Only describe motion |
| Very slow | Peak hours/complexity | Wait or simplify |

---

## Prevention Best Practices

1. **Start simple** - Test with minimal prompt first
2. **Add incrementally** - Build complexity gradually
3. **Check model limits** - Match complexity to model
4. **Always specify camera** - Never leave out
5. **End your motions** - I2V needs endpoints
6. **Count elements** - Stay under limit
7. **Test short first** - 5s before 10s
8. **Save working prompts** - Build a library
