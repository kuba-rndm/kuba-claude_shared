---
zdroj: YouTube playlist "ai" v Kubově knihovně, 21 videí přidaných do 7. 12. 2026; top 5 z celých přepisů (8. 12. 2026), zbytek z popisů a kapitol
jistota: nizka
aktualizovano: 2026-12-08
---
# Claude Design a design s Claude: videa (stav 7. 12. 2026)

Pět nejlepších je níže z celých přepisů (YouTube transcript ve vestavěném prohlížeči), ostatní jen z popisů a kapitol. Čísla jsou tvrzení autorů, neověřená. Většina kanálů prodává komunitu nebo kurz: Jack Roberts ukazuje výsledky, ale samotné skilly (design loop, Design DNA, Slop Monster) jsou v placené komunitě. Názvy z automatického přepisu („Referral Design“, možná Refero; „Zapia“) neověřené.

## Obsah pěti nejlepších (z přepisů)

### 1. Claude Design Just Solved its #1 Problem... I Quit
Jack Roberts, 20:09, https://www.youtube.com/watch?v=cM5n9priMjo

#### Co v tom reálně je
- Problém, který řeší: konzistence. Jedna povedená věc z design loopu nestačí, nikdo nezapíše, proč vypadá dobře, takže to nejde zopakovat.
- Krok 1, design loop: skill `/design-loop`. Dáš mu referenci ("chci, aby to vypadalo takhle") a on spustí 2 až 3 subagenty jako kritiky. Každý hlídá něco jiného (přesné zarovnání a mezery, věrnost referenci). Smyčka běží, dokud všichni neodsouhlasí. Zdůvodnění: když Claude 10x požádáš o vylepšení, vrátí 10 různých věcí.
- Skill se instaluje tak, že soubor dropneš do chatu a řekneš "turn this into a skill".
- Ukázka plakát: referenční plakát z galerie (Savee) jako screenshot, zadání "navrhni verzi pro AI konferenci pro AI tvůrce" a "vytvoř druhý soubor, který vysvětlí, jak design kritici pracovali". Obrázky generuje přes Higgsfield (MCP/CLI připojené Claudem). Výsledek: věrná kopie stylu včetně detailů (text nepřetéká řádkování, výška sloupce zrcadlí protější).
- Krok 2, "Design DNA": skill, který rozebere povedený design: změř, nepopisuj, hádej se sám, které části opravdu záleží, zapiš pravidla jako soubor, napiš testy, na kterých by špatná kopie neprošla, a z pravidel samotných znovu postav originál. Co se nepovedlo, je zapomenuté pravidlo, opakuj. Skill zahrnuje poměry (zlatý řez 1,61), barevné pravidlo 60/30/10, "divné tahy", odmítnutí (co tam není), stíny, ikony, křivky, pojmenované layouty. Ukázán jako Notion dokument, jehož odkaz se vloží do Claude s "udělej z toho skill".
- Výstup kroku 2: skill `/poster`, který se při použití sám zeptá na vstupy (subjekt, popředí, pozadí) a dá se pustit ve více barevných variantách.
- Krok 3, web: referenční web ze zdroje Referral Design (uvádí přes 2000 AI čitelných design systémů; příklad Duolingo, Mercury). Prompt: `/design-loop`, "postav verzi tohoto webu jako Duolingo pro AI, použij Higgsfield CLI na obrázky a můj skill na web design systém".
- Výstup webu není jen stránka: stránka "system" s typografií, tlačítky, ikonografií, plus grafický systém (obsazení postav, pravidla jejich stavby, inventář assetů, model sheet s proporcemi, paleta, motion smyčky, doporučené fonty) a copy systém.
- Copy systém ("anti slop"): čerpá z anti-slop repozitářů, Wikipedia principů AI textu, pravidel "don't make me think" a "name the pain". Příklad: místo "Get started" přijde "Everyone uses AI, almost nobody is good at it". Tvrdí, že největší zpětná vazba z komunity u stovek webů byla: moc textu a "napsáno AI".
- Krok 4, Vox styl motion (10s): do design loopu dá URL videa v aktuálním čase jako "gold standard", Higgsfield pro obraz a video, Fish Audio (S2.1) pro hlas. Fish Audio umí emoční tagy v textu a "auto tag", API klíč se do Claude vloží přes výzvu. Claude nejdřív rozebere referenci na komponenty (video pozadí, obrázek, šipka, žlutý popisek).
- Tvrzení: Fish Audio je 3 až 7x levnější než alternativy.

#### Co si vzít
- Pořadí "nejdřív povedený výsledek, pak ho rozeber na pravidla, pak z pravidel postav znovu a porovnej" je přenositelné na brand: je to v podstatě test, zda identitu popisují pravidla, nebo jen vkus.
- Kritici jako samostatní subagenti s různým úkolem (věrnost, spacing, brief) místo "vylepši to".
- Reference-first: dát screenshot hotové věci a nepopisovat ji slovy.
- Copy pass přes anti-slop pravidla jako samostatný krok.

#### Co nebrat / hype
- Samotný skill "Design DNA" ani design loop se v textu neukazuje, je v placené komunitě (odkazy v popisu), takže ho nejde zkontrolovat.
- "Solved its #1 problem" v titulku je clickbait; konzistence se tu řeší vlastním skillem, ne funkcí Claude Design.
- Vox ukázka je jen 10 sekund a hodnotí ji sám autor ("jako originál"); žádné měření.
- Silné prodejní zaměření (komunita, kurz, Higgsfield, Fish Audio, Zapia).

Čteno: ano, celý přepis (24 210 znaků).


### 2. Turn Claude into a Design Genius... Just Watch
Jack Roberts, 17:54, https://www.youtube.com/watch?v=NAumQObJEwM

#### Co v tom reálně je
- Teze: AI slop není špatný, ale rozpoznatelný. Pět znaků: typografie, obrazy, hierarchie, barva, mezery. Kdo promptuje stejně jako ostatní, dostane stejný výsledek. Claude dělá špatný design, protože nikdy neviděl, jak vypadá dobrý.
- Úroveň 1, referenční design systémy: web Referral Design (přes 2000 designů, uvedeno např. Linear, Slush, Whisper Flow, Phantom). Každý má rozšířený pohled na hierarchii, paletu, typografii, Tailwind a CSS proměnné a design tokeny.
- Použití A: vložit design systém jako architekturu. Prompt: "použij tuto design architekturu a postav krásný web na prodej titanových protein shaků", obrázky ať si vygeneruje.
- Použití B (silnější): porovnání vlastního webu s referenčním. Prompt: "Use the (Referral) website to look at this page and compare it with mine. Be ruthless. Understand the differences and how I can improve mine. Use screenshots. Output a beautiful HTML breakdown, concise and simple." Dostal tři mezery: moc volný letter spacing, žádný "elevation ladder", hero art soupeří s produktem. Výstup byl HTML s posuvníkem, který ukazuje hodnotu letter spacingu mezi jeho a referenčním webem, kopírovatelnými hexy a tabulkami (stíny, akcenty, border radius, display weights).
- Krok akce: najít 2 až 3 weby, které považuješ za skvělé, a pustit toto srovnání.
- Úroveň 2, design loop (pojmenoval ho "gauntlet loop" jiný autor, Jack ho přejmenoval): zdroj referencí na HTML e-maily (sbírka George Harleyho: Apple, Figma, Anthropic...). Pošleš screenshot, napíšeš `/design-loop` a zadání. Claude vytvoří 3 kritiky (splnění briefu, kvalita designu, vizuální dopad) a točí smyčku do splnění.
- Výsledek: HTML e-mail launche (Glider na Windows) napoprvé podle Apple referenčního e-mailu, pozor na "luminozitu, vibe, energii". Druhý: podle Anthropic e-mailu "Welcome to Claude platform" s oranžovým akcentem.
- Poslání: "Zapia" (tak zapsáno v přepisu; autentizační vrstva sdílená mezi Claude, Codex a dalšími), draft e-mail sobě, tlačítko funguje.
- Úroveň 3, "design OS": vlastní lokální operační systém nad Claude Code s přepínačem poskytovatelů obrázků (Higgsfield, Kie AI, OpenRouter, OpenAI), modelem (Nano Banana 2), cenou za generování (například 12 centů za 2 obrázky 16:9 2K), lokální knihovnou obrázků indexovanou levným modelem (hledání "burger" najde i bez metadat) a "style recipe": pojmenovaná sada referenčních obrázků s popisem (např. "Jack thumbnail"), kterou pak použiješ s pokynem "nahraď X jiným objektem".

#### Co si vzít
- Srovnávací audit "můj vs. referenční web" jako HTML s čísly (letter spacing, radius, stíny) je přesně nástroj na to, co sám neumíš pojmenovat. Dá se použít na review klientských webů.
- "Style recipe" = pojmenovaná sada referencí plus popis, znovupoužitelná. U Kuby to jsou brand soubory a sada referencí v repu.
- Tři kritici s oddělenými otázkami (brief, kvalita, dopad).

#### Co nebrat / hype
- "Design OS" a komunitní skill jsou jen ukázka, ne obsah videa.
- "Zapia" je reklama; pro Kubu zbytečná vrstva.
- Úsudek "dobrý design" dělá autor od oka; kritici nejsou nezávislá měření.
- Název "Referral Design" je v automatickém přepisu, skutečný název služby mohl být jiný (možná Refero); autor říká, že nejsou sponzor; neověřeno, kolik jejich systémů je skutečně extrahováno z reálných webů (uvedl 2000 AI-readable).

Čteno: ano, celý přepis (21 510 znaků).


### 3. Master Claude Design in 17 Minutes for Marketing
Grace Leung, 16:42, https://www.youtube.com/watch?v=aF57uCHuXgY

#### Co v tom reálně je
- Hlavní teze: neprompuj lepší design, postav systém, kde nikdy neděláš stejné rozhodnutí o assetu dvakrát. Claude Design = vizuální rozhodnutí, Claude (projekty, Cowork, Code) = kde se vykonává práce, protože tam je brand kontext a tón.
- Požadavek: placený plán; Claude Design běží zatím na samostatné platformě propojené z Claude.
- Krok 1, brand design system: minimum jsou logo, barvy a fonty, jeden reálný marketingový asset jako příklad (landing page nebo deck), vše v jedné složce plus poznámky o značce. Proces trvá "alespoň 15 minut" a vyrobí šablony, komponenty, paletu, UI prvky. Tip: nepřekomplikuj, začni jednoduše a přidávej (například nahrát knihovnu ikon a říct "přidej do systému"). Po spokojenosti Publish, lze nastavit jako výchozí pro firmu.
- Krok 2, šablona assetu (příklad sociální karusel): typ projektu blank, model Sonnet (úsporný). Prompt: reusable šablona s cover, body a end slidem a nejméně 6 variantami layoutu body slidu, poměry 1:1 a 4:5. Ladění přes Tweaks (rychlé návrhy), komentáře a přímou editaci, "buď na 99 % spokojený", konkrétní komentáře typu "tahle prompt box je moc technická, chci kreativní marketing vibe".
- Krok 3, skill: export celého projektu jako standalone HTML, nahrát do Claude Cowork nebo Code, "vytáhni šablonu a zabal do reusable carousel design skillu", uložit. Pak v projektu "marketing OS" tagnout skill, dát materiály (obrázek, přepis) a skill nejdřív navrhne osnovu a čeká na schválení. Bonus: skill na export do jednotlivých obrázků.
- Pravidlo, kdy dělat skill: opakovaný asset (deck, karusel, lead magnet) = skill; jednorázová věc (landing page kampaně) = přímo v Claude Design.
- Deck: nejdřív si nech navrhnout variety layoutů a ptát se, až pak generuj; výsledek 25 layoutů (včetně grafů a diagramů, placeholderů). Pak skill vygeneroval 12 slidový deck kampaně, obrázkové koncepty přes Nano Banana.
- Lead magnet: sada SVG ikon do Claude Design (důvod: škálují a Claude je přebarví), typ Document, layouty checklist, flowchart, scorecard, CTA.
- Landing page: typ UI mockup, model Opus (zjištěno testem, že Opus je u designu konzistentně lepší než Sonnet), existující lead gen stránka jako referenční layout. Hotovou stránku předat Claude Code (propojit formulář s e-mailem, nasadit) nebo exportovat standalone HTML.
- Animace: nejdřív nechat Claude pitchnout 3 směry konceptu, ne animovat. Pětidílná struktura promptu: velký obraz jedna věta, informace stručně, "jakou práci scéna dělá" (vysvětluje, srovnává, ukazuje statistiku...), tři směry konceptu, specifikace animace. Motion editor v Tweaks (délky scén), export do videa. Opus.
- Zmíněný zdroj: HubSpot guide "Claude Design in Action" (7 workflow, sponzor).

#### Co si vzít
- Rozdělení rolí: Design = vizuální rozhodnutí a šablony, Claude/Code = výroba s kontextem. Sedí na Kubovo repo s brand soubory.
- "Šablona s 6+ variantami layoutu" místo jednoho layoutu, aby výstupy nebyly monotónní.
- "Nejdřív koncepty, pak generuj" (3 směry, pak provedení) i pro layouty decku.

#### Co nebrat / hype
- Je to marketingový use case (karusely, lead magnety); pro identitu značky je systém jen základ, ne řešení.
- Sponzorovaný segment HubSpot.
- Export "standalone HTML jako zdroj pro skill" je nenáročné, ale autorka nijak neukazuje, zda se skill drží šablony i po měsících.
- Neuvádí žádná měření času nebo kvality, jen "vypadá dobře".

Čteno: ano, celý přepis (18 348 znaků).


### 4. How to Use Claude Design Better Than 99% of People
Jack Roberts, 34:50, https://www.youtube.com/watch?v=IYNAyRkUsjI

(Číslování "levelů" a "hacků" ve videu je nedůsledné; níže jen v pořadí, jak jdou.)

#### Co v tom reálně je
- Zdroj promptů: "prompting system" k videu, odkaz v popisu (v komunitě).
- Motion graphics: reference clip plus značka (logo, barvy, URL webu) plus stručné zadání. Příklad: dal adresu webu Glider a chtěl ptáky se zářícím logem.
- Smyčkové animace pro prezentace a Instagram reels: stejný první a poslední snímek, vždy zadat 3 stylové varianty a vybrat. Tvrdí "desítky tisíc zhlédnutí" touto metodou.
- "Dražší pocit": hover lift, jemný press, počítadla čísel. Claude to sám neudělá, pomáhají zdroje: LottieFiles (Lottie animace, kopírování URL), transitions.dev, 60fps.design, motion primitives.
- Brand guidelines: najdi výborné cizí (příklad Spotify, Adobe), zkopíruj odkaz do Claude: "líbí se mi jejich rozložení, vytvoř moje brand guidelines ve stejné struktuře, ale zcela originální". Cíl: jeden soubor (barvy, typografie, pravidla), který předáš Claudu kdekoli.
- Galerie inspirací: deck.gallery (decky), logosystem.co (loga: dej do chatu pár log jako koláž a požádej o 9 variant pro konkrétní startup), visualjournal.it (kampaně), rebrand.gallery (vizuální identity), navbar.gallery, footer.design, cta.gallery, 404s.design, onsection (bento gridy), 60fps.design, Mobbin (screeny z aplikací a webů), Referral Design (styly webů).
- Higgsfield CLI/MCP pro generování obrázků a videí (nastavení: sekce MCP na jejich stránce, připojit do Claude).
- Linearity (nástroj): import značky z URL (logo, barvy, typografie), pak "vytvoř Instagram post, 3 návrhy podle mé palety", výstup je editovatelné plátno (jako Canva), propojitelné s Claude desktop přes MCP.
- Fonty a ikony: Typol (aktuální fonty), Fonts In Use (najdi font v reálném projektu, zkopíruj obrázek a řekni "najdi nejbližší volně licencovaný font"), WhatTheFont, Fontshare; ikony Flaticon, Icons8; "ať Claude vygeneruje 6 až 9 variant fontů".
- Design loop (opět): gold standard (video nebo obrázek z Savee) plus skill plus Higgsfield. Příklad: plakát s plamenem přepsán na "1992 JR", Porsche motion 23 sekund, 404 animace z obrázku. Údajně "dimenze identicky", poznal paletu a překryv, focus uprostřed.
- Hack "agent checklist": prompt, který design pustí přes 5 specializovaných agentů, schválí až po všech kontrolách.
- "Don't make me think" (Steve Krug, "Systém 1 vs Systém 2"): zjednodušení, test pohledu za vteřinu, generovat více verzí a vybrat nejjednodušší. Největší chyba, kterou viděl u stovek webů z komunity: hustota textu.
- Slop Monster: anti-slop repozitář (vlastní, zdarma), prý kombinuje nejlepší anti-slop repa a přidává prodejní/marketingovou vrstvu; kontroluje slovník, vzory vět, interpunkci, výčty po třech. Příklady: "Trusted, reliable, built to last" -> "six nails per shingle". Doporučení: URL repozitáře do Claude, "projeď veškerý copy přes slop monster", případně udělat skill.
- ASD-STE100 (Simplified Technical English): letecký standard, údajně 900 schválených slov, jeden význam na slovo, aktivní hlas, jedna instrukce na větu, max 6 vět v odstavci, bez frázových sloves. Použít jako pokyn "komunikuj se mnou v tomto stylu" a pro vylepšení textů.
- Plakáty z Savee: screenshot plakátu + "vytvoř obraz ve stylu, rozlož následující informace" + vlastní reference.
- 3D web: skill (v komunitě) ptá se na otázky a volá Higgsfield, příklad smoothie web s padajícím ovocem.
- Agentic OS: zmínka, knihovna, metriky; prodejní.

#### Co si vzít
- Seznam galerií (deck.gallery, rebrand.gallery, logosystem.co, Fonts In Use, Mobbin, cta.gallery, footer.design...) je užitečný zdroj reference po jednotlivých sekcích webu. Postup "koláž 3 až 4 log do chatu a ptát se na 9 variant" se dá rovnou zkusit.
- Postup "najdi font na referenčním obrázku, pak nejbližší volně licencovaný" pro klienty bez rozpočtu na licence.
- Zjednodušovací test (pohled za vteřinu, hustota textu) před odevzdáním webu.
- STE100 pravidla jako pokyn pro stručné texty (sedí k Kubovým pravidlům o krátkých odpovědích).

#### Co nebrat / hype
- Titulek "better than 99%" a "hack 1 až 15" jsou rámování; hlavní obsah je pět opakovaných věcí: reference, design loop, Higgsfield, slop monster, galerie.
- Skill pro design loop, Slop Monster ani 3D web skill neukazuje obsahem, jen výsledky; většina v placeném balíčku.
- Údaje o zhlédnutích, stovkách webů a "dimenze identicky" jsou neověřitelná tvrzení.
- Licence fontů a ikon: sám říká "zkontroluj licenci"; AI nahrazení značkových fontů je u klientského projektu právní riziko.
- Linearity a Higgsfield jsou placené nástroje, které autor používá a doporučuje bez uvedení konfliktu zájmů ("odkaz v popisu").

Čteno: ano, celý přepis (44 401 znaků).


### 5. Figma Skills Explained
UI Collective, 17:07, https://www.youtube.com/watch?v=9o-fe0noDFc

#### Co v tom reálně je
- Figma skills = strukturované soubory (SKILL.md plus složka `references/` s dalšími .md), které učí AI, jak pracovat ve Figmě: vytvářet komponenty, generovat layouty, synchronizovat proměnné. Jednou nahrané jsou znovupoužitelné napříč Claude, Cursor a dalšími.
- Podle autora zatím víc využívají vývojáři než designéři.
- Základ: skill `figma-use` (základní, naučí AI tokeny, proměnné, styly a komponenty a jak je používat na plátně); další skilly bez něj nefungují správně.
- Postup bez terminálu: nainstalovat Figma konektor v Claude (Customize, Connectors, Figma, Connect, Allow access). Stáhnout z GitHubu SKILL.md a všechny soubory z `references/` a podsložky `working with design systems`. V Claude Skills "Upload skill" nahrát SKILL.md, pak soubory do `references/`, podsložku nechat Claude vytvořit příkazem. Cíl: stejná struktura složek jako na GitHubu.
- Praktická poznámka: soubor se musí jmenovat `SKILL.md` velkými písmeny, jinak jde nahrát, ale je to špatná praxe.
- Další skilly, které instaloval: `figma-generate-design` (tvoř nové návrhy z existujících komponent a proměnných), skill na hierarchické spacing s proměnnými, `audit design system` (audit Figma screenů na odchylky od design systému), `apply design system` (napoj existující návrh na publikované komponenty). `create voice` zmíněn jen jako budoucí video.
- Test: prompt "postav jednoduchou SaaS onboarding stránku uvnitř Figmy, použij tento design systém (URL souboru), bílé pozadí, formulář uprostřed v kartě, používej input komponenty, ne field komponenty". Důležité je zadat "uvnitř Figmy" a URL konkrétního systému (při více publikovaných systémech).
- Výsledek: 10 minut a hodně tokenů, komponenty použité, ale bez proměnných na stránce, kartě, textu, bez textových stylů. Ručně by to zabralo 2 až 5 minut.
- Pak audit skill: našel, kde chybí design systém (dobrý audit), po příkazu "oprav" opravil jen část (stále chybí fill proměnné, textové styly), tedy "wildly inconsistent". Autor říká, že stejný workflow mu dříve fungoval perfektně, takže výsledky kolísají.
- Závěr: dnes z toho použitelný jen audit skill; do budoucna se zlepší (design a kód, automatizace opakovaných úkolů). Doporučení: psát vlastní doplňkové skilly (dokumentace design systému, kdy použít jakou proměnnou, checkbox vs. radio), které mezery Figma skillů vyplní.

#### Co si vzít
- Praktická struktura skillu pro Figmu: SKILL.md plus references, a vlastní doplňkový skill o pravidlech tokenů a komponent.
- Audit design systému po generování jako samostatný krok (a to jako jediná hodnotná část dnes).
- Zadávat explicitně "ve Figmě", URL design systému a které komponenty (ne ty "podobné").

#### Co nebrat / hype
- Autor je upřímný: nepoužívat teď jako náhradu vlastní práce, není to rychlejší.
- Sám říká, že tvrzení typu "změní hru" nenašel pravdivá.
- Argument "jinak nedostaneš práci" je rámování, ne důkaz.
- Test je jeden případ (jedna stránka), ne systematické měření.

Čteno: ano, celý přepis (18 857 znaků).


### Křížová kontrola v NotebookLM (8. 12. 2026)
Notebook „Claude Design videa“ v Kubově NotebookLM (5 zdrojů = 5 videí výše, importuje jen přepis, video se nepouští). Dotaz: workflow, prompty, nástroje, příklady, přiznané limity, prodej. Shoduje se s rozborem výše; navíc doslovné prompty:
- design loop na plakát: "use my design loop skill with Higgsfield image and video generation to recreate this for me but instead of that text I want it to have 1992 and have JR in it" (Roberts, 99 %);
- loga z koláže: "I really love these kinds of designs, inspired by these give me nine options of a logo for a speech to text startup" (Roberts, 99 %);
- architektura z reference: "use this design architecture to build for me a beautiful website selling titanium protein shakes, make it look gorgeous, you can generate the images" (Roberts, Genius);
- HTML mail: "/design loop … recreate this product launch for me in HTML such that if I was to paste it into an email it would look beautiful … pay close attention to the luminosity, the vibe, the energy" (Roberts, Genius);
- skill z dokumentu: "go through this Notion document, turn it into a skill" (Roberts, #1 Problem);
- copy: "run all the copy through the slop monster", pak "turn this into a skill such that when I say slop monster…" (Roberts, 99 %).
Přiznané limity navíc: první text bývá divný ("six fishes six finishes one rim" na protein webu); formulář z Claude Design je jen obrázek, odesílání se dodělá v Claude Code (Leung). Galerie „save.com“ v přepisu je nejspíš Savee, „referral.design“ neověřený název (oba přepisy jsou z automatických titulků).
**Postup na příště:** videa do NotebookLM jako zdroje (URL), jeden strukturovaný dotaz, výsledek porovnat s přepisem z YouTube; nic se nepřehrává.

### Napříč videi

1. **Reference-first (screenshot nebo URL místo popisu)**: 1, 2, 4. Dáš hotovou věc (plakát, e-mail, web, video) a požadavek "vytvoř něco v tomto stylu s mým obsahem".
2. **Design loop, kritici jako subagenti**: 1, 2, 4. Tři až pět kritiků s oddělenými otázkami (brief, kvalita, dopad, věrnost), smyčka, dokud neschválí. Skill nikde neukázán v textu.
3. **Porovnání vlastní stránky s referenční (ruthless audit do HTML)**: 2. Čísla na letter spacing, radius, stíny, elevation, posuvník porovnání.
4. **Rozebrat povedené na pravidla (Design DNA) a ověřit rekonstrukcí**: 1. Měř, zapiš pravidla, testy, z pravidel postav znovu, co chybí, je zapomenuté pravidlo.
5. **Šablona z Claude Design -> HTML export -> skill, skill v projektu s brand kontextem**: 3 (nejkonkrétnější postup), 1 (poster skill). Pravidlo: opakovaný asset = skill, jednorázový = přímo v Designu. Šablona s 6 až 25 layouty.
6. **Koncepty před provedením**: 3 (tři směry animace, brainstorm layoutů decku), 4 (3 stylové varianty smyčky), 1 (design loop s rozborem).
7. **Anti-slop copy vrstva**: 1 (copy systém), 4 (Slop Monster, ASD-STE100, test "don't make me think"), 2 (pět znaků slopu: typografie, obrazy, hierarchie, barva, mezery).
8. **Sbírka galerií a zdrojů referencí**: 2, 4 (Referral Design, Savee, deck.gallery, rebrand.gallery, logosystem.co, Fonts In Use, Mobbin, cta.gallery, footer.design, 404s.design, 60fps.design, LottieFiles). A pro Figmu 5: skill = SKILL.md plus references, audit design systému po generování, nespoléhat zatím na plnou generaci.

#### Top 1 na zkoušku (do hodiny)
**"Ruthless" srovnání vlastního webu s referencí do HTML (video 2) a z toho rovnou skill/pravidla (video 1).**
1. Vyber jednoho aktuálního klienta nebo vlastní web (10 min) a jeden referenční web, který ti sedí (Referral Design nebo přímo URL).
2. Do Claude (s přístupem ke screenshotům): "Porovnej mou stránku s referenční. Buď bezohledný. Zjisti rozdíly (letter spacing, line height, border radius, stíny, spacing, hierarchie, paleta, hustota textu) a jak zlepšit moji. Použij screenshoty. Výstup: stručný HTML rozbor s hodnotami vedle sebe, tři největší mezery nahoře."
3. Přečti si tři mezery. Do 20 minut si z nich zapiš pravidla do jednoho `design-rules.md` (číselně, ne popisem) a pusť druhé kolo: "znovu navrhni hero podle pravidel", pak nechej druhého, čerstvého agenta jako kritika porovnat výsledek s referencí.
4. Výsledek: víš, zda jsou pravidla použitelná. Co nesedí, je pravidlo, které chybělo, doplň a opakuj.
Co tím ověříš: zda "pravidla jako soubor + nezávislý kritik" dává u tebe lepší výsledek než jeden prompt, bez placených skillů a bez Higgsfieldu.

## Co si vzít ze všech 21 (z popisů)
- Slop vzniká bez vizuální reference: dej reálné reference a benchmark (NAum, IYNA, cM5n). Totéž říká `designing-visuals`.
- Design loop: kritici v cyklu proti benchmarku. U nás `workflows/smycka-na-projektu.md`.
- "DNA" oblíbeného designu jako skill pro opakovatelnost (cM5n, aF57, 7rRV). Kandidát na rozšíření brand souborů pro AI (`../branding/brand-soubory-pro-ai.md`).
- Nejdřív systém, pak výstupy; opakovaný výstup zabalit do skillu (aF57, 7rRV, j_ZP).
- Mobbin a Refero jako zdroj reálných vzorů (IYNA, r-MPi, j_ZP).
- Komentáře v návrhu, ruční úprava, pak klikací prototyp, pak build; víc variant, wireframe před hi-fi ([oficiální video Anthropicu](https://www.youtube.com/watch?v=COJAZQM1aeQ), 7rRV).
- Mapa workspace zrychluje agenta (Pav Rusovs, [Zs3faMCDYNs](https://www.youtube.com/watch?v=Zs3faMCDYNs), vlastní měření autora). Odpovídá našemu `_mapa`.

## Co nebrat
- "Killed logo designers" ([uzp1rAgKXfs](https://www.youtube.com/watch?v=uzp1rAgKXfs)): ve skutečnosti Claude Code + GPT Image 2, rychlé koncepty bez strategie.
- "$10,000 brand" ([QYCmaI_wooE](https://www.youtube.com/watch?v=QYCmaI_wooE)): placená reklama na Kittl.
- "Brand in 5 steps" ([T5aFHHvIUcs](https://www.youtube.com/watch?v=T5aFHHvIUcs)): vizuální koncept bez pozicování; poctivé v tom, kde to selhalo.
- Brand z cizí reference = homogenizace (`../pasti.md`, bod o AI a nápadech).

## Všech 21
| Video | Kanál | Obsah | Hodnota |
|---|---|---|---|
| [VnrKSBmAqIM](https://www.youtube.com/watch?v=VnrKSBmAqIM) | Oliver Rasmussen | konektory, SKILL.md, denní automatizace | nízká |
| [_SVU3oC4JX8](https://www.youtube.com/watch?v=_SVU3oC4JX8) | RoboNuggets | 25 triků, samotné triky za Skool | střední |
| [NAumQObJEwM](https://www.youtube.com/watch?v=NAumQObJEwM) | Jack Roberts | anti-slop, benchmark, design loop | vysoká |
| [Zs3faMCDYNs](https://www.youtube.com/watch?v=Zs3faMCDYNs) | Pav Rusovs | rámec MAPS, mapa workspace | vysoká (systém) |
| [IYNAyRkUsjI](https://www.youtube.com/watch?v=IYNAyRkUsjI) | Jack Roberts | 15 hacků: motion z reference, Mobbin, 5 agent check, Krug | vysoká |
| [6sZAZaQ5SNU](https://www.youtube.com/watch?v=6sZAZaQ5SNU) | Ben AI | 5 use cases, popis jen reklama | nízká |
| [OVrJePt-4bs](https://www.youtube.com/watch?v=OVrJePt-4bs) | Vika Taylor | Claude Design jako záložka, projekt = artifact | střední |
| [COJAZQM1aeQ](https://www.youtube.com/watch?v=COJAZQM1aeQ) | Claude | designér Anthropicu, 1:42 | střední |
| [QYCmaI_wooE](https://www.youtube.com/watch?v=QYCmaI_wooE) | Design with May | Kittl, #ad | nízká |
| [T5aFHHvIUcs](https://www.youtube.com/watch?v=T5aFHHvIUcs) | Escapism | značka LOWTIDE, FLORA MCP | střední |
| [j6rfwigv_1Y](https://www.youtube.com/watch?v=j6rfwigv_1Y) | UI Collective | 3 workflowy bez detailu | nízká |
| [r-MPiu0E4W4](https://www.youtube.com/watch?v=r-MPiu0E4W4) | UI Collective | 112 min, design engineer, skill z design direction | střední |
| [Oo-5AWdQAt8](https://www.youtube.com/watch?v=Oo-5AWdQAt8) | UI Collective | Claude, Antigravity, Figma | nízká |
| [j_ZPV10bu54](https://www.youtube.com/watch?v=j_ZPV10bu54) | UI Collective | Claude vs Codex, limity Claude Design, tokeny | střední |
| [9o-fe0noDFc](https://www.youtube.com/watch?v=9o-fe0noDFc) | UI Collective | Figma Skills a MCP | střední |
| [xmyRjfzRUOE](https://www.youtube.com/watch?v=xmyRjfzRUOE) | Brendan Jowett | logo a brand kit z URL reference | nízká |
| [aF57uCHuXgY](https://www.youtube.com/watch?v=aF57uCHuXgY) | Grace Leung | marketingový systém, skill, limity | střední až vysoká |
| [uzp1rAgKXfs](https://www.youtube.com/watch?v=uzp1rAgKXfs) | Brendan Jowett | Claude Code + GPT Image 2 | nízká |
| [7rRVwjzVQsc](https://www.youtube.com/watch?v=7rRVwjzVQsc) | Austin Marchese | 17 use cases, sponzor Anthropic | střední |
| [cM5n9priMjo](https://www.youtube.com/watch?v=cM5n9priMjo) | Jack Roberts | Design DNA skill, konzistence | vysoká |
| [7FU98O0JLHs](https://www.youtube.com/watch?v=7FU98O0JLHs) | Chase AI | anti-slop, Higgsfield MCP | nízká |
