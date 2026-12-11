---
name: kontrola-dokumentu
description: >-
  Fills and then independently checks documents that carry money, legal or
  identity data before they go out: contracts, invoices, offers, budgets,
  it from sources (originals, registers, Kuba's backoffice note) and records
  where every value came from; two fresh checker subagents then verify it,
  one re-extracting every fact from the sources, one recomputing every number
  with code; any discrepancy is investigated and reported as one table. Use
  whenever such a document is filled or written, or when Kuba says "vyplň
  formulář", "připrav smlouvu", "udělej fakturu", "rozpočet", "kalkulace",
  "zkontroluj čísla", "sedí to?", "ověř údaje", "trojí kontrola", check the
  numbers, verify the contract.
---

> **Inspirace, ne šablona na klienta.** Skill vznikl na skutečné práci jednoho designéra. Používej ho, ale ne 1:1 na klientskou práci: nevyměň jen logo a barvy a nedělej totéž pro jiného klienta. Vezmi střeva (proces, postup, kontroly) a udělej vlastní vizuál, vlastní řešení a vlastní pravidla.


# Kontrola dokumentů

For documents where one wrong digit costs money, a deal or a signature. The creator fills, two independent checkers verify, nothing goes to Kuba unchecked. Output to Kuba in Czech, short. No em or en dashes.

Not for ordinary texts (mails without numbers, posts, briefs): there the overhead is waste. Rule of thumb: if the document has an amount, a date with consequences, an identifier or a signature, use this skill.

## House rules
- **Sources, not memory.** Every value comes from a source you can name: the original (mail, contract, statement, offer, price list), a public register (ARES, obchodní rejstřík, katastr, ISIR), Kuba's `osobni/` with the scans in `osobni/`, or git. A project LOG.md is a trail, never a source: the same Claude wrote it.
- **Identifier fields are Kuba's.** Claude never types ID card, birth or bank account numbers into a form field (its own fixed limit). Say so at the start and hand him those values in one copyable block per field, with the field name.
- **Unknown = XY.** A value with no source stays visibly empty or XY and goes on the open list. Never a plausible guess.
- **Checkers are independent.** They get the finished document and the list of sources, never the creator's value table or reasoning. A checker that sees the creator's answers only confirms them.

## Workflow

Copy and tick:
```
- [ ] 1. Sources listed (path, URL, mail id) and read whole
- [ ] 2. Document filled, source table written
- [ ] 3. Rendered and looked at
- [ ] 4. Checkers A and B run in parallel
- [ ] 5. Every finding resolved or put to Kuba
- [ ] 6. Report and copy block for Kuba
```

1. **Sources.** List every source and read it whole. For a company, pull ARES (`https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/<IČO>` and `.../ekonomicke-subjekty-vr/<IČO>` for jednatelé, společníci, adresy). Note when a source is older than another (an ID card address vs the register).
2. **Fill.** Fill the document. Next to it write a source table `<name>.zdroje.md` in the same private place as the document: field, value, source and where in it. Values that need Kuba's decision (a consent box, which period) are filled with the sensible default and listed as choices.
3. **Render and look.** Render every page (`pdftoppm -r 80 -png`) and read the images. Form fields often drop Czech characters (č became nothing in "Kč"): write CZK or avoid the letter, then re-render.
4. **Checkers.** Launch both in ONE message with the Agent tool, `subagent_type: general-purpose`, `model: opus`. Briefs in `references/briefy.md`: fill in the document path and the source list only. For PDFs both run `scripts/vytah.py` first.
5. **Resolve.** Each finding: open the sources yourself, decide which value is right and why, fix the document, re-render. If the sources disagree with each other (old address, rounded vs exact), do not pick silently: the newer or more authoritative source wins and the difference goes into the report. After fixes, rerun only the checker that found the issue, on the changed items. Two rounds at most; a third disagreement goes to Kuba as a question with your recommendation.
6. **Report.** One line when clean: "Sedí, kontroloři prověřili N údajů a M výpočtů." Otherwise a table: položka, v dokumentu, ve zdroji, zdroj, co jsem udělal. Then the copy block for identifier fields, then the file path in a code block. Log one line in the project LOG.md (what was checked, findings count).

## Files
| Need | File |
|---|---|
| checker briefs A (facts) and B (numbers) | `references/briefy.md` |
| text and form fields out of a PDF as JSON | `scripts/vytah.py` (run it: `python3 scripts/vytah.py <pdf>`) |
| test cases | `tests.md` |

## Gotchas
- Statements are in thousands of Kč: 120 in the rozvaha is 120 000 Kč. Write the unit with every number.
- Kuba filling a PDF in Claude's built-in browser: Claude cannot save it there. Tell him to use the viewer's download icon, "With your changes", then pick up the file from Downloads.
- Values that come from Kuba himself (phone, e-mail from his signature, consent choices) must be listed as a source in the checker brief, or checkers report them as unverifiable (first run, 1. 12. 2026).
- Every amount from a statement carries its date in the field ("120 000 CZK (k 31. 12. 2025)"), also zeros: a bare "0" reads as today (checker B, 1. 12. 2026).
- Tell the checkers which fields are left empty on purpose (identifier fields), or they spend the run hunting for them.
- poppler renders a gap after "@" in some form fonts ("me@ (osobní web)"); the field value is fine, check the value, not only the render.
