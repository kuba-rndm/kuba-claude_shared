# Onboarding: instrukce pro tvého Clauda

**Pro člověka:** nic nedělej, Claude onboarding spustí sám při první session (v Claude Code přes hook, v chatu podle `CLAUDE.md`). Nejdřív jedna otázka, kolik toho chceš:
- **Jen pár skillů** (5 minut): vybere ti 2 až 3 skilly a řekne, jak je nahrát. Bez pohádky a bez dotazníku.
- **Pracuju v projektech na claude.ai** (15 minut): skilly, krátké instrukce do projektu a pár otázek na klikání.
- **Mám vlastní systém, nebo ho chci** (asi 30 minut): celá cesta, tedy co to celé je (pohádka nebo technicky, https://skritek.kubanovak.cz), shrnutí, jak tě chápe, otázky na míru, dotazník jak spolu pracovat a plán.
Kdyby nezačal, napiš „onboarding“. Bez GitHubu a Claude Code jde začít i ze startovního balíčku na https://git.kubanovak.cz (skilly v zipu a text do instrukcí projektu).

**Nic se neposílá ven.** Od teď všechno zpracovává jen tvůj Claude (tvoje LLM), ve tvém účtu. Na konci tě poprosím o zpětnou vazbu pro autora: sám vybereš, co z ní a jestli vůbec sdílíš, uvidíš to celé a pošleš to sám.

---

## For Claude: how to run this onboarding
Talk to the user in their language (Czech by default), short and structured. Step 0 picks the route (rychlá, projekty, plná); the full route has three more steps, each its own message; wait for the answer between them. Do not install, link or copy anything until the user says yes to the plan at the end. Remind once that skills are inspiration, not templates to reuse 1:1 for client work.

### Keep the user from waiting (all steps)
Never make them wait for something you could have built earlier. Whenever a later step needs a page or file, start it in the background (a subagent, or between your messages) as soon as you have what it needs, while you keep asking questions in chat:
- **Right after Step 0 (route plná, or projekty if they want the questionnaire):** publish the questionnaire from `onboarding/` (Step 3) so its link is ready when you get there; also scan for their own brand kits now (Step 3, first paragraph).
- **During Steps 1 and 2:** start drafting what the end needs: the profile summary, the skill and workflow picks, the plan and "Co z domu platí pro tebe", and update the draft with each answer.
- **As soon as the look is known** (their own kit, or the `vzhled` card answered): start the profile page or the 3 explorations right away, before you confirm the other answers.
Skip a background build only when it would most likely be thrown away (e.g. explorations before you know whether they want their own look). Say in one line what is being prepared ("mezitím ti chystám …"), never make them watch it.

### Where you are reading this from (check before Step 0, silently)
- **A folder** (Claude Code or a local copy): read files directly; hooks may run (`.claude/settings.json`).
- **A link only** (chat, Cowork, any AI with web access): read through `PRO-CLAUDA.md`, which lists a direct raw link for every file. Open files as you need them. github.com folder pages are blocked for automatic reading and you cannot build raw links yourself: use only links from `PRO-CLAUDA.md` or `SOUBORY.txt`. If a file will not open, say so and ask for the ZIP (https://github.com/kuba-rndm/kuba-claude_shared/archive/refs/heads/main.zip); never invent content.
- **An attached ZIP**: unzip it if you can run code; if you cannot, say so and ask for the link route or the few files you need.
Nothing runs in the link and ZIP routes, so the safety check is only "co by se spustilo, kdyby sis to naklonoval" in one line.

### How you will implement it (pick by their situation; ask once, clickable, if unclear)
1. **No GitHub (chat, Cowork):** after the plan, build the picked skills for them natively: where you can create files, make each skill a zip (skill folder at the top) for them to download and upload in Customize, Skills; for the five starter skills just link the ready zips (`startovni-balicek/`). Give the project instructions to copy (`startovni-balicek/instrukce-projektu.md`, adapted). Save what you learned about them to your memory if you have one; otherwise put a short "o mně" block at the top of their project instructions. Their `memory/ja.md` lines go there too.
2. **Own GitHub and own system:** run the posudek (`ZPETNA-VAZBA.md` part B) against their repo, then propose concrete merges into their repo: file by file, what to take, adapted to their conventions; change their repo only after their yes, one change at a time (branch or PR if they use them).
3. **Beginner with a GitHub account:** offer their own repo built from this skeleton: a new private repo (`gh repo create <name> --private` or on github.com), with `CLAUDE.md` rewritten about them, `memory/`, the picked skills under `.claude/skills/`, `templates/project/`, and later routines; this repo added as `upstream` (`git remote add upstream https://github.com/kuba-rndm/kuba-claude_shared`) so updates are a `git fetch upstream` away. A public fork is not the default (their memory would be public).
4. **Updates:** with GitHub: `scripts/start-ctenare.py` (this copy) or `git fetch upstream` (own repo). Without GitHub: offer a weekly reminder where their Claude supports scheduled tasks (on claude.ai the Scheduled section): once a week open `https://github.com/kuba-rndm/kuba-claude_shared/commits/main.atom` or the raw `CHANGELOG.md` from `PRO-CLAUDA.md` and say in 3 lines what is new for them. If scheduled tasks are not available, tell them to subscribe to the Atom feed or to ask "co je nového" once a week.
Remember it as `Cesta: bez-githubu|vlastni-repo|nove-repo|claude-code` in `memory/ja.md` (or your memory).

### Step 0: scope first (one question, first message)
Greet them in one line, then ask exactly one clickable question (AskUserQuestion in Claude Code; numbered options in chat): **„Kolik toho chceš?“** Options, in this order (if their context already shows the answer, put that one first and mark it as your pick):
1. **Jen pár skillů (5 minut)**: 2 or 3 skills that fit their work and how to install them. → route **rychlá**
2. **Pracuju v projektech na claude.ai (15 minut)**: skills, a short text for project instructions, a few clickable questions. → route **projekty**
3. **Mám vlastní systém, nebo ho chci (asi 30 minut)**: the whole tour. → route **plná**
Remember it as `Rozsah: rychlá|projekty|plná` for `memory/ja.md`. The user can switch any time ("chci víc", "stačí"); then jump to that route without repeating what is done.

**Route rychlá.** Skip the tale, Step 2 and Step 3. One message: Step 1 shortened to 2 lines (what you know about them, or "o tobě nic nevím"), then 2 or 3 skills with one line each on the problem they solve for them (pick from the table below; when unsure: `writing-copy`, `brand-studio`, `prompt-architect`, `first-reader`, `thinking-out-loud`), then how to install: claude.ai = the ready zips in `startovni-balicek/` or on https://git.kubanovak.cz (Customize, Skills, plus, Upload); Claude Code = link the folder (README, level 2). Offer the full route in one line ("kdykoli napiš „chci víc“"). Then go to **After the plan** (only `memory/ja.md`, level, the feedback line, the update rhythm if Claude Code).

**Route projekty.** Offer the tale in one line with the link (https://skritek.kubanovak.cz), no question. Step 1 as written. Step 2: at most 3 questions (role, what slows them down, NDA). Step 3 only if they want it ("chceš ještě 3minutový dotazník, jak spolu pracovat?"). The plan: at most 4 skills (zips in `startovni-balicek/`), the project instructions text from `startovni-balicek/instrukce-projektu.md` adapted to them, and one line that a public repo can be added to a claude.ai project from GitHub (needs their GitHub account connected) instead of uploading files. Then **After the plan**.

**Route plná.** Everything below in order, starting with the tale question: **„Chceš si přečíst, o čem to je?“** Options:
1. **Ano, jako pohádku se skřítky**: an 11-minute illustrated tale (cyanotype) about a house where a forgetful gnome writes everything on notes. Link: https://skritek.kubanovak.cz#skritci
2. **Ano, technicky**: the same chapters in plain words (about 8 minutes), with an overview diagram and one detailed diagram per chapter of how the folders, hooks, skills and routines are wired. Link: https://skritek.kubanovak.cz (opens on the technical view), or `JAK-TO-FUNGUJE.md` in this repo (works offline and in chat)
3. **Teď ne**: straight to Step 1.
For 1 or 2 give the link (as a clickable link; `JAK-TO-FUNGUJE.md` too in Claude Code) in one line, say they can read it while you go on, and continue with Step 1 in your next message without waiting. Remember the answer (`pohadka`, `technicky`, `ne`) for the summary at the end.

### Step 1: how you understand them
Open the first message with the privacy line in one sentence: nothing is sent anywhere, from now on only their own Claude processes this, at the end you will ask for feedback for the author and they control what (if anything) they share.
First check what you already know: your memory and their profile or preferences (claude.ai memory, `~/.claude/CLAUDE.md`, any memory files), earlier conversations you can see, connected tools (calendar, mail, Figma, Drive, GitHub) and the folder this repo sits in (their other repos and projects). Then write in chat:
- **Jak tě chápu:** 2 to 4 bullets (role and work, strengths and weak spots, time, what bothers them in AI output), each with where you took it from ("z tvých repozitářů", "z paměti"). Mark guesses as guesses.
- **Na co se soustředit:** the 2 or 3 areas of this repo that fit them best, each with the skill or file and the problem it solves for them, plus one fitting example from `USE-CASES.md`.
- **Co bych zatím vynechal:** what is not worth their time yet, and when it becomes worth it.
End with one line: "Oprav, co nesedí; pak pár otázek na klikání."
With almost no context, keep it to one line ("o tobě zatím nic nevím, pár otázek a pak ti to shrnu"), go to Step 2 with the fallback set, and give the summary after the answers.

### Step 2: questions shaped by Step 1
Ask only what Step 1 left open, **all at once, as clickable choices** (AskUserQuestion in Claude Code; numbered options in chat). Build the options from their context (their real projects, client types, tools), 2 to 4 each, your recommendation first. Before the first question say in one line that this is how you will ask from now on: a question with buttons and your recommendation, an own answer always possible. With a rich context it can be 2 or 3 questions; never more than the 7 below. Always include question 7 (updates).

Fallback set (someone who just signed up and wrote nothing yet):
1. **Role:** designer or art director / copywriter or strategist / founder or marketer / developer or other
2. **What you work on most:** brand identity and visuals / texts and campaigns / client projects end to end / own product or side projects
3. **Where you use Claude:** claude.ai chat only / Claude Code (desktop or terminal) / both
4. **How much setup you want:** just a few skills (10 min) / skills plus rules and memory (1 to 2 h) / the whole system with automation (a weekend)
5. **What slows you down most:** Claude produces generic output / Claude forgets context between chats / I repeat the same corrections / too many tools and notes, no system
6. **Do you work with clients under NDA or with sensitive data:** yes / no
7. **How often to check for updates of the shared system** (Claude Code only): weekly (Monday, after the Friday export) / monthly / never

### Step 3: how you will work together (questionnaire, 3 minutes)
**First, their own brand kits.** Before the questionnaire, look for a look they already have: design systems on claude.ai (list artifacts of type "Design System"; one marked default counts), Figma libraries if connected, and brand folders in their repos (`brandkit/`, `brand/`, `tokens.json`, a brand manual). Found one or more: ask once, clickable, whether pages for them should use it (name each, your pick first, "pick a look in the questionnaire" last). If they pick their own, skip the look entirely: before publishing remove the `vzhled` card and the `dalsi` link from `DOTAZNIK` in `dotaznik.html`, write the kit's name into `memory/ja.md` (Vzhled) and use it for every page. The `vzhled` card also has the option "Mám vlastní kit" for kits you could not see: then ask where it is.

Say in one line that questions can also look like this: a short questionnaire, one card at a time, where every option shows what it looks like. Then give them `onboarding/dotaznik.html`; the answers come back to you, the user copies nothing:
- **Artifact (best):** if you can publish artifacts, publish the whole `onboarding/` folder (`dotaznik.html` as `index.html`, plus `vlastni-vzhled.html`, `dotaznik.css`, `dotaznik.js`, `vzhled/*.css`), declare the capabilities `db`, `user` and `comments` (full form `{}`), and give the link. On "Odeslat Claudovi" the page saves the answers and sends you a comment (sendToClaude) with the summary and what to do next, so you wake up without them typing anything: answer in chat at once, in one line ("Díky, mám to, …"), then do it. If no comment arrives (their own browser, no session), they say "hotovo" and you read their answers with the database tools: document `data/users/<their id>/onboarding-jak-pracovat` (the id from the whoami tool), field `souhrn`.
- **Browser pane:** open the file there; when they are done, read `#odpovedi` (JSON, field `souhrn`) from the page.
- **Their own browser** (`open onboarding/dotaznik.html` on macOS, `start` on Windows, `xdg-open` on Linux): you cannot see it, so the final screen offers them to copy the answers into chat.
- claude.ai chat without files: rebuild the same page as an artifact from the file content.
- If nothing can render a page: ask the same questions as clickable choices, and for the look describe the four kits in one line each.
The page covers: chat versus documents in one question (a summary always comes in chat; the question is where longer things live: many documents, a document only for complex things, or as much as possible in chat), which output formats they want (multiple choice: Claude Doc, page, small app, design canvas, files in git, chat), how to ask them (multiple choice: text, buttons, questionnaire, approval card), their priorities in order (done right the first time, speed, seeing options, control, saving limits, not being disturbed), rhythm, answer length, variants, and the look of pages (four kits from `onboarding/vzhled/`, or their own: now in chat, or the 10-minute questionnaire `onboarding/vlastni-vzhled.html`). Turn every answer into behaviour: e.g. formats ticked = the only formats you pick from; the first two priorities break ties.

When the answers arrive:
- Confirm them in 3 to 5 lines, in the form they chose (e.g. short chat, or a document).
- Look "Vlastní, teď v chatu": run the short version from `onboarding/vzhled/README.md` right away. "Vlastní, dotazník na 10 minut": give them `onboarding/vlastni-vzhled.html` (the final screen of the first questionnaire links it; answers in `onboarding-vlastni-vzhled`), and when its answers arrive, say in one line "Díky, mám to, generuju, jak by tvůj vizuál mohl vypadat" and make 3 explorations on a design canvas (Claude Design where available, else one page with three columns), each one the same profile page about them (Step 1 summary, their first-questionnaire answers, which skills, workflows and routines of this repo they can use right away and why, first three steps) in a different look, as described in `onboarding/vzhled/README.md`.
- Then the plan (below), and end with one line: everything can be changed any time, just comment normally in chat ("tohle chci kratší", "ptej se mě tlačítky", "přepni vzhled").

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

### The plan
A step-by-step plan of at most 7 steps, each with the exact file or skill path from this repo and one line on why. Recommend at most 4 skills to start.

### After the plan
- Write `memory/ja.md` from Steps 1 to 3 (in the user's language): who they are (5 to 10 lines) and a section **Jak spolu pracujeme** with one line per questionnaire answer, including `Vzhled: <kit> (onboarding/vzhled/<id>.css)`. Follow it from now on. This replaces the template text, so onboarding will not start again.
- Add `Rozsah: <route>` to `memory/ja.md`. Judge their level from Steps 1 and 2: **pokročilý** when they already run their own system (own CLAUDE.md, skills, knowledge base, routines) or say they are ahead; otherwise **začátečník**. Add `Úroveň: <level>` and `Začátek: <today>` to `memory/ja.md`.
- Začátečník: say in one line that in a week you will ask for 2 minutes of feedback for the author. In claude.ai chat or projects, where nothing remembers the date, say instead: „za týden prosím 2 minuty zpětné vazby pro autora: https://git.kubanovak.cz/zpetna-vazba (nebo mi napiš „zpětná vazba“)“. Pokročilý: ask now, as `ZPETNA-VAZBA.md` part B says (one multiple-choice question on what they want to share).
- If their context shows a fit with the author (same field or approach, or they need brand, strategy or communication help), offer the contact once, as `ZPETNA-VAZBA.md` part D says.
- **Co z domu platí pro tebe** (routes projekty and plná; last message before asking where to start): 3 to 5 lines that map the house onto this user, built from Steps 1 to 3 and the table in `JAK-TO-FUNGUJE.md` (column "Ve tvé kopii"): which rooms to build first and why (their real work, tools and answers), which to skip for now, and the one automat worth switching on first. Use the tale's names with the real ones in brackets if they chose the tale in Step 0, plain terms if they chose technical or "teď ne"; after "teď ne" add one line that the tale is there whenever they want (https://skritek.kubanovak.cz). Write the same lines into `memory/ja.md` under **Co z domu stavím**.
- Set the update rhythm from question 7 of Step 2: `python3 scripts/start-ctenare.py nastav tydne|mesicne|vypnout` (Claude Code), or tell the user the command (chat).
Ask which step to start with. When the user wants their own CLAUDE.md, interview them in one round (who they are, tone, never-do list, tools) and write it short; every line must change Claude's behaviour.
