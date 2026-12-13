---
name: drawing-isometric-illustrations
description: Draws clean isometric and axonometric SVG illustrations of buildings and objects (houses, halls, neighbours, roof boxes, panels, paving) from plan coordinates with a script, so walls are never seen from inside, the character of the real building is kept and the source scene can be redrawn later. Use for izometrie, axonometrie, ilustrace domu, technical illustration of a building, kresba objektu pro nabídku nebo deck, isometric drawing.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Isometric illustrations from a scene file

A drawing is generated from a scene JSON by a script, never painted by hand: the scene is the
source that can be changed and redrawn. Talk Czech to Kuba, no long dashes.

## House rules
- **Catch the character, shapes first.** Before drawing, write from the photos: (1) silhouette and
  massing (proportions, floors, wings, setbacks, towers, roof shapes); (2) the 3 to 6 things people
  recognise it by (a striking balcony, bay window, tower, cornice, portal). Every one goes in,
  simplified (rough size and position, plain shape). A missing key element is an error like a
  wrong number.
- **Nothing that is not in the photos or plans.** No default windows, balconies, trees or cars. A
  facade without a photo stays a clean mass.
- **Never a bare mass on a cover:** neighbours in grey (`role: okoli`), a street or paving, or a
  plinth.
- **Walls are never computed by hand.** Normals, visible walls, painter order and the self-check
  come from `scripts/geom3d.py`; a custom drawing script imports it.
- Colour roles, not decoration: one line colour, two wall tones, the object's own items (panels,
  technology) in their own colour, surroundings grey. The client or house palette goes into
  `styl`; the defaults are neutral.
- SVGs are transparent (no background rect): the slide or page gives the paper. Text and captions
  live on the slide, not in the SVG.

## Workflow
1. **Character list** in the chat from the photos (see above), plus where north and the street are.
2. **Plan coordinates** in metres (x right, y down, z up): outlines from the cadastre
   (`looking-up-cadastre`), dimensions from `measuring-from-images`, neighbours from the
   satellite (`measuring-from-images/scripts/satelit.py`).
3. **Scene JSON** (format in the docstring of `scripts/scena.py`, example `tests/scena_priklad.json`):
   prisms with `role` objekt, okoli or technika, a gable roof on rectangles, items on a host with
   `na` (chimney, roof box), flat polygons (panels, paving). Pick `pohled` from the side the street
   and the most telling facade face.
4. **Draw:** `python3 <skill>/scripts/scena.py scena.json out.svg`. The self-check stops the script
   when a wall would be drawn from inside. PNG for slides and canvases:
   `python3 <skill>/scripts/png.py out.svg` (2×, transparent; needs Playwright with Chromium).
5. **Check against the photos**, one line each: every key element present, floors, detached or
   between neighbours, street side and north, nothing invented. Look at the PNG once.
6. **Keep the source:** save `scena.json` and the SVG next to the outputs. Images uploaded into
   artifacts cannot be read back later; the scene can be redrawn.

Shapes the scene does not cover (hip roofs, towers, curved facades): write a small script that
imports `geom3d` (`kvadr` for prisms, `teleso` for any convex solid) and follow the same rules.

## When someone reports a visual error
1. Isolate: `python3 <skill>/scripts/geom3d.py obrys.json [--pohled 315] [--vyska 6]` prints every
   wall with its normal, side and visibility plus the self-check, and writes `izolace.svg`.
2. Find the cause in those numbers, not from the look. Fix at the source (outline, scene, helper).
3. Rerun `tests/test_geom3d.py` and the isolated part; say "opraveno" only when both pass, and say
   what the numbers showed.

## Test
`python3 <skill>/tests/test_geom3d.py`: box, L shape, turned box, north not up, flipped normals
caught, and `scena.py` drawing the example from four sides.

## Gotchas
- Painter order is by footprint centre. Two prisms that wrap around each other can sort wrong:
  split the bigger one.
- An item with `na` is drawn on top of its host: put chimneys and boxes on the slope facing the
  viewer, or its base shows through the ridge.
- An L or T house: two prisms that touch, the shorter wing's gable roof butts into the main roof
  without a valley. Fine for a cover; for a hip or valley roof write a script with `teleso`.
- A huge building next to small ones turns into a needle in true isometry; shorten heights on
  purpose and say "výšky zkráceně" in the caption.
