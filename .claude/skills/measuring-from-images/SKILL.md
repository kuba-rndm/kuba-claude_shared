---
name: measuring-from-images
description: Gets real dimensions out of photos, drone shots, satellite and 3D map views, plans and hand sketches with two independent estimates (data vs image), a stated accuracy level and a stop when they disagree, instead of guessing sizes in prose. Use for zaměření z fotky, změř to z dronu, rozměry ze satelitu, měřítko, how big is this roof or wall, EXIF GPS, kóty ze skici, accuracy of a survey.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Measuring from images

Every dimension gets two independent estimates and an accuracy level that travels with it to
every output. Talk Czech to Kuba, no long dashes.

## House rules
- Never estimate a dimension in prose. Pixels and references go through `meritko.py`.
- Two estimates: **A from data** (cadastre, project drawing, tape measure, planner report) and
  **B from the image** (at least three references of known size, of at least two kinds).
- A and B within 4 %: use the average rounded to 0,05 m. More: STOP, show the table and a
  hypothesis of what was mismeasured, ask. Never rescale the whole object because of ONE dimension:
  check it against the other edges first (on a hip roof height, hip and ridge must add up to the
  eave).
- A length the user measured on their own counts as one reference, not as B.
- Map, Street View and Maps screenshots are input only, never published (copyright): outputs get
  our own drawing.

## Accuracy levels (decide at the start, print it on every output)
| Level | Inputs | What outputs may claim |
|---|---|---|
| zaměřeno | measured on site, or drone plus a planner report | dimensions as a design basis |
| dron | drone top-down, no measurements | layout; counts "k ověření zaměřením" |
| satelit + fotky | top-down map, phone photos | orientačně; survey needed before anything is signed |
| jen ulice | street photos only | principle and a range, no counts |
| čísla od uživatele | only numbers in a message | an "orientační odhad", never a commitment |

## Workflow
1. **List the inputs** and set the level. `python3 <skill>/scripts/exif.py foto1.jpg ...` on every
   photo: GPS, time, focal length, drone altitude and gimbal (DJI XMP). No GPS: address and
   cadastre (`looking-up-cadastre`).
2. **References for B** in ONE image, ideally in the plane being measured: roof tile cover width,
   paving, window, door, car length 4,5 m, parking bay 2,5 × 5 m, lane 3,0 to 3,5 m, fence posts.
3. **Write `meritko.json`** (format in the script docstring) and run
   `python3 <skill>/scripts/meritko.py meritko.json`. Exit 2 = stop: show its table, ask.
   A cadastre wall vs a roof in the image: `"zed": true` with the overhang `presah` per side;
   without the overhang the script stops and asks for it.
4. **Oblique 3D views** (Google or Apple Maps): scale holds for the ground, a roof 20 m up is
   closer to the camera. Mark each reference `"rovina": "teren"` or `"strecha"` and set
   `"snimek": "3d"`: every dimension comes out as a range; take the smaller one for counting.
   Prefer a top-down map with a scale bar when it exists.
5. **Satellite positions** of surroundings (neighbours, trees, cars) into plan metres:
   `python3 <skill>/scripts/satelit.py body.json` (anchor corner, rotation, scale bar). Orientačně
   only: old imagery, lean of tall objects.
6. **Hand over** each dimension with its value, source, level and the open items for a survey.

## Network and privacy
Offline. Photos carry GPS and time: never publish raw photos or their EXIF; the script only reads.

## Test
`python3 <skill>/tests/test_mereni.py`: a matching case passes with 15,20 m, a 15 % mismatch and a
two-reference input stop with exit 2, the satellite transform moves and turns correctly.

## Gotchas
- All references of one kind (three cars) share one error: add another kind.
- A car stands lower than a roof: on an oblique shot it reads larger or smaller than the roof
  plane. Prefer references on the measured surface.
- A sketch measured on the roof gives TRUE lengths; an unknown slope then changes the drawing,
  not what fits. Say so instead of blocking.
- Drone flights: central cities, castles and airports are no-fly zones; check before planning one,
  otherwise use the state orthophoto.
