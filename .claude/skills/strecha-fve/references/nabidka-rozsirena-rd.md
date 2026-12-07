# Family-house offer when the attachments are rich

The intro deck is too thin when the customer sent a real inquiry: numbered requirements, project
drawings, a technical report, photos, device labels. Then build on the intro deck and add the
slides below, without waiting to be asked. Proven on a family-house inquiry (26. 11. 2026,
17 slides) after the first, plain version came back as "poměrně basic".

## When
Any two of: a list of requirements, project drawings (roof, rafters, electrical), a technical
report, photos of the roof or the technical room, a named appliance to control, a battery or
backup question.

## Slides added to the intro deck

| Slide (id) | Where | What goes on it |
|---|---|---|
| zadani | after kdo | every requirement of the inquiry as one table row: what they asked / what we have now / what we add (XY with who). Their numbering. Point to the slide that answers it. One line under it on roof safety and statics. |
| zamereni | after strecha | what we already know: value, which attachment it came from, what the visit verifies. Shows we read everything. |
| zapojeni | after konstrukce | simple flow: strings (panels per string from the layout) → inverter → switchboard with the real main breaker → priority order (house, the appliance they asked to control, car and grid), three cards on the open points. Label it zjednodušené schéma, the string split is a proposal. |
| mesice | after vyroba | monthly production as bars against average monthly consumption (`model_rd.py`, its `vyroba` = `model_rd.vyroba` from `vynos.py`). Source line from `vynos.json` (PVGIS, shade deducted as an estimate, what was modelled). The consumption line is an average: say so. |
| cena | replaces the intro cena | see Price below |
| uspory | after cena | three scenarios with yearly benefit and payback, see Savings below |
| nabijecka | after uspory | the standard charging slide (`assets/nabidka/slides/nabijecka.html`). A customer who already has a wallbox gets the headline about when and from what it charges. |

rozhodnuti, prubeh, servis and dalsi stay. Renumber footers and rewrite `deck.json`.

## Price
- With a klient z FVE offer or price list: `ceny.md`.
- Without one: a labelled orientační odhad from the working price list (`cenik.md`), when the user
  asks for a number or the inquiry asks for a price. Badge on the slide "ORIENTAČNÍ ODHAD · NENÍ
  TO NABÍDKA", three or four groups (never invented unit prices), bez DPH and s DPH side by side,
  ranges with "asi", the battery as its own row, a line naming what is not in the estimate (XY).
- The inquiry's wish for an itemised price stays open: say which items and types are still XY.

## Savings and payback
Only when the user asks for a model example. Run
`python3 scripts/model_rd.py vstup.json vystup.json mesice.html`; the file lists its inputs, every
one with a source (production from `vynos.py` or the technician, consumption from the customer, buy and
sell price as low, mid and high with a dated source).
- Three scenarios, for example today, car charged by day, with a battery. Shares of production
  used at home are a chosen example: the slide says so.
- Badge "MODEL · NENÍ TO SLIB ÚSPORY". Each card: share used at home, mid benefit and mid
  payback large, the full range in a line under them. Never the mid value alone.
- Under the cards: the prices behind mid and range, and what the model leaves out (shading if not
  deducted, panel ageing, price changes, financing, savings on another fuel).
- The script prints KONTROLA when a scenario uses more at home than production and consumption
  overlap month by month: then the card says it needs higher consumption than today.
- Show what the battery adds on its own, also when that makes its payback look bad.

## Files and money
Price and benefit inputs and outputs (`vstup.json`, `vystup.json`) stay in the job's scratchpad.
Before any amount is written into a repository, follow that repository's money rule and ask the
user where it belongs. Amounts from another customer's offer never go into this repo.

## Layout traps seen
- A chart image can sit in the middle while its plot does not: check the plot itself, and give
  drawings equal left and right margins (vyroba.py does). Centre image and caption together.
- A reference line over bars must not strike through value labels: line first, labels with a
  paper background (model_rd.py does).
- Look at every slide in a browser after building, not only at the new ones.
