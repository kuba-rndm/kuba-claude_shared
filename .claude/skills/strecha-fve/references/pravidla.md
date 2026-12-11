# Rules for the roof survey and the plan

Binding unless Kuba or technik klienta changes them. Where a value is provisional, it says so.

## Contents
- Accuracy levels
- Data collection (EXIF, RÚIAN)
- Two size estimates
- Plan rules
- Orientation
- Shading
- Lessons from the pilot (pilotní RD, 4. 11. 2026)

## Accuracy levels

Decide at the start, write it into `objekt.presnost`, it is printed on every output.

| Level | Inputs | What the outputs may claim |
|---|---|---|
| `dron + K2` | drone top-down, K2 Base or hand measurements | panel counts as a design basis |
| `dron` | drone, no measurements | layout, counts "k ověření zaměřením" |
| `satelit + fotky` | Mapy.cz / Google satellite, phone photos | layout orientačně, zaměření nutné před nabídkou na podpis |
| `Street View` | only street photos | principle and range only, no panel count in the offer |
| `rozměry od uživatele` | only numbers in the message | a count as "orientační odhad", never in an offer |

No drone image: continue with satellite and photos, mark the level, ask for a
survey. Never present a satellite plan as measured. No image at all: skip EXIF,
RÚIAN and the size estimates, build the model from the user's numbers, say the level.

## Data collection

- `exif.py` on every photo: GPS, time, focal length, DJI altitude and gimbal. No GPS:
  use the address and the cadastre.
- RÚIAN (ČÚZK ArcGIS REST, layer 3 StavebniObjekt). The shell cannot reach it:
  `ruian.py url LAT LON` prints the URL, fetch it with WebFetch with the prompt
  "Return the response verbatim as raw JSON", save the text with Write, then
  `ruian.py parse`. Keep the box small (default ±8 m), long replies get cut.
- Check the cadastre footprint shape against the image before using it. Different
  shape (extension, demolished part): use the image, note it.
- Orientation (`rotace_deg`) from the cadastre axis, not from a guess. Without the
  cadastre: Mapy.cz and Google satellite are north-up (`rotace_deg` 0 in their frame);
  a drone image needs the yaw from EXIF/XMP.

- Owner and segment: look the building up in the cadastre (nahlížení do KN: vlastník, SVJ or a
  person or a company). The segment decides the deck's texts; a "bytový dům" may belong to one
  family. Unclear: ask, do not assume SVJ.
- Oblique 3D views from Google or Apple Maps: the scale holds for the ground, not for a roof 20 m
  up. Prefer Mapy.cz Letecká (top-down, scale bar); with only a 3D view use `meritko.py` with
  `"snimek": "3d"` (ground references: car 4,5 m, parking bay 2,5 × 5 m, lane 3,0 to 3,5 m) and
  carry the range into K ověření.
- Big buildings: when WebFetch summarises the RÚIAN reply instead of returning it, use
  `ruian.py kod KOD` and `ruian.py radky` (vertices as lines).
- Map and Street View screenshots and user photos from Maps are input only, never on a slide
  (copyright): the slide gets our own drawing.
- Drone: central Prague, castles and airports are no-fly zones; check the zone before planning
  a drone flight, otherwise use ČÚZK orthophoto and 3D data.
- Courtyard blocks (a ring of wings): name the faces by wing and side ("V křídlo, dvorní"), not
  by the rectangle that owns them in zakazka.json.

## Two size estimates

A, from data: cadastre (outer walls, add the overhang), project, hand
measurements, K2. B, from the photo: roof tile cover width by tile type, paving,
cars, fence posts, furniture. **At least three references** (`meritko.py` stops
otherwise). Prefer references in the roof plane; a car is lower and shifts on an
oblique shot.

The cadastre gives the WALL, the image shows the ROOF with its overhang: compare
wall + 2 × overhang (`zed`, `presah` in `meritko.py`). Overhang unknown: ask for it
(street photo, project) before judging the gate. A length the user measured himself
in metres counts as one reference, not as B: ask for the image or the pixels.
All references of one kind (three cars) are one kind of error: add another kind.

A and B within 4 %: round the average to 0,05 m and use it. More than 4 %: stop,
show the discrepancy table with a hypothesis of what was mismeasured, ask.

## Plan rules

- Base zone 0,2 m from all roof edges, measured from the edge of the roof covering
  including the overhang (provisional for gable overhangs: confirm with technik klienta whether
  panels may sit above the verge).
- 0,5 m from lightning protection (ridges, hips, down conductors) and air terminals.
- 0,3 m from chimneys and vents.
- A panel intruding into a zone by at most 15 cm, or only with a corner up to
  0,05 m², is "k ručnímu posouzení" with the reason and the depth. Panels that fully
  comply but exceed the requested count (`cile`) are "+ navíc". The headline count
  never includes either.
- Plan dimensions vs true lengths on the roof: hips and valleys always both.
- "Na výšku" = long side down the slope. On faces sloping sideways in the image it
  looks landscape from above; the caption says so (the script does it).
- Lightning protection mapped from the drone image; down conductors drawn as
  polylines where they cross a face. K2 does not model lightning protection.
- Project the result back onto the drone image (overlay). Eave corners must match;
  ridges may shift on an oblique shot.
- Compare with every measurement edge by edge (`mereni`), deviation in %.
- Suitability by deviation from south (provisional, confirm with technik klienta): up to 100°
  vhodná, 100° to 135° rezerva (computed, not counted), over 135° nevhodná.
  Override per face in `plochy`.

## Orientation

The script proposes the orientation with more panels per face; on a tie, na výšku.
The plan has a switch per face, both variants precomputed. When the user picks
another one, write it into `orientace` and rerun, so the card and the offer follow.

## Shading

Chimneys, masts, air terminals and antennas as vertical cylinders. Window 9:00 to
15:00 local time, 21st of XII, I/XI, II/X, III/IX (pairs averaged), step 5 minutes,
minutes per panel rounded to 10. Heights are usually estimates from the photo: then
they go into `k_overeni`. A panel in the drawing gets a red frame above 60 minutes in
December. Long shade on a row: recommend optimizers or a separate MPPT, as advice in
the plan, not as a price item. These minutes are for the plan; the loss in kWh over the whole
year comes from `vynos.py` (Yield below).

## Yield (vynos.py)

kWh per year and month replace XY on the offer, always labelled odhad with its source line.
- **PVGIS v5.3** (EU JRC, `PVcalc`) per plane: tilt, azimuth, 1 kWp, losses 14 %, terrain horizon
  from PVGIS's elevation model (hills, not buildings or trees), SARAH3 radiation 2005 to 2023.
  Times kWp of the panels on that plane. Responses cached in the job folder with their date, so a
  deck rebuilt later shows the same numbers. Checked 7. 12. 2026: south 35°, Prague, 6,9 kWp gives
  7 541 kWh, the value PVGIS returned that day.
- **Shade, year-round** (`stin_rok.py`): sun every 15 minutes on the 6th, 15th and 24th of each
  month, 3 × 3 points per panel, obstacles as vertical prisms (chimneys, vents, parapet, neighbours,
  tree crowns). Per panel and month the share of beam light taken, weighted by clear-sky beam on
  the panel; times the plane's beam share from PVGIS (`seriescalc` 2014 to 2023) = energy lost.
  Cross-checked against the December minutes of `stin.py` on the pilot: within 5 minutes.
- **Not in the model**, name it when the reader asks: diffuse light taken by near obstacles,
  rows shading each other, the electrical effect of a partly shaded panel in a string (one shaded
  cell can cost more than its area without optimizers), panel ageing. A panel losing over 5 % a year
  goes to K ověření with the optimizer advice.
- **Range**: the year-to-year spread from PVGIS (SD_y). Real systems also differ from PVGIS by the
  inverter, soiling and snow: until klient z FVE's own production data are compared, say "odhad".
- **Heights** of neighbours and trees are usually estimates (floors from the cadastre × about 3 m,
  photos): `stin_okoli` with `zdroj`, and a zdroj with "odhad" goes to K ověření automatically.
  Flat roofs: parapet height above the roof `atika_vyska` (default 0,3 m, odhad), panel low edge
  0,15 m above the roof (orientačně).

## Lessons from the pilot

- Scale from the cadastre, roof tiles (30 cm) and cars agreed; hand-written K2
  measurements confirmed the geometry within 3 %.
- The error came from shrinking the whole roof because of ONE measurement (eave D
  6,95 m instead of 8,4 m). A conflicting dimension is checked against the other
  edges first: on a hip roof height, hip, valley and ridge must add up to the eave.
  `vypocet.py` does it by building the model from the outline and comparing every
  edge; a lonely outlier gets a hypothesis (in the pilot: measured from the valley
  to the down conductor), the model is not rescaled.
- K2 fits more panels than reality because it ignores lightning protection (face D:
  11 vs 10).
- Hand-written notes you do not understand: list them in `k_overeni` and ask. Never
  invent a meaning.
- One plan URL, versioned. Feedback arrives as comments in the artifact.
