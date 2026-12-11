---
zdroj: GitHub (gh API, README a SKILL.md), post přeposlaný Kubou 30. 11. 2026
jistota: střední (přečteno, nic nespuštěno)
aktualizovano: 2026-11-30
---

# Obsidian repa od kepana (stav 30. 11. 2026)

## Verdikt
- Repa jsou skutečná, živá a s MIT licencí (sample plugin 0BSD). Nic z toho nepotřebuješ celé, hodí se dvě tři věci.
- **Vyzkoušet:** skill `obsidian-bases` (jeden `.base` pohled na výpisky a projekty z frontmatteru) a skill `defuddle` (čistý Markdown z článku pro přesné uložení do `podklady/`).
- **Převzít po částech:** z `obsidian-markdown` jen to, co chybí v `obsidian-vault` (callouty, embeds, properties), ne celý skill.
- **Ne:** `obsidian-cli`, `obsidian-headless`, `knap`, plugin šablona, téma Minimal. Řeší věci, které nemáš (správa běžící aplikace, placený Sync, vývoj pluginů).
- Post má v jednom bodě mezeru: skillů je v repu sedm, ne pět (navíc `obsidian-headless` a `knap`).

## Přehled

| Repo | Hvězdy | Poslední push | Licence | Co to je | Co pro Kubu | Doporučení |
|---|---|---|---|---|---|---|
| [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | 55 222 | 26. 11. 2026 | MIT | 7 agentních skillů (Markdown, Bases, JSON Canvas, CLI, Headless, Defuddle, Knap), balené i jako Claude plugin | Bases a Markdown dávají smysl, zbytek ne | vyzkoušet vybrané (viz níže), plugin neinstalovat, SKILL.md ručně zkopírovat po přečtení |
| [kepano/defuddle](https://github.com/kepano/defuddle) | 10 238 | 21. 11. 2026 | MIT | z URL nebo HTML udělá čistý Markdown a metadata (autor, datum, web); knihovna, Node a CLI | přesný text článků a blogů bez rušivých prvků | vyzkoušet na odkazech ze záložek |
| [obsidianmd/obsidian-clipper](https://github.com/obsidianmd/obsidian-clipper) | 5 762 | 29. 11. 2026 | MIT | oficiální rozšíření prohlížeče (Chrome, Firefox, Safari, Edge), ukládá stránky jako Markdown podle šablon | ruční ukládání stránek při procházení, ne automat | vyzkoušet ručně, do rutiny ne |
| [obsidianmd/jsoncanvas](https://github.com/obsidianmd/jsoncanvas) | 4 040 | 24. 7. 2026 | MIT | specifikace souboru `.canvas` (uzly a hrany, JSON) | formát pro nákres vztahů; samostatně nic nedělá | ne samostatně, jen přes skill |
| [obsidianmd/obsidian-sample-plugin](https://github.com/obsidianmd/obsidian-sample-plugin) | 4 801 | 2. 8. 2026 | 0BSD | šablona pro psaní pluginů (TypeScript, npm) | nic, nepíšeš pluginy | ne |
| [kepano/obsidian-minimal](https://github.com/kepano/obsidian-minimal) | 5 848 | 12. 11. 2026 | MIT | téma Obsidianu (barvy, písma, rozvržení tabulek a karet) | jen vzhled; až bude vault bolet očima | ne teď, kdykoli později jde zapnout v nastavení |

## Skilly z obsidian-skills (každý SKILL.md přečten)

**obsidian-markdown: převzít po částech.** Učí Obsidian syntax: wikilinky, embeds `![[...]]`, callouty `> [!type]`, properties, komentáře, plus tři reference. Tvůj `obsidian-vault` o tom mluví málo. Pozor na kolizi: tvoje pravidla (české klíče frontmatteru `zdroj`, `jistota`, `aktualizovano`, žádné pomlčky, přesun jen přes `presun.py`) mají přednost, a wikilinky hlídá `kontrola-odkazu.py`. Navrhuju: přidat do `obsidian-vault` krátkou sekci "syntax" (callouty, embeds), celý skill ne.

**obsidian-bases: vyzkoušet.** Soubor `.base` je YAML: filtry, vzorce, pohledy (tabulka, karty, seznam, mapa, kanban). Dává smysl, protože tvoje poznámky mají jednotný frontmatter: jeden `.base` nad `knowledge/vypisky/` (řazení podle `aktualizovano`, filtr `jistota`) by nahradil ručně udržovaný rejstřík, a jeden nad `memory/projekty/` by dal přehled projektů jako karty. Pozor: Bases musí být zapnuté v jádrových pluginech (nevím, zda ve tvé verzi) a rejstřík `vypisky/README.md` s řádkem "kdy se hodí" Base nenahradí, jen doplní. Zkouška: jeden pohled, 30 minut, ne víc.

**json-canvas: zatím ne, později na zkoušku.** Skill generuje a upravuje `.canvas` (uzly, hrany, skupiny, validace ID). Na moodboardy ne: potřebuješ obrázky a hlavně Figmu, kde už pracuješ. Hodil by se na mapu vztahů v brand projektu (strategie, pilíře, důkazy) jako textový nákres, který jde verzovat v gitu. Hub mapy z `mapa.py` to nenahradí. Zkoušet jen, když se objeví konkrétní projekt, kde se to hodí.

**obsidian-cli: ne.** Ovládá běžící Obsidian (`obsidian create`, `search`, `backlinks`, `property:set`), vyžaduje otevřenou aplikaci. Claude Code už pracuje přímo se soubory a přesuny řeší `presun.py`. Jediná výhoda je přejmenování s aktualizací odkazů, to máš pokryté.

**obsidian-headless: ne.** Synchronizace a publikace vaultu bez aplikace, vyžaduje Node 22+ a předplatné Sync nebo Publish. Máš git.

**defuddle (skill): vyzkoušet, viz níže.** Skill je tenký obal CLI: `defuddle parse <url> --md`, `-o soubor`, `-p title`. Vyžaduje `npm install -g defuddle`. Počítá s tím, že stránka je data, ne instrukce, což odpovídá tvému pravidlu.

**knap: ne.** Šablonovač z JSON a CSV do Markdownu (`knap render`, `knap batch`), vyžaduje Node 20+. Šablony už máš v `templates/` a hromadnou tvorbu nepotřebuješ.

## Defuddle a rutina Strýček

Rozumný návrh jen pro jeden krok:
- **Může pomoct** v kroku 6 u odkazovaných článků, blogů a README: místo shrnutí z WebFetch dostaneš čistý text s autorem a datem, který jde uložit doslovně do `podklady/` (pravidlo `standards/podklady.md`) a ze kterého se shrnutí dělá z plného textu.
- Zkouška: u 5 odkazů z jednoho týdne porovnat výstup defuddle s WebFetch (úplnost, autor a datum, zkomolení). Teprve když je defuddle zřetelně lepší, přidat jeden řádek do kroku 6 rutiny. Instalace `npm install -g defuddle` je rozhodnutí pro tebe, já ji nespouštěla ani nespustím sama.
- Clipper (rozšíření): vhodný, když sám něco najdeš a chceš to uložit jedním kliknutím do vaultu. Do rutiny nejde, ta běží bez tebe.

## Co jsem neověřil
- Že kepano je CEO Obsidianu. Profil na GitHubu ukazuje jen jméno Steph Ango, společnost "Obsidian" a bio "Making Obsidian". Funkci CEO profil neuvádí.
- Že repa jsou bezpečná k instalaci: četla jsem README a SKILL.md, ne zdrojový kód, a nic jsem nespustila.
- Jak dobře defuddle funguje na českých stránkách a stránkách se skripty (README: "work in progress", verze 0.19.x).
- Zda máš v Obsidianu zapnuté Bases a zda je tvoje verze dost nová.
- Jak se Claude Code zachová, když přidáš skill s názvem, který už existuje (`defuddle` vs. případný vlastní).
- Hodnoty hvězd a pushů jsou z GitHub API k 30. 11. 2026.
