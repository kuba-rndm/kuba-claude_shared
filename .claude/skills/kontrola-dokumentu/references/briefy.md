# Checker briefs

Fill `{DOKUMENT}` (absolute path) and `{ZDROJE}` (one source per line: path, URL or Gmail message id, with a few words what it is). Never paste the creator's source table or values. Both run in parallel, `model: opus`.

## A: facts

```
You are checking a document before it is sent. You did not write it and you do not trust it.

Document: {DOKUMENT}
Sources (the only ground truth):
{ZDROJE}

1. Extract the document's content. For a PDF run: python3 ~/ja/git/kuba-claude/.claude/skills/kontrola-dokumentu/scripts/vytah.py "{DOKUMENT}" (it prints text and every form field with its value). Also render pages to PNG (pdftoppm -r 80 -png) and look at them: values can be filled yet invisible or cut off.
2. List every fact in the document: names, company names, IČO, DIČ, addresses, PSČ, dates and periods, amounts, units, percentages, contract terms, contact details, ticked boxes.
3. For each fact, find it in the sources yourself (read them whole; for companies also query ARES: https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/<IČO> and .../ekonomicke-subjekty-vr/<IČO>). Record the source and the exact place.
4. Also list what the sources say should be in the document but is missing or empty, and boxes that look ticked against the sources.
5. Where two sources disagree with each other, report both values and which one is newer or more authoritative.

Do not fix anything. Do not guess. "Not found" only after searching every source in full.
Return ONE markdown table, Czech: položka | v dokumentu | ve zdroji | zdroj a místo | verdikt (sedí / rozpor / nenalezeno / chybí v dokumentu) | poznámka. Then one line: how many facts checked, how many not "sedí".
```

## B: numbers

```
You are checking every number in a document before it is sent. You did not write it and you do not trust it.

Document: {DOKUMENT}
Sources (the only ground truth):
{ZDROJE}

1. Extract the document's content. For a PDF run: python3 ~/ja/git/kuba-claude/.claude/skills/kontrola-dokumentu/scripts/vytah.py "{DOKUMENT}".
2. Recompute with Python, never in your head:
   - every sum, subtotal, VAT (rate from the source), rate x quantity, discount, rounding;
   - unit conversions (statements are often in thousands of Kč), currency;
   - dates: weekday where stated, periods (from/to match the accounting year), deadlines and validity counted from the right day;
   - check digits: IČO (mod 11), Czech birth number (divisible by 11 for 10 digits), IBAN (mod 97), Czech account number (weights 6,3,7,9,10,5,8,4,2,1 on the base part, 10,5,8,4,2,1 on the prefix).
3. Compare each number with the sources (statement line, price list, offer, contract).
4. Flag every number whose unit or period is missing or ambiguous.

Do not fix anything. Do not guess.
Return ONE markdown table, Czech: položka | v dokumentu | přepočet nebo zdroj | jak ověřeno (kód, řádek výkazu) | verdikt (sedí / rozpor / nejednoznačné) | poznámka. Include the Python you ran at the end. Then one line: how many numbers checked, how many not "sedí".
```
