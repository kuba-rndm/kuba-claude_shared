# Nový klient: založení repa (do 30 minut)

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

První schůzka s klientem (příprava, otázky, co zapsat): `kickoff.md`. Bez repa jdou její výstupy do `prace/<klient>/`, dokud tohle repo nevznikne.

1. Kuba na GitHubu založí prázdné privátní repo `client-<název>` a povolí k němu přístup Claude GitHub App.
2. V Claude Code session s `kuba-claude` a novým repem: zkopíruj `templates/client-repo/` (včetně skrytých `.gitignore` a `.claude`) do nového repa a vyplň `CLAUDE.md` (název, typ zakázky, fáze, decider).
3. Podklady: podle `standards/podklady.md`. Hlavní textové podklady (kontext, zadání, kotlík, research) jako snímek do `podklady/` (interní do `prace/<klient>/podklady/`), interaktivní a binární věci jen odkazem, všechno v soupisu `podklady/README.md`. Knowledgebase claude.ai projektu přenese prompt `templates/prompts/export-podkladu.md`.
4. Přenos z chatu nebo jiného projektu: prompt `templates/prenos-z-konverzace.md`, výstup rozdělit do souborů.
5. Řádek do `memory/projekty.md`: do Projekty i do tabulky Repozitáře (s tím, kdo repo vidí). Když se bude sdílet s klientem, složka `prace/<klient>/` pro interní věci. Celý seznam míst: `workflows/zmena-struktury.md`.
6. První commit: "Set up client repo". Push hned.

Pozor (`standards/penize-v-projektech.md`): Kubovy ceny, sazby a hodiny patří jen do `prace/<klient>/docs/ceny.md`; ceníky klienta, schválený rozpočet a výkazy práce do klientského repa; smlouvy (i citlivé) do `prace/<klient>/smlouvy/` (ke každé zápis v `prace/<klient>/smlouvy/README.md`). Do klientského repa nepatří Kubovy ceny, smlouvy ani osobní údaje lidí. Hesla do žádného repa.
