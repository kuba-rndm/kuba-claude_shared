---
nazev: Dashboard rozvoje: noční aktualizace dat
kdy: denně 23:47, Europe/Prague
kde: claude.ai rutina (Cowork úloha, trig_01TegosFvzYARaGNUqfawGwb) vázaná na Kubův Mac, připojené složky ~/ja/git/osobni a ~/ja/git/kuba-claude
vstup: seznam artefaktů, naplánované úlohy, osobni a kuba-claude/knowledge
vystup: datasety dashboardu Kuba × Claude: rozvoj ((soukromý artefakt)), log claude/dashboard-log.md v projektu Second brain
stav: aktivní; 1. 12. 2026 krok 3 přepnut ze starého vaultu na git. Prompt na claude.ai je kopie tohohle souboru: při změně ho tam přepiš.
---
You refresh the data of Kuba's dashboard "Kuba × Claude: rozvoj" (Dashboard-type artifact, slug 4dcf110c-e1af-4d1f-98a9-7e09b91962e2, (soukromý artefakt)). Data only: NEVER edit files/index.html, files/app.js, dash/meta or any page code. Never delete datasets. No push notifications, no email, nothing sent outside. Do not use em or en dashes in any text you write.

Tools: load with ToolSearch in one call: mcp__claude-artifacts__list_artifacts, mcp__claude-artifacts__upload_asset, mcp__claude-artifacts__read_asset, mcp__claude-artifacts__db_get, mcp__claude-artifacts__db_list, mcp__claude-artifacts__db_write, mcp__claude-code-remote__list_triggers, mcp__remote-devices__device_bash, mcp__remote-devices__get_device_info. Work in /home/claude/dashrefresh (python3 for transforms). Today = the run date in Europe/Prague.

Step 0. db_list collection "datasets" on the slug. Read the current documents and their versions; keep each dataset's title/description, change only source.url, source.name, updated {at, by: "Claude noční aktualizace"} and edit {via: "claude", at}. Read the previous file of any dataset you update with read_asset (id = the part after /_blob/ in source.url) and keep its field names EXACTLY.

Step 1. Artifacts. list_artifacts limit 200 (page with cursor until done; skip soft_deleted). Assign "projekt" from title with these regex rules, first match wins (else "Second brain"; titles containing "kreativní profil" stay "Second brain"):
Assign "stav" (lowercase title tl), first match wins:
"explorace": explor|ilustrace|vizuály|layout|identita test|logo velké|swatch|designs|icons|prototype|3 cesty|tři směry|8 explorací|redesign ;
"finální": nabídka|case study|brand essentials|brand manual 1\.0|spolupráce|sada nabídek|cenová logika|jádro značky|design system|brand kit|finance|plán na 30|případová studie|fve na |pitch|koncept značky|6 přístupů|manifesto|final|1\.0, or type Design System or Dashboard (but "Brand kit vs Figma" is "pracovní") ;
"podklad": plánek|montáž|karta ; else "pracovní". If two artifacts share the exact same title and both are "finální", the older one becomes "pracovní". (The page itself merges "explorace" and "test / varianta" into one group, keep both values in the data.)
Type = type_title or "HTML".
Write:
- soubory.json: [{slug, nazev, typ, projekt, stav, upraveno (updated_at as given), url}] -> dataset "soubory".
- hodiny.json: [{slug, title, type, updated_local (ISO with Prague offset), hodina (int), den_tydne ("po","út","st","čt","pá","so","ne"), oblast (= projekt; but "Vlastní projekty" -> "Vlastní")}] -> dataset "hodiny".
- artefakty.json: [{den (local YYYY-MM-DD), tyden (Monday YYYY-MM-DD), typ, oblast (same as hodiny), nazev}] -> dataset "artefakty".

Step 1b. Derived from Step 1, update these too:
- zakazky.json: read the previous file; for each row set artefaktu = count of artifacts with that projekt and posledni = newest updated date (local YYYY-MM-DD) of that projekt. Keep every other field unchanged.
- modely.json [{model, uloh}]: count enabled scheduled tasks from list_triggers by model, human names like "Sonnet 5.5", "Opus 5.5", "Fable 5.2", "Haiku 5.5".

Step 2. Weekly series. tydny.json rows {tyden, zdroj, pocet} for the last 6 Mondays incl. this week, zdroj in exactly ["Artefakty","Soubory projektu","Poznámky ve vaultu","Konverzace v projektu"]. Read the previous tydny.json with read_asset and keep old values for any zdroj you cannot recompute. Artefakty from artefakty.json; Soubory projektu = project docs by created_at (Projects tool project_info, if available); Poznámky ve vaultu from Step 3 file mtimes; Konverzace v projektu: count via recent_chats if available.


Step 4. automatizace.json from list_triggers (enabled ones): [{uloha (name), rozvrh (human Czech, e.g. "po, st, pá 8:50"), posledni_beh (local YYYY-MM-DD of last_run.fired_at or ""), vysledek ("proběhl" / "selhal" / "čeká"), co_vzniklo (keep the previous text from the old file for tasks that already existed, else "")}].

Step 5. stav.json: read the previous file with read_asset and keep its fields; set dnes = today, posledni_aktualizace = now ISO, inbox_nezpracovano = number of project docs named claude/inbox-*.md or claude/radar-*.md newer than the newest claude/vault-prenos-*.md (keep old value if unknown). If the doc "Check-in a stav projektů" (Claude Docs, artifact 849be7f6-de15-465b-99e5-045121330444, section Denní check-in) shows a newer check-in date, use it for checkin_posledni.

Step 6. Datasets you do NOT recompute (agenti, posun, feedback, iterace, skilly, akce) stay untouched. upload_asset each new JSON (name = same file name) and db_write one "update" per dataset with ifVersion from Step 0: source {kind:"file", url:<new /_blob url>, name}, updated, edit. Max 50 ops, one call at a time.

Step 7. Append a short log (Czech, no dashes) to the project file claude/dashboard-log.md (project_read then project_write whole file; create if missing): date, which datasets updated, counts (artefakty, finální, vault poznámky, dny bez zápisu), anything skipped. Then a final line "Uloženo: dashboard X datasetů, projekt log / nic". Stay silent otherwise.
