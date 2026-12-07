---
tema: Výpisky z dokumentace Claude Code (stav listopad 2026), co nepoužíváme, co jde lépe a co je u nás špatně
zdroj:
  - https://code.claude.com/docs/en/memory
  - https://code.claude.com/docs/en/skills
  - https://code.claude.com/docs/en/hooks
  - https://code.claude.com/docs/en/sub-agents
  - https://code.claude.com/docs/en/scheduled-tasks
  - https://code.claude.com/docs/en/desktop-scheduled-tasks
  - https://code.claude.com/docs/en/routines
  - https://code.claude.com/docs/en/permission-modes
  - https://code.claude.com/docs/en/best-practices
  - https://code.claude.com/docs/en/features-overview
  - https://code.claude.com/docs/en/plugin-marketplaces
  - https://code.claude.com/docs/en/changelog
jistota: střední (stránky čtené 28. 11. 2026 přes WebFetch, dlouhé stránky jen zčásti; changelog přečtený jen 2.1.323 až 2.1.332, tedy 12. až 25. 11. 2026; body s "ověřit" jsou můj výklad, ne citace)
aktualizovano: 2026-11-28
---

# Claude Code dokumentace, výpisky (2026-11)

Značky: **nepoužíváme**, **používáme, jde lépe**, **chyba u nás** (dokumentace říká, že to takhle nefunguje). Měřítko: `Cíl systému.md` (náhodná věta → akce, dokumentace na pozadí, najdu cokoli, upozornění den předem). Sesterská poznámka pro claude.ai: `claude.ai nápověda a novinky, výpisky (2026-11).md`.

## Paměť a CLAUDE.md
- **chyba u nás:** CLAUDE.md v podsložce startovní složky se nenačte při startu, ale až když Claude čte nebo upravuje soubor v té podsložce. Session otevřená nad `~/ja/git` tedy na začátku nemá `kuba-claude/CLAUDE.md` (autonomie, jazyk, pravidla repa), jen router, který ho říká přečíst. Po `/compact` se znovu načte jen kořenový CLAUDE.md, vnořené až při dalším čtení souboru. Řešení: importovat ho v `~/ja/git/CLAUDE.md` přes `@kuba-claude/CLAUDE.md`. https://code.claude.com/docs/en/memory#how-claude-md-files-load
- **používáme, jde lépe:** doporučená délka je pod 200 řádků na soubor; víc znamená horší dodržování. Importy kontext nešetří, načtou se celé. Náš `kuba-claude/CLAUDE.md` má 72 řádků, ale 13,5 kB (dlouhé odstavce), takže v praxi je hustý. Vnořené soubory mají navíc limit 40 000 znaků (200K kontext), za ním Claude dostane jen začátek. https://code.claude.com/docs/en/memory#my-claude-md-is-too-large
- **nepoužíváme:** `/doctor prompt-audit` najde pokyny psané pro starší modely, odkazy na neexistující soubory a pravidla, která si odporují (CLAUDE.md, rules, skilly, agenti). `/doctor` navrhne škrty. Levná pravidelná kontrola pro večerního správce nebo jednou za měsíc. https://code.claude.com/docs/en/memory#audit-your-instruction-files
- **nepoužíváme:** HTML komentáře `<!-- ... -->` v CLAUDE.md se do kontextu neposílají. Místo pro poznámky "proč to pravidlo je" bez ceny v tokenech. https://code.claude.com/docs/en/memory
- **používáme, jde lépe:** auto memory (`~/.claude/projects/<projekt>/memory/MEMORY.md`) se načítá jen do 200 řádků nebo 25 kB, je jen na tomhle Macu a mimo git. Večerní správce ji nevidí jako součást repa. `autoMemoryDirectory` ji umí přesměrovat jinam (třeba do soukromého repa); zvážit kvůli soukromým poznámkám. https://code.claude.com/docs/en/memory#storage-location
- **pozor na mezery v cestě:** import cesty s mezerou musí mít zpětné lomítko před mezerou (`@Design\ Docs/x.md`), cesta v uvozovkách se neimportuje vůbec. Týká se našich názvů jako `Kuba × Claude.md`. https://code.claude.com/docs/en/memory#import-additional-files

## Skilly
- **chyba u nás:** skilly ve vnořeném `<podsložka>/.claude/skills/` se při startu nenačtou, jen při prvním čtení souboru v té podsložce (nebo přes `/add-dir`). V session nad `~/ja/git` tedy master skilly z `kuba-claude/.claude/skills/` na začátku nejsou; Claude místo nich vidí kopie nahrané v claude.ai účtu nebo pluginy (můžou být starší). https://code.claude.com/docs/en/skills
- **chyba u nás:** `~/.claude/skills/running-projects` je odkaz na starou složku `~/Freelance práce/kuba-claude/...`, ne na `~/ja/git/kuba-claude`. Soubory se liší, takže běží stará verze (zjištěno 28. 11. 2026, `diff`). Odkazy na složky skillů jsou podporované a stejný cíl se načte jen jednou. Řešení: v `~/.claude/skills/` mít odkaz na každý master skill v `~/ja/git/kuba-claude/.claude/skills/`. https://code.claude.com/docs/en/skills
- **používáme, jde lépe:** při shodě jmen platí osobní (`~/.claude/skills`) před projektovým; skilly synchronizované z claude.ai jsou pod `anthropic-skills:` a krátké jméno ustoupí. Duplicity (`copywriting` vs `writing-copy`, skilly zároveň jako pluginy) zabírají seznam a mate výběr; schovat přes `skillOverrides` nebo smazat. https://code.claude.com/docs/en/skills
- **v pořádku:** SKILL.md pod 500 řádků (náš největší má 313), popis plus `when_to_use` se ořízne na 1 536 znaků (naše jsou pod 700). Klíčové použití dát na začátek popisu.
- **nepoužíváme:** `disable-model-invocation: true` pro skilly se zásahem ven nebo jen na povel (popis pak nezabírá kontext). `context: fork` spustí skill v odděleném subagentovi (hodí se pro harvesting nebo dlouhé rešerše). `paths:` ve frontmatteru aktivuje skill jen nad odpovídajícími soubory. `` !`příkaz` `` vloží výstup příkazu do skillu před čtením (např. stav projektu). https://code.claude.com/docs/en/skills
- **nepoužíváme:** po kompakci se vrací jen prvních 5 000 tokenů každého použitého skillu (dohromady 25 000). U dlouhého `brand-studio` (24 kB) se konec může ztratit; podstatné dát nahoru, detaily do `references/`. https://code.claude.com/docs/en/skills

## Hooky
- **chyba u nás (riziko):** SessionEnd hooky mají společný rozpočet 1,5 s, s nastaveným `timeout` maximálně 60 s, a neblokují ukončení. Náš uklízeč projde všechna repa s `pull` a `push` (8 rep); při pomalé síti může být useknutý uprostřed. Řešení: hook jen spustí autosync odpojeně na pozadí (`nohup ... &`) a skončí. https://code.claude.com/docs/en/hooks
- **v pořádku:** výchozí timeout command hooku je 600 s; náš SessionStart má 20 s a plain stdout jde do kontextu, takže hlídač funguje, jak má. SessionStart bez matcheru běží i po `resume`, `clear` a `compact`.
- **nepoužíváme:** SessionStart s matcherem `compact` může po kompakci vrátit do kontextu router a jádro pravidel. https://code.claude.com/docs/en/hooks
- **nepoužíváme:** Stop hook (exit 2 vrátí Clauda do práce) jako vynucení "ověřeno, ne tvrzeno", třeba kontrola rozbitých odkazů nebo pomlček v textu pro Kubu. Dokumentace: co musí platit vždy, patří do hooku, ne do CLAUDE.md; preference do hooku nepatří. https://code.claude.com/docs/en/best-practices#enforce-the-check-with-a-stop-hook
- **nepoužíváme:** UserPromptSubmit hook s `additionalContext` přidá ke každé zprávě kontext (např. dnešní datum, otevřené úkoly na dnes, stav sync). Pro "náhodná věta → akce" by šel levně přidat seznam aktivních projektů. Timeout 30 s.
- **nepoužíváme:** PreCompact (stdout = pokyny pro shrnutí, co zachovat), `asyncRewake` (hook na pozadí probudí Clauda při chybě), `onFailure: "block"`, FileChanged, InstructionsLoaded (ladění, co se načetlo). https://code.claude.com/docs/en/hooks

## Subagenti
- **nepoužíváme:** `memory: project` dá agentovi vlastní trvalou paměť v `.claude/agent-memory/<agent>/` (v gitu). Hodí se pro kritika a večerního správce: učí se z Kubových reakcí napříč běhy. https://code.claude.com/docs/en/sub-agents
- **nepoužíváme:** pole `skills` (předem načtené skilly), `model: haiku` pro levnou práci, `isolation: worktree`, `permissionMode`, `background`, `maxTurns`. Subagent dostane celou hierarchii CLAUDE.md (kromě Explore, Plan a web-fetch). Naše `.claude/agents/` je zatím jen plán, to je v pořádku podle pravidla "jen ověření agenti". https://code.claude.com/docs/en/sub-agents

## Pluginy a marketplace
- **nepoužíváme:** repo s `.claude-plugin/marketplace.json` funguje jako vlastní marketplace (`claude plugin marketplace add <github-ucet>/kuba-claude`). Skilly, agenti a hooky se pak instalují jedním příkazem i na jiný stroj a aktualizují se. Řešilo by to rozjeté kopie skillů (claude.ai, `~/.claude/skills`, repo). Kontrola `claude plugin validate`. https://code.claude.com/docs/en/plugin-marketplaces
- **novinka:** od 30. 11. 2026 se marketplace z managed nastavení aktualizují samy; `optionalDependencies` v manifestu (2.1.331). https://code.claude.com/docs/en/changelog

## Nastavení a oprávnění
- **chyba u nás (ověřit `/status`):** projektové nastavení se bere z `.claude/settings.json` ve startovní složce. Deny pravidla v `kuba-claude/.claude/settings.json` (force push, `reset --hard`, čtení `.env`) a zákaz `osobni` v klientských repech v session nad `~/ja/git` nejspíš neplatí. Přenést deny do `~/ja/git/.claude/settings.json` nebo do `~/.claude/settings.json`. https://code.claude.com/docs/en/permission-modes
- **používáme, jde lépe:** auto mode je od 2.1.283 výchozí v terminálu. Klasifikátor vidí i CLAUDE.md; "nikdy" pravidla patří do deny, ne do textu (konverzační zákazy se ztratí po kompakci). `defaultMode: "auto"` funguje jen v `~/.claude/settings.json`, ne v projektovém. `autoMode.environment` popíše důvěryhodná místa přirozenou řečí (naše repa <github-ucet>). https://code.claude.com/docs/en/permission-modes
- **nepoužíváme:** output style (role, tón, formát pro celou session). Česky, krátce, bez pomlček by mohl být styl místo opakování v každém CLAUDE.md; není to ale vynucené. https://code.claude.com/docs/en/features-overview

## Plánované úlohy a běh bez Kuby
- **limit:** lokální úlohy v Desktopu běží jen při otevřené aplikaci a nespícím Macu. Zmeškaný běh se po probuzení dožene jednou (jen poslední za 7 dní), takže správce ve 22:41 může doběhnout ráno. Do promptu dát pojistku podle času. Nastavení **Keep computer awake**; zavřené víko uspí vždy. https://code.claude.com/docs/en/desktop-scheduled-tasks#missed-runs
- **nepoužíváme:** volba **Worktree** u úlohy: běh pracuje v odděleném git worktree a nesahá do rozdělané práce (bod 0, práce má přednost). Historie běhů včetně přeskočených s důvodem je na detailu úlohy. Úloha si umí sama upravit prompt přes `update_scheduled_task`. https://code.claude.com/docs/en/desktop-scheduled-tasks
- **pozor:** od 2.1.325 se plánované úlohy ptají před spuštěním skillu, který má `allowed-tools` nebo hooky; pro běh bez dozoru dát `Skill(název)` do `permissions.allow`. Uložené "always allow" se nabízí méně často. Po vytvoření úlohy jednou dát **Run now** a odsouhlasit dotazy. https://code.claude.com/docs/en/changelog
- **používáme:** cloudové úlohy (dřív routines) běží i při vypnutém Macu, klonují repa, větve `claude/`, auto mode, spouští se i přes API nebo GitHub událost. Načtou skilly z repa. https://code.claude.com/docs/en/routines
- **nepoužíváme:** `/loop` v session (do 30 dní od 2.1.330), `~/.claude/loop.md` jako vlastní výchozí údržbový prompt, Monitor místo dotazování. https://code.claude.com/docs/en/scheduled-tasks
- **nepoužíváme:** `claude -p` (headless) pro skripty; bez nastaveného módu startuje v Manual a dotazy zamítne, pro skripty `--permission-mode dontAsk` s výčtem povolených nástrojů. https://code.claude.com/docs/en/best-practices#run-claude-from-a-script

## MCP a konektory
- **nepoužíváme naplno:** Gmail a Google Drive konektory jsou v session připojené, ale "najdu cokoli" je zatím neindexuje. Večerní správce by z nich mohl brát termíny a přílohy; kalendář chybí pro "upozorní den předem". MCP nástroje se načítají líně (tool search), takže připojení nestojí kontext. https://code.claude.com/docs/en/features-overview

## Novinky (12. až 25. 11. 2026, 2.1.323 až 2.1.332)
- `/status` ukazuje rozbité skilly, agenty, příkazy, ignorovaná oprávnění a hook matchery, které nikdy nesedí (2.1.327). Dobrá rychlá kontrola po změně struktury.
- `/tasks` ukazuje plánované úlohy a probuzení session (2.1.329); "Exit and stop tasks" je ukončí.
- Skilly můžou přicházet z MCP serverů (`server:skill`, beta) a nový hook PreSkillShellCommand (2.1.332). Scheduled tasks přejmenované na "cloud scheduled task", `/routines` funguje dál.
- Stop hooky v Desktopu vidí poslední odpověď (2.1.331); PermissionDenied hook s `retry`.
- Sandboxovaný Bash se zase ptá podle běžných pravidel (2.1.325), `rm` mířící na domovskou nebo pracovní složku se ptá (2.1.330).
- Zbytek changelogu (září a říjen) jsem nečetl, stránka má přes 1,4 milionu znaků; doplnit při příští rešerši.
