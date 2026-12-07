# Intro offer deck: twelve slides for a family house

Goal: something concrete and imaginable to send soon after an inquiry, even a cold one.
Used when the inputs have no consumption data; with consumption data build the full deck
(`nabidka-podrobna.md`) instead. An inquiry with rich attachments (requirements, drawings, report,
photos) gets this deck extended by `nabidka-rozsirena-rd.md`.
Concrete, not detailed. Built only after the plan is confirmed. Proven on a family-house pilot (4. 11. 2026).

Everything needed lives in this skill: `assets/nabidka/deck.json`, `assets/nabidka/slides/*.html`,
`assets/brand/logo-fve-klient.svg`, `assets/brand/tokens.json`. No outside artifact is needed.

## Contents
- Two kinds of slides
- Setup
- Slots
- Slides
- Speaker notes and XY

## Two kinds of slides

| Kind | Slides | What changes per job |
|---|---|---|
| **Stálé** (fixed template) | cover, kdo, prubeh, servis | only slots: image, place, title, data line, date, duration. Copy otherwise untouched. |
| **Strukturované** (fixed structure) | navrh, strecha, vyroba, konstrukce, rozhodnuti, cena, nabijecka, dalsi | layout fixed, headline and copy rewritten from the plan, the K ověření list and the procedure. |

Never redesign a fixed slide for one job. If a fixed slide is wrong, fix the template in the skill.

## Setup

1. Artifact `list` types, create from the **Slides** type, title `<místo>: FVE na <plocha>`.
   If a design system called klient z FVE is listed, use it; else none (the slides carry
   their colours inline, `assets/brand/tokens.json` is the reference).
2. Render `izometrie_prostredi_cista.svg` (cover), `izometrie_cista.svg` (strecha),
   `plocha_<X>.svg`, `vyroba.svg`, `detail.svg` with `scripts/png.py` (2×, transparent). Upload
   them plus `assets/brand/logo-fve-klient.svg` and `assets/nabidka/nabijeni-schema.svg` (`{{IMG_NABIJENI}}`) as assets of the deck in one call; put the
   returned `/_blob/…` urls into the `{{IMG_*}}` slots.
3. Write `project/deck.json` from `assets/nabidka/deck.json` (fill slots; add the design-system
   record when one is used) and each `project/slides/<id>.html` from its template, **with the
   file tool, one file per call** (the Slides type refuses generated files). Publish index plus
   cover first, then the rest.

## Slots

| Slot | From |
|---|---|
| `{{MISTO}}`, `{{MISTO_KAPITALKY}}` | street and number as in the brief or the map screenshot ("Ulice 123"); the capitals version for eyebrows |
| `{{N}}` | panels counted (no "+ navíc") |
| `{{RADY}}` | "3 řady na výšku" from `varianty[orientace].rady` |
| `{{KWP}}` | `souhrn.kwp` only with confirmed Wp, else `XY` |
| `{{VYROBA_ROK}}` | `vynos.json` `celkem.rok` rounded to hundreds with a space ("8 700"); `XY` without coordinates |
| `{{VYROBA_ZDROJ}}` | `vynos.json` `radek_slide` without the final full stop ("Odhad: PVGIS v5.3 (EU JRC), ztráty 14 %, stín odečten") |
| `{{VYROBA_POZNAMKA}}` | presenter note: "Výroba z evropské databáze PVGIS pro tuhle polohu, sklon a směr; podle počasí se roky liší zhruba o ± N kWh (polovina `celkem.rozsah_mezi_roky`). Stín od <co bylo v modelu> je odečtený odhadem." Plus the curve: shape on a clear day, not a yield |
| `{{WP}}`, `{{PANEL_TYP}}` | `panel.wp` and `panel.typ` of the confirmation (`potvrzeni/plan`), never a remembered default; the number in the type must match (AIKO-A485 → 485 Wp), otherwise stop and ask |
| `{{ROZMER_PANELU}}`, `{{ORIENTACE_PANELU}}` | "1 762 × 1 134 mm" from `panel.d`, `panel.s`; "na výšku" / "naležato" from the plan |
| `{{ORIENTACE_VOLBA}}` | "Na výšku 11 panelů (návrh). Naležato se vejde 13, …" from `varianty` of the plan, both counts real |
| `{{PANEL_VETA}}` | "AIKO 485 Wp, 1 762 × 1 134 mm. Na něm stojí kWp i cena." from the confirmation; unknown parts XY |
| `{{PLAN_VERZE}}` | "v2 potvrzený 4. 11." from the confirmation |
| `{{STRECHA_VETA}}`, `{{ZDROJ_ORIENTACE}}`, `{{ZDROJ_ROZMERU}}`, `{{PODKLADY_KRESBY}}` | one line each from the plan: where the roof faces and the covering; where orientation and dimensions came from (katastr, satelit, výkres, odhad); what the drawing is based on and what is orientační |
| `{{DATUM}}` | date of the deck, "4. 11. 2026" |
| `{{IMG_*}}` | uploaded asset urls |
| `{{NABIJENI_NADPIS}}` | "Auto nabijete doma, i ze své střechy"; with a wallbox already in the house "Wallbox už máte, jde o to, kdy a z čeho nabíjí" |
| `{{NABIJENI_PROSTE}}`, `{{NABIJENI_CHYTRE}}` | two or three sentences each: plug and charge (solar only what comes in at that moment) / smart meter that watches the main breaker and charges from surplus; compatibility and price XY until verified |
| `{{KM_ZA_ROK}}`, `{{SPOTREBA_AUTA}}`, `{{ZDROJE_CEN}}` | the example's yearly km and kWh per 100 km (say them in the aside), the price sources with month and year |
| `{{KM_SIT}}`, `{{ROK_SIT}}` and the same for `FVE`, `AC`, `DC` | cost per 100 km and per year for home grid, half from PV, public AC, public DC: looked up on the day, never remembered; ranges where prices vary |
| `{{SIRKA_SIT}}` `…FVE` `…AC` `…DC` | bar widths in px, the dearest 470, the rest in proportion to the mid value |
| `{{PLOCHA_SLOVY}}`, `{{TED_RFC3339}}` | "jižní střeše", now |

## Slides

1. **cover** (stálý): paper, axonometry pinned right, logo, eyebrow segment · place, h1, mono data line.
2. **kdo** (stálý, schválený Kubou 4. 11. 2026): eyebrow "<slogan klienta>", headline "Maximum ze
   slunce pro váš domov nebo firmu", two short paragraphs (co děláme / kde všude může slunce pracovat),
   ecosystem illustration on the right (`{{IMG_EKOSYSTEM}}` = assets/brand/ekosystem.png from
   ekosystem.py: house above the diagonal grid, hall sharing surplus with a building without PV below
   it), three boxes with short yellow lines (od roku 2015 / od rodinného domu po průmyslový areál /
   víme, že nás pouštíte domů), proof line in mono at the bottom. Copy and layout never change; only
   the image slot. Facts to confirm before sending are in the aside.
3. **navrh**: one-sentence h2 of what goes where, three numbers (kWp, panels, kWh = XY), sun strip
   with orientation and covering.
4. **strecha**: clean axonometry and the face drawing with kóty, two equal columns 808 × 540,
   each with a one-line mono caption.
5. **vyroba**: production curve shape at 1200 × 560 (larger runs into the footer) (21. 6., 21. 3./9., 21. 12.); yearly kWh from `vynos.py` (`celkem.rok`, rounded to hundreds, "odhad") with `radek_slide` as the source line; the range between years in the aside. XY only when the job has no coordinates.
6. **konstrukce**: mounting detail plus three blocks from the procedure in customer words.
7. **rozhodnuti**: five rows. 01 orientation (counts of both variants), 02 panel type, then fixed:
   battery, charging, financing. No subsidy rules without a verified source; a loan is never a discount.
8. **cena**: range "XY až XY Kč s DPH" until the user supplies a price list; what is included and
   what changes the price. Prices are internal until Kuba releases them.
9. **nabijecka** (in every deck, also without a car in the brief): schema of smart charging, two
   cards (plug and charge, smart charging), bars with the cost of 100 km and of a year, sources in
   the footer. Without prices verified that day, leave out the bars and keep the schema and cards.
10. **prubeh** (stálý): five steps prohlídka, nabídka, papíry, montáž, zapnutí; slot = duration XY.
11. **servis** (stálý): warranty table, values XY until the components are chosen.
12. **dalsi** (navy): the visit, what we check (from K ověření), contact XY.

Footer on every slide: pinned 24 px mono row at `bottom:64px`, slide padding `128px 128px 160px`,
1920 × 1080, Carlito plus IBM Plex Mono. Colours: navy `#253A6E`, sun `#F89D0E` (one accent),
paper `#F6F3EC`, muted `#5B6788`, on navy `#C9D1E3`, sun tint `#FDE6C2`. No white on yellow.

## Check before handing over

`python3 scripts/nahled.py <deck>/project/slides <out> obrazky.json` renders every slide with the
local PNGs and writes a contact sheet. Open it; fix and republish before telling the user it is done.

## Speaker notes and XY

**Notes are public**: anyone with the link reads them. So two layers:
- `<aside>` = notes for the presenter only: what to say, the source of each number in plain words
  ("z vašich čtvrthodinových dat", "datasheet výrobce 02/2025"), how to answer the likely question.
- Everything internal goes to K ověření in the plan and to the final message, never to the aside:
  doubts about our own claims, names of colleagues, script names, corrections of offers, "ověřit",
  "pracovní verze", another job's data. A note that admits a known defect is a defect: fix it.
While a working version is internal, the internal layer may live in the asides; before anything
goes to a customer, run the clean pass (asides rewritten as presenter notes) and say so.

**XY never reaches a customer.** The working deck keeps XY; the customer version drops the
sentence or row with XY (or turns it into "doplníme po prohlídce" when the reader must know it is
coming). List the XY items in the final message with who supplies them.

**One number, one value.** The same quantity (edge zone, kWp, panels, consumption) has one value in
the whole deck; a manufacturer's minimum is shown as context ("návrh 1 m, minimum výrobce 0,6 m").
A battery appears only when the brief asks or the data earn it (below); the charging slide is in
every deck. The battery
slide argues with what the bilance shows: if the battery adds little money, say what it is for
(backup, NZÚ conditions, evening load) and show the variant without or with a smaller battery.


## Segment texts (pick by the customer, never send RD texts to an SVJ or a company)

The templates are written for a family house (RD). For a bytový dům / SVJ or a company, replace
these texts on the slides (same layout, same slots). Everything marked "ověřit" goes to the aside
and K ověření, not to the customer.

| Slide, place | RD (template) | SVJ / bytový dům | Firma, spolek, areál |
|---|---|---|---|
| cover eyebrow | Rodinné domy · místo | Bytové domy · místo | Firmy · místo (Spolky, Sportoviště by type) |
| cover h1 | Fotovoltaika na vaší jižní střeše | Fotovoltaika na střeše vašeho domu | Fotovoltaika na střeše vašeho areálu |
| rozhodnuti 03 | Baterie | Kam s elektřinou: společné prostory (výtah, osvětlení, VZT), nebo i byty. Rozhodne spotřeba domu, projdeme ji spolu. | Spotřeba přes den: co běží, když svítí slunce. Podle ní velikost elektrárny. |
| rozhodnuti 04 | Nabíjení auta | Baterie: jen tam, kde se vyplatí. Ukážeme na spotřebě domu. | Baterie a nabíjení na parkovišti: teď, nebo příprava na později. |
| nabijecka h2 | Auto nabijete doma, i ze své střechy | Nabíječka pro majitele na vyhrazeném místě, za elektroměrem bytu | Nabíjení pro firemní auta a návštěvy, přes den ze slunce |
| prubeh 01 | Prohlídka | Prohlídka: střecha, rozvaděče a technická místnost, spotřeba společných prostor. | Prohlídka areálu: střechy, rozvaděče, provoz a spotřeba. |
| prubeh 02 | Nabídka | Nabídka a schůze: přesná sestava a podklady pro shromáždění vlastníků. | Nabídka: sestava, výroba a cena bez DPH. |
| prubeh 03 | Papíry | Papíry: distributor, případně dotace a památkáři (jen když dům leží v památkové zóně). | Papíry: distributor, případně stavební úřad a dotace. |
| prubeh 04 | Montáž (střecha, pak elektro v domě) | Montáž: konstrukce a panely na střeše, elektro v technické místnosti. | Montáž: po etapách podle provozu areálu. |
| dalsi h2 | Domluvme si prohlídku. Hodinu na místě… | Domluvme si prohlídku s výborem. Délka XY, pak přesná nabídka. | Domluvme si prohlídku areálu. Délka XY, pak přesná nabídka. |
| cena | s DPH | s DPH (SVJ obvykle není plátce, ověřit) | bez DPH |

Optional topics are earned, not templated: a battery (rozhodnuti 03 in the RD template) appears
only when the brief asks for it or consumption data show evening load that a battery covers;
the charging slide stays, but the rozhodnuti point on charging only when the brief or the site
(parking, garage) points to it. Otherwise replace the point with one the job really raises (heritage, owners' meeting, statics, roof repair first).
The konstrukce slide always describes the system for THIS roof (tiles: hooks; sheet: its clamp;
flat: ballast) with its drawing, or it is left out.
**SVJ**: the full deck gets a slide "Pro vlastníky" before the closing one: price per flat (needs
the number of units, else XY), what it does to the repair fund and a loan instalment (only with
verified loan terms), who owns and runs the plant, who is liable for the roof, what happens in the
building during installation (days, crane, access to the roof, power cut), and the one next step
with a date. Approval rules of the owners' meeting only when verified; otherwise "postup schválení
připravíme s vaším správcem".
**Tall buildings** (parapet above 10 m): the cena slide's "upřesní se" names getting material up
(crane, street closure), lightning protection and the fire concept, and K ověření has them; the
konstrukce slide makes a structural assessment (statik) a condition when the building is old or
the ballast heavy.
**Case study** (no customer: a showcase, a heritage example): the intro deck without cena,
průběh and servis; instead vstupy, schéma, omezení (heritage), scénáře and what the case shows;
never claim klient z FVE works there.
A flat roof on ballast changes konstrukce and strecha too: "Konstrukce na zátěži, bez vrtání do
střechy" only when the system is a ballast one (D-Dome, S-Dome) and the parapet height and roof
load are flagged for the statik in K ověření. Show the památka line only when the check in step 1
found the address in the Památkový katalog or a zone.
