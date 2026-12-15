---
typ: prompt
datum: 2026-11-25
zdroj: "Vault inbox, sber z projektu (zobecneno)"
jistota: stredni
tags: [prompt]
aktualizovano: 2026-11-25
---
# Prompt: jednorázový sběr projektu do vaultu, verze 2

Kdy použít: jednorázový sběr přenositelného know-how z jednoho Claude projektu do sběrného dokumentu. Verze 2 opravuje první běh: pořadí zdrojů (skilly a artefakty před shrnutím chatů), kontrolu vizuálů, zákaz domýšlet useknutý text, průběžný zápis a pravidla pro sdílený dokument. Sestavil Claude na Kubovo vyžádání, zatím nevyzkoušeno.

```
Goal: one-time sweep of this Claude project into the shared Claude Doc "Vault inbox: prompty, hlášky, poznatky" (<link>), later moved into the git repo kuba-claude. Keep only what is reusable outside this client.

Sources, in this order (most value first):
1. Skills built in this project: read SKILL.md, CHANGELOG and every reference file in full.
2. Artifacts: list them all, sort by date, read the evolution (v1 vs later versions, "raw" vs edited). Read docs in full, not by outline. Look at visual work: download Design canvas boards (read_file with paths) and assets (list_assets, read_asset), render them locally to a contact sheet and look. Do not claim you cannot see something before you try.
3. Comments: only long threads (5+ comments) and threads on key slides or decisions. Kuba's short corrections are the best source of [past] and [best practice].
4. Project knowledge files and instructions.
5. Past conversations last: search by topic, then open the hit. A conversation summary is a lead, not a source; confirm in the transcript or the artifact before you write "Kuba approved".

Harvest types: [prompt] [skill] [workflow] [best practice] [past] [poznatek] [nápad] [výstup]. Entry format: H3 "RRRR-MM-DD · <project> · <title> [type]" at the top of the right section (Prompty / Poznatky for poznatek, best practice, past / Poznámky for the rest). Under it in Czech: Co, Kontext (where, when, approved by Kuba or "jen návrh Clauda"), Jistota (+ source), Cíl v gitu (path guess or "nevím").

Rules:
- Write to the doc in batches of 3 to 6 entries as you go, never all at the end. Before each batch read the doc changes since your last write (other sessions write to it too).
- Never complete a truncated quote. If you only saw the start of a sentence, open the source or paraphrase and say so.
- Quote Kuba verbatim where his wording carries the rule.
- Client data stays out: no people's names, prices, contracts, addresses, internal numbers. Generalize. Links to client artifacts only for [výstup], marked "patří klientovi".
- No duplicates: same thing already in the doc = one line "Potvrzeno i v <project>" under it. Your own earlier entry wrong = add "Opraveno <date>:" under it, never delete.
- Check publicly shared artifacts and flag them.
- No em or en dashes, ranges in words. Search the doc for both after the last batch.
- If the context runs low, stop at a batch boundary and list what is left.

At the end reply in Czech: entries by type, the 3 most valuable (one line each), what is risky (public links, ownership, open rules), what you could not reach and why.
```

Původ: Vault inbox (soukromý artefakt), záznam z 2026-11-25.
