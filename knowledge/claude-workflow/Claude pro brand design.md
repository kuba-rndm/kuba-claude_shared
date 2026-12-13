---
typ: znalost
tema: branding, AI workflow, design craft
zdroj: Grok PDF, NotebookLM (2×), Claude rešerše, brand-studio skill, emilkowalski/skills
jistota: u tvrzení v textu
datum: 2026-10-19
aktualizovano: 2026-10-19
---
# Claude pro brand design (verze 1.1)

Pracovní znalostní báze pro Clauda: jak používat Claude Design, Claude Code a navázané nástroje v brand designu. Syntéza čtyř podkladů (viz sekce 1) a ověření klíčových tvrzení proti oficiálním zdrojům.

Jistota: vysoká = oficiální dokumentace Anthropicu nebo ověřeno z víc nezávislých zdrojů. Střední = jeden seriózní zdroj nebo konzistentní praxe. Nízká = YouTube přepis, jeden praktik, neověřeno. **Nízké věci nikdy nepodávej Kubovi jako fakt.**

## 0 Jak tenhle soubor používat
- Při každém úkolu na brand identitu, design systém, prezentaci, landing page, logo nebo vizuál nejdřív sekce 3 až 6 a 14.
- Při startu nového brand projektu sekce 6 (fáze, prostředí, DESIGN.md) spolu se skillem brand-studio.
- U učebních úkolů (design craft) platí playbook 03: nejdřív Kubův pokus, Claude dává nápovědy, AI nedělá craft za něj. U zakázek normálně pomáhej.
- Nové tvrzení o nástrojích ověř, než ho doporučíš. Tahle oblast se mění po měsících.

## 1 Podklady a jak moc jim věřit
| Podklad | Původ | Jistota | Poznámka |
|---|---|---|---|
| Claude Code & Claude Design: Expert KB (PDF) | Grok, z X a GitHubu | střední | Nejlepší z cizích. Jádro sedí s oficiálními zdroji (ověřeno). Konkrétní GitHub skilly neověřeny. |
| Komplexní znalostní báze (CZ) | NotebookLM z YouTube videí | nízká | Užitečné nápady, ale zkomolené názvy a čísla bez zdroje. |
| Enterprise Design System Governance (EN) | NotebookLM, stejná videa | nízká | Tentýž obsah nafouknutý do korporátní prózy. Pro freelancera v identitě z 90 % irelevantní (CI/CD, Figma knihovny, týmy). Vymyšlená čísla ($2M, 100 h vs 3 h). |
| Jak pracovat s Claudem (rešerše) | Claude, oficiální zdroje | vysoká | Obecné principy, ne designové. Platí i tady (brief, ověření, čisté okno, paměť v souborech). |
| Ověřovací rešerše 15. 10. 2026 | support.claude.com, claude.com blog, GitHub, sekundární články | vysoká až střední | Viz sekce 15. |
| emilkowalski/skills (GitHub, MIT, 19. 10. 2026) | Emil Kowalski (Vercel, Linear), 15 skillů pro UI a motion | střední | Silná praxe, ne studie. 11 z 15 skillů je čistě kód (React, Expo, Swift). Převzaty jen principy (sekce 14) a skill animation-vocabulary. |

## 2 Co se opakuje napříč všemi (nejsilnější signál)
1. Bez design systému dostaneš průměr internetu (Inter, fialové gradienty, bento karty).
2. Systém = tvrdé hodnoty + **měkká pravidla sepsaná slovy**.
3. Nahrávat reálné soubory a hotové ukázky, ne popisy.
4. Explorovat široce, remixovat fragmenty, poslední míle ručně.
5. Začít jedním kusem (widget, obrazovka, slide), ne celou stránkou.
6. Audit po generování: brand, přístupnost, AI slop.
7. Paměť v souborech (design systém, DESIGN.md, skill), ne v konverzaci.

## 3 Claude Design: ověřená fakta (jistota vysoká)
- Plátno pro vizuální práci na claude.ai/design. Beta pro Pro, Max, Team, Enterprise. Na Team a Enterprise vypnuté, dokud ho admin nezapne.
- Nemá obrazový model. Není na generování obrázků ani na logo design. Správný postup: přinést existující logo a assety a Claude Design je skládá do layoutů.
- Výstupy jsou HTML: decky, landing pages, one-pagery do PDF, e-maily, animace, sociální vizuály, klikací prototypy. Každý artefakt má sdílitelný odkaz.
- Positioning: rané fáze (ideace, směry, buy-in), ne produkční software. Produkce = Claude Code.
- Propojení s Claude Code oběma směry: v Claude Code `/design` (vytvořit, upravit, synchronizovat design projekty), `/design-sync` stahuje design systém. Jistota u přesné syntaxe příkazů střední (primárně z blogu a sekundárních zdrojů).
- Funguje v něm web search a MCP konektory.
- Přímá editace na plátně (přesunout, smazat, text, velikost, barva) nestojí tokeny.
- Komentáře: klik na prvek a diktovat.

### Nastavení design systému (oficiální postup)
1. Na úvodní obrazovce "Set up design system": popis firmy, codebase, design soubory, obecné uploady.
2. Zdroje podle věrnosti: codebase nebo knihovna komponent (nejvyšší), živý web, Figma, decky a PDF, které už vypadají jako značka, jednotlivé assety (logo jako SVG/PNG, fonty).
3. Hotová landing page nebo web řekne o "feelu" značky víc než samotná paleta.
4. Claude projde systém po komponentách, schvaluje se "Looks good".
5. Validace: testovací projekt ("Create a landing page for [produkt]"). Když nesedí, přidat nebo vyměnit podklady a extrahovat znovu.
6. Přepínač "Published". Pak nové projekty v organizaci používají systém místo výchozího. Lze mít víc systémů (např. jeden na LinkedIn vizuály, jeden na newsletter).
7. Úpravy: v nastavení organizace "Open" u systému a pracovat s Claudem.

## 4 Nate Parrott: 10 best practices (autor Claude Design, blog 24. 7. 2026, jistota vysoká)
1. **Myslet před promptem.** Brief vymyslet mimo počítač (hlasovka na procházce, poznámky na gauči). Claude exekuuje vizi, nevymýšlí strategii.
2. **Říct, jak to má vypadat.** Jinak sáhne po svých oblíbených estetikách. Fonty, barvy, moodboard, nebo s ním brainstormovat font a barevné páry, dokud jeden nesedne.
3. **Opakovanou práci převést na design systém.**
4. **Chtít deset variant, pak remix.** Většina bude špatná, jedna dvě dobré. "Líbí se mi B a kousek D, dej pět riffů, které je spojí."
5. **Nakreslit, co neumím popsat.** Skica na papíře, fotka, upload.
6. **Ukázat a mluvit.** Klik na prvek, komentář diktem.
7. **Wireframy, když nezáleží na věrnosti.** Rychlejší, drží Clauda u struktury.
8. **Poslední míle ručně.** Přímá editace, nula tokenů, velikosti a zarovnání se stejně líp dělají okem.
9. **Reálný kontext.** GitHub, existující obrazovky a komponenty, web search, MCP.
10. **Pracovat souběžně.** Řadit zprávy do fronty, nečekat na dokončení.

Bonus: "Make it alive". HTML je živé médium: interaktivní dokumenty, decky, diagramy, které jsou i videa, nástroje, které si Claude postaví sám (Parrott si nechal postavit vlastní video editor a v něm udělal intro animaci; jindy slidery na barevné schéma místo popisu barev slovy).

## 5 Design systém pro brand práci
### Tvrdé hodnoty (Claude extrahuje dobře)
- Barvy se sémantickými rolemi (primary, surface, text-muted, accent) + pravidla použití.
- Typografie: rodiny, řezy, škála velikostí, proklad, prostrkání.
- Spacing (typicky základ 8 px), grid, radiusy, stíny.
- Komponenty (tlačítka, karty, navigace, formuláře), vzory layoutu.

### Měkká pravidla (Claude neextrahuje, musí se napsat)
Klíčové pro Kubu: tady se potkává jeho silná stránka (strategie a jazyk) s craftem. Psát jako brief pro talentovaného, ale doslovného juniora. Co zůstane implicitní, vyplní výchozí AI estetika.
Příklady:
- Akcentní barva max 8 až 12 % plochy.
- Titulky sebevědomé a krátké, text klidný a čitelný.
- Ostré a geometrické, nikdy měkké a hravé (nebo naopak).
- Poměr prázdna a obsahu: vzdušný, nebo hustý a informační.
- Fotografie: měkké světlo zleva, malá hloubka ostrosti, žádné stock úsměvy.
- Zakázané: Inter, Roboto, Open Sans, systémové fonty, fialové gradienty.
Jistota: střední (praxe z PDF, konzistentní s Parrottovým bodem 2).

### DESIGN.md (jistota vysoká)
- Formát zavedl Google Stitch, zpopularizoval repozitář VoltAgent/awesome-design-md (březen 2026, desítky tisíc hvězd). Markdown soubor v kořeni projektu: CLAUDE.md/AGENTS.md říká, jak stavět, DESIGN.md, jak to má vypadat.
- Standardních 9 sekcí: Visual Theme, Color Palette & Roles, Typography Rules, Component Stylings, Layout Principles, Depth & Elevation, Do's and Don'ts, Responsive Behavior, Agent Prompt Guide.
- awesome-design-md: 55 až 73 souborů (počet roste) extrahovaných z veřejného CSS reálných webů (Stripe, Linear, Vercel, Notion...), s náhledy light/dark. Bez záruky a bez nároku na vizuální identitu originálů.
- Omezení: nic automaticky neověřuje, že výstup DESIGN.md dodržuje. Proto audit (sekce 8).
- Pro Kubu: DESIGN.md je přenosná forma design systému mimo Claude Design (Claude Code, jiné nástroje). U klientů dobrý doplněk brand manuálu "pro AI".

### Reference: Refero Styles (jistota vysoká)
- styles.refero.design: kurátorská knihovna design systémů z reálných webů. Ke každému DESIGN.md, Tailwind theme, CSS proměnné, tokens.json. Hledání podle značky, nálady (minimal, editorial, playful), barvy, typografie, URL.
- Refero MCP (refero.design/mcp, vyžaduje token) dává agentům přístup k obrazovkám a flow reálných produktů. Existuje skill `refero-design` (research first, anti-slop).
- Pokrývá hlavně webové marketingové a produktové stránky, ne in-app obrazovky.
- Číslo "2000+ systémů" z NotebookLM neověřeno. Rozhodně ne "referero".
- Použití v identitě: reference a moodboard, ne kopie. Prokládat různé zdroje (Kornell a Bjork, playbook 03), míchat systémy jen jako inspiraci a hlídat, aby výsledek nekopíroval konkrétní značku.

### Typografie
Fontshare, Fontesk (zdroje), Fontjoy (párování). Zmíněno v NotebookLM, nástroje existují, užitečnost neověřena (nízká až střední). Pro Kubu spíš cvičení oka: páry vybírat sám, Clauda použít jako oponenta. Prostrkání a proklad podle velikosti: sekce 14.

## 6 Spuštění a průběh brand projektu (doplněno 15. 10. 2026)
Princip: **Kuba je kurátor, autor big idea a finálního craftu. Claude dodává šíři, rešerši, systematizaci a aplikaci.** Jistota celého postupu: střední (syntéza oficiálních zdrojů, brand-studio skillu a Kubova zadání, v praxi zatím neotestováno). Po prvním reálném projektu přepsat.

### 6.1 Kde se co dělá
| Prostředí | K čemu | Fáze | Jistota |
|---|---|---|---|
| Claude Project (chat) + skill brand-studio | strategie, insight, big idea, naming, claimy, brief, `brand-context.md`, `decisions-log.md`. Paměť = knowledgebase projektu. | 0, 1, 2, texty v 5 | vysoká |
| Claude desktop s připojenou složkou (dřívější Cowork) | soubory klienta na disku, Figma konektor, hromadné exporty, zápis do vaultu | kdykoli jsou podklady na disku | vysoká (funkce), střední (fit) |
| Claude Design (claude.ai/design) | vizuální explorace, wireframy, layouty key visualu, design systém, decky, sociály, prototypy, manuál jako živé HTML. Samostatná aplikace, nesdílí kontext s chatem: brief a pravidla tam nahrát. | 3, 5 | vysoká |
| Typy artefaktů Design a Design System přímo v Claude | plátno a design systém uvnitř chatu nebo projektu. Vztah ke claude.ai/design neověřen. | 3, 5 | nízká |
| Figma (+ Figma MCP) | cizelování, značka, finální craft, tisková data | 4 | vysoká |
| Claude Code | jen když vzniká web nebo kód, dávková SVG explorace značky, DESIGN.md v repozitáři, `/design` propojení s Claude Design. Pro Kubu výjimečně. | 3, 5, 6 | střední |
| Obraz a video (Nano Banana, Kling, Seedance, Higgsfield) | moodboardy, koncepty key visualu, fotografický směr. Vždy s Brand Lock (brand-studio `ai-production.md`). | 3, 5 | střední |

### 6.2 Fáze a role
| # | Fáze | Kuba | Claude | Kde | Výstup |
|---|---|---|---|---|---|
| 0 | Založení (do 30 min) | zadání, podklady | skill `zakladani-projektu` (instrukce, kontext, 01 brief, 02 klient); brand-studio šablony `brand-context.md`, `decisions-log.md` | Project | projekt v Claude, složka klienta |
| 1 | Ponoření | rozhovor s klientem, hledá "proč" | čte vše, audit, rozpory, rešerše, kandidáti insightu ([web], [od Kuby], [hypotéza]) | Project | shortlist insightů, otevřené otázky |
| 2 | Ideace (big idea) | **nejdřív 3 až 5 vlastních semínek offline** (hlasovka, papír), pak kurátoruje: vybírá, kombinuje, zabíjí. Finální věta big idea je jeho. | 15 až 20 hrubých směrů po jedné větě, aspoň 3 odvážné, u každého čin (acts, not ads); oponuje, test konkurenta | Project | 2 až 3 teritoria: věta, důkaz, 3 kotvy (reference, co z ní vzít, čemu se vyhnout) |
| 3 | Vizuální explorace | skici značky a layoutů na papír (foto upload), moodboard, výběr | 10 variant jednoho klíčového kusu na teritorium (plakát, přední strana obalu, hero webu), napřed wireframy; remix "B + kus D, 5 riffů"; obrazové koncepty přes image modely | Claude Design, image modely | 1 směr + key visual |
| 4 | Cizelování | značka, logotyp, typografie, signature device, poslední míle | kritika po pokusu, kontrastní varianty až potom, kontrola diakritiky, zátěžový test identity (sekce 14) | Figma, papír | jádro identity |
| 5 | Systematizace | diktuje 5 až 10 měkkých pravidel vlastními slovy, schvaluje | píše DESIGN.md a manuál (kostra z brand-studio), založí design systém v Claude Design, validuje testovacím kusem, aplikuje na formáty, audit (`design:design-critique`, `design:accessibility-review`) | Project + Claude Design | DESIGN.md, design systém, manuál, aplikace |
| 6 | Předání | finální kontrola, case do portfolia | aktualizace decisions-log a seznamu čísel, export | Project, Slides, Docs | balík pro klienta, portfolio case |

Brány:
- Z 2 do 3 jen se zapsanou větou big idea (od Kuby).
- Z 3 do 5 jen s jedním vybraným směrem. DESIGN.md ani design systém nevznikají dřív, jinak zakonzervují průměr.
- Fáze 2 a 4 jsou zároveň učení (playbook 03): nejdřív Kubův pokus, pak Claude.

### 6.3 DESIGN.md
**Kdy:** až po fázi 4 (schválené jádro identity). Do té doby stačí `brand-context.md`. Shodné s brand-studio.
**Formát:** Google Labs (YAML tokeny + próza), šablona v brand-studio templates/DESIGN.md (není v kopii). Kontrola: `npx @google/design.md lint DESIGN.md`. Tenhle formát preferovat před 9 sekcemi z awesome-design-md.
**Obsah:**
- Tokeny: `colors`, `typography` (rodina, velikost, řez, proklad, prostrkání), `rounded`, `spacing`, `components`.
- Typografické tokeny psát per úroveň, nikdy jedno prostrkání nebo jeden proklad pro všechno: velké titulky záporné prostrkání a těsný proklad, malý text mírně kladné prostrkání a volnější proklad (sekce 14).
- Overview: big idea a jeden signature device.
- Colors jako pravidlo, ne paleta (např. černá a bílá + jedna funkční + barva z produktu).
- Typography: role, skok mezi úrovněmi (řez + velikost + proklad jako sada), ověřená česká diakritika.
- Layout: grid, okraje jako poměr, kde žije titulek a produkt, kolik prázdna.
- Shapes, Components, Photography (co fotíme, jak, co nikdy), Voice (napětí "jsme X, ne Y").
- Motion (jen když značka hýbe): pojmenovat efekty přesnými termíny (skill `animation-vocabulary`), easing a délky jako tokeny.
- Do's and Don'ts: 5 nejpravděpodobnějších chyb, 2 až 3 pravidla označená jako nepřekročitelná.
- Iteration Guide (jak rozšiřovat) a Known Gaps (co soubor nepokrývá).
- Psát procedurálně ("násobky 4 px", "jeden vyplněný button na pohled"), ne přídavnými jmény. Chuť žije v próze vedle tokenů.

**Kam ho dát:**
1. Knowledgebase klientského projektu v Claude: zdroj pravdy. (vysoká)
2. Claude Design: nový design systém, v "Add assets" nahrát DESIGN.md + logo SVG + fonty + key visual, projít, zapnout Published, ověřit testovacím kusem. Alternativa: přiložit do prototypu a napsat "Create a design system from this DESIGN.md". Jeden design systém na značku, nemíchat. (střední: VoltAgent awesome-claude-design, ne oficiální dokumentace)
3. Složka klienta na disku vedle `brand-context.md` a `decisions-log.md`.
4. Kořen repozitáře, když vzniká web (Claude Code).
5. Klientovi jako součást předání ("manuál pro AI").
- Ne do Obsidianu: klientská data. Do vaultu jen obecná poučení.

### 6.4 Srovnání s brand-studio skillem
| Téma | brand-studio | Tato báze | Verdikt |
|---|---|---|---|
| Velikost vstupu | módy Spark, Brief, Project | fáze 0 až 6 | sedí, fáze rozvádí Project mód |
| Kotvy | 3 kotvy před generováním | totéž ve fázi 2 | sedí |
| Šíře nápadů | Spark 3 směry, doporučení + 2 alternativy | ideace 15 až 20 hrubých, explorace 10 variant (Parrott) | rozpor. Skill šetří čtení, kurátor potřebuje šíři. Návrh: kurátorský mód ve fázích 2 a 3 (hodně hrubých, jedna věta na kus), doporučení až po výběru. |
| Kdo začíná | Claude | nejdřív Kubova semínka | doplnit do skillu |
| DESIGN.md | Google Labs formát, až po schválení identity | totéž | sedí, skill je přesnější |
| Prostředí | neřeší, kde pracovat | tabulka 6.1 | doplnit do skillu |
| Design systém v Claude Design | chybí | 6.3 bod 2 | doplnit |
| Paměť projektu | brand-context.md, decisions-log.md | totéž | sedí |
| Output standard, review, anti-slop | podrobně | jen odkaz | skill je silnější, používat ho |

Navržené úpravy skillu (čekají na Kubu, nezapsané): 1 kurátorský mód, 2 Kubova semínka první, 3 routing prostředí, 4 krok založení design systému v Claude Design.

### 6.5 Kde AI ano a kde ne
Kde AI v identitě ano: explorace layoutů, aplikace systému na mnoho formátů (decky, sociální sítě, one-pagery), prototypy, brand manuál jako živé HTML, varianty pro prezentaci klientovi.
Kde ne (nebo opatrně): samotná značka a logo (craft), finální typografická rozhodnutí, finální fotografie bez art direction.

## 7 Logo a vektor
- **Claude Design na logo ne** (oficiálně, vysoká).
- **Claude Code umí čisté SVG**, pokud má strukturovaný postup (střední, praxe z PDF): 1) interview (název, účel, paleta, omezení), 2) explorace 5 až 25 SVG konceptů vedle sebe v HTML náhledu, 3) zpřesnění vybraného směru (negativní prostor, tloušťky, optické velikosti), 4) export (PNG velikosti, favicon, dark/light/mono, tokeny). Pravidla: čitelné na 16 a 32 px, geometrie v cestách místo textu, test na světlém i tmavém, existující logo vždy jako soubor, ne popis (jinak ho Claude překreslí).
- **Pipeline z NotebookLM** (GPT Image 2 → Adobe vektorizace → Vectorpea → Kittl/Flora AI): nízká jistota, neověřeno. Vektorizace z rastru dává horší křivky než kreslení. Na rychlé koncepty pro klienta možné, na portfolio důkaz craftu ne.
- **Pro učení (playbook 03):** logo, lettering a wordmark dělá Kuba. Claude dává kritiku po pokusu, případně generuje kontrastní varianty až potom.

## 8 Audit a kvalita
- Instrukce do promptu: po generování self-audit proti design systému + WCAG AA + AI slop checklist, vypsat odchylky a opravit před ukázáním (střední).
- Vícekrokový audit jako skill: Designer → Přístupnost → Brand konzistence → Slop → Finální kritika (střední). "Gauntlet loop do 10/10" z NotebookLM ber jako nápad, ne metodu: když se ptáš na chyby, nějaké najde vždycky (rešerše o práci s Claudem).
- V účtu je skill `design:accessibility-review` a `design:design-critique`. Použít místo stavění nových.
- Druhé oči: jiná instance s čerstvým kontextem, kritérium "jen co mění správnost nebo zadání".
- Zátěžový test identity (nejhorší případ) před uzavřením fáze 4: sekce 14.

## 9 Obraz a video mimo Claude
- Claude negeneruje rastr. Pro fotky a video externí modely.
- **Higgsfield**: oficiální hostovaný MCP (mcp.higgsfield.ai, OAuth) podle více zdrojů existuje (střední, nepotvrzeno z dokumentace Higgsfieldu). Komunitní servery, které obcházejí kredity přes session cookies, nepoužívat (porušení podmínek, bezpečnost).
- Kuba má skills na prompty: `nano-banana-prompting` (včetně prop sheetů), `ai-video-prompting` (Kling, Seedance). Do každého promptu vložit brand direktivy (barvy, měkká pravidla, práce s logem).
- "KAI" platforma z NotebookLM: neidentifikováno, nepoužívat jako fakt.
- Motion: GSAP, Lottie ikony (Lordicon), Whisper pro časování na řeč (nízká až střední, nástroje existují, pipeline neověřena). Claude Design sám umí animace v HTML. Než chceš pohyb po AI, pojmenuj ho přesně: skill `animation-vocabulary` (popis efektu → přesný termín).

## 10 Modely, tokeny, nástroje (opatrně)
- Benchmarky z NotebookLM (Grok 2 min a 47k tokenů, Opus 5.5 8 min a 75k, Fable 5 17 min a 128k a víc, Codex 3 až 4× levnější): **jeden test jednoho youtubera, nízká jistota**. Použitelný jen princip: explorovat levně a rychle, drahý model na finální kvalitu.
- "Platforma není model": model ve vlastním prostředí dává lepší vizuál než ve wrapperu (Cursor). Nízká až střední, dává smysl (systémové prompty nástroje).
- Figma: v Kubově účtu je připojený Figma konektor (MCP). Figma MCP = přístup k datům, Figma skills = jak s plátnem pracovat. Použít, až bude reálná potřeba (H2).
- 21st.dev, reactbits.dev, canvasui.dev: knihovny UI komponent a efektů. Relevantní jen pro webové výstupy.
- emilkowalski/skills: neinstalovat celé (Claude Code nad codebase, UI inženýrství). Výjimka `animation-vocabulary`. Principy v sekci 14.

## 11 Neověřené nebo pravděpodobně chybné (neopakovat jako fakt)
- `cla.ai/design` (správně claude.ai/design), "Grock", "styles.referero.design", "ASD-100" (správně ASD-STE100), "Higsfield", "Cling", "Lord Icon" (Lordicon).
- "CodeEx (Soulport engine)", "GPT-6 Astra", "KAI", `/take` jako Tweak panel, `/dallingo`, "Settings → Design Systems → Create" (oficiální cesta je "Set up design system").
- "Migrate tlačítko pro starší systémy", "úspora 80 % tokenů díky widget-first", "$2M refaktoring", "10 h vs 100 h": bez zdroje.
- "Claude Design: reverse engineering z prezentace/URL/screenshotu" je pravda (oficiálně upload decků, webu, screenshotů), ale detailní UI kroky z videí neověřeny.
- Google Antigravity existuje (agentní IDE od Googlu), ale "simulované uživatelské testování s personou a skóre důvěry" je nápad z videa, ne funkce. Nízká.

## 12 Tone of voice (okrajově)
- Kuba řekl: primární je design. ToV jen jako doplněk.
- V účtu je plugin `brand-voice` (generate-guidelines, enforce-voice, discover-brand). Použít ten, ne stavět nový skill.
- Anglické seznamy AI slopu nestačí, české klišé sepsat zvlášť.
- ASD-STE100 je norma pro technickou dokumentaci. Na UX mikrocopy ano, na brand copy ne.
- Pro klienty: měkká pravidla jazyka patří do stejného systému nebo DESIGN.md jako vizuál.

## 13 Napojení na Kubův projekt
- Priorita učení 1 je design craft = hotové kusy, které udělal Kuba. AI workflow je priorita 4 a učí se stavěním.
- Riziko H2: tahle oblast je plná nástrojů, MCP a skillů. Nový nástroj až když reálně chybí. Žádný setup víc než 20 minut bez výstupu.
- Návrh sprintu 1 (Kuba nerozhodl): vlastní freelance identita. Kuba napíše měkká pravidla a udělá jeden kus ručně, jeden kus z Claude Design ze stejného systému, porovnání, kritika. Prokládá craft a AI.
- Pecky: čtení 0. Trvalá poznámka vlastními slovy 1. Hotový kus 10.
- Vybavovací otázky k opakování (pro kvízy):
  1. Proč Claude Design bez systému dává generický výstup a co do systému patří navíc kromě hodnot?
  2. Co Claude Design neumí a jak to obejít?
  3. Jaký je postup "deset variant, pak remix"?
  4. K čemu je DESIGN.md a čím se liší od CLAUDE.md?
  5. Co ze tří čtyř podkladů má nízkou jistotu a proč?
  6. Proč má velký titulek záporné prostrkání a malý text kladné?
  7. Jak bys zátěžově otestoval novou identitu, než ji pustíš klientovi?

## 14 Principy z UI craftu (emilkowalski/skills, 19. 10. 2026, jistota střední)
Převzato jen to, co platí pro identitu a systémy. Kuba není a nechce být UI designer, animace v kódu a výkon ignorovat.
1. **Vkus se trénuje.** Není to osobní preference, ale vycvičený instinkt: obklopit se dobrou prací a u každé věci rozebrat, proč funguje. Sedí s prokládáním ukázek (playbook 03, Kornell a Bjork).
2. **Neviditelné detaily se sčítají.** Každá hodnota (mezera, řez, zarovnání, časování) musí jít obhájit, jinak je náhodná. Dobrý test pro kritiku i pro měkká pravidla.
3. **Jednoduchost není minimalismus.** Odstranit zbytečné, aby vyniklo jádro. Někdy kontext přidat znamená zjednodušit. (Apple, osm principů designu)
4. **Typografie podle velikosti.** Prostrkání se mění s velikostí: velké titulky záporné, malý text mírně kladné, jedna hodnota pro všechno je někde špatně. Proklad nepřímo úměrný velikosti: těsný u titulků, volnější u textu. Hierarchii stavět z řezu, velikosti a prokladu jako sady, ne jen z velikosti. Do DESIGN.md jako tokeny per úroveň. (Apple, The Details of UI Typography)
5. **Zátěžový test identity (z break-ui, přeloženo).** Systém rozbít nejhorším případem: dlouhý český název a claim, krátký jednoslovný, Ř Ů Č v kapitálkách, logo na 16 px, mono, tmavé a rušné pozadí, extrémní formát (bannery 970×90, story 9:16). Co se rozbije, řeší pravidlo v DESIGN.md.
6. **Pohyb pojmenovat přesně.** Ease-out na vstup, ne ease-in. Nic neroste z nuly (scale 0), vždy z menší viditelné velikosti. Skill `animation-vocabulary` jako slovník pro prompty.

**Nepřebírat:** apple-design radí jako výchozí systémový font. Pro značku opak, v sekci 5 je mezi zakázanými.

## 15 Zdroje
| Zdroj | Stav | Jistota |
|---|---|---|
| [Set up your design system in Claude Design](https://support.claude.com/en/articles/14604397-set-up-your-design-system-in-claude-design) | otevřeno ve výsledcích | vysoká |
| [Claude Design admin guide](https://support.claude.com/en/articles/14604406-claude-design-admin-guide) | otevřeno ve výsledcích | vysoká |
| [Nate Parrott: How the product designer who built Claude Design uses it](https://claude.com/blog/how-the-product-designer-who-built-claude-design-uses-it-to-explore-ideas-before-building-them) (24. 7. 2026) | přečteno celé | vysoká |
| [DESIGN.md a awesome-design-md](https://noqta.tn/en/blog/design-md-systeme-design-agents-ia-markdown-2026), [sourcepulse](https://www.sourcepulse.org/projects/27256155) | sekundární | střední až vysoká |
| [Refero Styles](https://notes.nicolasdeville.com/ai/refero-styles/), [refero-design skill](https://skills.sh/referodesign/refero_skill/refero-design) | sekundární | střední až vysoká |
| [Higgsfield MCP (komunitní, zmínka o oficiálním)](https://github.com/Hikhakk/higgsfield-mcp-unified) | sekundární | střední |
| [VoltAgent awesome-claude-design (DESIGN.md do Claude Design)](https://github.com/VoltAgent/awesome-claude-design) | otevřeno | střední |
| [Claude Design tutorial (Pietro Montaldo)](https://pietromontaldo.substack.com/p/claude-design-full-tutorial), [XRAY setup](https://www.xray.tech/post/claude-design-setup) | praktici | střední |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) (emil-design-eng, apple-design, break-ui, animation-vocabulary) | přečteny klíčové sekce | střední |
| Grok PDF, NotebookLM CZ + EN | Kubovy podklady 15. 10. 2026 | střední / nízká |
