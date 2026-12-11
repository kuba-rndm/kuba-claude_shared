# Flat roofs, energy balance, detailed offer

## Contents
- Inputs
- rovna.py: capacity per block
- bilance.py: energy balance and variants
- plan_rovna.py: plan and confirmation
- izometrie_rovna.py
- fasady_rovna.py
- Detailed offer (dodavatel level)
- What to say about batteries

## Inputs
Roof drawings (DSP, PDF) are the best source: render them, measure the parapet outline and the
technology (VZT, výdechy, výtahové strojovny) in metres, one block per roof. Satellite only fills
gaps. Consumption: the 15-min CSV per EAN (column `t` plus one column per EAN in kW). If the
customer sends xlsx, convert to that CSV first.

## rovna.py
`rovna.py rovna.json vysledek_rovna.json g/ [--rozmisteni ...] [--volba III=vz-y,...] [--potvrzeni potvrzeni.json]`
(input shape in the script docstring). Edge zone 1,0 m from the parapet, 0,6 m around technology, row offsets
tried in 0,2 m steps. All of that is ORIENTAČNĚ: the supplier's ballast calculation (K2 Base or
other) decides edge zones, aisles and row spacing for the building height and wind area.
`--potvrzeni` takes the saved plan confirmation (`potvrzeni/plan` as JSON): its `rozlozeni` replaces
`--volba`, `panely` trims each block, and `rozmisteni` (cells `[x, y, w, h, n]` per block, when a plan
with a hand editor saved them) replaces the computed layout, so every later drawing, card and deck
uses the confirmed plan.

klient z FVE offsets measured from the construction edge, not the module (technik klienta, 20. 11. 2026): atika 0,4 m,
hromosvod 0,5 m, other obstacles 0,3 m; base rails and ballast reach about 0,4 m beyond the modules
(read off K2, confirm), so a module ends at least 0,6 m from the edge as the D-Dome manual asks for
H >= 5 m. Blocks max 16 × 16 m with a gap of at least 140 mm (D-Dome manual). Until the K2 profile
(fields, centred grid) is back in rovna.py, set `odstup_atika` 0,8 and `odstup_prekazka` 0,7
(lightning conductors as thin obstacles get the same 0,7; the rule is 0,9, so K ověření) and say the
grid is not K2's.

### How flat-roof layouts work (technik klienta, klient z FVE, 5. 11. 2026: the rule, not a guess)
- **Východ-západ (vz)**: a stříška of two panels back to back, each 10 to 15°, one facing east
  (jihovýchod to severovýchod), the other west (jihozápad to severozápad). The **ridge runs
  north-south**. Dense and low.
- **Jih**: one panel 10 to 15° facing south (jihovýchod to jihozápad), **rows run east-west**, spaced
  so the row in front does not shade it. Fewer panels, more kWh per panel.
- Which one: by the building's overall orientation and the roof proportions. The technician decides
  in the plan; the tool only recommends.
- **North first.** Read the north arrow on every drawing sheet (DSP: S-JTSK arrow in the title block)
  or from the satellite, and write `sever_deg` per block before running. Every sheet can be rotated
  differently: never assume, never pick the axis by panel count.
- **North from a map screenshot** (no arrow on the drawing): Mapy.cz and Google Maps are north-up
  unless rotated; check the compass icon (rotated map shows its angle). Measure the angle of the
  building's long parapet edge on the map, match the same edge on the drawing, the difference is
  `sever_deg`. Say "sever ze satelitu, ±5°" in K ověření. Without `sever_deg` the result says
  "sever neznámý" and the plan forces a manual choice.
- Mistake this rule fixes (pilot bytový dům, v1): the axis was picked by panel count, so two of three
  roofs had the ridges east-west (panels facing north and south). technik klienta caught it.

Output: per block all layouts (vz-x, vz-y, jih-x; a jih layout facing more than 45° off south is
dropped), the recommended one, the chosen one, `roviny` (tilt, azimuth) for bilance, and drawings
`blok_<X>.svg` (chosen), `blok_<X>__<key>.svg` (each layout, for the plan's switch), with a north
arrow. Jih tilt 15° and row spacing for a 15° sun are orientačně (`system.jih`).

## bilance.py
`bilance.py bilance.json vysledek_bilance.json g/`. Put each block's `roviny` from rovna.py into
its OM (`om.roviny`), so the day shape follows the real azimuths; `vynos_kwh_kwp` and `mesice`
come from `vynos.py vysledek_rovna.json vynos.json` (its `bilance` block: PVGIS for the real planes,
parapet, roof equipment and `stin_okoli` shade deducted). Per OM: production, used on site (direct and
from battery), sold, benefit in Kč, battery cycles; monthly sums; a July day. Assumptions to
state every time:
- yield from `vynos.py` (PVGIS per plane, shade an estimate); 900 for east-west 10° only when offline,
- the measured period repeated over the year, no seasonal load change,
- price from the customer (say if it includes fixed parts), feed-in price an estimate,
- no sharing between OM unless the customer wants it.
Always run at least: the customer's variant, the same PV without battery, and a smaller battery
only where cycles are high. Add a variant that spreads PV over more OM if the roofs allow it.

## plan_rovna.py
`plan_rovna.py vysledek_rovna.json vysledek_bilance.json extra.json plan.html --verze n`;
`extra.json` holds the name, the hypothesis alert, panels per block (`rozmisteni`), the
recommended variant and K ověření. **No consumption data** (cold enquiry, case study): pass `-`
instead of the bilance file to plan_rovna.py and montaz_rovna.py. The plan then shows capacity,
a rough production estimate only when `extra.vynos_kwh_kwp` is given (labelled odhad), benefit XY
and no battery; the card drops the battery column. Never fake an empty bilance. The consumption
period in the plan comes from the CSV itself (`obdobi` in vysledek_bilance.json). Publish with `{"db": {}}`. Every block has a switch between its
layouts (drawing and panel count change live, the recommended one preselected). Confirmation
`potvrzeni/plan`: panel, wp, system, varianta, panely and **rozlozeni** per block, postup, krytina
`plocha`, verze_planu (an older version's confirmation shows as "potvrď znovu").
Panels per block follow the layout switch (Kuba, 20. 11.): a change of layout sets the count to that
layout's capacity, then it may be edited by hand; a live line shows total panels and kWp. Postup:
`navod` (preselected, the procedure we have for the chosen layouts; `postup_soubory` names the
files in `assets/k2/`, pass that one to montaz_rovna.py; both files when layouts are mixed),
`k2` (only `obecne.json`, the card has no system steps) or `vlastni` (`postup_nazev`: find that
manufacturer's manual, else ask for the PDF; build the card without steps meanwhile). After confirmation:
rerun `rovna.py ... --volba` with `rozlozeni`, then bilance (if a layout changed the kWp or the
azimuths), then every drawing, the card, the deck and the canvas. Nothing is drawn from an
unconfirmed layout.

## montaz_rovna.py
`montaz_rovna.py vysledek_rovna.json vysledek_bilance.json potvrzeni.json montaz.html [postup.json]`,
then `tisk.py montaz.html montaz.pdf` plus `tisk.py montaz.html montaz-<part>.pdf --jen <part>` for
kusovnik, navod and harmonogram, and publish all four PDFs the card with `files {"montaz.pdf": …}` and
`capabilities {"downloads": true}` (the "Stáhnout PDF" button needs it). Layout: facts, checks before leaving,
kusovník (first half visible, rest behind "Zobrazit další"), harmonogram (lead items XY, site days
estimated at about 25 panels a day, flagged), montáž (first half of the steps visible, rest behind
a button; each step has a top view and an east-west section from `kresby_rovna.py`, layers named
in the step's `kresba`), layout per block, roof checks, handover; the print stylesheet is black and white.
Procedures (real, from the K2 manuals klient z FVE supplied): `assets/k2/d-dome-6-xpress.json` for
východ-západ and `assets/k2/s-dome-6-xpress.json` for jih (no drawing layers yet, the card shows
steps with text and specs). Pick by the confirmed layout. The card shows the system rules table
(`pravidla`), tools and the manual's open points. Check the panel field against the system's max
block (D-Dome 16 × 16 m, S-Dome 15 × 15 m): a longer field needs a thermal gap, say so in the
card's checks and leave the exact split to K2 Base.

K2 Base report (optional, usually arrives late, never wait for it): `scripts/k2base.py report.pdf
k2base.json --bloky "1=IV,2=III,3=I" --kontrola vysledek_rovna.json potvrzeni.json` (map K2's
"Plocha N" to our blocks by the outline and dimensions on its overview page). Then
`montaz_rovna.py ... --k2 k2base.json` and publish the report PDF next to the card as
`k2base-report.pdf`. The card gets: real part quantities per block (Lokace), per block the K2
module blocks with ballast, weight, area, load, min. edge distance and a link to the block's page,
utilisation, row pitch, ballast capacity and clamps; an orange box lists every mismatch with the
plan (module count, building height vs parapet, panel type). A mismatch is reported, never
silently resolved: the plan stays the source until the user decides. Without the report the
card keeps XY and "podle K2 Base".

Card order (Kuba, 5. 11.): Situace (overview of all blocks: labelled axonometry and facts; one
block = its layout only) → Než vyjedete → Kusovník (Ks, Výrobek, Lokace = block, Krok, Poz. =
number in the manual's drawings, Č. výrobku) → Harmonogram → Montáž (the same steps for every
block, links to manual pages) → one section per block: landscape layout (`_navrh_sirka.svg`)
with its roof checks → Pravidla systému → Předání. "Zobrazit další" opens above its button, so
the button moves to the end of the list.

## Design canvas (flat)
Five artboards 1200 × 760 like `assets/canvas/` plus two 1200 × 960 (Fasady with callouts, FasadyCista without, from `fasady_rovna.py`): Main (izometrie_rovna with callouts), Zakladni
(`--bez-popisku`), Pudorys (the three `_navrh` drawings side by side, transparent PNG), Vyroba
(July day from bilance), Bilance (months). Every caption says what is schematic or estimated.

## izometrie_rovna.py
`izometrie_rovna.py vysledek_rovna.json out.svg --rozmisteni III=20,I=40,IV=42 [--pohled 135]
[--na-miste] [--bez-popisku]`. Blocks side by side, or with `--na-miste` on their site positions
from `scena.rozlozeni` (use that when blocks must be told apart, e.g. a sports hall with wings).
Heights × 0,35. Caption says "schematicky, výšky zkráceně". Transparent; `png.py` after. Use it on
the technical slides (strechy, rozmisteni). Obstacles may be turned (`rotace_deg`) or polygons
(`obrys`); rovna.py counts with the same shape.

## fasady_rovna.py
`fasady_rovna.py vysledek_rovna.json out.svg --rozmisteni ... [--pohled 315] [--scena scena.json]
[--bez-popisku]`. The cover and canvas axonometry: the building in its setting, with its character,
nothing invented. First the 3 to 6 key elements people know the house by, each into `fasada.prvky`
(balkon with floors and railing type, lodzie, rimsa also wavy, vstup with canopy, arkyr) or
`strecha_prvky` (kupole, socha as a wire frame, kept off the panels), simplified but present.
Inputs (schema in the script docstring), all from the photos and Street View:
- per block `fasada`: floors, window type (zadna, mala, velka, pasova), ground floor (plny, sklo,
  kolonada, sloupy), bands of material (cihla, omitka, tmava), bay windows, balconies and greenery
  only when seen; overrides per side (`steny.j`);
- per block `nastavby`: setback floor or roof structure as a real mass (rovna.py keeps panels off);
- `scena`: viewpoint, block positions, `okoli` (neighbours grey, `vlastni` masses without PV in
  building colours, on columns with `z0`, green roof, antennas, spires, tapering towers),
  `ulice` (side, cars, tram tracks, trees), `podstavec`.
No `okoli` and no `ulice` = model on a plinth, never a lone mass. One height per block: `atika_z`
feeds the plan, K2 and this drawing (a different height in the drawing is a wrong input, fix it).
Caption: "počty oken schematicky" when windows are drawn, "soused snížen" when `vyska_kresby` is used.

## Detailed offer (dodavatel level)
Templates and table: `references/nabidka-podrobna.md`. Summary of the main slides (the deck also has nabijecka):
cover, kdo (fixed, ecosystem illustration), navrh, spotreba (table per EAN + night, noon, evening load),
strechy (table per block + clean axonometry), rozmisteni (three block drawings), varianty
(battery comparison), den (July day chart), bilance (months), panely (datasheet, optional), konstrukce (ballast, XY system and
kg/m²), cena (rows that match the customer's comparison sheet, all XY until klient z FVE prices,
payment split XY %), navratnost (benefit split, payback XY, price sensitivity "každá koruna mění
přínos o …"), financovani (only what is verified; a loan is never a discount), prubeh (with the
owners' meeting), servis (template), rozhodnuti, dalsi.
If the customer sent a comparison sheet of offers, fill the klient z FVE column with what is known and
leave the rest empty (their sheet asks for empty, not zero).
Run `nahled.py` (it reads the order from deck.json) and look at the contact sheet.

## What to say about batteries
With a high base load (common areas, VZT, lifts) PV is used directly and a battery adds little.
Say it with the numbers from bilance (extra kWh per kWh of battery, extra Kč per year) and offer
the customer's variant next to a smaller one. The decision is theirs; the price decides.
