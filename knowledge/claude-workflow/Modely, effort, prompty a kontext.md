---
typ: know-how
tema: Claude, modely, effort, prompting, kontext, Claude Design
zdroj: Anthropic docs (Effort, Prompting best practices), Anthropic Engineering (Effective context engineering), Claude Help Center (Claude Design, model a effort), Designer Fund (design tým Anthropicu). Převzato z projektu Second brain (09, 20. 10. 2026)
jistota: u každého tvrzení
datum: 2026-10-20
stav: platí do další verze modelů, ověřovat
aktualizovano: 2026-12-15
---
# Modely, effort, prompty a kontext pro branding a design

## Fakta (oficiální zdroje)
- **Model a effort jsou dvě páky.** Model = strop schopností, effort = kolik práce vloží do odpovědi. (vysoká)
- **Opus 5.5 má výchozí effort medium**, adaptivní přemýšlení vždy zapnuté. (vysoká)
- **Sonnet 5.5:** chat a rychlost medium nebo low, vícekrokové úkoly medium, těžké high. (vysoká)
- **Haiku 5.5:** výchozí medium, low na chat a hromadné věci. Na low v dlouhých úkolech častěji vynechá kontrolu. (vysoká)
- **Když odpověď na nižším effortu vyjde mělce, zvedni effort, neobcházej to promptem.** (vysoká)
- Model a effort jde měnit kdykoli v konverzaci, platí od další odpovědi. (vysoká)
- **Claude Design:** komentáře na cílené změny komponent, chat na strukturální změny, přímá editace na rychlé vizuální úpravy. Konkrétní zpětná vazba, žádat 2 až 3 varianty. Bez design systému je výstup funkční, ale generický. (vysoká)
- Známý bug: komentáře občas nejsou vidět. Když je Claude nevezme, vlož je do chatu. (vysoká)

## Praxe
- Designérka v Anthropicu: 5 variant, Claude doporučí nejsilnější s odůvodněním, rozhodne člověk. (střední, jeden případ)
- Sonnet na objem, Haiku na levné průchody, Opus na nejtěžší kus, nebo Sonnet dělá a Opus kontroluje. (střední, praktici)

## Hypotézy k ověření
- Haiku v exploraci na kvantitu. Že dává rozmanitější nápady, doložené není. (nízká)
- Míchání modelů proti zestejnění. Test: stejný brief na Haiku, Sonnet, Opus, slepě seřadit. (nízká)

## Routovací tabulka (doporučení)
| Úkol | Model | Effort |
|---|---|---|
| Strategie, positioning, red team, finální kritika | Opus 5.5 | medium, klíčová rozhodnutí high |
| Nový směr v Claude Design | Opus 5.5 | medium |
| Dávka mechanických komentů v Claude Design | Sonnet 5.5 | low až medium |
| Úsudkové komenty ("víc premium") | Opus 5.5 | medium, dávky 3 až 5 |
| Kvantita v exploraci | Haiku nebo Sonnet, výběr Opusem | low až medium |
| Rešerše se zdroji | Opus 5.5 | medium až high |
| Zápis do vaultu, formátování, překlad | Sonnet nebo Haiku | low |
| Subagenti v agentech | Sonnet nebo Haiku | low |
| Lehký chat | Sonnet 5.5 | low až medium |

Pravidlo: když na nižším nastavení dvakrát po sobě opravuješ výsledek, jdi o stupeň výš.

## Prompty a kontext
- **Kontext je omezený rozpočet pozornosti.** Nejmenší sada informací s vysokým signálem, víc textu může výsledek zhoršit. (vysoká)
- **Načítat podle potřeby** (progressive disclosure). Skilly: model vidí název a popis, SKILL.md načte až při použití. (vysoká)
- **SKILL.md stručný**, detaily do referenčních souborů o úroveň níž. (vysoká)
- **Strukturované poznámky mimo kontext** (soubory, paměť) pro dlouhé úkoly. (vysoká)
- **Příklady jsou nejspolehlivější páka na formát a tón.** 3 až 5, oddělené tagy. (vysoká)
- **Claude jako chytrý nový kolega bez kontextu:** vysvětlit proč, ne jen co. (vysoká)
- **Dlouhé podklady nahoru, dotaz a instrukce dolů.** (vysoká)
- **XML tagy**, když se míchají instrukce, kontext, příklady a vstupy. (vysoká)

## Kde co v Claude žije (stav 20. 10. 2026)
| Místo | Co | Vidí jiné konverzace? |
|---|---|---|
| Soubory projektu | knowledgebase projektu | ano, v rámci projektu |
| Artifacty (Docs, Slides, Design, stránky) | patří k účtu, ne k projektu | ano, z jakékoli konverzace přes odkaz nebo název |
| Paměť Claude | fakta o mně, ukládá se sama | ano (část jen v projektu) |
| Vault na Macu | druhý mozek | jen konverzace s připojenou složkou (připojení platí pro konverzaci) |
| Konverzace | chat, pracovní soubory | ne |

- "Add to project" u souboru, který Claude už zapsal do projektu, nedělat: vznikne duplikát.
- PDF a obrázky do projektu přidává Kuba, Claude k nim píše MD výtah.
- Vault pro všechny konverzace: lokální MCP server nad složkou vaultu v desktop aplikaci (funguje jen když Mac běží). Zatím nenastaveno.

## Dělba práce mezi modely v jedné session (vyzkoušeno 30. 11. 2026, jistota střední, jeden případ)
Případ: zlepšení dotazníku pro klienta (cíl, UX, texty), Kubovo zadání „pusť si fable subagenta“.
- **Fable jako subagent na návrh.** Dostal úplný brief (cíl, Kubovy komentáře doslova, cesty ke zdrojům v repu, co dodat a v jaké formě, „nic neměň, zapiš návrh do souboru“). Za 7 minut vrátil ostrý rozbor, mapu otázka → rozhodnutí a plán implementace se zdroji u každého tvrzení. Hodnotu dal hlavně v tom, co vyhodit a proč. [praxe]
- **Opus rozhoduje a implementuje.** Návrh nepřebírat celý: tam, kde šel proti výslovnému Kubovu přání (víc písem, hodnoty), vyhrálo Kubovo slovo. Implementaci, test v prohlížeči a opravy dělat v hlavní session, kde je kontext. [praxe]
- **Sonnet řídí Gemini** podle skillu `gemini-oponent` (naslepo, pak kritika v novém chatu) a vrací tabulku změn se zamítnutými návrhy a důvody. Z 15 návrhů prošlo 13; Gemini vymýšlelo funkce a fakta, Sonnet je sám vyřadil. [praxe]
- **Proč subagent a ne přepnutí celé session:** subagent nese jen svůj brief, ne celou historii, takže je levnější a jeho pohled není zatížený předchozími rozhodnutími. Přepnout celou session dává smysl u dlouhé práce v jednom modelu. [hypotéza z jednoho případu]
- **Brief je páka.** Odkazy na soubory místo jejich obsahu, Kubovy věty doslova, výstup do souboru, jasné „neměň“. Bez toho by subagent hledal sám a vrátil obecnosti. [praxe]

## Spotřeba tokenů: co ji opravdu žere (měřeno z přepisů session 28. 11. až 2. 12. 2026, jistota vysoká pro tohle období)
Měřeno skriptem `scripts/spotreba.py` (přepisy v `~/.claude/projects`) (vážené jako cena: vstup 1, zápis cache 1,25, čtení cache 0,1, výstup 5). Celkem asi 270 M vážených tokenů ve 39 session, 30. 11. byl nejdražší den (asi 148 M). Plán Max (nástroj get_usage chybně hlásí Pro), 2. 12. ráno týdenní limit na 75 %; celý týden odhadem asi 340 M vážených tokenů (2,5 miliardy hrubých), bez claude.ai chatů a cloudových rutin.
- [důkaz] **Velikost kontextu je hlavní cena.** Každé volání nástroje znovu čte celý kontext. Čtyři nejdražší session (hradní hra, osobní projekt kolo 2, klient B dotazník, nastavení git kořene) daly 68 % spotřeby a běžely na 300 až 965 tisících tokenů kontextu; průměrné volání v nejdražší četlo asi 500 tisíc tokenů. Jedno volání při 600 tisících stojí zhruba desetkrát víc než při 60 tisících.
- [důkaz] **Auto-compact je u 1M okna až na 97 %,** takže session roste skoro do milionu. Dá se stáhnout nastavením `autoCompactWindow` (počet tokenů, nejméně 100 tisíc) v `~/.claude/settings.json` nebo příkazem /autocompact.
- [důkaz] **Session přes několik dní** (hlavní pracovní, osobní projekt, klient B) nesou celou historii do každého dalšího úkolu. Nový úkol v nové session začíná na pevném základu asi 85 tisíc (nástroje, MCP, paměť, skilly, systémový prompt).
- [důkaz] **Týden po změně (2. až 8. 12. proti 25. 11. až 1. 12. 2026):** denní rytmus s čerstvými bočními session a hlídač kontextu od 350k snížily průměrný kontext kroku hlavních session z 409k na 308k a podíl ceny z kroků nad 350k z 63 % na 38 %. Celková spotřeba přesto stoupla (69 → 88 M vážených za den), protože session bylo 128 místo 52 (víc práce, Fable běhy). Auto-compact 1M nechat, hlídač nechat jen jako připomínku logu. Měřeno `spotreba.py` a ad hoc skriptem po týdnech.
- [důkaz] **Subagenti** nejsou zadarmo, ale levnější než totéž v hlavní session: u hry 47 %, u osobní projekt 38 % spotřeby session, protože každý začíná na malém kontextu.
- [praxe] **Recenzní subagent nad deckem** (PNG slidů, data, povinné otázky, tabulka nálezů) stál 1 až 2 minuty a asi 110 tisíc tokenů; panel tří až čtyř rolí tedy 330 až 440 tisíc. Proto kontrola jednou na verzi, ne na draft (`workflows/kontrola-agenty.md`). Čtvrtá role (behaviorální psycholog) se ze dvou třetin kryla se zákazníkem, sloučit. (jeden případ, 5. 11. 2026)
- [důkaz] Plánované úlohy na Macu (správce, ranní přehled, připomínky) dohromady pod 5 %. Cloudové rutiny (dashboard rozvoje, inbox) tímhle měřením nejsou vidět.
- [důkaz] I malé vedlejší úkoly (mail kolega klienta, srovnání manuálu) četly průměrně přes 200 tisíc na krok: vedlejší session založené jako `fork` dědí celou rozjetou konverzaci. Čerstvá session s briefem začíná kolem 100 tisíc.
- [praxe] Co pomáhá: jeden úkol = jedna session (vedlejší session na úkol, hlavní jen řídí), velké čtení a rešerše do subagenta, hotový úkol uzavřít a další začít čistě, u dlouhé práce stav v `LOG.md` a nová session místo pokračování ve staré. Komentáře posílat hromadně v jedné zprávě, ne po jednom.

## Komentáře v artefaktech a spotřeba (praxe, 3. 12. 2026)
- Cenu dělá počet kol, ne délka komentářů: každá zpráva nebo komentář poslaný Claudovi spustí kolo, které znovu čte celou konverzaci. [praxe]
- Nejlevnější: nasázet všechny komentáře naráz bez „Send to Claude“ a pak v chatu jednou „zkontroluj komenty“ = jedno čtení, jedno kolo úprav, jedna nová verze. [praxe]
- Pět konkrétních komentářů na slide stojí skoro stejně jako jeden souhrnný; konkrétní ušetří další kolo, protože se nehádá. [hypotéza]
- Zavírání komentářů šetří málo; hlavně brání tomu, aby se vyřízené řešilo znovu. Claude vyřízená vlákna zavírá sám (jen ta poslaná Claudovi). [praxe]
