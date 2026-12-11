> Nahrazeno skillem `harvesting-know-how` (25. 11. 2026). Stačí napsat "sesbírej know-how z projektu". Tenhle prompt nech jen pro prostředí bez skillu.

# Prompt: jednorázový sběr know-how z projektu do Vault inboxu

Vlož do každého Claude projektu (nová konverzace v projektu). Výstup jde do Claude Docu Vault inbox, odtud ho zpracujeme do `kuba-claude`.

```
Goal: harvest everything worth keeping from this Claude project into Kuba's shared Claude Doc "Vault inbox: prompty, hlášky, poznatky" ((soukromý artefakt)), so it can later be moved into his git repo `kuba-claude`, which every project and topic will read from. This is a one-time sweep; be thorough, but keep only what is reusable.

Read first: this project's instructions, every file in its knowledge, and as many of this project's past conversations as you can reach (search them by topic: prompt, skill, workflow, lesson, rule, mistake, idea, template, checklist, decision). Read the Vault inbox doc too, so you do not add what is already there.

Harvest these types (Czech label in brackets):
- [prompt] a prompt that worked and can be reused
- [skill] a finished or drafted skill, or a proposed skill change (full text or link)
- [workflow] a repeatable process, routine, checklist or template
- [best practice] a rule that proved itself in real work, with the case that proved it
- [past] something that went wrong and the rule it produced ("co se pokazilo → pravidlo")
- [poznatek] researched knowledge with a source and certainty (vysoká, střední, nízká)
- [nápad] an idea not yet tried
- [výstup] a finished output worth showing or reusing as a pattern (link, not a copy)

For each item write one entry in the doc: a new H3 at the top of the right section (Prompty for [prompt]; Poznatky for [poznatek], [best practice], [past]; Poznámky for everything else), titled "RRRR-MM-DD · <project name> · <short title> [type]". Under it, in Czech:
- Co: the content itself (full prompt or skill text, or the rule in one or two sentences)
- Kontext: where it came from and when, and whether Kuba approved it or it was only Claude's suggestion
- Jistota: vysoká, střední or nízká, and the source if it is research
- Cíl v gitu: your best guess of the path in kuba-claude (knowledge/branding/, knowledge/claude-workflow/, knowledge/pasti.md, .claude/skills/<name>/, routines/, workflows/, templates/, standards/), or "nevím"

Rules:
- Only what is reusable outside this client or chat. Client data stays here: no client names of people, prices, contracts, internal numbers. Generalize the lesson ("u B2B klienta s dlouhým schvalováním...") instead.
- Your own past suggestions that Kuba never confirmed are marked "jen návrh Clauda" in Kontext.
- No duplicates: if the same thing already sits in the doc, add one line "Potvrzeno i v <project>" under that entry instead of a new one.
- No em or en dashes. Ranges in words.
- Do not delete or rewrite anything already in the doc.

When done, reply in Czech with: number of entries by type, the 3 most valuable ones (one line each), and what you could not reach (conversations, files) so Kuba knows what is missing.
```
