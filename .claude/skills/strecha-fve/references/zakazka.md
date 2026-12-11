# Job file `zakazka.json`

One file per building. Everything the scripts compute comes from here, so every
number in it needs a source (photo, cadastre, K2, hand measurement, user). Unknown
= leave it out, never guess silently. Worked example: `tests/pilotni-rd.json`.

## Contents
- Coordinates
- Keys
- Panel catalogue
- How to build the rectangles

## Coordinates

Metres in the top-down view, **x to the right, y down**, exactly like the drone
image scaled to metres (origin anywhere, usually a roof corner). `rotace_deg` is
the azimuth of the image UP direction (0 = north up, 242 = image up points WSW).
Get it from the cadastre (`ruian.py` prints the building axis) and the drone yaw.

## Keys

| Key | Meaning |
|---|---|
| `objekt` | `nazev`, `lat`, `lon` (EXIF or cadastre), `rok`, `presnost` (see `pravidla.md`) |
| `strecha.sklon_deg` | slope, from K2, photo of the gable or a measurement. Estimated = add to `k_overeni` |
| `strecha.okap_z` | eave height above ground, m |
| `strecha.obdelniky` | roof OUTLINE incl. overhang as rectangles `{id, x, y, w, h, stity}`; `stity` lists gable sides `top/right/bottom/left` |
| `strecha.steny` | outer walls from the cadastre as a point list (drawing only) |
| `strecha.nazvy_ploch` | face id (`R1.top`) to the letter people use (`A`). Use K2's letters when K2 exists |
| `plochy` | override suitability: `{"C": "ne", "F": "rezerva"}` |
| `orientace` | per face `vysku` or `lezato`; missing = the script proposes |
| `cile` | requested panel count per face (from the customer or K2); panels beyond it are marked `+ navíc` |
| `panel` | `typ, d, s, wp, mezera` (m, Wp); default below |
| `hromosvod.hrany` | `auto` (all ridges and hips), `zadne`, or a list of edge ids |
| `hromosvod.bez` | edge ids without a conductor, e.g. `["B|C"]` |
| `hromosvod.svody` | conductors over a face as plan polylines `{popis, body}`; also the link to an air terminal |
| `prekazky` | `{nazev, typ, x, y, r}` or `{..., w, d}`; `typ`: `komin`, `odvetrani`, `okno`, `jimac`, `antena`, `stozar`, `vikyr` (wall dormer or raised bay on the face: its plan rectangle, zone 0,3 m); heights for shading: `vyska_nad_okapem` or `vyska` (above the roof at that point) |
| `mereni` | `{hrana, hodnota, zdroj, popis}`; `hrana` = `A.okap`, `A.vyska` (eave to ridge on the roof), `A|D` (edge between faces, true length) |
| `k_overeni` | open items in Czech, shown in the plan and the card |
| `dron` | `{soubor, body: [{plan: [x, y], px: [u, v]}, ...]}`: at least 4 roof corners for the overlay check |
| `stin_okoli` | neighbours and trees that cast shade (vynos.py): `{nazev, obrys: [[x, y], ...]}` or `{nazev, x, y, r}` (tree crown), `vrchol_z` (top above the ground the roof heights use), `zdroj` (a zdroj with "odhad" goes to K ověření). Same plan frame as the roof; also allowed per block in rovna.json, with `atika_vyska` |
| `okoli` | neighbouring buildings for the drawing only, each `{popis, sklon_deg, okap_z, obdelniky}` like `strecha`; grey, never counted |
| `strecha.krytina` | `{odhad, zdroj}`; `odhad` one of `tasky`, `plech`, `vlnity_plech`, `trapez`, `plocha`, `atyp`. Estimate from the brief or photos, the plan offers it as "doporučeno" and the user confirms |
| `prostredi` | drawing only (`izometrie.py --prostredi`), each item has `typ`; positions in plan m from `satelit.py`. See below |

### `prostredi` items (only what the satellite image or photos show, all orientačně)

| `typ` | Keys |
|---|---|
| `silnice`, `chodnik`, `trava` | `body` (ground polygon); `silnice` may have `osa` (two points, dashed centre line) |
| `strom` | `x, y, r` (crown radius), `h` (height) |
| `lampa` | `x, y, h`, `rameno` `[dx, dy]` (arm toward the road) |
| `auto` | `x, y`, `smer` `x` or `y` (along which axis it is parked) |
| `plot` | `body` (polyline), `h` |
| `pergola` | open frame on posts: `x0, y0, x1, y1, h`, `sloupky` `[[x, y], ...]` |
| `pristavek` | annex box `x0, y0, x1, y1, h`; `zabradli` list of edges `s, v, j, z` (y0, x1, y1, x0) for a terrace railing |
| `komin` | `x0, y0, x1, y1`, `z` (top, m above ground); drawn from the roof up |
| `vikyr` | raised bay or wall dormer flush with the eave: `x0, y0, x1, y1` (y1 = eave line), `okap_z` (its own eave), optional `sklon_deg`; walls plus a roof hipped toward the eave. Pair it with a `prekazky` item `typ: vikyr` so panels keep clear |
| `okno`, `dvere`, `garaz` | on a wall: `x, y` (point on the wall line), `osa` (`y` = wall runs along y), `sirka`, `z0`, `z1`; drawn only on walls facing the viewer |

A dormer or bay with a higher eave cannot be a rectangle of `strecha` (one eave height for the
whole roof): draw it with `prostredi` `vikyr`, keep it out of the layout with `prekazky` `vikyr`, and
if its own roof could carry panels, run it as a separate job file with its own `okap_z`.

Keep the ground items within about 10 m of the house, and leave out trees that would hide
the panels from the chosen view. Add one line to `k_overeni` saying the surroundings are orientačně
and from which image and date.

A hand sketch with dimensions measured ON the roof (common): build one rectangle whose
depth is `2 × slope height × cos(slope)` with the two gables marked, so the face has exactly
the sketched true size whatever the slope estimate. Windows from the sketch go to `prekazky`
as `typ: okno` with `w` (plan) and `d` (plan = true × cos(slope)).

`mereni` holds only INDEPENDENT measurements (K2, tape, project). A number used to
build the rectangles is not a check: comparing it with itself always "sedí".

Edge ids are printed by `vypocet.py` (and listed in `vysledek.json` under `hrany`).
Run it once with an empty `mereni` to see them, then fill in the measurements.

## Panel catalogue

| Typ | d × s (mm) | Wp | Poznámka |
|---|---|---|---|
| AIKO-A485-MCE54Mb | 1 762 × 1 134 | 485 | default (brief) |
| AIKO-A485-MCE54Db | 1 762 × 1 134 | 485 | in the K2 vzor K2 report; which variant klient z FVE buys: ask technik klienta |
| Jinko Tiger Neo 475 Wp | 1 762 × 1 134 | 475 | dodavatel offer |

`mezera` default 0,02 m between panels (clamp). Other panels: take the datasheet
from the user, never from memory.

## How to build the rectangles

1. Trace the roof outline on the drone image (or satellite) in pixels, convert with
   `meritko.py` (`body` section) to metres.
2. Split the outline into rectangles: rectangle house = 1, L = 2, T = 3. A wing
   rectangle runs **through** the main one to its far eave, otherwise its hip end
   stays buried inside the main roof and creates a false face.
3. Mark gables (`stity`). Shed roof = three gables.
4. Flat roofs and roofs that are not rectangles (round, curved, mansard) are out of
   this model: say so and stop.
