---
name: plan-stranka
description: Turns a plan or brief that someone must approve (brand plan, web brief, job scope, campaign plan, bigger system change) into one interactive HTML page with a claim tree, one example per claim, decisions with a preselected recommendation and a single copyable answer. Use for "plán ke schválení", "zadání pro klienta", "udělej z toho plán", "co mám odsouhlasit".
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Plan page

1. Copy `kuba-claude/templates/plan-stranka/plan.html` next to the project (never edit the template) and read `templates/plan-stranka/README.md`.
2. Fill only the JSON in `<script id="plan">`: goal in one sentence; claim tree (Proč with a sourced quote › Co uvidí with an example › Jak › Kde), max 3 levels and 5 children, each claim one true-or-false sentence under 12 words; 2 to 5 options per decision with your recommendation preselected and one-line reason; `sdilene` and `nemeni_se`. Facts without a source are XY (`standards/fakta-a-cisla.md`).
3. Check it before showing: open it in the browser pane, open every claim, run Odpovědět once and read the generated answer.
4. For Kuba: publish as a private artifact or open in the pane. For a client: only with Kuba's yes; swap colours and font in `:root`.
5. When the answer comes back: decisions into `docs/decisions/`, open items into `open-questions.md`, a line into the project `LOG.md`.
