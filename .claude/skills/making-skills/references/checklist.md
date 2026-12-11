# Pre-delivery checklist

Copy, tick, report anything that fails.

## Trigger
- [ ] `name`: lowercase, hyphens, max 64 chars, no "claude"/"anthropic", folder name matches
- [ ] `description`: third person, what + when, real trigger words (CZ and EN), under 1024 chars
- [ ] Would it be picked over similar skills? Would it wrongly fire on unrelated requests?

## Body
- [ ] SKILL.md under 300 lines (hard max 500)
- [ ] Workflow as numbered steps, checklist for multi-step work
- [ ] Task to reference table, all references linked directly from SKILL.md (one level)
- [ ] Reference files over 100 lines have a table of contents
- [ ] Nothing Claude already knows; nothing time-sensitive in the body
- [ ] Adjectives turned into rules; explicit don'ts present
- [ ] One term per concept
- [ ] `## Gotchas` section exists

## Taste and honesty
- [ ] Preferences and references are his, sourced; guesses marked provisional
- [ ] No invented numbers, claims or examples presented as real

## Tests
- [ ] `tests.md` with 3 inputs (simple, typical, messy) and must contain / must avoid
- [ ] All 3 run as a stranger and passed; pass/fail table reported
- [ ] One real output shown to Kuba

## Package
- [ ] No em dash in any file (search every file for the em dash character, Unicode U+2014)
- [ ] Scripts run, handle errors, constants documented, dependencies listed
- [ ] Zipped with the folder at the root; install steps given in 3 lines
