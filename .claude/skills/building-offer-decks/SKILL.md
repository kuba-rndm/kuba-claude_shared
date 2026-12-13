---
name: building-offer-decks
description: Builds an offer or proposal deck as HTML slides from confirmed numbers and drawings, with fixed and structured slides, slots instead of copied values, one source for every number, a preview contact sheet with blocking checks, and an independent review by fresh reader agents before it goes out. Use for nabídka jako prezentace, prezentace pro klienta, offer deck, pitch deck z dat, slidy k nabídce, proposal slides.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Offer decks from data

The deck is the last step: it is built only from confirmed inputs (a plan, a measurement, prices)
and every number on it can be traced back. Talk Czech to Kuba, slides in the client's language,
no long dashes.

## House rules
- **Built after confirmation.** No deck before the plan or numbers it shows are confirmed in
  writing. A quick preview is allowed only with "náhled, nepotvrzeno" on the cover.
- **One source per number.** Counts, sizes, power, yield and prices come from one result file;
  the deck never retypes them from memory or from an older version. After any change, search
  every slide for the old value.
- **XY, not guesses.** A missing number is XY plus an item on the open list. Nothing with XY goes
  to a client.
- **Prices** only from the client's own price list or offer. Without them an internal range,
  labelled, never on a client slide. Savings and payback only as a labelled MODEL with ranges and
  assumptions, never one number alone.
- **Text rules:** no general eco claims (EU directive 2024/825), no "na klíč", "komplexní řešení",
  "ušetříte až", no promise of an installation date; speed is promised for the reply only. A loan
  or subsidy is never shown as a discount.
- **Notes are public** with the link: nothing internal in speaker notes (`aside`).
- **No map or Street View screenshots** on slides (copyright): our own drawings only.

## Two kinds of slides
| Kind | Examples | What changes per job |
|---|---|---|
| Fixed template | cover, who we are, process, service | only slots (image, place, title, data line, date) |
| Fixed structure | proposal, the object, production, construction, decisions, price, next step | layout fixed, headline and copy rewritten from the data |
Never redesign a fixed slide for one job. A wrong template is fixed in the template. A new kind of
request becomes a new optional slide (a module), not a change to the base.

## Workflow
1. **Pick the deck by the data, do not ask:** rich data (consumption, prices) = full deck; little
   = a short intro deck. Say in one line which and why; the user can switch.
2. **Templates with `{{SLOT}}` only**, no values from a past job. A slot table says where each
   value comes from (file and key). Segment texts (family, owners' association, company) are
   swapped before writing.
3. **Drawings** from scripts (`drawing-isometric-illustrations`), PNG 2× transparent, uploaded as
   assets of the deck in one call; the returned urls go into the image slots.
4. **Write the slides** one file per call with the file tool (the Slides artifact type refuses
   generated files). Publish index plus cover first, then the rest.
5. **Preview and checks:** `python3 <skill>/scripts/nahled.py slides_dir out_dir --obrazky
   obrazky.json --hodnota '(\d+(?:,\d+)?)\s*kWp=<confirmed>'` (one `--hodnota` per key number).
   Every KONTROLA line blocks publishing. The script checks only slots, `--hodnota`, XY and local
   paths: the text rules and the notes above are read by hand (and by the reviewers). Then look at `prehled.png`: text into the footer, images
   too small, a box around a drawing, wrapped data lines.
6. **Independent review** (anything that goes to a client): fresh agents that did not see the
   work, never forks, each with one persona and five questions (`workflows/kontrola-agenty.md` in
   kuba-claude when available):
   - Odborník: does the drawing match the real object, do numbers agree everywhere, which risk
     would a specialist raise first, is every claim about rules backed.
   - Zákazník (by segment): what I do not understand, what worries me, what I miss to decide,
     do I recognise my building, what I do after reading.
   - Řemeslo: three weakest slides, ad-like or imprecise sentences, inconsistencies, legibility
     of drawings, internal notes that must not be public.
   Plant a canary (one changed key number on one slide) in the reviewers' copy; the review folder
   holds only that copy and the raw inputs. Fix everything that is not a business decision, then
   one fresh reviewer checks the fixes. Report "Kontrola: N nálezů, opraveno X, zamítnuto Y,
   na tobě Z".

## Test
`python3 <skill>/tests/test_nahled.py`: the sample deck in `tests/ukazka/` passes; a copy with an
unfilled slot, a wrong kWp, a wrong Wp, XY and a local path is stopped by one line each.
Screenshots need Pillow and Playwright with Chromium; `--jen-kontrola` runs without them.

## Gotchas
- A number split by tags ("9,7</b><br>kWp") is still checked: the script reads the text without
  tags. Write units the same way everywhere ("9,7 kWp", not "9.7kWp").
- A deck built from another job's template once shipped that job's house on the cover: compare
  the cover drawing with the photos before anything goes out.
- Fonts from the web fall back to a system font offline; judge layout, not the exact font, in the
  preview.
