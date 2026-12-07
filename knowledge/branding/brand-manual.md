---
tema: Brand manuál a design systém jako pracovní nástroj (struktura, kódy, škála, grid, layouty, fakta, jazyk, AI, art direction)
zdroj: Vault inbox, sběr 25. 11. 2026 (FVE klient 23. 10. až 20. 11., Branding 21. 10. až 25. 11. 2026); sběr z food klienta 26. 11. 2026 (manuál 1.0 až 1.7.4, noční běhy 6., 9. a 10. 11., evaluace, experiment „z 8 na 12“, rozhodnutí 25. 10. až 23. 11.)
jistota: střední (u každého bodu zvlášť)
aktualizovano: 2026-11-26
---

# Brand manuál

Související: `identita-craft.md` (typografie, okraje, logo), `claimy-a-regulace.md`, `brand-soubory-pro-ai.md`, `../prace/Agentní běh s kritiky (šablona promptu).md` (noční stavba s kritiky), `../pasti.md`.

## Co drží a co se točí (střední, závěr je názor Clauda)
- Jeden manuál přes desítky verzí za 6 týdnů: jádro (hlas, nepřítel, mise, hlavní principy) bylo hotové v první verzi. Zbytek práce šel do důkazů, příkladů, systému a čištění claimů, růst počtu slidů skoro celý do appendixu s pravidly designu.
- Nejčastěji se měnila zastřešující věta. Cover si přitom nechal starou.
- Pravidlo: zmrazit jádro dřív a nepřepisovat ho v každém kole.
- [praxe] Druhý případ to potvrdil: obsahové jádro stálo od konce října, hýbala se jen umbrella a design. Kubova vlastní diagnóza: „piplání je ve verzích, ne v obsahu“. Verze 1.2 proto měnila málo strategie a hodně struktury, důkazů a layoutu. (případ: e-shop s výživou (bývalý zaměstnavatel))

## Systém jako pár kódů, ne seznam bloků (střední, Kuba rozhodl)
- [praxe] Osm „stavebních bloků“ se v pozdější verzi nahradilo čtyřmi kódy plus katalogem layoutů. Kód je věc, podle které značku poznáš i bez loga: obal (kde každý kus začíná: kopíruj layout, písmo a pořadí), skutečné jídlo nebo produkt, typografický kód (tučné písmo nese sdělení, barva jen z produktu), grid a layouty. (případ: e-shop s výživou (bývalý zaměstnavatel))
- Základ jednou větou: jeden font, dva řezy, jedna věc obrovská, zbytek malý. Design nese informaci, nikdy nezakrývá její nedostatek.
- Ke kódům napsat **zamčeno / volné**: zamčená čísla formátu, živá plocha, hrany na gridu, stupně písma; volný obrázek, split, opuštění gridu celým kusem (jen jedna věc na kus).
- **80 % šablony, 20 % nápady.** Říct, co se neláme nikdy (fakta, skutečný produkt).
- Test na každý kus: zakryj logo, je to pořád naše?

## Škála písma (střední, otestováno na slidech a sociálních formátech)
- [praxe] Pevná škála stupňů a mezi nimi nic (případ: 16 / 24 / 36 / 48 / 72 / 144 / 288 / 400). Tým nemá vymýšlet velikost, jen vybrat stupeň.
- Kontrast: skok aspoň o dva stupně (288 s 36, 144 s 48, 72 s 24). Výjimky vypsat jménem (lockup, promo cena), jinak nejsou.
- Proklad a prostrkání jako tabulka podle stupně: velké těsně (85 až 95 %), text volněji (105 až 140 %); prostrkání záporné jen od velkých stupňů, pod tím nula, nikdy kladné.
- Řezy podle role (nadpis, text, popisek), ne podle chuti. „Nikdy kapitálky“ a podobné zákazy psát přímo k písmu.
- Hierarchie a fonty pro partnery: firemní font uvnitř, otevřený (Inter) pro web, Docs a partnery, systémový nouzově. Vše vypsat na jednom místě.
- Pravidla v manuálu sázet čitelně (aspoň 24 px na slidu 1920). Závazné pravidlo v 16px poznámce kritici i testeři přehlédli. (případ: e-shop s výživou (bývalý zaměstnavatel), evaluace 1.2)

## Okraje a grid pro všechny formáty (střední)
- Vzorec okraje je v `identita-craft.md` (kratší strana ÷ 15 pro obrazovku, zeď a papír, ÷ 10 pro telefon a sociální).
- [praxe] Jeden grid na všem: 12 sloupců ve čtyřech blocích po třech a 12 řad (6, kde by řada byla nižší než mezera). Text začíná na okraji nebo hraně bloku, nikdy v mezeře. Nadpisy sedí na linii řady. Prázdné bloky jsou klid, ne chyba. (případ: e-shop s výživou (bývalý zaměstnavatel))
- Tabulka formátů do přílohy: formát, rozměr, okraj, sloupec, řada, živá plocha (zóny platformy). Zóny platformy jsou samostatná vrstva, před exportem vypnout.
- [praxe] Do tabulky patří i formáty, na které se zapomíná: web banner, hero e-shopu, link preview, roll-up, billboard, mobil web. Test použitelnosti padl právě na chybějícím web banneru.
- Jedna odpověď na jednu otázku a čísla, která se shodují mezi slidem a přílohou. Výjimky (mezera na mobilu, sazba A4) napsat výslovně.
- Mimo grid vypsat jménem (obaly, produktové fotky e-shopu).

## Katalog layoutů podle práce kusu (střední, návrh Clauda, Kuba přijal do manuálu)
Každý layout jednou větou, kdy ho použít, a co je v něm zamčené. Ověřená sada (případ: e-shop s výživou (bývalý zaměstnavatel)):
- **Etiketa v ploše:** zkopíruj obal na texturu produktu. Vynechávat lze, přesouvat ne. Je-li obal v obraze, neopakuj etiketu, přidej jeden fakt.
- **Render na bílé:** základ. Bez stínu a pozadí, informace v rozích živé plochy.
- **Rohy:** tři varianty podle práce (značka: krátký claim a logo; produkt: jméno a spec; edukace: bez loga).
- **Velké písmo:** jedna věta, omezený počet řádků, na bílé.
- **Split:** na polovině nebo třetině, šev uprostřed mezery, bez linky.
- **Švýcarský grid:** pro sortiment a prodejnu, prázdné buňky záměrně.
- **Produkt:** jeden produkt, jeden důvod. Číslo s jednotkou, bází a zdrojem, cena nikdy téma.
- [praxe] Monotonie je skutečný problém: v jedné verzi byla většina slidů nadpis 144 nad čtyřmi sloupci textu 24 px s prázdným středem. Opravovat tam, kde to láme vlastní art direction, ne všude.

## Struktura manuálu (střední)
### Manuál, podle kterého se dá hned dělat, 17 slidů (FVE klient)
Pořadí: titulka · umbrela (claim, tři pilíře) · persony (hypotézy označené) · umbrela × segmenty (komu, sdělení, důkaz, vstupní nabídka) · jak mluvíme · logo · barvy v poměru skutečných ploch · písmo (role × velikost na slidu a v dokumentu) · layout slidu jednou větou · výkres · sada ilustrací · pět opakovaných prvků s rozměry · kostra nabídky · symbol · „Nikdy“ · tři kroky práce · výstupy s odkazy · otevřené věci.
- Každý nadpis je pravidlo, ne název kapitoly („Navy nese plochu, žlutá je jediný akcent“).
- Strukturu jako celek Kuba nekomentoval, jednotlivosti opravoval.

### Pořadí Proč, Co, Jak, Kdo (střední, food klient)
- [praxe] Přeskupení stejného obsahu do Proč (problém, mise, vize), Co (sortiment, kde koupit, standard), Jak (fakta, hlas, prodej, look, checklist), Kdo (kdo co drží) vyhrálo nad původními čtyřmi díly, které otevíraly pravidly loga. Čerství kritici dali přeskupené verzi víc ve všech kategoriích.
- Na začátek jedna strana „celá značka jako etiketa“ (název, co to je, složení, obsahuje, neobsahuje, výživové hodnoty, návod, vyrobil, minimální trvanlivost). Funguje u značek, které mají vlastní formální jazyk (obal, výkres, protokol). (případ: e-shop s výživou (bývalý zaměstnavatel))
- Eyebrow jako otázka, nadpis jako odpověď: manuál jde číst jen po nadpisech.
- [praxe] Dva paralelní decky (krátký a dlouhý) se rozcházely. Lepší: krátká verze + moduly podle role (jídlo, strategie, komunikace, design). Dlouhá verze je krátká plus moduly, takže si nemůžou odporovat. (Kuba zvolil, 1.5)
- Pořadí verzí, které se vyplatilo: A = dotažení stávající, B = přestavba na stejném obsahu. Výsledek byl B se třemi nejsilnějšími slidy z A (důkazy, přepisy, logo). Archivovat A v souboru.

### Deset principů manuálu za 10/10 (střední, syntéza Clauda z veřejných manuálů, neotestováno na klientovi)
1. Sortiment je identita: vést produktem (IKEA). 2. Krédo se vejde na jednu stranu (Nike, Rams). 3. Každý princip dokazuje skutečná věc. 4. Číslo je hrdina, metoda je malé písmo (Apple). 5. Mantinely a dvojice před a po (Mailchimp, Monzo). 6. Vyprávěné jako cesta (Valve, Tesla Master Plan). 7. Vrstvy podle role: karta, průvodce, specifikace (NASA). 8. Dodržuje sám sebe, je to předmět, který si lidé nechají (Oatly). 9. Jmenuje nepřítele a odpoví na zjevnou kritiku. 10. Živý: s datem, vlastníkem a čitelný pro nástroje (GOV.UK, 37signals).
- Typicky slabé místo: dobré mantinely, slabé ukazování a důkaz na sobě. Manuál, jehož art direction zní „etiketa, velká“, byl obyčejný deck.
- Zrcadlo: polovina dobrého manuálu systému jsou aplikace v provozu.

### Polička plakátů, nebo deck (střední, Kuba rozhodl)
- [praxe] Experimentální forma „polička“: každá strana je hotový kus ve formátu postu na výšku, jeden ověřený fakt obrovský, skutečný produkt, pravidlo jako malé písmo. Strana přibude, až když je fakt ověřený. Kritici ji hodnotili nejvýš (je důkazem sama sebe).
- Proti: je to vzorník, ne příručka, drahá na údržbu s rostoucím sortimentem, nemá stranu publika. Kuba vybral evoluční deck jako obsahový základ a plakáty patří dovnitř jako důkazní slidy. Pravidlo: forma „důkaz sama sebe“ jako vrstva v decku, ne místo něj.

## Test použitelnosti manuálu (vysoká, opakovaně ve dvou kolech)
- Konkrétní role s konkrétními úkoly: post 4:5, CLV, prodejní web banner, popisek, odpověď na stížnost na cenu, týdenní plán, Black Friday. Výstup: zvládnu sám / zvládnu s dotazy / nezvládnu, plus co chybí.
- [praxe] Padá vždy to, co nemá formát a nakreslený příklad (banner bez specifikace). Black Friday z manuálu neuděláš: termíny, produkty a hloubka slevy jsou obchodní vstup. To napsat do manuálu jako hranici.

## Tři kroky pro tým bez designera (střední, jen návrh Clauda)
1. Vezmi šablonu z design systému, texty přepiš, pozice nech. 2. Při práci s AI vlož na začátek preprompt. 3. Projdi checklist (barvy, písmo, podíl akcentu, jen ověřená čísla).
Manuál končí tabulkou, kde každý výstup žije. Šablona + preprompt + checklist je přesně to, co pak použije skill.

## Design systém pro malou firmu: anatomie (střední, Kuba stavbu vedl)
- README: značka v kostce, jak mluvíme, logo s ochrannou zónou, barvy jako tokeny s rolí a kontrastními zákazy, písmo role × formát, signature device, layout, ilustrace, fotky a AI, výroba po touchpointech, otevřené otázky.
- Preprompt: dlouhý pro Clauda, krátký anglický pro generátory obrázků. Layouty: mřížka, okraje, opakované prvky („prvek / jak“), kostra nabídky. Dál ilustrace, art direction, persony, deset šablon s náhledem, JSON s evidencí assetů.
- Změny proti logu rozhodnutí, neověřené označit „ověřit“ přímo u tokenu.

## Jazyk značky (střední až vysoká)
### „Místo toho napište“ (střední)
Zákaz bez náhrady tým nepoužije. Ke každé zakázané frázi konkrétní náhrada z práce značky, tabulka Ne / Ano / Proč („Spolehlivý partner“ → „Uklidíme po sobě, a když se něco nepovede, řekneme to.“). Sloupec Proč učí princip, ne jen frázi (pryč přídavná jména, superlativ ven, žádná morálka, strach ven a rada dovnitř, poctivě, co tam je). Segment mění důraz a vstupní nabídku, ne tón ani vizuál. Persony jsou hypotéza, dokud je neověří výzkum (to Kuba schválil).

### Pravidla copy, která se osvědčila (vysoká, Kubova pravidla v manuálu food klienta)
- **Piš jako etiketa:** 1. číslo a co znamená, 2. odkud to je, 3. co chybí, řečeno přímo. Číslo a jednotka jsou dvě slova.
- **Test zaměnitelnosti:** když by to mohla říct jiná značka v kategorii, neřekneme to.
- **Hlas jako dvojice „jsme X, nikdy Y“** (přímí, ne agresivní; experti, ne v laboratorním plášti). Viz tři napětí v `Značka a identita, poučení z praxe.md`.
- **Tři úrovně slov:** zakázaná (premium, best, guilt-free, detox, superfood); podmíněná, jen s důkazem vedle (clean label, science-backed); výjimka jen s opravdu dobrým důvodem. Ve dvou jazycích, pokud značka mluví dvěma.
- **Kategorie, nikdy značky** konkurence. Chválit dobrou věc, i když není naše.
- **Námitky s odpovědí:** tři nejčastější („moc drahé“, „strašíte“, „tváříte se jako jediná správná volba“) a jednou větou, jak odpovědět.
- **Prodej:** fakt je nadpis, cena vedle o stupeň menší, dřívější cena jen podle pravidla (viz `claimy-a-regulace.md`). Žádný odpočet, falešné „bylo“, „poslední šance“. Black Friday je promo jako každé jiné.
- **Úrovně značení podle kanálu:** organic bez loga, prodej na vlastních kanálech bez loga a placený s logem, promo v šabloně, brand a outdoor vždy logo. „Volitelně“ není pravidlo.
- **Kanály s úkolem:** ke každému jedna věta, co má udělat (feed zastaví scroll jedním faktem, carousel naučí jednu kontrolu, poslední snímek dá cestu ven).
- **Komentáře a eskalace:** první řádek fakt nebo otázka, na kritiku veřejně týž den se zdrojem, chyba se přizná. Zdraví, alergie, novinář, právní hrozba: do hodiny správci manuálu.
- **Natáčení jako vzorec:** hook (předmět v ruce, bez intra) → fakt (jedno číslo z etikety) → obrat (lepší krok vedle) → cesta ven. Když poslední věta straší, točit znovu.
- **Before it ships:** pět otázek na konci (užitečné i pro toho, kdo nic nekoupí? jedna myšlenka? číslo, zdroj nebo test? skutečná věc? zakryj logo, je to pořád naše?). Jeden checklist, ne tři.
- [praxe] Pravidla, která Claude dopsal v noci (popisky, eskalace, TikTok, co-branding), nést v manuálu jako „k potvrzení“ s vlastníkem, ne jako hotová.

### Umbrella a podpis (střední)
- Kandidáti dělají různou práci: podpis, chování (hlas), popis toho, co jsme, struktura. Nejsou rivalové, jedna věta nemá dělat čtyři věci. Tabulka: linka / jakou práci umí / silné / slabé / kde ji vidíš v provozu.
- Před výběrem: kontrola obsazenosti (kdo v kategorii totéž říká, ochranné známky, nejbližší dvojče na trhu). Přídavné jméno jako slib („jen to dobré“) obvykle neprojde vlastním testem zaměnitelnosti.
- [praxe] Claude v experimentu doporučil žádný slogan (podpis je měřený fakt). Kuba později vybral linku, která popisuje chování, ne slib. Rozhoduje Kuba; Claude dává mapu, ne verdikt.
- **Mapa nejbližších dvojčat:** hráč / co dělá / kde se překrýváme / co zůstává naše. Před nejbližším dvojčetem neutíkat, zostřit rozdíly a vyhnout se jeho slovům. (případ: e-shop s výživou (bývalý zaměstnavatel))

## Registr faktů (vysoká; kdo princip schválil, nevím)
Jeden slide nebo soubor: fakt, zdroj, datum čtení, správce. Ostatní slidy a kampaně berou fakta jen odsud, nový fakt se nejdřív zapíše sem. „Co tu není, není ani v kusu.“
- [praxe] Manuál s principem „fakta, ne přídavná jména“ nesl neověřená čísla a všichni kritici to jmenovali jako první problém. Neověřené se z důkazních slidů **maže**, ne jen označuje, a jde na seznam „k ověření“ s vlastníkem. Po takovém průchodu stoupla pravdivost u všech pěti čerstvých kritiků. (případ: e-shop s výživou (bývalý zaměstnavatel), evaluace 1.2)
- Jeden fakt nesmí nést důkaz na čtyřech slidech. Registr má růst: cíl jeden fakt na kategorii. Ověřené fakty z webu, které se nikde nepoužily, jsou promarněný důkaz.
- Přiznání (co v produktu je a proč, krok nad vlastním produktem) působí věrohodněji než čistota. Kritici i „outsider“ věřili hlavně tam.
- Fakt na obrázku (render, obal) kontrolovat proti registru: viz past v `../pasti.md`.
- Vize z registru: veřejná stránka faktů a pravidlový soubor pro AI nástroje ze stejného registru (nápad, nevyzkoušeno).

## AI v obrazech značky (vysoká, Kubovo rozhodnutí)
- Nikdy AI na vlastní produkty, prodejny a lidi jako skutečné. 3D jen z reálného obalu.
- Chybí render nebo fotka → placeholder „[render]“ nebo „[photo]“, nikdy AI ani mockup.
- AI jen jako zřetelná stylizace, která nemůže být foto (kresba, koláž, manga), nebo jako zástupce cizí kategorie s vymyšleným obalem. Skutečné značky ne. Všechno označit jako AI.
- [praxe] I tak to v manuálu prosákne: generované obrázky na škále srovnání porušily vlastní pravidlo a skončily na seznamu k nahrazení. Při kontrole projít každý obrázek: skutečný, nebo AI?
- Právo: `ai-v-brandingu.md`, `claimy-a-regulace.md`.

## Ukázky nesmí porušovat pravidla (vysoká, Kuba opravy přijal)
Když je struktura hotová, většina chyb je v ukázkách a vedlejších řádcích (staré posty se zakázanými slovy, staré číslování, zmenšenina se starou verzí slidu). Před odevzdáním projít každou ukázku proti pravidlům. Staré reálné kusy nepřepisovat, popsat „Older pieces, not to copy“.
- [praxe] Hotová práce ve velikosti známky nic nedokazuje. Ukázky ve skutečné velikosti, jinak je kritici přeskočí.

## Art direction
- **Z neúspěšných směrů jedna věc na jedno místo** (vysoká): tabulka „Směr / Bereme / Kam / Nebereme“. Odvážné varianty „k testu“ s podmínkou použití. Podle Kubových rozhodnutí ze 17. 10.
- **Stejný obsah v pěti směrech vedle sebe** (střední): obsah zmrazit, měnit jen vizuální jazyk, stejná velikost, vybrat jeden a rozpracovat jen ten. Kubova slova k výběru nedohledána.
- **Historie toho, co padlo** (střední): v manuálu nebo logu seznam zkoušeného a vyřazeného (schodová škála, půlky s obřími čísly, mono písmo, kapitálky, zdravotní statistiky na slidech, strašení). Šetří další kolo před znovuobjevením.
