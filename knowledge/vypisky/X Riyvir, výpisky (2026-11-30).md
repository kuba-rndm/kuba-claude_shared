---
zdroj: x.com/Riyvir (profil, přečteno asi 140 vlastních postů a citací z 7. 9. až 29. 11. 2026; plné texty 14 postů otevřeny jednotlivě, např. https://x.com/Riyvir/status/2126768135512748128, https://x.com/Riyvir/status/2125643219065327705, https://x.com/Riyvir/status/2125680956803825721, https://x.com/Riyvir/status/2125318544464412804, https://x.com/Riyvir/status/2124259024309002587, https://x.com/Riyvir/status/2123869023012258066, https://x.com/Riyvir/status/2123144251425128494, https://x.com/Riyvir/status/2124593795270627598, https://x.com/Riyvir/status/2127130480399335827, https://x.com/Riyvir/status/2107583865141485709, https://x.com/Riyvir/status/2106107916050935902); weby lunagraph.com a neithernor.studio
jistota: střední (vlastní tvrzení autora, čísla bez důkazu)
aktualizovano: 2026-11-30
---

# X @Riyvir (River Marchand), výpisky

## Kdo to je
Zakladatel studia neither___nor (web neithernor.studio: "brand and product design for tech companies", reference Google Doodles, Nike Virtual Studios, Mozilla.Social, Webflow, AngelList, Greyscalegorilla) a zakládající design engineer v Lunagraph. 15 let brand a produktový designér, dnes dělá vše v kódu s týmem 4 až 6 agentů. Přečteno asi 140 vlastních postů a citací (7. 9. až 29. 11. 2026), 14 z nich v plném znění. Asi polovina jsou krátké hlášky a citace cizích postů, podstatných je kolem 25. [praxe, vlastní tvrzení]

## Co z toho pro Kubu
- Nejbližší Kubovi ze všech sledovaných: brand projekt, agenti a kód. Jeho model (jeden člověk, 4 až 6 agentů, "systems over slot machines") je přesně to, co si Kuba staví.
- Předávka brandu jako živý systém (generátor motivu, agentní design systém, CMS pro agenty klienta, voice guide) místo statického PDF je konkrétní nabídka do Kubových brand projektů.
- Dva triky na řízení agentů, které jdou vyzkoušet hned: reference s popisem, co se z které líbí, a "opakovaná chyba se opraví v systému, ne v promptu".
- Brand belief workshop (emoce, bezpečný prostor) je dobrý úvodní blok diagnostiky.
- Tvrdí, že u loga, písma a creative direction je AI pořád špatná a dělá je sám. To sedí s Kubovou pozicí (řemeslo a vkus nad agenty).
- Pozor na marketing: většina postů zároveň prodává Lunagraph.

## Vizuální inspirace
- https://x.com/Riyvir/status/2125680956803825721 : Immigration Pathways. Poster videa (viděl jsem): web s tmavě vínovým pozadím, serif nadpis ("Build your future with immigration support tailored for your case") v krémové barvě, zlatá CTA, pod tím bílá karta s fotkou, profilem a třemi kroky. Pozadí nese jemné linky guilloché (ochranný vzor pasů a víz), generované vlastním nástrojem na každý refresh. Technika: kód plus vlastní generátor v design systému klienta. Videa samotná jsem nepřehrál, jen úvodní snímek.
- https://x.com/Riyvir/status/2126768135512748128 : video k brand belief workshopu (25,8 tisíce zobrazení). Poster: šedá mřížka, vějíř karet v pastelových barvách (modrá, zelená, růžová, žlutá), na každé symetrický pixelový "Rorschach" vzor v černé, červené, žluté a modré, vpravo nahoře neithernor.studio. Technika: generativní pixelová grafika z kódu, sklad karet jako identita studia.
- https://x.com/Riyvir/status/2125643219065327705 : video k workflow. Poster: světle šedé pole a logo studia z pixelových čtverců (X ze 4 tmavých čtverců, jeden červený, jeden modrý). Minimalistický motion znak.
- https://x.com/Riyvir/status/2107583865141485709 : video 11 minut o 6 týdnech stavění Lunagraph (82 PR), obsah videa neviděl, jen poster.

## Postupy, AI a nástroje
- **Brand belief workshop** (https://x.com/Riyvir/status/2126768135512748128). Otázky pro zakladatele: co je podle vás rozbité, co ostatní přijímají; jaké otázky se bojíte položit zákazníkům; zaslouží si firma existovat. Smysl: v malé skupině vytvořit bezpečný prostor, aby nevyhrál ten, kdo mluví nejvíc. [praxe/názor]. Zkusit: přidat jako úvodní blok do workshopů v `kuba-claude/knowledge/branding/`.
- **Šestikrokové workflow** (https://x.com/Riyvir/status/2125643219065327705): 1) nahrát každou schůzku a dát agentům, 2) první draft z hotového design systému (shadcn), 3) agenti navrhnou 20 variací a ukážou jen ty přes "taste bar", 4) každý prvek na komponentu, aby agenti remixovali systém, 5) hodiny ladění detailů a oprava každé opakované chyby v systému, 6) předávka do kódu nebo Figmy. "Systems over slot machines." [praxe]. Zkusit: porovnat s `kuba-claude/workflows/smycka-na-projektu.md`, doplnit krok 5.
- **Reference s popisem** (https://x.com/Riyvir/status/2124259024309002587): jedna reference s "líbí se mi" dá téměř kopii, hromada bez popisu dá chaos. Funguje: 2 až 3 reference, u každé co se líbí (písmo z 1, barvy z 2, vzory z 3) a "nic nekopíruj, spoj to". [praxe, bez testu]. Zkusit: přímo do briefu pro agenty v `designing-visuals` a `brand-studio`.
- **Smyčka frustrace** (https://x.com/Riyvir/status/2106107916050935902): když agent mine cíl, zeptá se proč to udělal, odpověď ukáže slepé místo v design systému, opravu zapíše do systému a jede dál. [praxe]. Zkusit: pasti a pravidla v `knowledge/pasti.md` fungují stejně, zachovat.
- **Živá předávka brandu** (https://x.com/Riyvir/status/2125680956803825721): generátor motivu, agentní design systém držící značku na brandu, CMS pro agenty klienta, voice guide proti "slop" textům. [praxe]. Zkusit: nabídkový prvek pro Kubovy brand projekty.
- **Provoz studia s agenty** (https://x.com/Riyvir/status/2123869023012258066): tvrdí zhruba ztrojnásobení příjmu; agenti dělají první draft z poznámek ze schůzek a běží jako chief of staff, project manager, CFO, content strategist, osobní asistent. Sweet spot 4 až 6 agentů, ne stovky. [vlastní tvrzení, bez důkazu]
- **Halucinace v regulovaném produktu** (https://x.com/Riyvir/status/2123144251425128494): agent čte klientovy dokumenty, každá odpověď odkazuje na zdroj, druhý agent kontroluje proti zdroji, každé rozhodnutí se loguje. Dobrý argumentační vzor pro prodej agentního produktu opatrným klientům. [praxe]
- **Klientské AI návrhy jako brief** (https://x.com/Riyvir/status/2124593795270627598): klient poslal rozházený layout z Claude; ukázal, co je pro něj v příběhu hlavní a co vyžaduje zákon. Zkusit: žádat od klientů hrubé AI skici při kickoffu.
- Další myšlenky: "all design is anticipating needs" (28. 10.), taste = obsession x time (11. 11.), "no spring and bounce animations in UI" (8. 10.), kód není zdrojem pravdy design systému (10. 10.), design v kódu kvůli ztrátě při předávce (https://x.com/Riyvir/status/2127130480399335827). [názory]

## Nástroje a odkazy
- Lunagraph (lunagraph.com, otevřeno): desktopová designová plocha, kde je každá vrstva React kód; stylování, komponenty se stavy, props, export React kódu nebo odeslání agentovi; import design systému z kódu (shadcn, Tailwind, CSS proměnné), vlastní agent (Claude Code, Codex, Cursor) přes MCP nebo chat, komentáře pro agenty, Chrome rozšíření na zachycení živého webu. Ukázkové demo je ovládací panel mise. Pro Kubu: zkusit jen jako experiment, jeho stack je Claude Code, ale myšlenka "design vrstva nad kódem" je užitečná. Stojí za to: spíš ne teď (je to jiná kategorie než jeho workflow), ale sledovat.
- neithernor.studio (otevřeno): portfolio, jen seznam klientů a projektů bez popisů. Ne.
- https://x.com/putrikarunian/status/2125662390004129832 : Putri Karunia (Lunagraph) o agentovi, co odpovídá vizuálně místo zdí textu. Obsah v kartě zkrácený, plný jsem neotevřel.
- Zmíněné cizí nástroje (jen názvy v citacích): Graphical od joshpuckett (nástroj na vizuální jazyk pro agenty), Elyx, Conductor (Meta), inflight (feedback pro prototypy), swiped.design, skill na mazání zbytečných UI textů (paste.rachel.systems, 17. 9.). Neotevřeno.

## Ostatní
- 2 noví klienti (krypto brand sprint na 2 týdny plus retainer, 28. 11.). Jen kontext.
- Žertovné posty o Claude (odhady času, "going to bed"), názory na hlasovou diktaci, brýle a cloudové AI. Nízká hodnota.
- Rozptyl: autor píše hodně o Lunagraph, takže čísla a nadšení čte jako reklamu.
