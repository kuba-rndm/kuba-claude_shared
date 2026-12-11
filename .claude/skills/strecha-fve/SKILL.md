---
name: "strecha-fve"
description: Turns whatever arrives about a roof (satellite or Street View screenshots, drone shots, phone photos, drawings, cadastre, measurements, sketches, briefs, notes, price offers, consumption data) into a roof plan, drawings, an installation card from the K2 manuals, visuals and the best offer deck the inputs allow, for family houses, flat roofs of apartment buildings (SVJ) and halls, for klient z FVE. Use when someone asks how many panels fit, wants a roof plan or layout for a house (plánek střechy, rozmístění panelů, kolik panelů se vejde, FVE na střechu, zaměření z dronu, výkres střechy, montážní karta, nabídka pro rodinný dům, poptávka FVE).
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Střecha FVE: from photos to offer

Builds ONE roof model from the inputs and derives everything from it: plan, drawings,
installation card, visuals, offer deck. Users: Kuba, technik klienta, klient. Talk Czech, write
outputs in Czech, never use long dashes. The skill is self-contained: templates, logo,
tokens and the default K2 procedure are in `assets/`.

## House rules
- Numbers only from inputs, scripts or the user. Missing = XY plus an item in K ověření.
- Never rescale the whole roof because of one dimension. A conflicting edge is reported
  with a hypothesis and goes to re-measurement.
- Prices from klient z FVE first: rows of a cenová nabídka or a price list they sent, checked
  (references/ceny.md). Without them only an orientační odhad from the working price list
  (references/cenik.md): a range, labelled, basis in the notes, never as an offer. Savings and
  payback from an estimate go on a slide only when the user asks for a model example: labelled
  MODEL, with ranges and assumptions on the slide (`references/nabidka-rozsirena-rd.md`);
  otherwise the notes.
- Every offer deck has the charging slide (`nabijecka`), whether or not the brief mentions a car.
- Hand-written notes you do not understand: list and ask, never interpret.
- Everything is internal until Kuba releases it. No external actions (e-mail, Drive)
  without an explicit instruction. Nothing with XY goes to a customer.
- Customer names and addresses stay out of anything shared.

## Inputs scale the output
The skill must work from the least (two screenshots: satellite and Street View) and use
everything more that arrives. Never wait for a document that may not come.

| What came | What it unlocks |
|---|---|
| Satellite + Street View only | plan with ranges, axonometry, short intro deck (12 slides), visuals |
| + drone, phone photos, LiDAR, measurements, sketch | counts per face, kóty, the plan at a higher accuracy level |
| + drawings (DSP, project), cadastre | exact outlines, technology on flat roofs, north from the sheet |
| + consumption data (15-min CSV, xlsx) | energy balance, battery variants, the full deck (19 slides) |
| + numbered requirements, project drawings, technical report, photos | the extended family-house offer: requirements point by point, survey sources, wiring, monthly production, price estimate, model of savings (`references/nabidka-rozsirena-rd.md`) |
| + klient z FVE price offers (CN) or price list | cena, návratnost, servis and záruky slides filled; a budget sheet |
| + brief, notes, voice message, chat screenshot | the customer's goal and limits in the deck, K ověření updated |
| + supplier manuals | real installation steps and rules in the card |
| + K2 Base report (late, optional: `k2base.py`) | part quantities, ballast and loads per block in the card, mismatches with the plan listed |
| + an edited deck (PDF/PPTX) from klient z FVE | merge their edits into the live deck, slide by slide, say what changed |

**Modules on top** (references/moduly.md): Varianty, Doplňky (baterie per OM, ohřev vody,
nabíječky), Odhad ceny, Srovnání s konkurencí, Prodejní nadstavba, Studie, Podklady a obhlídka,
Zápis zakázky. Each switches on by its trigger in the inputs; say which and why in one line.
Modules add slides or documents; they never rewrite the base templates. A new kind of input or
request becomes a new module, not a change to an existing one.

Every new input: read it all (transcribe audio, read screenshots), say in one line what it
changes, check it against what we have (numbers, panel specs, block names) and list conflicts.
Then rebuild only what it touches. Extra documents when the inputs call for them: a budget
(Sheets) from several price offers, a site checklist, a K ověření list for the customer.

## Workflow

**Quick preview** ("bez detailů, rovnou deck"): skip the confirmation gate, but say so on the
cover ("náhled, plánek nepotvrzený") and in every aside; the photo check and the review stay.

**Quick question** ("kolik se vejde", numbers only, no photos): steps 1, 3 and 4 only.
Write a minimal `zakazka.json`, run `vypocet.py`, answer in chat with the count per
face (both orientations), the level `rozměry od uživatele` and what is unknown.
Offer the plan, do not build the rest unasked.

**Full job:** copy the checklist into the task list. Two phases, one hard gate between them.

```
PHASE 1: PLAN
[ ] 1 Inputs and accuracy level
[ ] 2 Size estimates A and B          (gate: A vs B > 4 %)
[ ] 3 Model, measurements             (gate: edge does not fit, hip roof does not close)
[ ] 4 Layout, both orientations       (script proposes; user switches in the plan)
[ ] 5 Plan artifact with variants, manual editor and confirmation block, one URL
    GATE: user picks orientation, resolves K ověření, confirms panel + procedure in the plan
PHASE 2: AFTER CONFIRMATION (read potvrzeni/plan first)
[ ] 6 Drawings: axonometry, faces with kóty, stages, curve, detail; yield (vynos.py)
[ ] 7 Installation card
[ ] 8 Design canvas with the visuals
[ ] 9 Offer deck: full if consumption data, else intro
[ ] 10 Check: numbers against vysledek.json, card steps against the manual PDF, XY list, open the card and deck once, independent review agents
```

1. **Inputs.** List what came: drone, satellite, phone photos (LiDAR .usdz/.obj/.ply), project,
   K2 Base report, hand measurements, sketch, a supplier manual. Run `scripts/exif.py` on photos,
   cadastre footprint with `scripts/ruian.py` (two steps, WebFetch in between). Look the address up
   in the Památkový katalog (pamatkovykatalog.cz: the building, a památková zóna or rezervace);
   the result, found or not found, goes to K ověření and to the rozhodnuti slide; never write
   "není památka" without that lookup. Owner and segment from the cadastre (SVJ, a person, a
   company) before choosing the deck's texts. Set the accuracy level (`references/pravidla.md`). No drone: satellite, marked. Only Street View: principle and
   range, no count. Unclear notes go to the user now and into `k_overeni`.
2. **Size estimates.** A from data, B from the photo with at least three references.
   `scripts/meritko.py`. Exit 2 = stop: show its table and the hypothesis, ask.
3. **Model.** Write `zakazka.json` (`references/zakazka.md`), run `scripts/vypocet.py`.
   Exit 2 = stop: show the rows that do not fit with their hypotheses, ask for re-measurement.
   Continue only when the user says so (the plan can go out with the alert on top).
4. **Layout.** Panel from the inputs, else ask (catalogue in `zakazka.md`). The script computes
   both orientations and proposes one per face (more panels, tie = na výšku); do not ask, say it
   can be switched in the plan. Requested counts go to `cile`.
5. **Plan.** When the layout depends on a decision, or the roof needs more than one job file,
   build each as its own result and join them with `scripts/sloucit.py spec.json vysledek.json`
   (variants in a dropdown, one recommended; a variant with a condition is never recommended).
   Then `scripts/plan.py vysledek.json plan.html --verze n`, publish with the `db`
   capability (`references/vystupy.md`). Same path every version. Tell the user to pick the
   orientation, deal with K ověření and press "Potvrdit" in the plan. Stop here.
A gable family house gets its cover and roof drawing from `scripts/kresba_rd.py` (vystupy.md),
   never from izometrie.py.
6. **After "potvrzeno".** Read `potvrzeni/plan` with ArtifactData, write it into `zakazka.json`
   (`orientace`, and `rozmisteni` when faces were hand-edited; `kolize` goes to K ověření and to the
   user before anything else), rerun `vypocet.py`. Choose the procedure: `assets/k2/basicrail-vlnity-plech.json` by default,
   or a new `postup.json` from a manual the user uploaded; the confirmed `krytina` must match it.
   No procedure for that covering (e.g. tašky): ask once for the manufacturer's manual (PDF); without
   it build everything anyway and the card leaves the steps out (layout, rows and zones stay).
   Then drawings: `satelit.py` for the `prostredi` positions, `izometrie.py --prostredi
   --bez-popisku`, `koty.py` (plus `--etapa 0..5`), `vyroba.py`, `detail.py`; `png.py` for
   transparent PNGs. Yield: `scripts/vynos.py vysledek.json vynos.json [--okoli stin_okoli.json]`
   (PVGIS per face, cached in `pvgis/` next to vynos.json, minus year-round shade; flat roofs the
   same with `vysledek_rovna.json`). Its kWh feed the vyroba and mesice slides, `model_rd` and
   `bilance` blocks feed those scripts. Neighbours and trees with estimated heights go to K ověření.
7. **Installation card.** `scripts/montaz.py vysledek.json montaz.html postup.json detail.svg`.
   The K2 consent and the "návod od výrobce" block follow `potvrzeni` automatically.
8. **Design canvas.** Four artboards from `assets/canvas/`. Every building drawing in two versions:
   čistá (just the object and its technology) and s okolím (neighbours, street, greenery and the plot
   line in grey `line-ghost` #A9B1C4, roads and paved areas `ground` #ECE8DF; never navy or yellow).
   **Keep the SVGs reusable:** assets uploaded into a Design canvas or a deck can never be read back by
   a later session, so every drawing is also saved as SVG (not only PNG) into the klient z FVE design
   system ((soukromý artefakt)), group Ilustrace, named
   `zakazka-<slug>_<pohled>.svg` and `..._okoli.svg`, with its record added to `design-system.json`.
   No customer name or address in the file or its name; the design system stays internal.
9. **Offer deck: pick by the data, do not ask.** Consumption data in the inputs (15-min profile,
   or at least monthly or yearly consumption with a price per kWh) → the full nineteen-slide deck
   from `assets/nabidka-podrobna/` (`references/nabidka-podrobna.md`) with `bilance.py` behind it.
   No consumption data → the intro deck, twelve slides from `assets/nabidka/`
   (`references/nabidka-slidy.md`); with rich attachments extend it by
   `references/nabidka-rozsirena-rd.md`. Say in one line which one and why; the user can switch.
   The templates speak to a family house: for an SVJ or a company swap the segment texts
   (nabidka-slidy.md, Segment texts) before writing the slides. Wp, panel type, counts and
   orientation always from the confirmation, never from a template.
10. **Check.** Every number on the card, canvas and deck against `vysledek.json`; `nahled.py
    ... --wp <confirmed Wp>` for the deck: every KONTROLA line (unfilled slot, a Wp that is not the
    confirmed panel's) blocks publishing; look at the contact sheet; screenshot the card. List all
    XY with who supplies them. **Drawings against the photos**, one line each: every key element
    of the character list present (simplified is fine, missing is not), floors, detached or
    between neighbours, street side and north, facade kinds, masses without PV
    (`references/vystupy.md`, Graphics). `python3 scripts/test_geom3d.py` after any drawing change.
    A reported visual error follows the isolate, numbers, fix, recheck routine in vystupy.md;
    never "opraveno" before the isolated part checks out.
    **Then the independent review in two rounds** (`references/kontrola-agenti.md`). Round 1: fresh
    agents that did not see the work read the rendered deck (and the plan or card), quick mode
    Technik + Majitel for an intro deck, full mode Technik, Majitel, Řemeslo for anything that goes
    to a client; plant the canary in their copy. Fix right away everything that is not Kuba's
    business decision. Round 2: Marketér alone checks the fixes against the round-1 table. Report
    "Kontrola: N nálezů, opraveno X, zamítnuto Y, na tobě Z".
    The card against the manual: `scripts/kontrola_navodu.py assets/k2/<system>.json --stranky dir`.
    Every number it does not find: open that page image and look. Only in a drawing = add it to
    `kontrola_ok` with where you saw it; different in the manual = fix the procedure file, rerun.
    Publish the card with the manual PDF the script copied next to it (steps link to its pages,
    plus the manufacturer's online page); the card does not repeat the manual's drawings.

**Flat roofs and buildings with a load profile** (bytový dům, SVJ, hala; drawings of the roof,
technology on the roof, a 15-min consumption CSV): replace steps 3 to 5 with
read the north arrow of every sheet first (`sever_deg` per block) →
`rovna.py` (východ-západ and jih layouts on ballast, capacity per block, north rule recommends) →
`bilance.py` (energy balance per odběrné místo, variants with and without battery) →
`plan_rovna.py` (plan with a layout switch per block, variants, bilance charts and confirmation of
panel, layout, variant and panels per block). Rules for vz and jih: references/rovna.md, never
pick the row axis by panel count. Phase 2, all of it every time, from the confirmed layout:
save `potvrzeni/plan` as `potvrzeni.json` and run `rovna.py ... --potvrzeni potvrzeni.json` (layout,
panels per block, hand edits and panel power from the confirmation; replaces `--volba --rozmisteni`),
then `izometrie_rovna.py ... g/izo.svg --na-miste` for the drawings
(technical slides; the card's Situace reads `g/izo.svg`),
`fasady_rovna.py` for the cover axonometry, shapes first: the silhouette and massing of the house,
then the 3 to 6 key elements people recognise it by (balcony, bay window, tower, cornice, portal,
sculpture), each drawn simplified (a missing type is built from `tvar` or a mass); then neighbours,
street or plinth; all only from the photos,
no consumption data yet: `-` instead of the bilance file (plan and card still build),
`montaz_rovna.py` for the working checklist (always built; without the system manual it has no
steps and says so), the Design canvas (five artboards: axonometry with and without callouts,
layout, July day, months), and the offer deck chosen by step 9 (with a consumption profile,
which an SVJ or a company usually sends: the full 19-slide deck (panely optional)).

Update `zapis.md` and its project mirror (M8). Finish with: the headline numbers (panels per face, kWp), what is XY or open and who answers it.
No recap of steps.

## Load only what you need
| Task | Read |
|---|---|
| Accuracy levels, plan rules, zones, shading, yield (PVGIS, accuracy), pilot lessons | `references/pravidla.md` |
| Writing `zakazka.json`, edge ids, panel catalogue | `references/zakazka.md` |
| Plan, confirmation, graphics, card, canvas, customer wording | `references/vystupy.md` |
| The twelve offer slides, slots, assets, the charging slide | `references/nabidka-slidy.md` |
| Inquiry with rich attachments: added slides, price estimate, savings model (`scripts/model_rd.py`) | `references/nabidka-rozsirena-rd.md` |
| Default mounting procedure (shape for any other supplier) | `assets/k2/basicrail-vlnity-plech.json` |
| Flat roofs, energy balance, flat-roof card | `references/rovna.md` |
| Detailed offer deck (19 slides) | `references/nabidka-podrobna.md` |
| Supplier manuals → installation rules, which file for which roof | `references/navody.md` |
| Price offers from klient z FVE: reading, checks, slides | `references/ceny.md` |
| Estimating a price without an offer, market prices for options | `references/cenik.md` |
| Modules (variants, add-ons, competitor, sales deck, study, podklady, job log), consumption estimates, add-on illustrations | `references/moduly.md` |
| Final review by independent agents: roles, prompts, canary, how findings become fixes | `references/kontrola-agenti.md` |
| Examples of job files | `tests/pilotni-rd.json` (L hip roof, drone, K2), `tests/rd-sedlo-okno.json` (gable, sketch only, roof window, neighbour), `tests/rd-vikyr-satelit.json` (hip and gable, wall dormer, satellite and photos only, prostředí) |

Scripts need Python 3.12+ (they use 3.12 f-strings; macOS system Python 3.9 fails) with shapely, numpy, Pillow (png.py and nahled.py also Playwright with Chromium). On Kuba's Mac use `~/.venvs/fve/bin/python`. Install only when a script says it is missing
(one `pip install shapely --break-system-packages`, once per session).
**Run without permission prompts:** call every script by its full path, one plain command per call
(`python3 /path/to/skill/scripts/rovna.py rovna.json vysledek_rovna.json g`), from the job folder in
the scratchpad. Keep all job files (inputs, results, PNGs) in that scratchpad folder. Never `cd`
into the skill folder, never chain commands with `cd ... &&`, `;` or pipes, never write into the
skill folder (copy logo or ekosystem.png to the scratchpad before uploading). Every script prints
its usage without arguments.
Regression: `python3 tests/regrese.py` (all OK before handing over a change; it also runs
`scripts/test_geom3d.py` for the drawings).

## Don't
- Don't write installation steps, spacing, torques or ballast from research or memory: only from a supplier manual or planner report klient z FVE supplied, each with its page (references/navody.md).
- Don't pick a flat-roof row axis by panel count: north arrow first, vz ridges north-south, jih rows east-west.
- Don't build the card, canvas or deck before the plan confirmation is read back.
- Don't estimate dimensions in prose. Pixels and references go through `meritko.py`.
- Don't place panels from K2 as they are: K2 ignores lightning protection.
- Don't leave out a key element of the house (a striking balcony, bay window, tower, cornice):
  draw it simplified. Don't add windows, balconies, antennas or surroundings that are not in the
  photos; a facade without photos is a clean mass. Don't compute wall normals by hand: `scripts/geom3d.py`.
- Don't put a bare mass on the cover: neighbours, street or a plinth.
- Don't paint panels yellow. Yellow is technology and callouts only.
- Don't upload drawings only as PNG into one canvas or deck: the SVG (clean and s okolím) also goes to the design system.
- Don't write mounting steps, spacing or torques from memory.
- Don't promise an installation date or a saving.
- Don't show a payback on a slide without a klient z FVE price unless the user asked for a model
  example; then label it MODEL and show ranges and assumptions, never one number alone.
- Don't drop the charging slide, and don't write amounts or prices into this skill.
- Don't bend the base templates to one job: put the job-specific part into a module.
- Don't trust a yield the customer brought (e.g. 1 460 kWh/kWp for Prague): flag it.

## Gotchas
- A wing rectangle of an L or T must run through the main rectangle to its far eave,
  otherwise a buried hip creates a false face. Check the overlay.
- `A.vyska` is the distance eave to ridge on the roof, not to the highest point of an
  irregular face.
- WebFetch summarises pages: always ask it for raw JSON verbatim for RÚIAN.
- Fonts load from Google Fonts; offline renders fall back to Arial, that is fine.
- A sketch measured on the roof gives true lengths: the slope then changes only the
  drawing, not the panel count. Say so instead of blocking on an unknown slope.
- A semi-detached house: the shared edge still gets the 0,2 m zone; draw the neighbour
  as `okoli` so the drawing reads right.
- The customer's wish (e.g. "naležato") can lose to the confirmed plan: keep the wish in
  `k_overeni` and the rozhodnuti slide, so the salesperson explains it.
- No measurements at all (satellite with a scale bar plus photos): rectangles from the satellite
  rotated to the street axis, heights from a frontal photo scaled by a known width; say it is
  ± 0,5 m and run the uncertain variant (gable or hip, dormer roof) as a second job file.
- Slides and Design types refuse files generated by a script: write each file with the file tool.
- The address is usually in the brief or on the map screenshot (Mapy.cz label): read it from
  there before writing XY.
- Company facts for the kdo slide come from the client's documents and website, not from memory.
- Lightning conductors seen on a drone shot: model them as thin obstacles with `vyska: 0` (they
  keep the clearance in rovna.py, the drawings skip them). Their trace is a guess: K ověření.
- Several buildings (SVJ): drawings and deck name blocks by what the customer knows (č. p.), not
  A/B. For the deck, copy vysledek_rovna.json with `nazev` "č. p. XXX" etc. before drawing.
- Customer already holds a third-party study: compare our capacity with its maximum and its
  recommended size on the slides (M4), and present full capacity as the proposal only together
  with surplus use (M2) and the cheaper variant (M1).
- Several buildings with their own HDS: size, battery and sharing per building. Sharing between
  buildings pays full distribution and adds almost nothing; one battery for all does not work.
- A study that counts with a "dotace": check the programme today (NZÚ for apartment buildings is
  a loan with interest compensation, a renovation passport required) and ask what decision the
  customer actually holds.
- Keep `zapis.md` from the start (M8): long jobs outlive the context.
- After a confirmation that changes the counts, existing outputs are updated, not rebuilt: rerun the
  model (variants, batteries, price) on the confirmed kWp, swap the plan and cover images, then grep
  every deck, study and doc for the old panel count, kWp, yield, benefit and price before saying done.
  Look again for a better variant on the new numbers (an SVJ job: up to 100 kWp with batteries gave
  almost the benefit of the full roof without battery for about three quarters of the price).
- Paybacks in a study and its decks use one basis (with or without DPH, which rate); say which.
- Apartment roofs on K2: explain differences against technik klienta's K2 by rules (manual, klient z FVE offsets,
  construction overhang, shadow of tall objects), never by tuning parameters until the count matches.
  Read the D-Dome manual in references/navody-pdf before guessing any distance. The cadastre outline
  is the building footprint: overlay it on the map and other sources first.
