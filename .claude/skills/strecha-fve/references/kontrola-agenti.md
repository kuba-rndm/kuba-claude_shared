# Final review by independent agents (step 10, approved by Kuba 5. 11. 2026)

Before a plan, deck or card goes to Kuba as finished, reviewers who did not see it being made
read it and return concrete findings. They see only the output and the raw inputs, never the
chat or the reasoning behind it.

## Who reviews what

| Output | Reviewers | Why |
|---|---|---|
| Plan (internal) | Technik | the plan is a technical gate; the customer never sees it |
| Deck (intro or full) | Technik, Majitel, Řemeslo, Rozhodnutí | the customer reads it alone, without a salesperson |
| Installation card | Technik (+ Montážník when the card has steps) | the crew works from it on the roof |

Quick mode (default for an intro deck from screenshots): round 1 Technik + Majitel. Full mode
(full deck, first deck for a new segment, anything Kuba sends to a client): round 1 Technik,
Majitel, Řemeslo (the Rozhodnutí lens folded into Majitel after the test A test). Both modes end
with round 2, Marketér alone (below).

## Roles

**Technik.** A PV designer with 15 years of flat and pitched roofs, ballast systems, statics,
fire safety, grid connection and work at height. Reads every slide (PNG and HTML including the
notes), the plan drawings, `vysledek*.json`. May search the web for the address (photos,
description, heritage protection). Does not dissect the installation manuals.
Must answer: (1) does the drawing on the cover and the roof slide match the real building
(the key elements people know it by are all there, even simplified; floors, detached or between
neighbours, facade, setback floors), with the source; (2) do layout,
orientation and edge zones make sense on this roof; (3) are panel count, kWp and Wp the same
everywhere; (4) which risk a designer would raise first (statics, parapet, wind, getting material
up, lightning protection, fire); (5) is every claim about rules, subsidies, heritage backed.

**Majitel (the customer).** Persona by segment: RD owner; chair of an SVJ committee; operations
manager of a company. Knows the property, not PV; has read a bit and knows a few neighbours with
PV. Cares about home or business, money, peace. Reads only the slide PNGs, as the customer will,
no notes. Must answer: (1) what I do not understand; (2) what worries me or makes me distrust it;
(3) what I miss to decide (or to take it to the owners' meeting); (4) do I recognise my building;
(5) what I do after reading, and is it what klient z FVE wants.

**Řemeslo (designer and copywriter).** Typography, hierarchy, rhythm of Czech, consistency of
numbers and units, legibility of drawings at slide scale, advertising phrases, the notes (they are
public with the link). Reads PNG and HTML. Must answer: (1) the three weakest slides and why;
(2) sentences that read as an ad or are imprecise; (3) inconsistencies; (4) drawings: on style,
readable at slide size; (5) internal notes that must not be public.

**Rozhodnutí (behavioural psychologist and B2B marketer).** Decision path (several people, an
owners' meeting), perceived risk, proof and trust, cognitive load, framing of numbers, the next
step. Reads the PNGs. Must answer: (1) the one step the reader should take, and is it clear;
(2) where friction or delay appears; (3) which proof of trust is missing; (4) how XY, "~" and
ranges are framed and what that does; (5) what to add or drop so the decision can be made.

## How to run it
1. Copy the deck's slides to a review folder, plant the canary (change one key number on one
   slide), render with `nahled.py` (PNG per slide and prehled.png).
2. Start the reviewers in parallel as fresh agents (general-purpose, never forks), one brief each:
   role and persona from above, the object in one line (segment, address, what inputs existed),
   the paths (PNG for everyone; HTML with notes and the job's JSON files only for Technik and
   Řemeslo), the five mandatory questions, the output shape and the rules below.
   The review folder holds ONLY the reviewed copy and the job's inputs, never the original deck
   (test B test: Technik found the canary by diffing against the live copy next to it).
3. Check the canary first: a reviewer that missed it is rerun once with a sharper brief.

## Output (every reviewer, same shape)

A table of at most 10 findings, most severe first:
`# | Priorita | Kde (slide id or file) | Co vidím (quote or description) | Problém | Oprava (concrete text or change) | Jistota (ověřeno jak / domněnka)`.
Priorita as in Skills feedback: Vysoká = spoils the output for the customer or states a wrong
fact; Střední = weakens it or forces a workaround; Nízká = cosmetic.
Then the five mandatory questions, each answered with evidence ("Podlaží: kresba 6, fotka 5").

## Against nodding along
- Fresh agents (not forks): no chat, no reasoning, no earlier drafts. They get paths and the
  segment, nothing about what the author thinks is good.
- The brief says the author is not there to please, and that the job is to find what a customer
  or colleague would find first. No praise, no general advice ("zvažte"), no finding without a
  quote or a pointer.
- The five mandatory questions force a look at the known weak spots even when nothing jumps out.
  "Nic" is a valid answer only with what was checked and how.
- At least five findings, or for each missing one the check that came back clean.
- Bold option, the canary: the reviewers get a copy of the deck with one planted defect (a wrong
  kWp on one slide, a sentence promising a saving). A review that misses it is rerun with a
  sharper brief; the canary never reaches the real deck. Costs a copy and one extra minute.

## Two rounds (Kuba, 6. 11.: feedback first, fix right away, then one check)
**Round 1, all reviewers of the mode**, in parallel, as above. Then the skill fixes at once,
without asking, everything it can fix on its own:
1. Merge duplicates across reviewers; a conflict between roles (Majitel wants less, Technik more)
   is decided by Claude and noted.
2. Vysoká: fix, or reject with a one-line reason (a reviewer can be wrong; a business decision is
   Kuba's: battery size, scope, price, what to promise).
3. Střední: fix when it is text, numbers, notes or a drawing input; list the rest for Kuba.
   Nízká: fix when trivial, otherwise list.
4. Write the merged table with a status per row: opraveno / zamítnuto (proč) / na Kubovi.

**Round 2, one reviewer: Marketér.** A fresh agent (B2B marketer with the customer's eyes) gets
the fixed deck (PNG, and HTML for the notes) plus the round-1 table with statuses. Brief: check
every "opraveno" row is really fixed on the slide, that no fix broke something else (numbers,
layout, tone), name at most five new problems, and say in one sentence whether the deck is ready
for the customer. Output: the table with a column "ověřeno / neopraveno / zhoršeno", then the new
problems. The skill fixes what Marketér found unfixed or broken; no third round.

**Report to Kuba**: "Kontrola: N nálezů, opraveno X, zamítnuto Y (proč), na tobě Z; Marketér
ověřil X, nové W." Then the list of Z with one line each.

## Test on test A v1 (5. 11. 2026), four agents in parallel, canary 46 → 64 panels on navrh

| Known defect | Technik | Majitel | Řemeslo | Rozhodnutí |
|---|---|---|---|---|
| Canary: 64 vs 46 panels | yes | yes | yes | yes |
| Cover is another building (balconies, detached) | yes, with sources | yes | yes, but only from the note that admitted it | no |
| Internal notes public | yes | (does not read notes) | yes | (does not read notes) |
| No path through the owners' meeting | no | yes | no | yes |
| Konstrukce slide without a picture | no | no | no | no |

Found and nobody had: the house may belong to a family, not an SVJ (owner check); statics of a
1908 ceiling under ballast; 5 floors not 6; edge zone 1 m vs 0,6 m; the "since 2015" claim
contradicted by its own note. Each agent took 1 to 2 minutes and about 110 thousand tokens.

Lessons: (1) Rozhodnutí overlaps Majitel by about two thirds, so full mode = Technik, Majitel
(with the decision lens added to the persona) and Řemeslo; (2) every role gets the question
"is there a picture wherever the slide needs one"; (3) the review copy keeps the notes, but a
note that admits a known defect is itself a finding (fix the defect, never describe it in the
note); (4) the canary works and costs nothing: keep it.

## Cost
Quick mode three agents (two plus Marketér), full mode four. Round 1 runs in parallel, about 2 to
3 minutes; fixes 5 to 15 minutes; round 2 about 2 minutes. Once per output version at step 10,
never on drafts.
