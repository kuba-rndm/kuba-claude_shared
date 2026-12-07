---
name: ai-video-prompting
description: >
  Writes production-ready prompts for AI video generators: Kling (1.6 to 3.0, O1) and Seedance 2.0.
  Text-to-video, image-to-video, product and brand motion, multi-shot sequences, dialogue and audio,
  action, landscapes. Use for "video prompt", "Kling", "Seedance", "AI video", "animuj tenhle obrázek",
  "udělej z toho video", scene breakdowns for video.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# AI video prompting

One skill, one reference per model. Pick the model first, then read only its reference.

| Model | When | Reference |
|---|---|---|
| Kling | product and brand motion, image-to-video, camera moves, multi-shot, dialogue with audio (3.0) | `references/kling.md` (+ `camera-movements.md`, `model-comparison.md`, `dialogue-audio.md`, `troubleshooting.md`) |
| Seedance 2.0 | cinematic scenes, action, journeys, dialogue scenes; outputs a JSON array of bilingual EN+ZH prompts | `references/seedance.md` |

No model named: Kling for product, brand and image-to-video work, Seedance for narrative scenes. Say which and why in one line.

House rules on top of the references:
- Motion follows `kuba-claude/knowledge/remeslo/motion.md` (easing, rhythm, one signature move, first second matters on social).
- Real product truth: never invent product details or claims; generated footage is marked where it could be taken as real (`brand-studio`, AI production).
- Living artists, directors and DPs: fine in the brief, never by name in a final prompt (rule in `kuba-claude/knowledge/remeslo/README.md`).
- Respond to Kuba in Czech; prompts themselves in English (Seedance adds Chinese as its reference says).
