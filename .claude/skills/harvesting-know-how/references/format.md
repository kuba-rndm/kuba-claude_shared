# Entry format, types, target map

## Types
| Type | What |
|---|---|
| [prompt] | a prompt that worked and can be reused (full text) |
| [skill] | a finished or drafted skill, or a proposed skill change (full text or link) |
| [workflow] | a repeatable process, routine, checklist, template |
| [best practice] | a rule proven in real work, with the case that proved it |
| [past] | what went wrong → the rule it produced |
| [poznatek] | researched knowledge with source and certainty |
| [nápad] | an idea not yet tried |
| [výstup] | a finished output worth reusing as a pattern (link, "patří klientovi") |

## Entry (Czech)
Heading: `RRRR-MM-DD · <projekt> · <krátký název> [typ]` (date = when it happened, not today).
```
Co: the content itself (full prompt or skill text, or the rule in one or two sentences; for [past] "co se pokazilo → pravidlo")
Kontext: where and when, and "Kuba schválil" (with his words) / "jen návrh Clauda" / "nevím"
Jistota: vysoká / střední / nízká (+ source for research)
Cíl v gitu: path from the map below, or "nevím"
```

## Example (from a real harvest)
```
### 2026-10-18 · klient · Komentář k odrážce není pokyn rozepsat ji [past]
Co: Na Kubův komentář k jedné odrážce Claude odrážku rozepsal do dlouhého principu. Kuba: „tys to jenom hloupě přepsal, za mě je tohle spíš něco, co si obecně zapsat a zapracovat k brandu“. Pravidlo: rozsah úpravy odpovídá místu v dokumentu; obecný princip do brand-context, v dokumentu jedna věta.
Kontext: vlákno 12 komentářů v dokumentu pro klienta, 18. 10. 2026. Kuba opravy přijal.
Jistota: vysoká
Cíl v gitu: knowledge/pasti/texty-nabidky-a-dokumenty.md
```

## Git target map (kuba-claude)
| Path | What goes there |
|---|---|
| `knowledge/pasti/<obor>.md` | [past] tied to a domain: one line "co se pokazilo → pravidlo (zdroj, datum)"; files: `vizual-a-znacka.md`, `texty-nabidky-a-dokumenty.md`, `cisla-skilly-a-sablony.md`, `system-a-nastroje.md` |
| `knowledge/pasti.md` | [past] that fits no domain (general), same one-line format |
| `knowledge/branding/<téma>.md` | brand, identity, claims, offers, motion, research |
| `knowledge/claude-workflow/<téma>.md` | tools, environment limits, how Claude and git work |
| `knowledge/napady.md` | [nápad] |
| `knowledge/zivot/<téma>.md` | non-sensitive know-how outside work |
| `standards/<téma>.md` | rules for every job (facts, skills, client deliverables, working with Kuba): PR, merge it yourself and tell Kuba in one line |
| `workflows/<téma>.md` | repeatable processes |
| `templates/prompts/<název>.md` | proven prompts in full |
| `.claude/skills/<název>/` | skill changes: PR, merge it yourself and tell Kuba in one line |
| `routines/<název>.md` | scheduled task prompts |
| `memory/projekty.md`, memory/lide.md (není v kopii), `memory/glosar.md` | changing facts: project status, work contacts (role only), Kuba's terms |
| client repo `client-<name>` | only-this-client facts and decisions (`docs/decisions/`) |
