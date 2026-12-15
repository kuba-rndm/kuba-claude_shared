---
name: making-skills
description: Designs, writes, tests and improves Agent Skills (SKILL.md packages) for Kuba, from a recurring workflow, a finished conversation, a pasted guide or an existing skill. Use when he asks to make, turn something into, fix, slim down, review or package a skill, or when the same multi-step task keeps repeating across chats.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Making skills

Turn a recurring way of working into a skill that triggers at the right moment, stays lean, and carries real taste. Respond in Kuba's language (Czech). Never use the em dash character.

This skill decides **what** goes into a skill and **how it is shaped**. If the `skill-creator` skill is available and the skill needs formal benchmarking (variance runs, description optimization), hand off to it after Step 4.

## How skills work (explain this when he asks)

- At startup only the `name` and `description` of every enabled skill are loaded. Nothing else.
- When a request matches a description, Claude reads `SKILL.md`. Reference files load only when SKILL.md points to them and the task needs them.
- Activation is automatic, by description. He can also name it ("použij brand-studio"). In Claude Code `/skills` lists them. So the description is the trigger; a weak description means a skill that never fires.

## Step 1: Find the real job (before writing anything)

Ask at most 3 questions, clickable when possible. Get:

1. **The recurring task.** What does he do again and again? Evidence beats wishes: ask for 2 or 3 real past examples (chats, documents, outputs he liked and disliked).
2. **The failure.** What goes wrong when Claude does it without a skill? This is what the skill must fix. No failure, no skill.
3. **The trigger.** What words would he use when he needs it? These go into the description.

If the input is a finished conversation, extract: context he provided repeatedly, corrections he made, the format of the final approved output. Those three are the skill.

If it does not recur or has no failure, say so and recommend a saved prompt or a project instruction instead. Not everything deserves a skill.

## Step 2: Write three test inputs first

Before the skill exists, write three realistic prompts that cover the range (for example: a one-liner, a typical brief, a messy complex case). For each, write what a good result must contain and what it must avoid. These are the evals. Keep them in `tests.md` inside the skill folder.

## Step 3: Shape the skill

**Name:** lowercase, hyphens, max 64 chars, gerund preferred (`reviewing-packaging`, `writing-claims`). Never "claude" or "anthropic". No `helper`, `tools`, `utils`.

**Description (the most important 1024 characters):** third person, says what it does AND when to use it, includes his actual trigger words in Czech and English. Test: could Claude pick this skill from 50 others based on this line alone?

**Body, `SKILL.md`, under 300 lines** (hard ceiling 500):
- Start with what the skill is for and the house rules in a few lines.
- Then the workflow as numbered steps. For multi-step work give a copyable checklist.
- Then a table: task type to reference file.
- End with a `## Gotchas` section, empty or with known failures. This becomes the most valuable part over time.

**References:** one level deep only (SKILL.md links to every file directly, files never chain to other files). Files over 100 lines get a short table of contents at the top. Name files by content (`claims.md`, not `doc2.md`).

**Templates:** strict when the format must be exact, flexible ("sensible default, use judgment") otherwise. One input/output example teaches style better than a paragraph about style.

**Scripts:** only when a step is fragile or repetitive (validation, conversion, counting). Handle errors inside the script. Document every constant. State clearly "run this" vs "read this".

## Step 4: Write it lean

- **Claude is already smart.** Delete anything Claude knows anyway (what a PDF is, what a tagline is). Keep only what is specific to Kuba, his clients, his taste, his tools, his past failures.
- **Match freedom to fragility.** Open creative work gets goals and principles. Fragile steps (file formats, legal claims, client deliverables) get exact rules.
- **Operationalize adjectives.** "Bold", "crafty", "premium", "clean" mean nothing to an agent. Translate each into a rule: what to do, how much, what never (Bakaus: an adjective with nothing behind it is decoration).
- **Carry taste, not defaults.** Shared skills make everything converge. Put his opinions, references he actually named, and explicit don'ts into the skill. Without don'ts, output drifts back to the model's default within paragraphs.
- **One term per concept.** Do not alternate "brief", "zadání", "assignment" for the same thing.
- **No time-sensitive facts in the body.** Tool versions, prices, trends go into a dated reference file that can be replaced.
- **Never invent his preferences.** Use what he said or did; mark guesses as provisional.

## Step 5: Test like a stranger

Run the three test inputs as if you had never seen this conversation (ideally a fresh chat or a subagent with only the skill loaded). For each:

- Did the skill trigger from the description?
- Did it read the right reference and only that?
- Does the output meet the "must contain / must avoid" list?

Report a short pass/fail table. Fix, rerun the failed case, stop when all three pass. Then show Kuba one real output, not the skill text. He judges results, not instructions.

## Step 6: Install and hand over

- Folder name must equal the `name` field. The skill lives in `.claude/skills/<name>/`; install it with `ln -s .claude/skills/<name> ~/.claude/skills/<name>` and add its row to `.claude/skills/README.md`. No zip, nothing uploaded to claude.ai.
- Run the em dash check and the frontmatter check (name format, description length).
- Tell him in 3 lines: what it does, how it triggers, and that it is installed (symlink in place).

## Improving an existing skill

1. Read the whole current skill first.
2. Collect the failures (his complaints, wrong outputs). Each failure becomes either a gotcha line, a stronger rule, or a test input.
3. Change the smallest thing that fixes it. Prefer moving content out of SKILL.md over adding to it.
4. Rerun the tests. Deliver the complete updated folder, never a partial patch.

Watch for: files never read (cut or signal better), files read every time (move into SKILL.md), rules ignored (rewrite as MUST with a reason).

## Kuba's conventions for all his skills

- Instructions in English, output in the user's language (Czech by default).
- No em dash anywhere, in skill text or outputs.
- Short outputs, decisions first, clickable questions (AskUserQuestion) instead of questionnaires.
- Separate facts, user statements and assumptions. Never invent numbers, references or preferences.
- Push back once, briefly, with a reason, then do the work.
- Keep systems small. He explicitly rejected over-sophisticated setups (six process documents for an untested practice). If a skill needs more than five reference files, question it.
- Every skill ends with a `## Gotchas` section.

See `references/checklist.md` for the pre-delivery checklist and `templates/SKILL-template.md` for a starting skeleton.

## Gotchas

- Do not write the skill before having real examples; skills from imagination read generic.
- Descriptions that only say what, not when, rarely trigger.
- Long explanatory prose in SKILL.md costs context on every use. If it reads like an article, it belongs in a reference file or nowhere.
