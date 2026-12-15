# client-<name>

Client repo for <Client>. General methodology, tone and rules come from `kuba-claude` (attach it to the session). This file only adds what is specific to this client.

## Engagement
- Client: <Client>, <one line on what they do>
- Scope: <brand cleanup / rebrand / communication / ...>
- Decider on the client side: <role, not personal details>
- Current phase: <0 to 6, see workflows/brand-projekt-faze.md>
- Next step: <when X, then Y>

## Before you propose anything
Quality bar (`standards/kvalita-prace.md`): pick the mode by phase (fast and raw while exploring, finished when delivering), understand the goal before producing, deliver finished work when it is a deliverable, check it yourself against the brief, decisions and craft before showing, make craft calls yourself, turn every comment from Kuba into a fix of the cause. Kuba is the last escalation.
Read the project log first (Stav teď, newest entries): copy `templates/project/LOG.md` into the project folder as `LOG.md` when it is missing (a shared repo keeps it in `prace/<client>/`). Write to it at each decision with the reason and rejected options, not only at the end.
Read `docs/decisions/` (why things are the way they are). Do not reopen an accepted decision; if you think it is wrong, say so and propose a new decision that supersedes it.

## Files
- `brief.md` scope, goals, deadlines
- `brand-context.md` what we know about the brand (category, customer, competitors, assets, positioning)
- `docs/decisions/` one decision per file (standard: `standards/decisions.md`)
- `docs/schuzky/` meeting notes and quotes, see skill `running-projects`
- `open-questions.md` what we do not know yet
- `LINKS.md` where everything lives (materials, outputs, communication). Links only.
- `DESIGN.md` only after the identity core is approved

## Rules for this client
- Money: the client's price lists, approved budgets and work reports live here; Kuba's rates, hours and estimates only in `prace/<client>/` (`standards/penize-v-projektech.md`).
- <client-specific constraints. Quote approved brand rules word for word.>
- Mark every claim about the client: [od klienta], [od Kuby], [web], [hypotéza].
- Live progress and to-dos belong in the Zápis document. Meeting files only record what was agreed that day.
- At the end of every session: new decisions as files, update `open-questions.md` and `LINKS.md`, then commit and push (routine writes need no approval; run `scripts/autosync.sh` from this repo if no hook fired).

> **Ve sdílené kopii:** `.claude/settings.json` v téhle šabloně zakazuje klientské session číst a měnit tvoje soukromé repo. Než šablonu použiješ, nahraď v něm `~/<cesta-k-tvemu-soukromemu-repu>/**` skutečnou cestou (třeba `~/git/osobni/**`), jinak pravidlo nechrání nic.
