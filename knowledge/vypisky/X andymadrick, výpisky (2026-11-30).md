---
zdroj: x.com/andymadrick (profil, přečteno 98 vlastních postů a citací z 25. 2. až 25. 11. 2026; plný text otevřen u https://x.com/andymadrick/status/2095287853450399859 a článku https://x.com/johnbai/status/2092019324797989023; další https://x.com/andymadrick/status/2112709462884839454, https://x.com/andymadrick/status/2124986603118735826, https://x.com/andymadrick/status/2114821495713329430, https://x.com/andymadrick/status/2088420142489420106, https://x.com/andymadrick/status/2076771263763382532, https://x.com/andymadrick/status/2035136980724719695, https://x.com/andymadrick/status/2028660129848303911, https://x.com/andymadrick/status/2027212088326647877, https://x.com/andymadrick/status/2035010316845949293, https://x.com/andymadrick/status/2029743774872850439)
jistota: střední
aktualizovano: 2026-11-30
---

# X @andymadrick (andy), výpisky

## Kdo to je
Produktový designér, který staví v kódu. Kariéra v 2026 podle postů: Notion (do 16. 7., dashboardy, AI meeting notes, kredity, modály), pak Cursor (červenec až srpen), SpaceXAI (Grok Bot, loading indikátor v Grok), a od 21. 10. 2026 Anthropic, kde "designs Claude Code" (pinned post, 39 tisíc zobrazení). Učí placený kurz Craft at Speed (Maven, 30 lekcí o tvorbě UI s AI nástroji) a pořádá demo večery. Přečteno 98 postů, z toho asi 40 je jeho vlastních, zbytek citace kolegů. Důležitá oprava prvního průchodu: nejde o zdroj z léta, ale o souvislou osu od února s několika pracovišti, a poslední část je Claude Code. [praxe]

## Co z toho pro Kubu
- Je to designér uvnitř týmu Claude Code, takže jeho posty ukazují, kam se produkt vyvíjí (nový postranní panel s taby 23. 11., "Install as app" pro artefakty 25. 11.). Užitečné pro Kubovy artefakty a dashboardy.
- Vzorový přístup k vizuálním prototypům: pro každý prvek postavit malý ladící dev server s ovladači (parametry), pak ladit očima ("orbital lab", animační playground).
- Silný cit pro restraint: vypadá to jako Notion estetika, jemné šedé UI, hodně prázdna, veřejně dostupná umělecká díla jako obálky a modaly. Dobrá reference pro Kubovy dashboardy (už mají vlastní design systém, takže jen inspirace).
- Praktické: "kuratorská vrstva produktu" (malby jako obálky) a jednoúčelový agent s pamětí v databázi.
- Pozor: zdroje jsou jeho vlastní demo, ne měření. Kurz prodává, takže tvrzení typu "design systém za 2 dny" čte jako marketing.

## Vizuální inspirace
- https://x.com/andymadrick/status/2114821495713329430 (26. 10.): nový loading indikátor v Grok, 27 bodů v krychli nebo kouli, postavený v "orbital lab" (dev server s ovladači). Dvě videa; poster je bílá obrazovka mobilu s klávesnicí a krátkým textem, vlastní animace tam není vidět. Technika: bodový 3D útvar v kódu, na webu vypadal slabě, na 3x retina displeji dobře.
- https://x.com/andymadrick/status/2029743774872850439 (6. 3., kredity v Notionu, 5 médií): pozadí mnoha pokusů, první snímek je světlý Notion panel s plynulou šedou plochou grafu (kumulativní využití jako jemný kužel čar), vlevo postranní lišta. Technika: poctivé UI s minimem barvy, zkoušky grafu. Obsah ostatních je jen v tiskovém náhledu.
- https://x.com/andymadrick/status/2028660129848303911 (3. 3.): klasické obrazy (public domain) vložené do produktového UI, oznamovací modály. Snímek: sepia modal ve světlém okně, nadpis v serifu ("Powered by Notion AI"), vpravo kolonka s ikonami a malba jako rastr. Technika: obrazové okno ve fixním layoutu.
- https://x.com/andymadrick/status/2031179177496555547 (10. 3.): dashboard mock pro Notion, bílé okno na barevném abstraktním malířském pozadí (zelená, žlutá, modrá), v něm sloupcový graf, tabulka, modré CTA. Technika: Figma plus dev kit.
- https://x.com/andymadrick/status/2035010316845949293 (20. 3.): spec obrazovka, snímek: bílá plocha s tenkou kótou a oranžovými rozměry kolem vstupního pole ("Hudson 5.1"), klasický redline spec. Autor lituje, že je Figma MCP nahradil.
- https://x.com/andymadrick/status/2124986603118735826 (23. 11.): "my first ship with the team", nový panel Claude Code na desktopu (taby), tmavé okno s chatem a seznamem souborů vpravo.
- https://x.com/andymadrick/status/2027212088326647877 (27. 2.): prototyp skateboardu (UI z Tome) v Notionu, video. Neviděl jsem pohyb.
- https://x.com/andymadrick/status/2076771263763382532 (13. 7.): omnibar v Notionu, video, nepřehráno. https://x.com/andymadrick/status/2035136980724719695: "notch" pro meeting notes, video (29 tisíc zobrazení), nepřehráno.

## Postupy, AI a nástroje
- **Ladicí dev server na jeden prvek** (https://x.com/andymadrick/status/2114821495713329430): pro vizuální prvek (loader, motiv) vzniká malý lokální web s ovladači všech parametrů, takže se hodnoty ladí oči a pak se zapíšou. Totéž popisuje John Bai ("Motion God"): playground na localhostu kolem skutečného animation spec souboru, ladění časování, pružin, měřítka, easingu a krátké srovnávací pokyny ("hold the look down-left longer"). [praxe, doloženo videi]. Zkusit: pro identitní motivy (generativní grafika v panelu parametrů); doplnit do `kuba-claude/knowledge/remeslo/` jako postup pro motion a generativní grafiku.
- **Design systém za 2 dny** (https://x.com/andymadrick/status/2088420142489420106): s @flowstated, "lotta agents" v Cursoru a Figmě, plus ruční doladění; 33 tisíc zobrazení. [vlastní tvrzení, bez ukázky]
- **Agent specializovaných rolí** (článek Johna Baie, otevřen celý): čtyři boty, každý s jednou rolí: Figma Bro (opakovaná produkce ve Figmě), Motion God (prototypy pohybu), Experiments (nápady zhmotnit dřív, než je jasné, zda mají smysl), Devbot (odpovědi na engineering otázky). Boti si delegují a vracejí práci. Příklad: tři varianty přístupu k botovi (notch, vykukující postava z rohu plochy, následující kurzor). Platforma je Grok Bot od SpaceXAI, ne Claude. [praxe]. Zkusit: rozdělení rolí agentů podle `workflows/smycka-na-projektu.md` (kreátor, kritik) a přidat roli "Experiments".
- **Jednoúčelový agent s pamětí v databázi** (https://x.com/andymadrick/status/2095287853450399859, 47,9 tisíce zobrazení): coffee companion. Řekneš, jaká máš zrna, navrhne recept, po vaření zapíše poznámky do Notion databáze a příště z historie upraví poměr, mletí a teplotu. [praxe, demo]. Zkusit: stejný vzor pro Kubu (Claude agent plus tabulka v `osobni`), např. recepty.
- **Parametrické 3D prvky** a "kurátorská vrstva": veřejná malířská díla v produktu (obálky, modaly). [praxe]
- Poznámky bez detailu: "fable 5.1: pretty good designer" (3. 9.), Raycast v2 dictation místo Wispr Flow, Conductor v práci.

## Nástroje a odkazy
- https://x.com/johnbai/status/2092019324797989023 : článek Designing Grok Bot with Grok Bot (5 minut čtení, otevřeno celé). Obsah viz výše. Ano, přečíst celé kvůli konkrétním ukázkám role-agentů a motion playgroundu.
- Grok Bot (x.ai/bot): platforma AI týmových botů, kde bot nosí vlastní počítač a paměť. Nepoužitelné pro Kubu, jiný ekosystém, ale zajímavé pro porovnání.
- Craft at Speed (maven.com/andy-madrick/craft-at-speed): odkaz z postu vrací 404, kurz je pravděpodobně přesunutý. Obsah z postů: 30 lekcí, živé sezení, konzultace; není nutné.
- ridd podcast s Andym (květen, youtube.com): "design a prototyp v kódu s inženýry", neotevřeno.
- Zmíněno bez otevření: Notion jako kód (TypeScript), Conductor, Raycast v2, Figma MCP, https://x.com/trq212 (Thariq o skicování ve Figmě a doladění Claude Codem).

## Ostatní
- Osobní (svatba, barvení vlasů, stěhování do SF), kolegové, zaměstnání a hiring posty. Nízká hodnota.
- Rada ohledně pohovorů: žádat zpětnou vazbu a zkoušet víckrát (22. 10.).
- Žertovné, krátké komentáře k produktům.
