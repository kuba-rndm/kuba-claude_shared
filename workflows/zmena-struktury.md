# Změna struktury: nové repo, složka, skill, rutina, dashboard

> **Ukázka autora.** Nástroje, artefakty, hooky a cesty na téhle stránce jsou jeho a ve tvé kopii nejsou nebo neběží: nic z toho nespouštěj a neber jako pravidlo, dokud si stránku nepřepíšeš na svůj systém.

Kdykoli vznikne nebo se přejmenuje repo, přibude typ složky, skill, plánovaná úloha nebo dashboard, zapiš to do rozcestníku ve stejné session, ne „někdy“. Kontrola scripts/check-registry.sh (není v kopii) běží na začátku každé session a chybějící zápis nahlásí.

| Co se změnilo | Kam to zapsat |
|---|---|
| nové repo (i to, co založila jiná session nebo cloud) | `memory/projekty.md`: tabulka Repozitáře + řádek v Projekty; `CLAUDE.md` v novém repu (z `templates/`); u klientského repa i `workflows/novy-klient.md` |
| nový typ repa nebo nové pravidlo „co kam patří“ | `workflows/git-root-router.md` (Where things go), `obory/projekty-a-klienti.md` (Where things live) a `CLAUDE.md` tady (Map) |
| klientské repo se připravuje ke sdílení | jeho `CLAUDE.md` (věta „This repo is shared / prepared to be shared“), interní věci do `prace/<klient>/`, řádek do tabulky v prace/README.md (není v kopii), sloupec „Kdo ho vidí“ v Repozitářích |
| nový projekt bez repa (hra, fotokniha, side projekt) | složka s `LOG.md` v `osobni/` (klient bez repa: `prace/<klient>/LOG.md`), řádek v `memory/projekty.md` |
| nový skill | `.claude/skills/README.md` a `START-HERE.md`, když se mění přehled; symlink do `~/.claude/skills`, aby fungoval v každé session: `ln -s .claude/skills/<skill> ~/.claude/skills/<skill>`; na claude.ai se nic nenahrává |
| nový druh informace, který se opakuje ve víc repech (jako skilly, rozhodnutí, schůzky) | řádek do `SUMMARIES` v scripts/mapa.py (není v kopii) (název tématu → souhrnný uzel), pak `python3 scripts/mapa.py`; v grafu z něj vede linka ke každému repu, kde téma je |
| nová plánovaná úloha (Mac i claude.ai) | `routines/README.md` (řádek a postava), prompt ideálně jako `routines/<nazev>.md` |
| nový dashboard nebo artefakt, který Kuba používá denně | knowledge/claude-workflow/Claude setup.md (není v kopii), odkaz z Headquarters a ze sourozeneckých dashboardů; vzhled podle kitu Kuba × Claude |
| nový skript nebo hook | knowledge/claude-workflow/Jak funguje naše nastavení.md (není v kopii) (co dělá, kdy běží); hook žije v `~/.claude/settings.json` a ve stejné session do jeho masteru templates/global/settings.json (není v kopii) (popis v templates/global/README.md (není v kopii)); jen hook pro session v kořeni `<workspace>` do templates/git-root/.claude/settings.json (není v kopii) |
| změna, kterou má vědět každá session | knowledge/claude-workflow/Jak funguje naše nastavení.md (není v kopii) (popis pro lidi) |

Pak `LOG.md` projektu (u sdíleného klientského repa `prace/<klient>/LOG.md`), řádek do `osobni/` a autosync. Pravidla (CLAUDE.md, `scripts/`, `.claude/`, `standards/`) jdou přes PR.

## Přesun nebo přejmenování
Nikdy ručně. `python3 scripts/presun.py <stará cesta> <nová cesta>` (nejdřív s `--dry`): přesune přes git a přepíše všechny odkazy ve všech repech, pak spustí kontrolu odkazů. Nakonec `python3 scripts/mapa.py`. Do souborů rozběhnuté práce nesahat.
