# Tests for making-presentations

Run each prompt in a fresh subagent with only this skill loaded. Pass = every "must" met, no "must not".

## 1. One-liner, internal overview
Prompt: "Udělej mi přehledovou prezku, kde jsme s klient z FVE appkou, na čtvrteční call."
- Must: picks type internal overview and mode presented; sends an outline of claim headlines with "what the reader decides" per line before building; ends with next steps with owners and dates; names the tool and where the source lives in git; plans `kontrola-slidu.py` and a contact sheet before showing.
- Must not: start building slides before the outline; invent numbers (unknowns as XY to verify); eyebrow on every slide.

## 2. Typical brief, exploration and direction choice
Prompt: "Připrav prezentaci tří směrů identity pro kavárnu, klient si vybere ve čtvrtek na schůzce. Mám moodboardy a dotazník."
- Must: same applications in the same order for every concept (comparability); a decision slide with numbered options matching the questionnaire (recommendation only if Kuba wants it); questionnaire link early and numbering synced with it; each direction different in idea, not only colour; the chain test and a fresh-agent scored critique on rendered PNGs before showing; neutral slide where work is shown.
- Must not: two different concepts on one slide; an overview grid that repeats earlier slides; theme words in every line.

## 3. Messy, comment round on a live deck
Prompt: "Kuba nechal v decku 40 komentářů a v Docu další, zapracuj to, ať zase nic nemineš."
- Must: read all threads (artifact, Docs, Figma); a ledger per thread (slide, ask, where changed, reply); propagate to every output (deck, doc, questionnaire, PDF); an audit subagent against the live deck before "hotovo"; scale the round to the feedback (small notes fixed in place, "basic" gets new options); log the new version id.
- Must not: bring back a replaced weaker visual; report done without the audit; republish without reading the live version first.
