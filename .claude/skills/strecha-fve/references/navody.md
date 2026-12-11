# Supplier manuals: how the skill learns installation rules

## Contents
- The rule
- What to ask for
- Turning a manual into rules
- What the card does with them

## The rule
Installation steps, torques, spacing, ballast, edge zones and part numbers come only from a manual
or a calculation the user (klient z FVE) supplied. Not from web research, not from memory, not from
another supplier's manual. Web search may find the official PDF link to ask for; it never writes a
step. Without a manual the card has no steps and says so (the orange block).

## What to ask for
Per system klient z FVE actually installs, the newest PDF from the manufacturer: montážní návod, the
K2 Base (or other planner) report for the job, the datasheet of the panel and the inverter. Name the
file `<vyrobce>-<system>-<verze>.pdf` (e.g. `k2-d-dome-6-2024.pdf`).

## Turning a manual into rules
1. Read the whole PDF (pdf-reading skill), note version and date.
2. Write `assets/<vyrobce>/<system>.json` in the `postup.json` shape (etapy, kroky, kresba,
   kusovník with catalogue numbers), every step with `zdroj`: "<file>, str. N". Quantities stay XY
   unless the job's planner report gives them.
3. Write the hard limits as a short list in the same file (`pravidla`: max spacing, min edge
   distance, torque, max slope, which roofs): each with its page.
4. Anything the manual leaves to a calculation (ballast, edge zones, row pitch) stays orientačně and
   points to the planner report.
5. Run `scripts/kontrola_navodu.py` on the file (numbers vs the cited pages), look at every page it
   renders, mark drawing-only numbers in `kontrola_ok`. Then show Kuba or technik klienta the rules; a
   technician confirms before the first card uses them.
6. A newer manual replaces the file; note the change in the file's `verze`.

## Manuals in the skill (from klient z FVE, 5. 11. 2026)
PDFs in `references/navody-pdf/` (images downsampled), rules in `assets/`:

| Roof | System | File | Manual |
|---|---|---|---|
| plochá, východ-západ | K2 D-Dome 6 Xpress | `assets/k2/d-dome-6-xpress.json` | CS V2 0626 |
| plochá, jih | K2 S-Dome 6 Xpress | `assets/k2/s-dome-6-xpress.json` | EN V3 0926 |
| tašky, břidlice | K2 SingleRail + střešní hák | `assets/k2/singlerail-stresni-hak.json` | EN V13 1026 |
| asfaltové pásy, šindel | K2 SingleRail + SpliceFoot | `assets/k2/singlerail-splicefoot.json` | EN V2 0425 |
| trapéz, vlnitý plech | K2 BasicRail | `assets/k2/basicrail-vlnity-plech.json` | EN V22 0526 |
| vláknocement, sendvič, plech na vaznicích | K2 stokrouby a solární šrouby | `assets/k2/stokrouby.json` | EN V2 0726 |
| falcovaný a drážkový plech | K2 svorky na stojatou drážku | `assets/k2/falc-svorky.json` | V5 0726 |
| všechny K2 | obecné zásady, bezpečnost, údržba | `assets/k2/obecne.json` | EN V4 0426 |
| panel | AIKO Neostar 3S+54 MCE54Db | `assets/panely/aiko-neostar-3s-plus-54-mce54db.json` | V2.1 02/2025 |

Each file has `nejasnosti`: open points to clear with K2 (e.g. Connector Set 14 Nm in the
SpliceFoot manual vs 16 Nm in the roof hook manual). Not yet supplied: AIKO installation manual
(clamping zones; K2 asks the module maker to approve short-side clamping on Dome systems),
inverter and battery manuals, a K2 Base report.

## What the card does with them
`montaz.py` / `montaz_rovna.py` take the postup file the plan confirmation names (`postup`). The
card shows the manual's name and version, steps with their page, and the kusovník. Illustrative
files (`*-ilustracni.json`) carry the disclaimer at the top and never pass as the real procedure.
