# Rutiny

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Plánované úlohy (scheduled tasks) jako verzované prompty. Repo drží zadání, plán spouští claude.ai nebo Claude Code. Když se prompt změní tady, je potřeba ho přepsat i v plánované úloze.

## Formát souboru `routines/<nazev>.md`
```
---
nazev: <jak se úloha jmenuje v plánovači>
kdy: <např. út 8:41, Europe/Prague>
kde: <claude.ai scheduled task / Claude Code projekt>
vstup: <co čte>
vystup: <kam zapisuje>
stav: aktivní | pozastaveno | test
---
<celý prompt>
```

## Běží v Claude Code na Macu (prompt mimo repo, v `~/.claude/scheduled-tasks/<id>/SKILL.md`)

Každá úloha na konci zapíše lísteček `<workspace>/.claude/routine-status/<id>` (`RRRR-MM-DD HH:MM OK|FAILED|BLOCKED <věta>`); hlídač při startu session ohlásí selhání a každou denní úlohu (Kdy začíná „denně“), jejíž lísteček je starší než 2 dny. Dlouhé běhy vedou stav podle `templates/stav-behu.md`.
| Úloha | Kdy | Co dělá |
|---|---|---|
| denni-session-rano | denně 7:30 (spouští kolem 7:42) | ranní kontrola: připraví den, založí měsíční sekci v sidebaru a dá Kubovi prompt na hlavní session „[Den] DD/MM/YY“ do ní (plánovaný běh nejde přesunout do sekce ani zakládat sessions), podle templates/denni-session.md (není v kopii); model z výchozího nastavení (Opus) |
| ranni-prehled | denně 6:30 | fronta ranní přehled, karty z úkolů, novinky, učení; sync úkolů git a artefakt, Top 5 |
| ranni-prehled | denně 12:30 a 18:30 | fronta ranní přehled a srovnání karet se stavem úkolů |
| vecerni-spravce | denně 22:41 | log dne, souvislosti napříč repy, drobný úklid knowledge, logy projektů, v pondělí a čtvrtek review pravidel, v neděli jedna novinka k vyzkoušení; zadání `routines/vecerni-spravce.md` |
| tydenni-dmarc-kontrola | po 9:00 | reporty DMARC pro (osobní web) ze štítku DMARC v Gmailu, ozve se jen při selhání nebo chybějících reportech, jen čte; zadání routines/tydenni-dmarc-kontrola.md (není v kopii) |
| strycek-zalozky | čt 18:33 | záložky a lajky z X a IG vestavěným prohlížečem do `knowledge/vypisky/`; zadání `routines/strycek-zalozky.md` |
| tydenni-export-sdilene | pá 15:00 | sdílená kopie kuba-claude: novinky týdne, export, nezávislá kontrola, push; zadání routines/tydenni-export.md (není v kopii) |


Nová plánovaná úloha dostane řádek sem, jinak ji scripts/check-registry.sh (není v kopii) nahlásí.

## Běží na claude.ai (stav k 13. 12. 2026; aktuální seznam s dalším během je prace/claude-inventar.md (není v kopii), obnovuje ho večerní správce)
| Úloha | Kdy | Role |
|---|---|---|
| Reklamní radar a týdenní poznatky do vault inboxu | út 20:37 | strýček: oborové novinky; seznam zdrojů je nově `routines/radar-zdroje.md`, prompt úlohy zatím čte kopii v projektu Second brain |
| Týdenní radar: toolkit, Anthropic, Figma, Obsidian, design | pá 7:53 | strýček: novinky nástrojů |
| Vault inbox do kuba-claude | ne 19:37 | prompt jen odkazuje na `routines/inbox-do-gitu.md` v repu, oprava v gitu tedy platí sama |
| Inbox úklid a check-in (2x denně) | po až pá 7:54 a 15:54 | úklid inboxu, obsahuje i check-in |
| Týdenní souhrn a review (neděle večer) | ne 21:26 | týdenní review |
| Claude Max reminder | 15. v měsíci 8:42 | připomínka předplatného |

Vypnuté: „Bookmarks a likes z X a IG“ (28. 11. 2026, nahradila ji úloha strycek-zalozky na Macu), „Vault inbox: třídění do Obsidianu“ (28. 11. 2026, duplicita s „Vault inbox do kuba-claude“), „limit pokus“. „kreativní agentura: co je nového“ (strýček, radar kampaní) v inventáři 13. 12. chybí, asi smazaná.


## Postavy (jak tomu říká Kuba)
- **Hlídač**: scripts/check-registry.sh (není v kopii) na začátku každé session. Jen kontroluje rozcestník, levně, bez AI.
- **Uklízeč**: `scripts/autosync.sh` na konci session. Uloží a odešle, nic nevylepšuje.
- **Večerní správce**: `vecerni-spravce`. Zapíše den do logu, hledá souvislosti, drobně uklízí a vylepšuje.
- **Strýček**: rutiny, které chodí ven (novinky v ranní přehled, reklamní radar, kreativní agentura co je nového, sběr záložek). Nosí nové hračky do ranní přehled a do `knowledge/vypisky`.

## K převedení (zatím běží mimo repo)
Vault inbox rutina, týdenní review (bookmarky nahradil strýček, dashboard rozvoje převeden 1. 12.). Převést až při další úpravě každé z nich, ne najednou.
