# Modules: switched on by the inputs

The base job (plan, drawings, card, canvas, intro or full deck) always runs. Modules add
slides, pages or documents on top. Each module has a trigger; say in one line which modules
you switch on and why ("Varianty: kapacita XY kWp je nad 100 kW"). Kuba or the user can turn
one on or off. A module never rewrites the base templates: it adds slides after the base slide
it belongs to and keeps the deck's look.

## Contents
- Overview
- M1 Varianty velikosti
- M2 Doplňky: baterie, ohřev vody, nabíječky
- M3 Odhad ceny
- M4 Srovnání s konkurencí
- M5 Prodejní nadstavba
- M6 Studie proveditelnosti
- M7 Podklady a obhlídka
- M8 Zápis zakázky
- Estimating consumption without data

## Overview
| Module | Trigger (any) | Adds |
|---|---|---|
| M1 Varianty | capacity over 100 kWp in total or per OM; a competitor proposes another size; consumption known | slide Varianty (2 columns) |
| M2 Doplňky | surplus over about 30 % of production; a boiler room or hot-water tank; parking or garages; SVJ or company | slide Doplňky (intro deck) or Kam s přebytky + Baterie (sales deck) |
| M3 Odhad ceny | no klient z FVE CN or price list | cena slide with a range from `cenik.md` |
| M4 Konkurence | the customer holds another study or offer | orange boxes "Studie X:", comparison slide, table of contradictions |
| M5 Prodejní | the user asks for a sales or committee version; SVJ with a committee decision | separate sales deck |
| M6 Studie | the user asks for a study; an SVJ needs a document for the assembly | study deck or document |
| M7 Podklady | always offered after the first deck for SVJ and companies | checklist, questions, e-mail for the committee |
| M8 Zápis | always | job log |

## M1 Varianty velikosti
Two columns, never three: the recommended size and a cheaper safe one. Rows: panels and kWp,
yearly production, used on site (MWh and %), yearly benefit, price range (M3), permits and
licence. Recommended first and highlighted.
- 100 kW is the line for building permit (drobná stavba) and licence. Count it per výrobna
  (per OM or per building with its own HDS) and say whether the authority may treat several
  buildings as one (cadastre: one stavební objekt). A size just above 100 kW total carries the
  paperwork of a big plant without using the roof: name it in the notes, do not offer it.
- Full capacity is recommended only with surplus use (M2); without it the notes say the
  smaller variant pays back faster. Payback only in notes (cenik.md).
- Numbers from `bilance.py` (with consumption data) or the per-OM model with estimated
  consumption (last section). Write the assumptions in the aside.

## M2 Doplňky: baterie, ohřev vody, nabíječky
- **Battery per OM**, never one battery for several OM with their own HDS. Size it by a sweep in
  `bilance.py` (variants 0, 10, 15, 20, 30, 40, 60 kWh per OM): pick the largest size whose last
  step still pays back in 10 years at the market price (cenik.md). Report per OM: kWh, MWh used
  extra, Kč per year, the highest price per kWh that pays back in 10 years. Check the size holds
  for low and high consumption. Typical result: an OM with about XY MWh a year and XY kWp
  saturates at 20 to 30 kWh; bigger consumption carries more.
- **Hot water**: only when the inputs show a boiler room or tanks. Say what it needs (tank,
  heater, control) and that size follows hot-water consumption. No number without data.
- **Chargers**: the offer deck always has the charging slide (`nabidka-slidy.md`, nabijecka). More
  than that (per-flat chargers, costs, upsell) only when there is parking, garages or a question
  about cars. For SVJ: a charger
  on a reserved space behind the flat's own meter, paid by the owner, gets shared PV like the
  rest of the flat (upsell). Price from cenik.md market rows. Count of spaces is K ověření.
- Intro deck: one slide Doplňky (three cards, one box with the battery price limit).
  Sales deck: Kam s přebytky, Baterie po OM (table), Nabíječka for owners (dark slide).
- Illustrations: `scripts/ilustrace_svj.py out --patra N --sirka m --hloubka m` draws three generic
  isometrics (sharing within a building, 01 battery 02 hot water 03 charging, a charger on a reserved
  space in inverse colours for a dark slide). Labels min 36 px in the SVG so they stay readable on a
  slide. They are schematic: one building stands for all, never "váš dům". Before drawing, check the
  design system group Ilustrace: reuse `svj_*.svg` when nothing job-specific changes. New ones go
  there as SVG (generic names, no customer data) with their record in `design-system.json`.

## M3 Odhad ceny
Follow `cenik.md`: bottom-up range bez DPH, options as separate lines, DPH rate K ověření,
basis in the aside without the source customer's name. A competitor price only in an orange box.

## M4 Srovnání s konkurencí
Read the whole study or offer. Check it against the rules we know (permits, licence, sharing
within a building, current subsidy programme, panel counts against our plan, internal sums).
- Orange box on the slides where it differs, always labelled "Studie <firma>:" with its number.
- One comparison slide: where we agree, where we differ (size, sharing, battery, financing,
  consumption), in a table.
- For a study or a long document: a table of contradictions (what it says, why it does not
  hold, impact). Facts only, no tone against the competitor.
- A claimed subsidy is never taken over: check the programme today and ask the customer what
  decision they actually hold.

## M5 Prodejní nadstavba
A separate deck that builds on the base deck. Order: cover, přínos (Kč per year, per flat or
per company), obavy (four questions the decision makers ask, with answers), návrh, jak
elektřina dojde (diagram), kdy vyrábí, varianty (M1), přebytky and baterie (M2), nabíječky (M2,
when parking; slides 5, 8 and 10 carry the M2 illustrations), konstrukce, cena a financování (M3 and the current subsidy or loan programme),
srovnání (M4), průběh, kdo jsme, další krok with the podklady (M7). One idea per slide,
headlines as sentences with the number. Estimates labelled; nothing with XY goes out.

## M6 Studie proveditelnosti
On request. Sections: shrnutí pro rozhodnutí, výchozí stav, pravidla (permits, licence,
sharing, subsidy, each with a dated source), kapacita střech, velikost a ekonomika (variants
chart and table), sdílení, baterie a technika, srovnání (M4), postup a podklady, K ověření a
zdroje. Brand look as the deck; plans, curve and section drawings from the job. Rules and
subsidies only with a source and date; every number from the model with its assumptions.

## M7 Podklady a obhlídka
The living document "klient z FVE: podklady a otázky pro nabídky SVJ" (project) is the master list.
Per job: pick what is still missing, as a short e-mail for the committee (subsidy decision and
renovation passport first, then 15-minute data, flats sample, main breakers, roof documents,
parking, boiler room, statutes) and a site-visit checklist. Never send it: show the draft.

## M8 Zápis zakázky
Keep `zapis.md` in the job folder from the first step and mirror it to the project as
`claude/zakazka-<slug>-log.md` at every milestone (plan confirmed, deck out, big decision).
Content: outputs with links and their role, decisions with who made them, model numbers and
assumptions, open items with who answers, short history. Newest on top. When context runs
out, the next session starts by reading it. Lessons for the skill go to the skill's CHANGELOG
as proposals, not straight into the rules.

## Estimating consumption without data
Use only until real data arrive, always as scenarios, assumptions in the aside.
- Flat in an apartment building, heating and hot water not electric: median about 1,8 MWh a
  year (our estimate); scenarios 1,5 and 2,45 MWh. ČSÚ Energo 2021 gives an average of about
  2,45 MWh per flat in apartment buildings; the median is lower and households cut use after 2022.
- Common areas: from invoices only (lifts, lights, boiler room pumps vary too much).
- Family house and company: no default, ask (a family house with a heat pump or EV differs by
  a factor of three).
