---
name: modeling-sun-and-yield
description: Computes where the sun is for a place and time, how much obstacles (chimneys, neighbours, trees, parapets) shade a surface over the year, and the yearly and monthly production of solar panels from PVGIS minus that shade, with sources and a year-to-year range. Use for sun path, shading, insolation, oslunění, stín od souseda nebo stromu, kolik vyrobí FVE, výnos, roční výroba, PVGIS, kWh per kWp.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Sun, shade and yield

Three questions, three scripts, one frame. Answers are estimates with a source line, never a
promise. Talk Czech to Kuba, no long dashes.

## House rules
- Every kWh figure carries "odhad" and its source line (`radek_zdroje`) wherever it appears.
- A yield someone brought (a customer, a competitor's study) is checked against PVGIS for the same
  place, tilt and azimuth before it is repeated. Far off = flag it.
- Heights of neighbours and trees are usually estimates: write `zdroj` with "odhad" and they go
  to `k_overeni` automatically. Floors from the cadastre × about 3 m is a fair first guess.
- Say what the model leaves out (below) whenever the number goes outside.

## Frame
Plan metres, x east, y SOUTH (plan drawn north up, y down), z up from one ground level. A rotated
plan: `rot` = compass azimuth of the plan's up direction. Azimuths are compass degrees from north,
clockwise (180 = south). Tilt in degrees from horizontal.

## Which script
| Question | Run |
|---|---|
| Where is the sun on a day, when does it rise, how high at noon | `python3 <skill>/scripts/slunce.py LAT LON YYYY-MM-DD [--krok 30]` |
| kWh per kWp for one plane, monthly, with the year-to-year spread | `python3 <skill>/scripts/pvgis.py LAT LON TILT AZIMUTH [cache_dir]` |
| Production of a whole system, minus shade, with K ověření items | `python3 <skill>/scripts/vynos.py vstup.json vynos.json [--cache dir]` |
| Shade share per panel and month inside your own script | import `stin_rok.py` (`sun_table`, `panel_loss`, `cylinder`) |

Input of `vynos.py`: its docstring; example `tests/priklad.json` (one south plane, six panels,
a tree south of the house). Call scripts by full path from the work folder, never `cd` into
the skill.

## How the numbers are made
- **PVGIS v5.3** (EU JRC) `PVcalc`, 1 kWp, losses 14 %, terrain horizon from its elevation model
  (hills, not buildings or trees), SARAH3 radiation. Times kWp of the plane. Responses are cached
  with the download date, so a document rebuilt later shows the same numbers.
- **Shade** (`stin_rok.py`): sun every 15 minutes on three days a month, 3 × 3 points per panel,
  obstacles as vertical prisms. The share of clear-sky beam light lost, times the plane's monthly
  beam share from PVGIS `seriescalc`, is the energy lost.
- **Range**: `rozsah_mezi_roky` = 2 × PVGIS SD_y (combined over planes). Weather years differ by
  roughly that much; say "± half of it".

## Not in the model (name it)
Diffuse light taken by near obstacles, panel rows shading each other, the electrical effect of a
partly shaded panel in a string (one shaded cell can cost more than its area without optimizers),
ageing, soiling, snow, inverter clipping. A panel losing over 5 % a year lands in `k_overeni` with
the optimizer advice.

## Network and privacy
`pvgis.py` sends latitude, longitude, tilt and azimuth to re.jrc.ec.europa.eu (public EU service,
no key, no account). Exact coordinates of a private house identify it: round to 3 decimals
(about 100 m, under 1 % change in yield) unless the exact spot matters. `PVGIS_OFFLINE=1` uses the
cache only. `slunce.py` and `stin_rok.py` run offline.

## Test
`python3 <skill>/tests/test_slunce_vynos.py` (offline, cached PVGIS answers for Prague centre):
noon sun at both solstices within 0,3°, a wall south of a panel takes the December beam, a wall
to the north takes none, `vynos.py` end to end. Needs Python 3 with numpy.

## Gotchas
- PVGIS aspect is 0 = south, -90 = east; the scripts convert from compass azimuth. Never pass a
  PVGIS aspect into `vynos.py`.
- Summer sun rises in the north-east at mid latitudes: a tall wall north of a panel does shade it
  in June mornings and evenings.
- A flat field with east-west panels is two planes (east half, west half), each with its own tilt
  and azimuth.
- `slunce.py --utc` is the standard-time offset of the place; EU summer time is added by date.
  Outside the EU, check the clock rule.
