---
tema: Ze zakázky (pilotu) postav obecný skill
zdroj: Vault inbox, sběr 24. 11. 2026
jistota: vysoká
aktualizovano: 2026-12-15
---

# Ze zakázky (pilotu) postav obecný skill

klient, 4. 11. 2026. Kuba použil a jednou opravil (skill nesmí záviset na datech pilotu). Skill vznikl a běží na dalších zakázkách.

Kdy použít: z jedné odpilotované zakázky se staví obecný skill. Klíč je oddělit „z čeho se učíme“ od „na čem to stavíme“: pilot dodá jen poučení a referenční artefakty, skill nesmí záviset na jeho datech. Odstavec o obecnosti vznikl z Kubovy opravy („tohle by nemělo být závislé na vstupu konkrétních fotek“). Použito, skill funguje na dalších zakázkách.

```
# Skill "<název>": from <vstupy> to <výstupy>

Build a Claude skill that turns <vstupy> into <výstupy>. Use the making-skills skill to build it.

The skill must be generic: it works for any <objekt> from whatever inputs the user uploads. <kavárna> is only the source of the lessons below and of the reference artifacts. Do not ask for the pilot inputs and do not make the build depend on them. In this conversation we build the skill, we do not process a specific case.

Language: talk to me in Czech and write all outputs in Czech. This prompt is in English only for precision.

## Inputs the skill must handle
- <typ vstupu 1, ideální a nejhorší varianta>
- <typ vstupu 2>
- Any combination of the above; the skill states which inputs it got, which are missing and how that affects accuracy.

## Workflow
1. Data collection: <odkud a jak>.
2. Two independent estimates: A) from data, B) from proportions or another method, at least three references.
3. Comparison: if A and B differ by <práh> or less, use the average. If more, stop and show a discrepancy table with a hypothesis. Never rescale everything because of one conflicting value.
4. <hlavní výstup>: first ask <volby, které rozhoduje člověk>, then build.
5. <další výstupy podle referencí>.

## Rules
- <pravidla z pilotu, každé konkrétně s čísly>

## Lessons from the pilot
- <co sedělo, co se pokazilo a proč>
- Notes you do not understand: list them and ask. Do not invent meanings.
- Keep one URL per case and version it. Feedback arrives as comments in the artifact.

## Reference artifacts
- <odkaz>: <co z něj brát (formát, ne data)>

## What I want from you
1. Read the references and tell me in 5 to 10 points what you take from each.
2. Ask about open items (clickable options): <zdroj cen, kdo skill používá, chování bez ideálního vstupu, formáty výstupu>.
3. Propose the skill structure: SKILL.md, references and scripts. Build it after I approve.
4. Testing is optional and comes later: on a case I upload, otherwise on synthetic data with known answers.

Project rules apply: only verified numbers or XY, prices are internal, no external actions without my instruction, no long dashes.
```
