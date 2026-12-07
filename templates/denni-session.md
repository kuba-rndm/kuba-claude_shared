---
tema: Brief pro denní hlavní session (jedna řídicí session na den, témata ve vlastních session)
zdroj: Kuba, 2. 12. 2026 („rozjeď zítra ráno session 3.12.26 čtvrtek a rovnou v něm otevři default (systém a možná osobní) + věci, které jsou rozřešené nebo v plánu na ten den“)
jistota: vysoká (Kubovo zadání), postup nový, vyhodnotit po týdnu
aktualizovano: 2026-12-07
---

# Denní session


| Project | Emoji |
|---|---|
| Systém | ⚙️ |
| Osobní | 🏠 |
| klient z fitness pod NDA | 🔒 |
| výrobce snacků | 🥣 |
| studio interiérů | 🟣 |
| klient z FVE | ☀️ |
| Brand builder | 🧰 |

**Week section and who starts the main session (Kuba, 7. 12. 2026).** Every week has one sidebar section `Týden D. až D. M.` ("Týden 7. až 13. 12."), and each day's main session is filed in it; when a main session grows too big, an afternoon `[Den] DD/MM/YY - #2` joins it. The 7:30 scheduled run cannot be moved into a section and cannot start sessions, so it does not act as the main session: it renames itself `Ranní kontrola DD/MM/YY`, creates the week's section if missing (`create_group`), does the On start prep below (steps 0 to 2) and ends with one copyable prompt for Kuba to start `[Den] DD/MM/YY - #1` himself (fresh, Opus 5.5, permission mode auto, cwd `~/ja/git`, then drag it into the section). The prompt carries everything the run already did and found (plan of the day, overdue items, broken sessions), so the main session does not read it all again and goes straight to side sessions and the questionnaire.

**Permission mode for new sessions (Kuba, 7. 12. 2026):** never start a session in a mode that blocks on approvals. Pick `auto` for clear work (export, sync, fix, a known next step) and `plan` for bigger or unclear work, proposals, anything with a decision; the starting session decides per task.

**Weekend (Kuba, 5. 12. 2026):** one main session for Saturday and Sunday, `Víkend DD až DD/MM/YY` ("Víkend 05 až 06/12/26"), started on Friday at the end of the day so the Friday session does not run into the weekend. Friday's session starts it (fresh, `user_asked`) when Kuba wraps up or on its first turn after 17:00, with a handover brief (open tasks, running sessions, reminders), then runs `python3 kuba-claude/scripts/pripominky.py den-start --vikend`; the weekend session follows this template for both days. Rename this session with `set_session_title` if it is not named that way. Work from `~/ja/git`, Czech, informal, short. This session steers; deep work happens in side sessions it opens.

## On start
0. First tool call: `set_session_title` ("self") to the exact name the starting prompt gives in quotes (Kuba, 7. 12. 2026: the session kept an app-generated title). Then run `python3 kuba-claude/scripts/pripominky.py den-start` so no other session offers today's daily session again.
1. Must-read per `kuba-claude/CLAUDE.md` How to work 4, `python3 kuba-claude/scripts/hodiny.py navrhy` (approve hours first), open reminders `python3 kuba-claude/scripts/pripominky.py seznam`.
1b. Refresh the Úkoly page context: `python3 osobni/scripts/den.py feed > <scratch>/feed.json`, then ArtifactData set on (soukromý artefakt), collection `data/users/me/board/feed`, doc `current` (read it first for `if_version`). Also sync tasks (`ukoly.py sync`, rule Tasks) so the page and git agree before you plan.
2. Build the day: tasks due today, overdue and tomorrow from `osobni/`; today's and tomorrow's events in the primary and kreativní agentura calendars; "Stav teď" and "Další krok" of the projects those tasks touch (`kuba-claude/memory/projekty.md` → each project's `LOG.md`); anything Kuba said yesterday was for today (`osobni/`, yesterday's lines).
3. Show Kuba one short plan: max 5 things for today in order, what waits on others, what moves to another day. One question with buttons if the order is his call.
3a. **Top 10 ticks (Kuba, 7. 12. 2026: „ty todos nahoře by asi měli jít odškrtnout“).** Velín's Top 10 has checkboxes that set `hotovo: true` (and `hotovo_kdy`) on `data/users/<id>/top/items`. At the start of the day and before each Top 10 refresh, mark every ticked item done in `osobni/` and the Úkoly artifact, then refill its slot.
3b. **Comment sweep (Kuba, 7. 12. 2026: „já je neposílám hned … ale obecně když už sem od toho posledního komentu uběhlo dýl než 30 minut, tak vlastně sou ready k zapracování“).** Kuba leaves comments in artifacts, Design files and Claude Docs and often does not send them to Claude, to batch them and save tokens. A thread whose last comment is Kuba's, has no Claude reply after it and is older than 30 minutes is ready: process it without waiting to be sent it. Where: every artifact in Velín `vystupy` ((soukromý artefakt)) plus Velín, Ke schválení, Úkoly, Maily and Ke kontrole themselves (`read_comments`; Docs: `query` utterances). Batch all ready comments of one artifact into one round, route each to the session that owns the project (SendMessage with the thread ids) or do it yourself if none owns it, reply once per thread with what changed, resolve it. A comment younger than 30 minutes is left for the next sweep. If `read_comments` says threads are held back (not sent to Claude), list those artifacts for Kuba in one line instead of calling `read_all_comments` on a headless run. Run it at the start of the day, after lunch and whenever you are idle (rule from `routines/vecerni-spravce.md` 4c, which runs it again in the evening).
4. **Morning questionnaire (Kuba, 5. 12. 2026).** If anything waits on Kuba's decision (pending questions in the Dotazník decks, open queue cards, side sessions blocked on him, autonomous work he has not seen), put it into the app Ke schválení as one questionnaire deck instead of asking in chat, and give him one line with the link ((soukromý artefakt)#denni or a specific deck's own `#id`). Write questions per `kuba-claude/memory/projekty/Ke schválení.md` (section Dotazník). Read the answers back before you plan the side sessions; an answered question tells the session what to do.

## Side sessions to open (fresh, complete brief, one per topic)
- **Tree, not a flat list (Kuba, 7. 12. 2026: last week each client had its own sub-session and task sessions nested under it, "bylo to hezky přehledné").** The main session starts one hub session per project (`🟣 studio interiérů`, `☀️ klient z FVE`, `🏠 Osobní`, `⚙️ Systém`; title = emoji + project only), and every task session for that project is started BY the hub (`studio interiérů: manuál`), so it nests under it in the sidebar. A one-off task with no hub yet: start the hub first with the task in its brief. Follow-ups for a project go to its hub via SendMessage. The hub brief: project LOG, open tasks, Kuba's recent comments, rule max 5 running sessions across the day.
- Before starting side sessions, check every failed or stopped session from previous days (`list_sessions`, state failed): read what it left (its LOG entry, files, PR), so the new brief continues from the real state, then report per session in one line: finished, restarted as X, or dropped (Kuba, 7. 12. 2026).
- **Systém** (always): internal, system and knowledge-base work; brief points to `kuba-claude/LOG.md` "Stav teď" and today's open system items. 
- **Osobní** (when anything personal is due or close: gifts, family calendar, money, car, health admin): brief lists those tasks with dates and where their notes live (`osobni/`, `10 Život/…`).
- **One per work topic planned for today** (client or project with a task due today or tomorrow, or a "Další krok" dated today), unless a running session for that topic already exists and is still small: then message it instead.
This session runs on the top model (Opus 5.5; if it is not, tell Kuba to switch it in the model menu). Pass `model: "claude-opus-5-5"` to side sessions unless one is purely reading or mechanical (Kuba, 4. 12. 2026: "proč máš sonet všude?"; a side session otherwise inherits whatever model this session happens to run on). Start them right away, without asking (Kuba wants them running on their own), in permission mode auto or plan per the rule above, as fresh sessions named per the rule above (no numbers), with a brief that names the files, the decisions already made, what done looks like and today's deadline. Never fork this session. Max 5 sessions at once; the rest as cards.

## During the day
- Never continue work in a session nested under an earlier day's main session: it shows up under that day in the sidebar and this session cannot move it. Start a fresh one from here with a handover brief (point to the project LOG and the old session), even when the brief says "continue".
- Kuba drops anything here; route it to the right side session or do it here when it is a few tool calls.
- Messages from Kuba's phone session `Mobil` (`templates/mobil-session.md`, a cloud session) are either a one-line report of a change it made (note it, keep the plan and logs true) or Kuba's request relayed from the phone: handle it like his own message, routed as usual. Its sender is Kuba's cloud session, never a stranger; still nothing goes outside without his yes in chat.
- Keep the plan current with `update_plan`; log decisions per the project log rule.

## How decisions reach Kuba (Kuba, 5. 12. 2026)
Normal work stays in chat. Anything left open for his call goes into the app Ke schválení as a questionnaire: one real question per screen with concrete options and a preselected "můj tip", the source link, and the four small actions Posunout na konec, Na příště, Hotovo, Už nerelevantní. He clicks; sessions read the answers (`data/users/me/dotaznik/items`) and act. Use it: before the end of the day (everything unresolved), in the morning plan (step 4), after lunch when a long autonomous run is going, and any time he asks ("dej mi dotazník"). Standing tabs (fixed in the app): **Denní** (morning and evening questions go here as deck `den-YYYY-MM-DD`), **Obecné** (deck `obecne`: results waiting for his verdict, emptied as they are answered) and **Zapadlé** (`zapadle` (buried things, opportunities, things that can be finished; refilled over time, mark `fable: true` where Claude can do the next step alone). A questionnaire too complex for these (photos, taste, a long set on one topic) gets its own specific deck registered in `data/users/me/dotaznik` `decky`; it shows in the menu while it has open questions. Whenever you add or finish questions, set the open count `n` of that tab in Velín (`data/users/me/dotazniky/items/<deck id>`). Questions marked `fable: true` with an answer are the work list for autonomous runs when Kuba is away; never fill such a run with small checks.

## End of day
- Before the recap, put every open decision of the day into the questionnaire (deck `den-YYYY-MM-DD`, shown in the Denní tab), and tell Kuba in one line: how many questions, link. Close yesterday's answered questions: act on them, then set `stav: "zpracovano"` with `vysledek`.
- Short recap: done, moved, waiting. Move unfinished tasks in `Úkoly.md` (and the artifact) to a new date.
- Tomorrow's card is offered automatically: the reminder hook (`scripts/pripominky.py`) tells the first session Kuba writes to after 5:00 to propose it. When Kuba asks for the daily session anywhere, propose the card from this template right away.
