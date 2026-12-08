---
name: gemini-oponent
description: Runs Gemini as an independent second writer and critic on Kuba's copy, texts, briefs or ideas. Round 1, Gemini writes its own version from the brief, context and data only, without seeing the current output. Round 2, in a separate conversation, Gemini gets the current version and iterates on it. Claude compares the versions, watches for sameness or Gemini pushing its own draft, and makes the final cut. Use when Kuba says zapoj Gemini, zkontroluj s Gemini, druhý názor, ať to napíše Gemini, oponent, nebo když chce text vylepšit dvěma modely.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Gemini as an independent opponent

Purpose: a second model that did not see Claude's draft writes its own version first, so the comparison is real. Then it improves Claude's draft. Claude decides the final text and keeps the facts.

## Access
- Use gemini.google.com in the built-in browser pane, where Kuba is signed in; this is the default (Kuba, 8. 12. 2026: "používej prohlížeč"). Do not ask him to log in to the `gemini` CLI: for personal Google accounts that path is dead (8. 12. 2026, CLI v0.72.1 after a successful Google login: "This client is no longer supported for Gemini Code Assist for individuals … migrate to Antigravity"). The only other route would be a Gemini API key; do not push it. Insert text with `document.execCommand('insertText', …)` into `rich-textarea .ql-editor` and press Return; read the answer from the last `model-response` element (wait 30 to 60 s; `get_page_text` may show only the first line while streaming).

## Run
1. **Brief file first.** Write `<project>/…/gemini-brief.md`: the goal, audience, tone (Kuba's voice, Czech rules: no en or em dashes, short, plain), the hard facts as data, what to write (structure, lengths), "nic nevymýšlej". No current draft in it.
2. **Round 1, blind (conversation A).** New Gemini chat, paste the brief only. Save the answer verbatim to `…-gemini-1.md` with date.
3. **Round 2, iteration (conversation B, a new chat).** Separate conversation so round 1 does not anchor it: paste the brief plus Claude's current version, ask it to rewrite it shorter and stronger, keep facts, same structure. Save as `…-gemini-2.md`. (Use the same chat as round 1 only when the point is to merge both versions; then say so in the log.)
4. **Compare, three columns per item:** current, Gemini 1, Gemini 2. For each item pick the best or combine. Mark in the log what came from where.
5. **Guards:**
   - **Facts:** strike anything Gemini invented (Kuba 27. 11.: "založil jsem čtyři firmy", "excelové modely nepostavím"). Facts only from the project's fact sheet.
   - **Sameness:** if Gemini 1 is nearly the same as the current draft (same structure and most phrases), the brief leaked the draft or is too tight; loosen the brief and rerun round 1 in a fresh chat once.
   - **Self-promotion:** if in round 2 Gemini mostly restores its own round 1 wording instead of improving the given draft, discard that part and rerun round 2 in a fresh chat without any trace of round 1.
   - **Voice:** Kuba's words beat both models; approved lines stay.
6. **Final cut by Claude**, then the usual self-check (render, length, facts). Tell Kuba in two lines what Gemini contributed and what was rejected.

## Files and log
- Keep all rounds next to the output (`gemini-brief.md`, `…-gemini-1.md`, `…-gemini-2.md`), never overwrite; a new run gets `-3`, `-4`.
- One line in the project's `LOG.md`: date, what went to Gemini, what was taken, what was rejected and why.

## Learned
