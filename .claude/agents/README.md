# Subagenti

Claude Code načítá subagenty z `.claude/agents/<název>.md` (frontmatter `name`, `description`, volitelně `tools`, `model`; tělo = systémový prompt). Subagent běží ve vlastním kontextu, hlavní session dostane jen výsledek.

## Rozhodnutí (29. 11. 2026)
Role z plánu 8 agentů (diagnostik, stratég, ideace, identita, motion, performance, strážce) pokrývají skilly a subagenti, které skilly a postupy pouštějí za běhu (čerství tvůrci a kritici podle `workflows/smycka-na-projektu.md`, brief `templates/prompts/critic-brief.md`). Funguje to, proto se osmička nestaví.

## Kdy sem soubor přidat
Jen když se stejný brief subagenta kopíruje potřetí, nebo role potřebuje omezené nástroje či jiný model. Pak sem patří ten brief jako soubor, ne nový systém. Max 2 h bez výsledku na reálné zakázce.

## Šablona
```
---
name: <kebab-name>
description: <kdy ho použít, jedna věta>
tools: Read, Grep, Glob, WebSearch
---
<role, vstup, postup, výstupní formát, kontrola proti checklistu, co nikdy>
Read kuba-claude/knowledge/branding/README.md and only the notes it points to.
You propose, Kuba approves. Never send anything outside.
```
