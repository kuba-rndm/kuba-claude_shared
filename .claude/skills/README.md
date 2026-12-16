# Skilly

Kubovy vlastní skilly. Master je tohle repo; Claude Code je načítá přes symlinky v `~/.claude/skills/` (platí v každé session na Macu).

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
| making-presentations | jakákoli prezentace: čtenář a argument, osnova s rozhodnutím na slide, srovnatelné koncepty, test škrtů, layouty, skript `kontrola-slidu.py` na hygienu, laťka vkusu (hodnocení čerstvým agentem), protokol kol komentářů, pipeline Slides a export; podklady `knowledge/remeslo/prezentace-podklady.md` |
| building-offer-decks | nabídka nebo návrh jako HTML deck z potvrzených čísel: stálé a strukturované slidy, sloty, kontrola náhledu, čerství recenzenti |
| drawing-isometric-illustrations | izometrie budov a objektů ze scény (JSON → SVG), stěny hlídá geom3d, charakter domu z fotek |
| looking-up-cadastre | půdorys budovy z RÚIAN, vlastník, památková ochrana; veřejné registry ČÚZK |
| measuring-from-images | rozměry z fotek, dronu, satelitu a skic: dva odhady, úroveň přesnosti, stop při nesouladu |
| modeling-sun-and-yield | poloha slunce, celoroční stín od překážek, výroba FVE z PVGIS |
| packing-modules-on-area | kolik modulů (panelů) se vejde na plochu se zónami, obě orientace, kandidáti k posouzení |


## Nový klient: co kdy
- Balík pro claude.ai projekt (instrukce, knowledgebase, ocenění): skill `zakladani-projektu`.
- Git repo klienta: `workflows/novy-klient.md`.
- První schůzka (příprava, otázky, co zapsat): `workflows/kickoff.md`.
- Zápisy ze schůzek, log, další kroky: skill `running-projects`.

## Jeden zdroj pravdy
- **Master je tohle repo.** Změnu skillu udělej tady (ideálně přes `making-skills`), commitni.
- Claude Code čte skilly odsud přes symlink `~/.claude/skills/<název>` → `.claude/skills/<název>`. Nový skill: `ln -s .claude/skills/<název> ~/.claude/skills/<název>`, jinak se mimo repo nenačte.
- Na claude.ai se nic nenahrává a nedělají se `.skill` balíčky: stejnojmenná kopie v účtu se načte vedle repa a rozjede se s masterem.

## Mimo repo (`~/.claude/skills/`, cizí skilly)
| Skill | K čemu | Kdy vyhrává repo |
|---|---|---|
| ui-ux-pro-max | databáze UI stylů, palet, fontových párů a stacků pro webové a appkové UI | před každou webovou stránkou, landingem nebo dashboardem jde první `designing-visuals` (registr, pre-flight); ui-ux-pro-max jen jako katalog podnětů |
| nano-banana | generování a úprava obrázků přes Gemini CLI (rozšíření nanobanana) | prompt píše `nano-banana-prompting`, tenhle skill jen spouští generování |
| remotion-best-practices | pravidla pro video v Reactu (Remotion) | vizuální směr a motion z `designing-visuals`, prompty pro AI video z `ai-video-prompting` |
| first-reader | simulovaní beta čtenáři: kde přestanou číst, co si zapamatují |
