# Rutiny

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

Každá úloha na konci zapíše lísteček `~/ja/git/.claude/routine-status/<id>` (`RRRR-MM-DD HH:MM OK|FAILED|BLOCKED <věta>`); hlídač při startu session ohlásí selhání a správce, který 2 dny nezapsal. Dlouhé běhy vedou stav podle `templates/stav-behu.md`.
| Úloha | Kdy | Co dělá |
|---|---|---|
| denni-session-rano | denně 7:30 (spouští kolem 7:42) | ranní kontrola: připraví den, založí týdenní sekci v sidebaru a dá Kubovi prompt na hlavní session „[Den] DD/MM/YY - #1“ do ní (plánovaný běh nejde přesunout do sekce ani zakládat sessions), podle `templates/denni-session.md`; model z výchozího nastavení (Opus) |
| kubova-herna-rano | denně 6:30 | fronta herny, karty z úkolů, novinky, učení; sync úkolů git a artefakt, Top 5 |
| kubova-herna-sync | denně 12:30 a 18:30 | fronta herny a srovnání karet se stavem úkolů |
| tydenni-export (neaktivní, čeká na ano ke sdílení) | pá odpoledne | sdílená kopie kuba-claude: novinky týdne, export, nezávislá kontrola, push; zadání `routines/tydenni-export.md` |
| strycek-zalozky | čt 18:33 | záložky a lajky z X a IG vestavěným prohlížečem do `knowledge/vypisky/`; zadání `routines/strycek-zalozky.md` |
| pripominka-zaloha-na-disk-2026-11-30 | jednorázově po 30. 11. 2026 20:00 | připomínka zálohy na externí disk (soubory z Koše, staré Stažené), nic nemaže ani nepřesouvá |
| vecerni-spravce | denně 22:41 | log dne, souvislosti napříč repy, drobný úklid knowledge, logy projektů, v neděli jedna novinka k vyzkoušení; zadání `routines/vecerni-spravce.md` |

Nová plánovaná úloha dostane řádek sem, jinak ji `scripts/check-registry.sh` nahlásí.

## Běží na claude.ai (snímek 24. 11. 2026, zdroj `knowledge/claude-workflow/Claude setup.md`)
| Úloha | Kdy | Role |
|---|---|---|
| Reklamní radar a týdenní poznatky do vault inboxu | út 20:37 | strýček: oborové novinky; seznam zdrojů je nově `routines/radar-zdroje.md`, prompt úlohy zatím čte kopii v projektu Second brain |
| Dashboard rozvoje: noční aktualizace dat | denně 23:47 | funguje (asi 5 min, 9 datasetů, log v projektu); zadání `dashboard-rozvoje.md` (1. 12.: čte osobni a kuba-claude/knowledge místo starého vaultu); složky a prompt se mění jen v nastavení úlohy v appce, API je ignoruje |
| Vault inbox: třídění do Obsidianu | st 11:23 | VYPNUTO 28. 11. 2026: duplicita s „Vault inbox do kuba-claude“, psala do staré složky vaultu |
| Vault inbox do kuba-claude | ne 19:37 | prompt jen odkazuje na `routines/inbox-do-gitu.md` v repu, oprava v gitu tedy platí sama |
| kreativní agentura: co je nového | týdně | strýček: radar kampaní, designu, socialu |
| Bookmarks a likes z X a IG | čt 18:33 | strýček: záložky; v cloudu nemá prohlížeč a vždy skončí za 13 s; nahrazená úlohou na Macu strycek-zalozky (26. 11.), cloudovou vypnout (Kuba) |

Úplný a denně obnovovaný seznam všech rutin a artefaktů: `prace/claude-inventar.md`. Další na claude.ai: Inbox úklid a check-in (2× denně v pracovní dny, obsahuje i check-in), Claude Max reminder (15. v měsíci), Týdenní radar (pá 7:53), Týdenní souhrn a review (ne 21:26). Vypnuto 28. 11. 2026: „Bookmarks a likes z X a IG“ (duplicita s `strycek-zalozky` na Macu ve stejný čas, v cloudu nemá prohlížeč). K vypnutí Kubou: „Denní check-in (pracovní dny)“ 14:52, duplicita s check-inem v Inbox úklidu (15:54).

## Postavy (jak tomu říká Kuba)
- **Hlídač**: `scripts/check-registry.sh` na začátku každé session. Jen kontroluje rozcestník, levně, bez AI.
- **Uklízeč**: `scripts/autosync.sh` na konci session. Uloží a odešle, nic nevylepšuje.
- **Večerní správce**: `vecerni-spravce`. Zapíše den do logu, hledá souvislosti, drobně uklízí a vylepšuje.
- **Strýček**: rutiny, které chodí ven (novinky v herně, reklamní radar, kreativní agentura co je nového, sběr záložek). Nosí nové hračky do herny a do `knowledge/vypisky`.

## K převedení (zatím běží mimo repo)
Vault inbox rutina, týdenní review (bookmarky nahradil strýček, dashboard rozvoje převeden 1. 12.). Převést až při další úpravě každé z nich, ne najednou.
