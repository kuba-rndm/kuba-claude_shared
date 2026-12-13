---
name: looking-up-cadastre
description: Finds a Czech building's footprint, orientation and basic facts from public state registers (RÚIAN at ČÚZK, nahlížení do katastru, Památkový katalog) by address or coordinates, and turns the footprint into metres for plans and drawings. Use for katastr, RÚIAN, půdorys budovy, parcela, číslo popisné, vlastník, SVJ, památková ochrana, building outline, which way the house faces.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Cadastre and address lookup (Czech Republic)

Public registers give the outer walls, the owner type and heritage status. They do not give the
roof, heights or what was built without a permit. Talk Czech to Kuba, no long dashes.

## House rules
- The cadastre outline is the OUTER WALLS, not the roof: a roof adds its overhang on every side.
- Check the outline against a current image before using it. A different shape (extension,
  demolished part) = trust the image, note the difference.
- Orientation from the outline's axis (the script prints it), never by eye.
- Heritage: never write "není památka" without the Památkový katalog lookup. Found or not found,
  the result goes to the K ověření list.
- Owner type (person, company, SVJ, municipality) decides who decides; a "bytový dům" can belong
  to one family. Unclear = ask, do not assume.

## Workflow
1. **Address to coordinates.** From the brief, a map screenshot label or the user. Mapy.cz or
   ČÚZK geocoding; keep 5 decimals.
2. **Footprint.** `python3 <skill>/scripts/ruian.py url LAT LON [HALF_M]` prints the query URL
   (box ±8 m by default; small boxes keep the reply short). Fetch it: `curl -s "<url>" -o ruian.json`
   where the shell has internet, else WebFetch with the prompt "Return the response verbatim as
   raw JSON" and save the text. Then `python3 <skill>/scripts/ruian.py parse ruian.json LAT LON`:
   the building that contains the point first, its edges with lengths and azimuths, the main axis,
   and one JSON line with the outline in metres (x east, y south, from the point).
3. **Big buildings** (WebFetch summarises instead of quoting): `ruian.py kod KOD` gives a URL
   for one object with simplified geometry; ask WebFetch for "vrcholy jako lon,lat, jeden na
   řádek", save as vrcholy.txt, run `ruian.py radky vrcholy.txt LAT LON`. The code comes from the
   first query or from vdp.cuzk.cz (stavební objekt).
4. **Owner and parcel.** nahlizenidokn.cuzk.cz: parcel, building, owner type, number of units.
   Read in the browser; copy only what the task needs.
5. **Heritage.** pamatkovykatalog.cz: the building itself, a památková zóna or rezervace. One
   line with the result and the date of the lookup.
6. **Hand over** the outline JSON, the axis, owner type, heritage line, and what still needs a
   look on site.

## Network and privacy
All sources are public state services, no key, no account. The query carries coordinates to
ags.cuzk.cz; nahlížení and the heritage catalogue see what you search for. Owner names of private
persons are personal data: use the owner TYPE in documents, never the name, unless the task is
the owner's own file. Keep addresses out of file names of anything shared.

## Test
`python3 <skill>/tests/test_ruian.py` (offline): a saved RÚIAN reply for a public building on Old
Town Square, Prague, through both parse paths. Python 3, no extra libraries.

## Gotchas
- A big block prints every edge (dozens); read the main axis line. Its `rotace_deg` hint is for
  `measuring-from-images/scripts/satelit.py`.
- WebFetch summarises long JSON; always ask for raw output, or use `curl`.
- Coordinates from a map pin can sit on the street: if no outline contains the point, the script
  lists the nearest ones with distances. Pick by the address, not by distance alone.
- Terraced and semi-detached houses share a wall: the outline of one number may end in the middle
  of a roof.
- Courtyard blocks come as one outline with many edges: name parts by wing and side, not by
  edge numbers.
