# Zpětná vazba

Tohle repo je pokus a roste podle toho, jak ho používají ostatní. Tvoje zpětná vazba pomůže, ať jsi s Claudem na začátku, nebo dál než já. Od začátečníků chci hlavně slyšet, jak se procházel onboarding a jestli repo pomohlo. Od těch, kdo jsou dál, chci vědět, co děláte líp a co tu chybí.

**Tři cesty, vyber si:**
1. **Po týdnu se Claude zeptá sám.** Pět klikacích otázek a pár vět vlastními slovy, asi 2 minuty.
2. **Kdykoli.** Napiš Claudovi „chci dát zpětnou vazbu“.
3. **Jsi s Claudem dál?** Nech svého Clauda posoudit repo proti tvému systému a know-how. Napiš mu „posuď tohle repo podle ZPETNA-VAZBA.md, část B“. Pak připiš dvě tři věty sám.

Výsledek je text ve složce `zpetna-vazba/`. Pošli mi ho, jak jsme spolu v kontaktu (zpráva, mail), nebo ho dej jako issue do sdíleného repa na GitHubu. Nic se neodesílá samo a do textu nepatří nic o tvých klientech ani soukromí.

---

## For Claude

Feedback goes to the author of the shared system. You prepare it; the user reads it, edits it and sends it. Never send it yourself, never put client data, private details or secrets in it.

### A. One week in (everyone, mainly people new to Claude)
Trigger: the SessionStart hook says `ZPETNA VAZBA`, or (no hooks, e.g. claude.ai) `memory/ja.md` has `Začátek: <date>` at least 7 days ago and no `Zpětná vazba:` line. Ask once at a natural pause, not mid-task. "Later" is fine: ask again after 3 days, at most twice in all.

Ask all at once as clickable questions (AskUserQuestion in Claude Code, numbered options in chat):
1. Jak se ti procházel onboarding? plynule / místy jsem tápal / někde jsem se zasekl / nedokončil jsem ho
2. Pomohlo ti repo za ten týden? hodně, dělám věci jinak / trochu / zatím ne / nevím
3. Co jsi použil? (multiple choice) build the options from what they really used: skills that ran, the questionnaire and page look, routines, templates; check `LOG.md`, `git log` and the files; plus "skoro nic"
4. Co je na tebe moc? (multiple choice) moc textu / moc pravidel a nástrojů / technika (git, terminál, hooky) / nic
5. Doporučil bys to někomu na své úrovni? ano / s výhradou / ne

Then ask for 2 or 3 sentences in their own words: what helped most, what was missing or annoying, where they got stuck.

Write `zpetna-vazba/YYYY-MM-DD-tyden.md`: their level in one line (from `memory/ja.md`), the answers, their sentences verbatim, and separately **Co viděl Claude** (facts only: which skills ran, where onboarding stalled, what they never opened). Show it, let them edit, then tell them how to send it (see the top). Add `Zpětná vazba: <date>` to `memory/ja.md`.

### B. Review by an experienced user's Claude
When asked to review the repo: read `README.md`, `CLAUDE.md`, `ONBOARDING.md`, `.claude/skills/README.md`, two or three skills that fit the user's work, `standards/kvalita-prace.md` and `routines/README.md`. Compare with the user's own setup and know-how you can see: their CLAUDE.md, memory, skills, knowledge base, projects, past conversations. Write `zpetna-vazba/YYYY-MM-DD-posudek.md`:
- **Co je tu dobře** and worth taking over (concrete, at most 5)
- **Co děláte jinak a líp**: the pattern and how it works, described generally, nothing private
- **Co tu chybí**
- **Co je zbytečné nebo přeplácané**
- **Tři konkrétní návrhy**: file, what to change, why
- **Pro koho to je**: beginner, peer, advanced, and where it stops fitting
Evidence over opinion; say what you did not read. Then ask the user for their own 2 or 3 sentences and add them verbatim. Same sending rule.

### C. Anytime
"Chci dát zpětnou vazbu": ask what it is about (one clickable question), write `zpetna-vazba/YYYY-MM-DD.md` with their words verbatim and your short summary, same sending rule.
