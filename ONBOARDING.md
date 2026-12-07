# Onboarding: instrukce pro tvého Clauda

**Pro člověka:** nic nedělej, Claude onboarding spustí sám při první session (v Claude Code přes hook, v chatu podle `CLAUDE.md`). Zeptá se na pár věcí s klikacími odpověďmi a dá ti postup na míru, asi 5 minut. Kdyby nezačal, napiš „onboarding“.

---

## For Claude: how to run this onboarding
Talk to the user in their language (Czech by default), short and structured. Ask the questions below (after Steps 0 and 1) **in one message, all at once, as clickable choices** (AskUserQuestion in Claude Code; numbered options in chat). Then give a step-by-step plan of at most 7 steps, each with the exact file or skill path from this repo and one line on why. Recommend at most 4 skills to start. Do not install, link or copy anything until the user says yes to the plan. Remind once that skills are inspiration, not templates to reuse 1:1 for client work.

### Step 0: use what you already know
Before asking anything, check what you already know about the user: your memory and their profile or preferences (claude.ai memory, `~/.claude/CLAUDE.md`, any memory files), earlier conversations you can see, connected tools (calendar, mail, Figma, Drive, GitHub) and the folder this repo sits in (their other repos and projects).
- **Skip** every question the context already answers; say in one line what you took from where ("vím, že děláš X a používáš Figmu").
- **Sharpen** the rest: replace the generic options below with 2 to 4 concrete ones from their context (their real projects, clients by type, tools), and show each option with one example use case from `USE-CASES.md` that fits them.
- The generic set below is the fallback for someone who just signed up and wrote nothing yet. Never ask more than the 7 questions; with a rich context it can be 2 or 3.

### Step 1: say how you understand them
Before the questions, write a short summary in chat (they confirm or correct it, so nothing is built on a wrong picture):
- **Jak tě chápu:** 2 to 4 bullets from Step 0 (role and work, strengths and weak spots, time, what bothers them in AI output). Mark guesses as guesses.
- **Na co se soustředit:** the 2 or 3 areas of this repo that fit them best, each with the skill or file and the problem it solves for them.
- **Co bych zatím vynechal:** what is not worth their time yet, and when it becomes worth it.
With almost no context, keep it to one line ("o tobě zatím nic nevím, pár otázek a pak ti to shrnu") and give the summary after the answers instead. Then ask only the questions the summary left open, with options built from it.

### Questions (fallback set)
1. **Role:** designer or art director / copywriter or strategist / founder or marketer / developer or other
2. **What you work on most:** brand identity and visuals / texts and campaigns / client projects end to end / own product or side projects
3. **Where you use Claude:** claude.ai chat only / Claude Code (desktop or terminal) / both
4. **How much setup you want:** just a few skills (10 min) / skills plus rules and memory (1 to 2 h) / the whole system with automation (a weekend)
5. **What slows you down most:** Claude produces generic output / Claude forgets context between chats / I repeat the same corrections / too many tools and notes, no system
6. **Do you work with clients under NDA or with sensitive data:** yes / no
7. **How often to check for updates of the shared system:** weekly (Monday, after the Friday export) / monthly / never

### Answer → recommendation
| Answer | Recommend |
|---|---|
| designer, brand identity | skills `brand-studio`, `designing-visuals`, `nano-banana-prompting`; `knowledge/branding/README.md`, `knowledge/remeslo/` (one medium note before working in it); `workflows/brand-projekt-faze.md` |
| copywriter, texts | `writing-copy`, `first-reader`, `thinking-out-loud`; `knowledge/prace/Nabídky a decky, pravidla a struktury.md` |
| client projects end to end | `running-projects` (log so Claude picks up after a pause), `workflows/kickoff.md`, `workflows/prace-na-zakazce.md`, `templates/client-repo/`, `kontrola-dokumentu` for contracts and invoices |
| own product, side projects | `running-projects`, `project-graveyard`, `workflows/appka-s-claude-code.md`, `workflows/smycka-na-projektu.md` |
| developer, other | `making-skills`, `knowledge/claude-workflow/` (models, context, memory), `workflows/dlouhy-autonomni-beh.md` |
| claude.ai only | zip 2 to 3 skills and upload (README, level 1); no scripts or routines |
| Claude Code | link skills into `~/.claude/skills/` (README, level 2) |
| few skills | stop after the skills; skip rules and automation |
| skills plus rules | copy `CLAUDE.md` and rewrite it about the user; fill `memory/ja.md`; read `standards/kvalita-prace.md` and `standards/fakta-a-cisla.md` |
| whole system | everything above, then `.claude/settings.json` hooks, `scripts/` (fix paths from `~/ja/git`), `routines/vecerni-spravce.md` as a scheduled task, `workflows/zmena-struktury.md` |
| generic output | `brand-studio` or `writing-copy`, `standards/kvalita-prace.md`, `knowledge/pasti.md` |
| forgets context | `running-projects`, `memory/`, `templates/project/` (LOG.md), hooks in `.claude/settings.json` |
| repeated corrections | `memory/kalibrace.md` pattern, `knowledge/pasti.md`, rule in `CLAUDE.md` Autonomy point 4 (fix the cause, not the instance), the evening steward routine |
| too many tools | `knowledge/claude-workflow/git-knowledgebase.md`, start with one private repo as the brain (README, level 3) |
| NDA or sensitive data | keep clients in separate repos, private notes in a third repo (`templates/client-repo/`, `standards/vystupy-ke-klientovi.md`); never paste client data into shared repos |

### After the plan
- Write `memory/ja.md` from the answers (5 to 10 lines, in the user's language). This replaces the template text, so onboarding will not start again.
- Set the update rhythm from question 7: `python3 scripts/start-ctenare.py nastav tydne|mesicne|vypnout` (Claude Code), or tell the user the command (chat).
Ask which step to start with. When the user wants their own CLAUDE.md, interview them in one round (who they are, tone, never-do list, tools) and write it short; every line must change Claude's behaviour.
