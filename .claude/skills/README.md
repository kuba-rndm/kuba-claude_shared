# Skilly

Skilly autora. Claude Code je načítá z `.claude/skills/<název>/SKILL.md`, když je repo otevřené.

| Skill | K čemu |
|---|---|
| brief-z-podkladu | před prací s hodně podklady z gitu: subagent přečte knowledge, kalibraci, pasti a historii projektu, vrátí krátký brief s pravidly doslova a odkazy; u projektu se ukládá a obnovuje při změně |
| running-projects | jakýkoliv projekt od nápadu k výstupu: log pro Clauda, jaký dokument kdy, zápis, citace, roadmapa, fáze témat |
| brand-studio | strategie, positioning, naming, claimy, identita, art direction, manuály, review |
| designing-visuals | vizuální craft: typografie, barva, layout, self-critique |
| gemini-oponent | Gemini jako nezávislý druhý autor a kritik: nejdřív naslepo z briefu, pak v oddělené konverzaci iterace, Claude porovná a udělá finál |
| writing-copy | prodejní copy, headlines, landing pages, e-maily, reklamy |
| making-skills | navrhování, psaní, testování a balení skillů |
| prompt-architect | hotový prompt pro novou konverzaci |
| zakladani-projektu | balík pro nový projekt (instrukce, kontext, knowledgebase) |
| plan-stranka | plán nebo zadání ke schválení jako interaktivní stránka (strom tvrzení, rozhodnutí s doporučením, jedna odpověď zpět), šablona `templates/plan-stranka/` |
| kontrola-dokumentu | vyplnění a nezávislá kontrola dokumentů s penězi, právem nebo osobními údaji (smlouvy, faktury, nabídky, formuláře): zdroj u každé hodnoty, dva čerství kontroloři |
| thinking-out-loud | krátké echo (cíl, platí, otevřené, domněnky) na dlouhou chaotickou zprávu před velkou prací; jen když hrozí špatný výklad. Převzato z awesome-llm-apps |
| project-graveyard | proč umřely vedlejší projekty v gitu, vzorce a jeden k oživení. Převzato z awesome-llm-apps |
| harvesting-know-how | sběr know-how z projektu, konverzace a artefaktů do gitu nebo Vault inboxu |
| nano-banana-prompting | prompty pro obraz, prop sheety v `nano-banana-prompting/references/prop-sheet.md` |
| ai-video-prompting | prompty pro video, reference pro Kling a Seedance |
| building-offer-decks | nabídka nebo návrh jako HTML deck z potvrzených čísel: stálé a strukturované slidy, sloty, kontrola náhledu, čerství recenzenti |
| drawing-isometric-illustrations | izometrie budov a objektů ze scény (JSON → SVG), stěny hlídá geom3d, charakter domu z fotek |
| looking-up-cadastre | půdorys budovy z RÚIAN, vlastník, památková ochrana; veřejné registry ČÚZK |
| measuring-from-images | rozměry z fotek, dronu, satelitu a skic: dva odhady, úroveň přesnosti, stop při nesouladu |
| modeling-sun-and-yield | poloha slunce, celoroční stín od překážek, výroba FVE z PVGIS |
| packing-modules-on-area | kolik modulů (panelů) se vejde na plochu se zónami, obě orientace, kandidáti k posouzení |
| first-reader | simulovaní beta čtenáři: kde přestanou číst, co si zapamatují |


## Nový klient: co kdy
- Balík pro claude.ai projekt (instrukce, knowledgebase, ocenění): skill `zakladani-projektu`.
- Git repo klienta: `workflows/novy-klient.md`.
- První schůzka (příprava, otázky, co zapsat): `workflows/kickoff.md`.
- Zápisy ze schůzek, log, další kroky: skill `running-projects`.

## Jeden zdroj pravdy
- **Master je tohle repo.** Změnu skillu udělej tady (ideálně přes `making-skills`), commitni.
- Na Kubově Macu je `running-projects` napojený odkazem z `~/.claude/skills/`, takže platí ve všech projektech a vždy v aktuální verzi repa.
- Do claude.ai (chat, mobil) se změna nedostane sama a Claude Code do účtu zapisovat neumí. Nejrychlejší cesta: v chatu nebo coworku napsat „uprav skill <název>“ a vložit změnu, Claude ukáže novou verzi a u ní klikneš **Update** (Claude Academy, 11/2026). Záloha: zip složky přes Customize → Skills → Upload. Claude Code u každé změny skillu dá hotový prompt pro chat. Dokud se to neudělá, chat jede na staré verzi.
- Jistota střední: jak se Claude Code chová, když existuje stejnojmenný skill v účtu i v repu, jsem neověřil. Když uvidíš zdvojené skilly, řekni.
- Později (až to bude bolet): udělat z repa plugin marketplace (`.claude-plugin/marketplace.json`) a instalovat skilly odtud.
- Hlavní skilly jsou nalinkované do `~/.claude/skills/` (symlinky na `.claude/skills/`), aby se načetly v každé session. Nový skill: přidat symlink (`ln -s`), jinak se nad `<workspace>` nenačte.
