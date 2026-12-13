---
name: packing-modules-on-area
description: Packs rectangular modules (solar panels, tiles, raised beds, stands, boxes, parking bays) into one flat or sloped area with clearance zones around edges, obstacles and lines, in both orientations, and lists near-miss slots for a human to judge. Use when someone asks how many fit, wants a layout or rozmístění on a roof face, wall, plot or floor (kolik se vejde, rozmístění panelů, rozvrh plochy, layout modulů, how many panels fit).
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Packing modules on an area

One area, one module size, clearance rules: the script finds the layout with the most modules
and says what is near-miss. Talk Czech to Kuba, no long dashes.

## House rules
- Only numbers from the input, a measurement or the user. A missing dimension is XY, never a guess
  in prose. Dimensions from photos go through `measuring-from-images` first.
- The headline count holds only modules that fully respect every zone. Near-miss slots
  ("k ručnímu posouzení") and modules over the requested count ("navíc") are reported apart.
- Clearances come from the user, a standard or a manufacturer's manual, with the source. Without
  one, use the defaults below and say they are defaults.
- Never shrink the area to make a count match someone else's number. Explain differences by rules
  (zones, gaps, orientation), not by tuning.

## Workflow
1. **Area.** Outline in metres in the plane of the area. A sloped surface (roof face, ramp) uses
   TRUE lengths in that plane, `v` up the slope from the lower edge. Several faces = one run each.
2. **Zones.** Edge clearance (`okraj`), obstacles with their own clearance (`prekazky`, box or
   circle), lines with a clearance (`cary`: conductors, joints, paths). Each with its source.
3. **Module.** Long side `d`, short side `s`, gap `mezera`, all in metres, from the datasheet.
4. **Run** `python3 <skill>/scripts/rozmistit.py vstup.json vysledek.json [nahled.svg]` from the
   work folder (full path to the script, never `cd` into the skill). It computes both
   orientations and proposes the one with more modules; a tie goes to `vysku` (long side up `v`).
5. **Report** in one block: count per orientation, the proposal, near-miss slots with reason and
   depth, extras over `cil`, which clearances were defaults. Show `nahled.svg` (or its PNG via
   `drawing-isometric-illustrations/scripts/png.py`) next to the numbers.
6. **Check.** Count the modules on the picture once against the number. A user who wants the
   other orientation gets it from the same result file, no rerun needed.

Input format and all keys: the docstring of `scripts/rozmistit.py` (run it without arguments).
Example: `tests/priklad.json` (10 × 6 m face, chimney, down conductor, requested 18).

## Defaults (use only when nothing better is given, and say so)
| Zone | Default | Typical source that replaces it |
|---|---|---|
| Edge of the area | 0,2 m | fire code, wind zone, mounting manual |
| Lightning conductor, air terminal | 0,5 m | lightning protection designer |
| Chimney, vent, roof window | 0,3 m | manual, chimney sweep |
| Near-miss tolerance | 15 cm deep or 0,05 m² | the person who signs the layout |

## Not in the model
Structural load, wind and snow zones, string design, row-to-row shading on flat roofs (use
`modeling-sun-and-yield`), access paths unless given as `cary` or `prekazky`. Say so when the
count goes to anyone outside.

## Test
`python3 <skill>/tests/test_rozmistit.py`: an empty 10 × 6 m area gives 24 portrait and 20
landscape (computed by hand); no module may touch a zone. Run it after any change to the script.
Needs Python 3 with shapely.

## Gotchas
- An outline from the cadastre is the WALL; a roof adds its overhang on every side.
- On an L or T roof, each face is its own area; a buried corner of one rectangle creates a false
  face.
- "Na výšku" on a face that slopes sideways in the picture looks landscape from above: name the
  orientation by the slope, not by the picture.
- A count from someone's planning software can be higher because it ignores zones it does not
  know (lightning protection). Compare zone by zone.
