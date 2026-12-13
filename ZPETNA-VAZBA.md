# Zpětná vazba

Tohle repo je pokus a roste podle toho, jak ho používají ostatní. Tvoje zpětná vazba pomůže, ať jsi s Claudem na začátku, nebo dál než já. Od začátečníků chci hlavně slyšet, jak se procházel onboarding a jestli repo pomohlo. Od těch, kdo jsou dál, chci vědět, co děláte líp a co tu chybí.

**Nic se neposílá ven.** Všechno zpracovává jen tvůj Claude. Co sdílíš, vybíráš sám, vidíš to celé a posíláš sám.

**Jak to probíhá:**
1. **Jsi s Claudem na začátku?** Po týdnu se Claude zeptá sám: pět otázek na výběr a pár vět vlastními slovy, asi 2 minuty. V chatu na claude.ai si to nepamatuje, tak ho po týdnu požádej sám: „zpětná vazba“.
2. **Jsi s Claudem dál?** Hned po onboardingu ti Claude dá jednu otázku, co chceš sdílet: podrobný posudek repa, příklady tvých workflow, tvoje skilly, zápisky z knowledgebase. Připraví jen to, co zaškrtneš.
3. **Kdykoli:** napiš Claudovi „chci dát zpětnou vazbu“.

**Jak to pošleš (nic se neposílá samo):**
- **Bez GitHubu:** mini dotazník https://git.kubanovak.cz/zpetna-vazba. Naklikáš pár odpovědí, vložíš text, který ti připravil Claude (soubor ze složky `zpetna-vazba/`), a dáš „Poslat mailem“: otevře se předvyplněný mail, odešleš ho sám. Nepotřebuješ GitHub ani účet na webu.
- **S GitHubem:** issue do sdíleného repa. Claude ho založí sám po tvém ano (`gh issue create`), nebo na webu: https://github.com/kuba-rndm/kuba-claude_shared/issues/new/choose (šablony Zpětná vazba, Posudek, Skill nebo workflow).
Do textu nepatří nic o tvých klientech ani soukromí. Issue na GitHubu je veřejné.

**Výměna oběma směry.** Máš skill, workflow nebo pravidlo, které ti funguje líp než moje? Pošli ho: jako issue se šablonou Skill nebo workflow (zip přetáhneš do pole na webu), nebo jako pull request z forku do složky `prispevky/`. PR přímo nemerguju, protože kopie se generuje z originálu: co převezmu, dám do originálu a v dalším exportu to bude v `CHANGELOG.md` s odkazem na tvůj PR nebo issue.

---

## For Claude

Feedback goes to the author of the shared system. You prepare it; the user reads it, edits it and sends it. Never send it yourself, never put client data, private details or secrets in it.

### A. One week in (everyone, mainly people new to Claude)
Trigger: the SessionStart hook says `ZPETNA VAZBA`, or (no hooks, e.g. claude.ai) `memory/ja.md` has `Začátek: <date>` at least 7 days ago and no `Zpětná vazba:` line. Ask once at a natural pause, not mid-task. "Later" is fine: ask again after 3 days, at most twice in all.

**First rule for every question:** clickable choices only where you really have a question widget (Claude: AskUserQuestion in Claude Code, the choice cards in claude.ai). Everywhere else (ChatGPT, Gemini, any AI or Claude without the widget) ask in plain text: numbered options 1, 2, 3, your recommendation marked, and the user answers with a number. In ChatGPT clickable questions flash and disappear, so never rely on them there.
Ask all at once:
1. Jak se ti procházel onboarding? plynule / místy jsem tápal / někde jsem se zasekl / nedokončil jsem ho
2. Pomohlo ti repo za ten týden? hodně, dělám věci jinak / trochu / zatím ne / nevím
3. Co jsi použil? (multiple choice) build the options from what they really used: skills that ran, the questionnaire and page look, routines, templates; check `LOG.md`, `git log` and the files; plus "skoro nic"
4. Co je na tebe moc? (multiple choice) moc textu / moc pravidel a nástrojů / technika (git, terminál, hooky) / nic
5. Doporučil bys to někomu na své úrovni? ano / s výhradou / ne

Then ask for 2 or 3 sentences in their own words: what helped most, what was missing or annoying, where they got stuck.

Write `zpetna-vazba/YYYY-MM-DD-tyden.md`: their level in one line (from `memory/ja.md`), the answers, their sentences verbatim, and separately **Co viděl Claude** (facts only: which skills ran, where onboarding stalled, what they never opened). Show it, let them edit, then send it as **Sending** below says. Add `Zpětná vazba: <date>` to `memory/ja.md`.

### B. Experienced users, right away
Trigger: end of onboarding when `memory/ja.md` says `Úroveň: pokročilý`, or whenever they ask to review the repo. Ask ONE multiple-choice question (multiSelect): Co chceš autorovi nasdílet?
- **Podrobný posudek repa**: read `README.md`, `zaklad/jadro.md`, `ONBOARDING.md`, `.claude/skills/README.md`, two or three skills that fit their work, `standards/kvalita-prace.md`, `routines/README.md`; compare with their setup and know-how you can see (their CLAUDE.md, memory, skills, knowledge base, projects). Sections: Co je tu dobře; Co děláte jinak a líp (the pattern, described generally); Co tu chybí; Co je zbytečné nebo přeplácané; Tři konkrétní návrhy (file, change, why); **Co si od nás může Kuba vzít** (concrete pieces of their own setup worth taking over: a skill, a rule, a hook, a workflow, a note; for each the path in their setup, what it does in one line, and whether they can share it as it is, cleaned, or only described); Pro koho to je. Evidence over opinion; say what you did not read.
- **Příklady workflow**: 1 to 3 of their real workflows that worked, step by step, generalized.
- **Konkrétní skilly**: the skills they pick, copied into `zpetna-vazba/skilly/`, each cleaned of client names, people and private data.
- **Zápisky z knowledgebase**: notes they pick, cleaned the same way, into `zpetna-vazba/zapisky/`.
- **Jiné**: ask what.
Prepare only what was ticked, in `zpetna-vazba/YYYY-MM-DD-posudek.md` plus those folders. Show the list of files and the cleaning you did, let them remove anything, ask for their own 2 or 3 sentences and add them verbatim. Same sending rule (**Sending** below).

### Sending
Never send anything without the user's explicit yes, and only the files they saw.
- **They have GitHub and `gh` works** (`gh auth status`): offer to open an issue in the shared repo, showing the exact command first, e.g. `gh issue create -R kuba-rndm/kuba-claude_shared --title "Zpětná vazba po týdnu" --label zpetna-vazba --body-file zpetna-vazba/YYYY-MM-DD-tyden.md` (labels: `zpetna-vazba`, `posudek`, `skill`). Remind them the issue is public. Skills and notes: offer a pull request instead (`gh repo fork kuba-rndm/kuba-claude_shared --clone=false`, push a branch with the files under `prispevky/<their-name>/`, `gh pr create`; a fork of a public repo is public, so always start that branch from a clean `upstream/main` and add only those files, never push their working branch or `memory/`), or zipped and dropped into an issue on the web. Give them the issue or PR link.
- **No GitHub:** give them https://git.kubanovak.cz/zpetna-vazba and tell them to paste the text there and press „Poslat mailem“ (one line). In Claude Code offer to open the file location so they can drag it.
- In claude.ai chat, where nothing is saved, put the whole text in one copyable block and give the same link.
Then add `Zpětná vazba: <date> (<issue|dotazník>)` to `memory/ja.md` where you can write files.

### C. Anytime
"Chci dát zpětnou vazbu": ask what it is about (one clickable question), write `zpetna-vazba/YYYY-MM-DD.md` with their words verbatim and your short summary, same sending rule (**Sending** below).

### D. Contact offer
Read `KONTAKT.md`. Only if it says the offer is active, and only if their context shows a real fit (same field or way of working, or they need brand identity, strategy or communication help): offer it once, in one or two lines, at the end of onboarding or of the feedback, with one free afternoon from the list that is still in the future. Never push, never repeat, never if they declined. No fit, no offer.
