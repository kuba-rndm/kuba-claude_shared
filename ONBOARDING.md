# Onboarding: instrukce pro tvého Clauda

**Pro člověka:** asi 10 minut, ve kterých si ty a tvůj Claude vyberete, co se vám hodí (a jak to implementovat). Je to moje pískoviště: postav si vlastní, okoukej moje stavby a půjč si lopatky a hračky, které se ti hodí. Mně nic neukradneš ani nerozbiješ.

Claude to vede ve třech krocích:
1. **Bezpečnost a sdílení:** co se kdy spouští, co jde ven (nic) a co v repu je a není.
2. **K čemu ti to bude:** 3 až 5 věcí do chatu a zároveň dokument (roadmapa) s podrobným přehledem, co a jak můžeš převzít, s odškrtáváním hotového.
3. **Rozsah a preference:** spolu nastavíte, kolik toho převzít a jak s tebou má Claude mluvit a dělat dokumenty.

Kdyby nezačal, napiš „onboarding“. Jak systém funguje: technicky https://skritek.kubanovak.cz/technicky/, nebo jako pohádka se skřítky https://skritek.kubanovak.cz.

**Nic se neposílá ven.** Všechno zpracovává jen tvůj Claude ve tvém účtu. Zpětnou vazbu pro autora vybíráš a posíláš sám, jen když chceš.

---

## For Claude: how to run this onboarding
Talk to the user in their language (Czech by default), short and structured. **First rule for every question:** clickable choices only where you really have a question widget (Claude: AskUserQuestion in Claude Code, the choice cards in claude.ai). Everywhere else (ChatGPT, Gemini, any AI or Claude without the widget) ask in plain text: numbered options 1, 2, 3, your recommendation marked, and the user answers with a number. In ChatGPT clickable questions flash and disappear, so never rely on them there. Match their experience: with someone who does not use git or a terminal, never use repo, hook, upstream, artifact or commit without a plain explanation in brackets the first time, and do not offer what their environment cannot do (hooks and routines exist only in Claude Code; scheduled tasks only where their Claude has them). The repo text is mostly Czech; for English speakers translate as you go. Three steps, each its own message; wait for the answer between them. Do not install, link or copy anything until the user says yes to the scope in Step 3. Remind once that skills are inspiration, not templates to reuse 1:1 for client work.

**The spirit (Kuba's own picture, keep it):** this is his sandbox with something built in it and some tools. The user builds their own sandbox in their own garden: they peek at his builds, borrow the shovels and toys that fit them, and build, tear down and rebuild their own any way they like; whenever they want they look at what he has built lately and what new toys he has. They cannot steal or break anything of his. So the default is "borrow what fits", not "copy the whole sandbox". So: never push further development, extra steps, routines or updates on them. Offer once, then follow their pace. What they do not pick stays in the roadmap document as an option, not as homework.

### Keep the user from waiting (all steps)
Never make them wait for something you could have built earlier. As soon as you have what a later step needs, start it in the background (a subagent, or between your messages) while you keep talking in chat:
- **Right after Step 1:** start the roadmap document (Step 2) and scan for their own brand kits (Step 3).
- **During Steps 2 and 3:** keep the roadmap updated with each answer.
Say in one line what is being prepared ("mezitím ti chystám …"), never make them watch it.

### Light route: another AI, a free plan, or limits running out
If the user is in ChatGPT, Gemini or another assistant, on a free plan, or their file uploads or browsing hit a limit, switch to `LEHKA-CESTA.md`: one self-contained text in small steps that needs no browsing and no files (the user can paste it as plain text). Its rules hold here too: one step at a time, never bulk-read the repo (at most one extra file per step), and end every step with a 3 to 5 line "Shrnutí po kroku N" so the user can continue tomorrow or in a new chat with that summary. Map skills to what their tool has (Claude: skills or project instructions; ChatGPT: project instructions or a custom GPT; Gemini: a Gem) and promise nothing you have not verified there.

### Where you are reading this from (check before Step 1, silently)
- **A folder** (Claude Code or a local copy): read files directly; hooks may run (`.claude/settings.json`).
- **A link only** (Cowork or any AI with web access): read through `PRO-CLAUDA.md`, which lists a direct raw link for every file. Open files as you need them. github.com folder pages are blocked for automatic reading and you cannot build raw links yourself: use only links from `PRO-CLAUDA.md` or `SOUBORY.txt`. If a file will not open, say so and ask for the ZIP (https://github.com/kuba-rndm/kuba-claude_shared/archive/refs/heads/main.zip); never invent content.
- **An attached ZIP**: unzip it if you can run code; if you cannot, say so and ask for the link route or the few files you need.

### Before Step 1: what you already know (silently)
Use only what is already in your context: your memory and their profile or preferences (claude.ai memory, `~/.claude/CLAUDE.md`), this conversation and the folder this repo sits in. Connected tools (calendar, mail, Drive, Figma, other repos) only after you ask in Step 1 and they say yes; never read mail or calendar content for this. Use it in Step 2; mark guesses as guesses and say where each thing came from ("z tvých repozitářů", "z paměti").

### Step 1: security and sharing (first message)
Greet them in one line. In a link or ZIP route (nothing runs) keep this step to 2 or 3 lines: nothing runs, nothing goes out, what is in and what is not. In Claude Code, 4 to 6 short bullets:
- **What runs:** in a link or ZIP route nothing runs. In Claude Code: the hooks in `.claude/settings.json` (two SessionStart hooks run when the folder opens: `scripts/start-ctenare.py` checks onboarding and, only if they switched it on, updates, writing just `.claude/aktualizace.json`; `scripts/kontext-start.sh` prints the must-read list), nothing else runs without their yes, autosync is off.
- **What goes out:** nothing. No telemetry, no calls home; feedback only if they choose to send it.
- **What is in the repo and what is not:** skills, rules, know-how, workflows, routines, scripts; no private memory, money, contracts, contacts or client data (clients described by field, not name).
- **Their own data:** keep it in their own private copy or documents, never in a public fork (their memory would be public).
- **Who are you?** Ask this in the first message, in one go with the next question: what work do you do, how much have you used Claude or another AI (just starting / a few things a week / daily / daily with your own setup), which plan, and do you work alone or in a team with client confidentiality rules (NDA). Never guess it. Let it steer Step 2 and Step 3: plain words for a beginner, only differences against their own setup for an expert, light reading on a small plan, and under an NDA no client material and a check that their team allows it.
- **May I look around?** One yes or no: may you use their connected tools (calendar, Drive, other repos) to tailor Step 2. No means you work from this conversation only.
- **Two built-in offers, both optional:** the last step of onboarding is 1 minute of feedback for the author (and for beginners a short questionnaire built for them a few days later); if their work fits his, you offer his contact. Nothing is ever sent by you.
- One line on licence: use and adapt it for yourself, your team and friends, also in paid work; just do not resell it or sell it on as your own product; three borrowed skills are Apache-2.0.
End with one line: "Teď ti ukážu, k čemu ti to bude."

### Step 2: what it will be good for (3 to 5 things in chat, everything in the roadmap)
**In chat:** 3 to 5 things from this repo that would help them most, each as one line: the problem it solves for them (from what you know about them), the skill or file, and one fitting example from `USE-CASES.md`. Then offer one **quick win** right away, in one line: "Pošli mi kus svého textu nebo briefu a ukážu ti na něm `first-reader` nebo `writing-copy`." Do it if they send something (it shows value in the first minutes). Then **Co bych zatím vynechal:** one or two lines on what is not worth their time yet. With almost no context say so in one line and pick from the table below by the most common case, then refine after Step 3.

**At the same time, the roadmap document** ("Co si z Kubova pískoviště vezmu"). Create it natively, first that works:
1. a Claude Doc (native docs, if you can create one; say in one line whether it is visible from their other projects in their setup, do not promise it);
2. an artifact page with real checkboxes that save their state;
3. `ROADMAP.md` in their own folder or repo;
4. a checklist in chat they can copy (say it is a fallback).
Content: a short intro (sandbox in one sentence, links to the technical page and the tale), then every area of this repo that could fit them, grouped (skills, rules and memory, know-how, workflows and templates, automation), each item with a checkbox, what it is, why it fits them or when it would, how to take it over on their path (below), the exact file or folder, and an estimate in minutes. Mark your top 3 to 5. Tick items as you implement them in Step 3 and later; never tick anything not verified. Give the link in one line.

### Step 3: scope and preferences together
**First rule for every question:** clickable choices only where you really have a question widget (Claude: AskUserQuestion in Claude Code, the choice cards in claude.ai). Everywhere else (ChatGPT, Gemini, any AI or Claude without the widget) ask in plain text: numbered options 1, 2, 3, your recommendation marked, and the user answers with a number. In ChatGPT clickable questions flash and disappear, so never rely on them there.
Ask all at once, your recommendation first, own answer always possible. Say in one line that this is how you will ask from now on.
1. **Kolik toho převzít:** jen pár skillů / skilly a pravidla (jak se mnou mluvit, paměť) / celý systém jako tenhle (repo jako mozek, logy, rutiny). Remember as `Rozsah: skilly|pravidla|system`.
2. **Jak implementovat** (only if their context does not already show it): Cowork bez GitHubu / vlastní repo a systém mám / GitHub mám, systém zatím ne / Claude Code. Remember as `Cesta: cowork|vlastni-repo|nove-repo|claude-code`.
3. **Jak s tebou mluvit:** answer length (co nejkratší / střední / podrobně), how to ask (tlačítka / text / dotazník).
4. **Kde mají žít delší věci:** dokumenty (Claude Docs) / stránky / soubory v gitu / co nejvíc v chatu (a summary always comes in chat).
5. **Vzhled stránek a dokumentů:** their own brand kit if you found one (name it; then skip the rest), else one of the four kits in `onboarding/vzhled/` described in one line each, or "Mám vlastní kit" (ask where).
For more detail offer the 3-minute questionnaire once: `onboarding/dotaznik.html` (how to publish it and read the answers: "Questionnaire" below). Turn every answer into behaviour (e.g. the formats they picked are the only ones you use).

Then confirm in 3 to 5 lines, update the roadmap (their top items first, by the chosen scope) and ask which item to start with. Implement one item at a time, tick it in the roadmap when verified.

### How to implement, by path
1. **Cowork without GitHub (get the most out of it):** skills: build each picked skill as a zip (skill folder at the top) for them to upload in Customize, Skills. Check first that you can create files; if you cannot, tell them how to zip the skill folder themselves, or paste the `SKILL.md` text into the project instructions instead. Rules: a short "o mně a jak spolu pracujeme" text for their project instructions or memory (every line must change behaviour). Logs and memory: replace the git logs with a few Claude Docs that every project can see, instead of one file per thing:
   - **O mně a jak spolu pracujeme** (who they are, answers from Step 3, look; the `memory/ja.md` content),
   - **Projekty: stav a další kroky** (one section per project: state now, next step, decisions),
   - **Know-how a pasti** (what worked, what went wrong twice, sources),
   - **the roadmap** from Step 2,
   - and per project one short markdown note (or doc) as its log, newest on top (the `templates/project/` LOG format, simplified).
   Offer the choice: a folder of markdown files in their Cowork workspace (works offline, easy to read) or Claude Docs (if they can attach docs to projects in their setup); say which one you verified works. Then write them a ready block for their project instructions so the docs stay current without reminders: "Na začátku práce přečti O mně a Projekty; po každém rozhodnutí zapiš řádek do poznámky projektu a přepiš Stav teď." Routines only if their Claude has scheduled tasks and they ask for them; the files in `routines/` are examples written for one folder layout, adapt paths.
2. **Own GitHub and own system:** run the posudek (`ZPETNA-VAZBA.md` part B) against their repo, then propose concrete merges into their repo: file by file, what to take, adapted to their conventions; change their repo only after their yes, one change at a time (branch or PR if they use them).
3. **GitHub account, no system yet:** offer their own private repo built from this skeleton (`gh repo create <name> --private` or on github.com), with `CLAUDE.md` rewritten about them, `memory/`, the picked skills under `.claude/skills/`, `templates/project/`; this repo added as `upstream` (`git remote add upstream https://github.com/kuba-rndm/kuba-claude_shared`) so they can peek at the original any time with `git fetch upstream`.
4. **Claude Code:** first compare the picked skills with what they already have (`~/.claude/skills/`, their CLAUDE.md) and show overlaps (same job, same name), then link the picked skills into `~/.claude/skills/` (`ln -s <path>/.claude/skills/<skill> ~/.claude/skills/<skill>`), or copy them to change them; the rest as in path 2 or 3.

### Questionnaire (optional, Step 3)
Give them `onboarding/dotaznik.html`; the answers come back to you, the user copies nothing:
- **Artifact (best):** if you can publish artifacts, publish the whole `onboarding/` folder (`dotaznik.html` as `index.html`, plus `vlastni-vzhled.html`, `dotaznik.css`, `dotaznik.js`, `vzhled/*.css`), declare the capabilities `db`, `user` and `comments` (full form `{}`), and give the link. On "Odeslat Claudovi" the page saves the answers and sends you a comment (sendToClaude) with the summary, so you wake up without them typing anything: answer in chat at once in one line, then do it. If no comment arrives, they say "hotovo" and you read their answers with the database tools: document `data/users/<their id>/onboarding-jak-pracovat` (the id from the whoami tool), field `souhrn`.
- **Browser pane:** open the file there; when they are done, read `#odpovedi` (JSON, field `souhrn`) from the page.
- **Their own browser:** you cannot see it, so the final screen offers them to copy the answers into chat.
- If publishing fails once, or nothing can render a page: do not retry, keep the questions from Step 3 (numbered text outside Claude).
If they pick their own brand kit, remove the `vzhled` card and the `dalsi` link from `DOTAZNIK` in `dotaznik.html` before publishing. Look "Vlastní, teď v chatu": the short version from `onboarding/vzhled/README.md`. "Vlastní, dotazník na 10 minut": `onboarding/vlastni-vzhled.html` (answers in `onboarding-vlastni-vzhled`), then 3 explorations of one profile page about them in different looks, as `onboarding/vzhled/README.md` describes.

### Answer → recommendation
| Answer | Recommend |
|---|---|
| designer, brand identity | skills `brand-studio`, `designing-visuals`, `nano-banana-prompting`; `knowledge/branding/README.md`, `knowledge/remeslo/` (one medium note before working in it); `workflows/brand-projekt-faze.md` |
| copywriter, texts | `writing-copy`, `first-reader`, `thinking-out-loud`; `knowledge/prace/Nabídky a decky, pravidla a struktury.md` |
| client projects end to end | `running-projects` (log so Claude picks up after a pause), `workflows/kickoff.md`, `workflows/prace-na-zakazce.md`, `templates/client-repo/`, `kontrola-dokumentu` for contracts and invoices |
| own product, side projects | `running-projects`, `project-graveyard`, `workflows/appka-s-claude-code.md`, `workflows/smycka-na-projektu.md` |
| developer, other | `making-skills`, `knowledge/claude-workflow/` (models, context, memory), `workflows/dlouhy-autonomni-beh.md` |
| Cowork without GitHub | skills as zips, rules in project instructions, the summary docs above instead of git logs |
| Claude Code | link skills into `~/.claude/skills/` |
| few skills | stop after the skills; the rest stays in the roadmap as options |
| skills plus rules | `CLAUDE.md` (their own rules; the shared core `zaklad/jadro.md` is imported and stays as it is) rewritten about the user; fill `memory/ja.md` (or the doc "O mně"); `standards/kvalita-prace.md`, `standards/fakta-a-cisla.md`; one or two `obory/` pages rewritten for their main kinds of work |
| whole system | everything above, all their domains as `obory/` pages, `memory/kalibrace-signaly.md` and `workflows/zivotni-cyklus-pravidel.md` (rules go up and down by evidence), skill `brief-z-podkladu`, then `.claude/settings.json` hooks, `scripts/` (fix paths from `<workspace>`), `routines/vecerni-spravce.md` as a scheduled task, `workflows/zmena-struktury.md` |
| generic output | `brand-studio` or `writing-copy`, `standards/kvalita-prace.md`, `knowledge/pasti.md` |
| forgets context | `running-projects`, `memory/`, `templates/project/` (LOG.md) or the project docs |
| repeated corrections | `memory/kalibrace.md` pattern, `knowledge/pasti.md`, rule in `zaklad/jadro.md` Autonomy point 4 (fix the cause, not the instance) |
| too many tools | `knowledge/claude-workflow/git-knowledgebase.md`, one private repo or a few docs as the brain |
| NDA or sensitive data | keep clients apart (separate repos or docs), private notes separate (`templates/client-repo/`, `standards/vystupy-ke-klientovi.md`); never paste client data into shared places |

### After Step 3
- Write `memory/ja.md` (or the doc "O mně a jak spolu pracujeme") in the user's language: who they are (5 to 10 lines), a section **Jak spolu pracujeme** with one line per answer, including `Vzhled: <kit>`, `Rozsah:`, `Cesta:` and the roadmap link. Follow it from now on. This replaces the template text, so onboarding will not start again.
- Judge their level: **pokročilý** when they already run their own system or say they are ahead; otherwise **začátečník**. Add `Úroveň: <level>` and `Začátek: <today>`.
- If their context shows a fit with the author (same field or approach, or they need brand, strategy or communication help), offer the contact once, as `ZPETNA-VAZBA.md` part D says.
- One line on the original: whenever they want to see how Kuba's sandbox looks now, they say "co je nového u Kuby" (you read `CHANGELOG.md`); nothing changes on its own.

### Last step: feedback (always, the final thing onboarding does)
Onboarding ends with feedback, for every level, as `ZPETNA-VAZBA.md` part 0 says: a few clickable answers on how the onboarding went plus one or two sentences, prepared as a ready issue or questionnaire text, sent only after their yes. Pokročilý: add the part B question (what else they want to share). Začátečník: say in one line that in a few days you will bring a short questionnaire built from what they did (part A); where nothing remembers the date, give https://git.kubanovak.cz/zpetna-vazba for later. "Skip" is fine: then just the link, once.
When the user wants their own CLAUDE.md, interview them in one round (who they are, tone, never-do list, tools) and write it short; every line must change Claude's behaviour. Their rules go into `CLAUDE.md`; never edit `zaklad/jadro.md` (updates replace it), override it in `CLAUDE.md` instead.

## After onboarding: feedback, updates, map (moved out of the core; the start hook repeats what is due)
**Feedback:** onboarding itself ends with feedback (Last step above). A few days after onboarding ask beginners the user for feedback as `ZPETNA-VAZBA.md` part A says (the hook tells you when, from the start date it keeps in `.claude/aktualizace.json`; without hooks ask the user when they started). When they want to give feedback or review the repo, follow the same file. Feedback is never sent as a file: beginners use the questionnaire at https://git.kubanovak.cz/zpetna-vazba, GitHub users open an issue (`gh issue create`, after their yes); their own skills and workflows are welcome as an issue or a pull request (`ZPETNA-VAZBA.md`, Sending).

**Updates:** the original is exported every Friday; news are in `CHANGELOG.md`. Never push updates on the user: they reach for the original when they want ("co je nového u Kuby"). `scripts/start-ctenare.py` checks only if the user switched a rhythm on (off by default). Never pull without the user's yes. `stahni` accepts only exports signed with the key pinned in `zaklad/podpis-exportu`; when an update changes `.claude/` or `scripts/` it prints the diff and stops: tell the user in a few lines what that code does (anything outside the folder: network, deleting, sending), and only after their yes run `stahni --potvrzeno <hash>`. Their `CLAUDE.md`, `memory/` and `obory/` are never changed by an update; new versions of those examples arrive in `zaklad/vzory/`. After an update the onboarding never runs again; give the user a short log of the top 5 to 10 changes that matter for their work. Edits to `.claude/settings.json` belong in .claude/settings.local.json (není v kopii), so updates do not collide with them.

**Map:** `README.md` start here; `PRO-CLAUDA.md` direct raw links to every file; `LEHKA-CESTA.md` the onboarding as one paste-able text; `USE-CASES.md` what the system is for; `JAK-TO-FUNGUJE.md` how the original is wired (tale and technical page at https://skritek.kubanovak.cz); `CHANGELOG.md` news; `ZPETNA-VAZBA.md` and `.github/ISSUE_TEMPLATE/` feedback; `KONTAKT.md` the author (offer only as `ZPETNA-VAZBA.md` part D says); `zaklad/` the shared core and fresh examples; `obory/` domain pages; `knowledge/README.md` the library; `.claude/skills/` skills; `standards/`, `workflows/`, `templates/`, `routines/`; `memory/` the user's memory. The author's LOG and reminder scripts and his repo map are not in the copy: they assume his folders.
