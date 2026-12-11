# Outputs: plan, graphics, installation card, canvas, offer deck

All outputs in Czech. Internal unless Kuba says otherwise. Fonts Carlito (headings,
body), IBM Plex Mono (labels, kóty, numbers). No long dashes.

## Contents
- Order and gates
- Plan artifact and confirmation
- Graphics
- Installation card and the procedure logic
- Design canvas
- Offer deck
- Text rules for anything the customer may see

## Order and gates

1. Plan (one URL, versions). 2. User picks orientation per face in the plan. 3. Items in
K ověření are resolved or accepted. 4. User confirms in the plan: panel type, Wp, size, procedure.
**Nothing below is built before the confirmation is read back.** 5. Installation card.
6. Design canvas with the visuals. 7. Intro offer deck.

## Plan artifact and confirmation

`plan.py` builds it: header with the accuracy badge, stop alert with the hypothesis, KPIs,
drawing with an orientation switch per face, drone overlay, "Plochy s kótami" (each face
square on, with overall size, row chain, field offsets, obstacles and grey zones), tables,
K ověření, and the **confirmation block**.

Load `artifact-design` and `artifact-capabilities` before the first publish. Publish with the
`db` capability, `capabilities: {"db": {}}` (defaults: signed-in people read, Contributors and up write; the owner confirms); keep **one URL**: every new version republishes
the same file with `--verze n+1`. Read comments before each new version.

Pitched plans have a variant dropdown (from `sloucit.py`) and a manual editor in the face views;
the stored document then also has `varianta`, `rozmisteni` per edited face ([u, v, w, h] in face
metres) and `kolize`, and the version key is `verze`.
The confirmation block stores `potvrzeni/plan` in the artifact db: `kdy`, `verze_planu`,
`orientace` per face, `panel` (typ, wp, rozmer), `krytina` (dropdown taška, plech, vlnitý plech,
trapéz, plochá, atyp; the estimate from `strecha.krytina` is preselected and marked "doporučeno"),
`postup` (`k2` or `vyrobce`) and, when the panel
is not in the K2 catalogue, `k2_pro_rozmer` (true or false). Read it with ArtifactData `get`,
write it into `zakazka.json` as `potvrzeni`, rerun `vypocet.py`. If `verze_planu` is older than
the current version, ask again.

## Graphics

All from the same model, in the klient z FVE art direction: building navy line on paper `#F6F3EC`,
walls `#E9EAF0` and `#D8DCE7`, roof `#F7F6F2`; panels always blue (navy, far side `#4A5E92`, white
cell lines); yellow `#F89D0E` only for technology and for callouts; dashed yellow = inside,
underground or optional; okolí grey, only what is on the satellite image; nothing on the building
that is not in the photos.

| Script | Output |
|---|---|
| `izometrie.py vysledek.json dir [--pohled deg] [--prostredi] [--bez-popisku]` | `izometrie.svg`: the clean, functional axonometry with okolí (neighbour), yellow letter callouts and dimension lines. `--prostredi` adds `izometrie_prostredi.svg` with the `prostredi` layer (street, cars, lamps, trees, fence, annex with terrace, chimneys, windows and doors from the photos). `--bez-popisku` adds `*_cista.svg` without callouts, for slides (callouts are unreadable at slide scale). Pick `--pohled` from the side where the house has its own gable. |
| `satelit.py body.json` | satellite pixels to plan metres (anchor corner, rotation, scale bar), for `prostredi` and `okoli`. |
| `koty.py vysledek.json dir [--etapa N]` | `plocha_<X>.svg`: each used face square on with kóty; `--etapa 0..5` draws installation stages (yellow = what is mounted now). Rails at 1/4 and 3/4 of the panel, clips every 1,2 m are ORIENTAČNĚ. |
| `vyroba.py vysledek.json vyroba.svg` | production curve shape, % of summer peak, three days. Needs lat/lon. Never kWh. |
| `detail.py postup.json detail.svg` | mounting section; labels from the procedure `popisky`; coverings `vlnity_plech`, `trapez`, `tasky`. |

All SVGs are **transparent** (no background rect): the slide, canvas or card gives the paper.
PNG for decks and canvas: `png.py a.svg b.svg` (2×, transparent). Never upload a PNG with a white
or paper box around the drawing.

Which visual where: the clean axonometry is the default (plan, card, strecha slide); the
version with prostředí goes on the cover and in the canvas, so the customer recognises the
house and street. Use details from the photos (garage, terrace, door, windows, chimneys), never
invented ones; a wall with no photo stays blank.

**Flat-roof konstrukce slide**: `python3 scripts/kresby_rovna.py rez rez.svg` (section through one
east-west pair, all mounted, panels navy) then `png.py`; production curve for flat roofs:
`vyroba.py vysledek_rovna.json`. Files from the skill folder (logo, ekosystem.png) cannot be
uploaded as assets directly: copy them to the scratchpad first.

**Walls are never computed by hand.** Every drawing takes its outward normals, visible walls and
painter order from `scripts/geom3d.py` and runs its self-check (the top edge of a visible wall must
lie on the NEAR edge of the roof on screen); the script stops on an error. After any change to a
drawing script run `python3 scripts/test_geom3d.py` (box and L seen from the north-west, turned
VZT, flipped-normal detection). A hand-written drawing for an unusual building (towers, curved
facades) imports geom3d too, never its own normal formula.

**Gable family house: use `scripts/kresba_rd.py`** (dum.json in its docstring) for the cover and
the roof slide. Read wall openings from the elevation drawings or photos; follow
`brandkit/ilustrace.md` (three levels of detail, windows filled navy, okolí grey). izometrie.py is
the fallback for hip, L and T roofs.

**Catch the character of the house** (Kuba, 5. 11.: "když je tam výrazný balkon, chci tam balkon,
nemusí být stejně velký ani propracovaný, ale musí tam být"). Shapes first, then details. Before
the cover drawing, write in the chat from the photos and Street View: (1) the silhouette and
massing: proportions, heights, setbacks, towers, roof shapes, wings, what sticks out of the block;
(2) the 3 to 6 things people recognise the building by: a striking balcony or loggia, a bay
window, a wavy or heavy cornice, an entrance or portal, a colonnade, bands of brick, a sculpture.
Every one goes into the drawing, simplified (rough size and position, plain shape). The script's
element types are a toolbox, not a menu: a shape it lacks is built from `tvar` (any polygon on a
wall, pushed out) or a mass, never left out. After drawing,
tick them off on the picture; a missing key element is an error like a wrong number. Nothing is
added that the photos do not show.

**The cover is never a bare mass.** Flat roofs: `fasady_rovna.py` draws only what `fasada`
(with `prvky`: balkon, lodzie, rimsa incl. wavy, vstup, arkyr), `strecha_prvky` (kupole, socha),
`nastavby` and `scena` say (no default balconies, greenery, street or trees). Give it the
neighbours and buildings without PV (`scena.okoli`, types blok, sedlo, valba, vez with a spire,
valec with a tapering profile, masses on columns, green roofs), the street (`scena.ulice`: cars,
tram tracks, trees) or let it stand on a plinth (model na podstavci, the default without either).
Pick `scena.pohled` so the street facade shows.

**Check every drawing against the photos before it goes on a slide** (one line each in the chat,
the drawing next to the photo): every key element from the character list, number of floors, detached or between neighbours, which side the
street is and where north is, facade kinds (bands of material, window type, ground floor,
bay windows, balconies only if seen), masses without PV, setback floors. A mismatch is fixed in
the input (`fasada`, `scena`, `okoli`), never by painting over the PNG. A deck whose cover was not
compared with the photos does not go out (the test A test shipped another job's house).

**When someone reports a visual error** (a wall missing, seen from inside, wrong side):
1. Isolate the part: `python3 scripts/geom3d.py vysledek_rovna.json --blok X [--pohled az]
   [--prekazka i]` draws only that prism and prints every wall with its normal, side and
   visibility plus the self-check.
2. Find the cause in those numbers (which wall is visible and should not be, which normal points
   inside). Do not guess from the look, do not fix something nearby.
3. Fix it at the source (input outline, the helper, the script), rerun `test_geom3d.py` and the
   isolated drawing, then the full drawing.
4. Say "opraveno" only when the isolated part checks out, and say what the numbers showed.

## Installation card and the procedure logic

`montaz.py vysledek.json montaz.html postup.json [detail.svg]`, layout like the K2 vzor card:
facts, before you leave, bill of materials (quantities XY without K2 Base), then one block per
stage with the face drawing at that stage, the detail, checklist, torques and notes.

Which procedure:
- **Default**: `assets/k2/basicrail-vlnity-plech.json` (K2 BasicRail on corrugated sheet).
- **User uploaded another manual or catalogue**: write a new `postup.json` in the same shape
  (system, zdroj, popisky, pred_vyjezdem, etapy with t, lead, items, specs, note, kusovnik),
  copied from that document with its step numbers. Never write steps, spacing or torques from
  memory. Check the plan zones and rails against its rules; if they differ, new plan version.
- **Panel not in the K2 catalogue (size entered by hand)**: the plan asks for consent.
  `k2_pro_rozmer: true` = K2 steps with the orange disclaimer "Jiný rozměr panelu než v katalogu
  K2 … Některé věci nemusí sedět."; `false` = no steps, only the orange block "Montážní návod je
  třeba vzít od výrobce". `montaz.py` does both from `potvrzeni`.

- **Confirmed covering differs from the procedure** (`potvrzeni.krytina` vs `krytina` in the procedure
  JSON, e.g. taška vs the default corrugated-sheet K2): `montaz.py` prints no steps, no bill of
  materials and no procedure checks, only the orange block "Postup je pro X, střecha je Y". The deck's
  konstrukce slide then has no detail drawing and says the system is XY until a manual for that
  covering is added to `assets/`.

Publish as an HTML artifact (checkboxes work on a phone at the site); same path for every version.

## Design canvas

Create from the **Design** type (`list` types), title `<místo>: vizuály`. Upload the four PNGs,
then write `project/canvas.json` and four artboards from `assets/canvas/` (Main = axonometry,
Pudorys = face with kóty, Vyroba = curve, Detail = mounting), filling the `{{…}}` slots. Each
artboard 1200 × 760, paper background, eyebrow, h1, image, one mono caption that says what is
estimated. Five artboards: Main (axonometry with prostředí), Zakladni (clean axonometry), Pudorys,
Vyroba, Detail. Use the klient z FVE design system if one is listed (install its tokens per the type's
instructions); else none.

## Offer deck

Twelve slides, recipe and templates in `nabidka-slidy.md`. Before handing it over run
`nahled.py` and look at the contact sheet: text into the footer, unreadable images and boxes
around drawings are the usual faults.

## Text rules for anything the customer may see

- "Distributor", never ČEZ. No "komplexní řešení", "na klíč", "partner", "zelená energie",
  "ekologické", "inovativní", "prémiový", "ušetříte až", "energetická nezávislost" without a number.
- No general eco claims (EU directive 2024/825, in force since 27. 9. 2026).
- Speed is promised for the reply and the offer, never for the installation date.
- A loan or subsidy is never shown as a discount. Backup during an outage only where the set can do it.
- Customer address and name are confidential: not in file names of shared outputs.
