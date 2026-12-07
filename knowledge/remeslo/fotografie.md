---
tema: Fotografie ve značce
zdroj: viz Zdroje na konci
jistota: střední (principy světla, optiky a práv vysoká; brand příklady z druhé ruky; čísla platforem ověřit před použitím)
aktualizovano: 2026-11-30
---

# Fotografie ve značce

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen u nového média nebo velké dodávky.

| Úkol | Čti |
|---|---|
| Definice foto stylu značky do manuálu | §2 Fotografický styl, §6 Barva a grading, §14 Typické chyby |
| Příprava focení a brief pro fotografa | §3 Art direction focení, §13 Brief pro fotografa, §15 Kontrolní seznam |
| Packshoty na e-shop nebo obal | §4 Světlo, §7 Produkt a packshot, §5 Ořezy |
| Lifestyle a lidé do kampaně nebo na web | §8 Lifestyle a portréty, §11 Práva a licence |
| Fotky do šablon postů a bannerů (ořezy pro formáty) | §5 Objektiv, kompozice a ořezy, §6 Konzistence knihovny; formáty sítí v `socialni-site.md` |
| AI fotografie (lifestyle, produkt, nálada) | §12 AI fotografie, §10 Retuš a etika, §14 Typické chyby a AI slop |
| Výběr ze stocku nebo audit stávající knihovny | §1 Kdy a jaká fotka, §8 autenticita vs. stock, §11 Práva |

Jak fotografii ve značce režírovat, objednat, vygenerovat a zkontrolovat na úrovni dobrého studia. Kuba fotí málo, hlavně režíruje fotografa a generuje v AI. Navazuje na `designing-visuals` (Imagery: pořadí preferencí, ořezy, jedno ošetření pro všechny fotky, text přes fotku), `.claude/skills/brand-studio/references/ai-production.md` (Brand Lock, plán generování, model failures, §9 přiznání), `nano-banana-prompting` (struktura promptu, šablony, e-shop s výživou (bývalý zaměstnavatel) parametry) a `3d.md` (produktové světlo, lesk, sklo, CGI packshot). Co je tam, se tu neopakuje.

## 1. Kdy a jaká fotka ve značce

| Typ | Úkol | Default |
|---|---|---|
| Packshot | ukázat přesně, co si koupím | reálné focení nebo CGI z dat (`3d.md`), nikdy volná AI |
| Lifestyle a užití | ukázat, komu a kdy produkt patří | focení se skutečnými lidmi; AI na koncept a doplňkové záběry |
| Portrét zakladatele a týmu | důvěra, tvář za značkou | vždy reálné focení |
| Jídlo | chuť a skutečnost | reálné focení se skutečným produktem |
| Místa a interiéry | že to existuje a jak to tam vypadá | reálné focení |
| Kampaň, key visual | idea, zastavit pohled | cokoli, co slouží ideji, včetně AI a montáže, přiznané |

Pravidlo: čím víc obraz slouží jako důkaz (produkt, výsledek, místo, člověk), tím víc musí být reálný. Čím víc je to idea, tím volnější médium [praxe, Kubův default z `ai-production.md`].

## 2. Fotografický styl značky

Styl se odvozuje z identity a pozice, ne z Pinterestu. Spotify u rebrandu 2015 (Collins) sjednotilo fotky různých fotografů jedním duotónem odvozeným z hudební historie (obaly desek a plakáty 60. let), později styl uvolnilo a drží jen písmo a barvy [praxe, Collins, Transform]. Patagonia stojí na větě zakladatele „an honest shot: real people doing real things“, vzešlé z nepovedeného katalogu s modely v roce 1980 [praxe, Patagonia]. Mailchimp při rebrandu 2018 fotil zákazníky v jejich prostorech kvůli autenticitě a vedle toho měl surreální experimentální linii [praxe, Mailchimp Design Lab, Design Week]. Airbnb píše fotografům samostatné briefy po produktech: přirozené barvy bez těžkých filtrů, rozptýlené světlo, u zážitků kandidní momenty [důkaz, Airbnb briefy]. Aesop: omezená paleta, texturované pozadí, materiál a formulace v hlavní roli [praxe, case study agentury; oficiální manuál nedostupný].

Co do foto stylu patří (jedna strana, s 6 až 10 schválenými ukázkami a 3 záporňáky):
- **Idea stylu jednou větou** (Patagonia: skuteční lidé, skutečné věci).
- **Světlo**: kvalita (tvrdé, měkké), zdroj (slunce, okno, blesk), denní doba, kontrast a hloubka stínů.
- **Barva**: teplota, sytost, jak se brand barva v obraze objevuje (v rekvizitě, oblečení, prostředí, ne barevným světlem), grade.
- **Kompozice a vzdálenost**: typický záběr (blízko, střed, celek), výška kamery, objektivová rodina, kolik volného místa pro text.
- **Lidé a casting**: kdo (věk, typy, těla, oblečení), jak se chovají (dělají něco, nepózují do kamery), kolik obličeje.
- **Prostředí a rekvizity**: skutečná místa značky, povolené a zakázané rekvizity.
- **Retuš**: co se smí (prach, odlesky, barva), co nikdy (tvar těla, kůže do plastu, produkt).
- **Co nikdy**: konkrétní seznam (e-shop s výživou (bývalý zaměstnavatel): žádné černé pozadí, šplouchání mléka, sterilní studio, wellness rekvizity, viz `nano-banana-prompting`).
- **Test stylu**: dá se podle té strany natočit 5 nových záběrů jiným fotografem a sednou k sobě?

## 3. Art direction focení

Pořadí výroby: brief, moodboard, shot list, casting a lokace, styling, call sheet, den focení, výběr, retuš, předání [praxe, Milanote, StudioBinder].
- **Moodboard** je argument, ne koláž: 8 až 15 obrazů, u každého jedna věta, co z něj bereme (světlo, vzdálenost, gesto) a co ne. Oddělit sekce: světlo, lidé, styling, lokace. Reference rozložit podle Brand Lock (`ai-production.md` §1 a §4), nikdy nekopírovat konkrétní fotku.
- **Shot list** je smlouva o výstupu: číslo, popis záběru, formát a orientace, plocha pro text, kanál, priorita (A musí, B chceme, C bonus), kdo je v záběru, produkt a SKU. Seřadit podle světla a lokace, ne podle důležitosti. Hero záběr ze začátku dne, když jsou všichni čerství, pokud ho nedrží konkrétní světlo (golden hour) [praxe].
- **Call sheet**: datum, čas srazu, adresa a parkování, harmonogram po blocích, kontakty (fotograf, asistent, stylista, MUA, modelové), počasí a záložní plán, rozsah záběrů, kdo schvaluje na place. Poslat aspoň den předem a chtít potvrzení [praxe, Milanote, StudioBinder].
- **Casting**: ideálně skuteční zákazníci, sportovci, zaměstnanci; agenturní modelové jen s pokynem „ne modelově“. Fotka z castingu bez make-upu za denního světla. Rozmanitost podle skutečného publika značky, ne podle kvóty do jednoho záběru (rodina pěti typů na gauči je stock tell) [praxe].
- **Styling**: paleta oblečení vázaná na brand barvy (1 akcent, zbytek neutrální), bez cizích log, vše vyžehlené a nové jen tam, kde to sedí. Rekvizity mají historii (opotřebované, skutečně používané) [praxe].
- **Lokace**: obhlídka ve stejnou hodinu, kdy se bude fotit; fotit směr slunce, hluk, zásuvky, povolení. Prostory značky (provozovna, sklad, trénink) mají přednost před pronajatým „hezkým“ bytem.

## 4. Světlo

Fyzika, ze které se dá odvodit všechno ostatní:
- **Měkkost řídí velikost zdroje vůči vzdálenosti od objektu**: větší nebo bližší zdroj = měkčí přechod stínu, menší nebo vzdálenější = tvrdší [důkaz, ASC, Neil van Niekerk]. Slunce je obří, ale daleko, proto tvrdé; mrak z něj dělá obří softbox.
- **Útlum se vzdáleností** (zákon převrácených čtverců): blízký zdroj = měkké světlo a rychle tmavnoucí pozadí; vzdálený zdroj = tvrdší, ale rovnoměrnější scéna [důkaz, fyzika; reálné softboxy se od čisté křivky odchylují].
- **Směr říká náladu**: zepředu ploché a čitelné, z boku tvar a textura, zezadu (protisvětlo) obrys, průsvit, šťáva u jídla, vzduch.
- **Key, fill, rim**: hlavní světlo kreslí, fill (odrazná deska nebo slabší světlo) určuje hloubku stínu, rim odděluje od pozadí. Poměr key a fill je rozhodnutí stylu (energie: hluboký stín, klid: otevřený stín) [praxe]. Detaily lesku a skla v `3d.md` §3.
- **Okno** je nejlevnější dobré světlo: boční okno, objekt kousek od skla, protější stranu zvednout bílou deskou. Airbnb u služeb preferuje okenní světlo a vypnout umělé [důkaz, Airbnb].
- **Golden hour** (nízké slunce po východu a před západem): teplé, dlouhé stíny, protisvětlo. Plánovat přesně podle aplikace na slunce, okno je krátké [praxe].
- **Polední slunce** jen záměrně (tvrdý styl, ostré stíny, sport, energie) nebo pod stínem a difuzí.
- **Blesk venku**: blesk ztlumí okolí (podexponovat pozadí o 1 až 2 EV), objekt vystoupí; přímý blesk na foťáku je legitimní styl (deadpan, editorial, noc), ne chyba, když je to rozhodnutí pro celou sérii [praxe].
- **Smíšené světlo** (okno plus žárovky plus zářivky) dává nečistou pleť a barvu produktu; vypnout nebo sjednotit filtry [praxe].
- **Jedna světelná logika na sérii**, ne mix studia a slunce v jedné kampani bez důvodu.

## 5. Objektiv, kamera, kompozice a ořezy

- **Ohnisko je vzdálenost, ne zoom**: perspektivu tvoří vzdálenost kamery od objektu, ohnisko jen ořez. Fotka obličeje z cca 30 cm (selfie) dělá nos o asi 30 % širší než z 1,5 m [důkaz, Ward a kol. 2018, z tiskových zpráv]. Portrét proto z dálky: 85 až 135 mm ekvivalent na hlavu a ramena, 50 mm na polopostavu.
- **Co ohniska komunikují** [praxe]: 24 až 35 mm vtahuje do prostoru, dokumentární blízkost, kontext (lifestyle, místa, kuchyně); 50 mm přirozené oko; 85 až 135 mm odstup, komprese, čisté pozadí (portrét, produkt v kontextu); makro 90 až 105 mm detail materiálu.
- **Clona a hloubka ostrosti**: mělká (f/1.4 až f/2.8) izoluje, ale u produktu musí být etiketa ostrá; f/8 až f/11 pro produkt a skupiny. Přehnaný bokeh všude je stock i AI tell.
- **Výška kamery**: v úrovni očí je rovnost, zespodu síla, shora dohled nebo flatlay. V sérii drž jednu výšku.
- **Kompozice pro multiformát**: fotit širší než finál, hlavní subjekt do střední třetiny výšky, klíčové věci (obličej, produkt, ruka) ve středovém čtverci, ať přežijí 1:1 i 9:16. Volná plocha pro text na jedné straně. U hero záběrů fotit zvlášť na výšku i na šířku, crop z jednoho souboru je nouzovka [praxe].
- **Safe zones**: Reels a Stories reklama podle Meta asi 14 % shora, 35 % zdola a 6 % po stranách bez textu a loga, s disclaimerem 40 % zdola [praxe, sekundární zdroje, Meta to v čísle možná netiskne; ověřit v aktuálním Ads Guide]. Web hero: ořez se mění s šířkou okna, obličej a produkt dej do středu, ne k okraji.
- **Poměry série**: malá sada (např. 4:5, 16:9, 1:1, 9:16) a nic jiného, viz `designing-visuals`.

## 6. Barva, grading a konzistence knihovny

- **Barva produktu musí sedět**: na začátku každé scény a světla vyfotit ColorChecker (nebo aspoň šedou kartu), z něj profil a vyvážení bílé jako preset [praxe, X-Rite, Luminous Landscape]. Profil platí pro kameru, objektiv a světlo, při změně nový.
- **Grade jako preset knihovny**: jeden základní preset (profil, bílá, křivka, sytost, zrno ano nebo ne) plus nejvýš 2 varianty (den, noc). Preset předat fotografovi před focením, ne po něm.
- **Grade nesmí přebarvit brand barvu**: teal a oranž nebo zelený posun stínů změní obal. Kontrola: obal na fotce vedle Pantone nebo hexu.
- **Konzistence knihovny** testuj mřížkou: 12 fotek vedle sebe v malém náhledu. Vyskočí ta, která má jinou teplotu, kontrast nebo vzdálenost. Spotify řešilo různé fotografy jedním filtrem; to je legitimní cesta, když je filtr odvozený z identity [praxe, Collins].
- **Ukládání**: RAW archiv, export sRGB pro web, tiskový profil od tiskárny, pojmenování `projekt_scena_cislo_verze`, metadata s autorem a licencí.

## 7. Produkt a packshot

Fyzika lesku, skla, gradientů a CGI cesta: `3d.md` §3 až §6. Tady jen focení a standard.
- **E-shop standard**: jeden úhel, jedna výška kamery, jedno ohnisko, jedna velikost produktu ve formátu pro celou řadu SKU. Amazon hlavní obrázek: čistě bílé pozadí RGB 255, 255, 255 [důkaz, Amazon Seller Central], produkt kolem 85 % plochy [praxe, sekundární zdroje a fórum], bez textu, log a vložených obrázků.
- **Sada záběrů na SKU** [praxe]: frontál, tři čtvrtě, záda (složení, tabulka), detail materiálu nebo uzávěru, produkt v ruce (měřítko), obsah balení nebo textura, lifestyle. U doypacku a sáčků vyrovnat tvar, ne přefouknout.
- **Stín**: rozhodni jednou (bez stínu, měkký kontaktní, tvrdý vržený) a drž. e-shop s výživou (bývalý zaměstnavatel): bílé pozadí, tvrdý stín, geometrie.
- **Retuš packshotu**: prach, škrábance, švy fólie, odlesky, které zakrývají text, srovnání etikety. Nikdy: změna tvaru, barvy nebo velikosti, aby vypadal lépe než v ruce.
- **Vzorky**: 2 až 3 kusy na SKU (jeden se při stylingu zničí), vybrat ten s nejlépe nalepenou etiketou.
- **Text a tabulky** musí být čitelné na 100 % u záběrů, které je ukazují.

## 8. Lifestyle, lidé, portréty: autenticita vs. stock

- **Spotřebitelé deklarují, že chtějí skutečné, neupravené fotky**: podle Getty VisualGPS 63 % Evropanů říká, že značky mají v reklamě používat jen skutečné neupravené obrazy, jen 7 % souhlasí s AI lidmi v reklamě [praxe, Getty, komerční průzkum bez dohledané metodiky].
- **Stock look se pozná**: všichni se smějí do kamery, dokonalé zuby a pleť, neutrální bezejmenný prostor, produkt držený jako trofej, nikdo nic nedělá, symetrická rozmanitost.
- **Autentický look vzniká v produkci, ne v gradu**: skutečná činnost (trénink, vaření, práce), skutečné místo, delší focení stejné situace, výběr momentu mezi pózami. Fotograf jako „moucha na stěně“ [důkaz, Airbnb brief pro zážitky].
- **Produkt v lifestyle**: používaný, ne vystavený. Etiketa může být částečně vidět; čitelné logo v každém záběru je reklama, ne život.
- **Portrét zakladatele**: ve vlastním prostředí (dílna, kancelář, sklad), s předmětem práce, 85 až 135 mm z odstupu, sada: hlavní portrét na výšku, širší environmentální, detail rukou při práci, 1 až 2 momentky. Brief: kdo to je jedním slovem (řemeslník, vizionář, soused) a podle toho světlo. Pleť retušovat jen dočasné věci (pupínek, otisk brýlí).
- **Tým**: ne řada lidí u zdi; malé skupiny v práci, nebo jednotný portrétní setup (stejné světlo a pozadí, každý zvlášť), aby šlo přidávat nové lidi za rok.
- **Casting a rozmanitost**: podle reálného publika a trhů (16 trhů = lokální casting, ne jeden „globální“ obličej), různá těla, věk, pleť bez retuše na jeden ideál.

## 9. Jídlo, místa, interiéry

- **Jídlo**: koupit víc a vybrat „hero“ kus [praxe, food styling]; jedno hlavní světlo z boku nebo zezadu a odrazné desky, rekvizity podřízené, negativní prostor. Jídlo degraduje rychle (zelenina vadne, omáčky tuhnou), proto styling na poslední chvíli a stand-in na nastavení světla [praxe]. Reklama musí ukázat skutečný produkt: FTC v roce 1970 zasáhla proti Campbell, který dal do polévky kuličky, aby zelenina vystoupala nahoru [důkaz, Britannica]. Styling ano, podvod s množstvím, velikostí nebo složením ne.
- **Místa a interiéry**: vyfotit, jak to opravdu vypadá. Airbnb: hlídat přirozené i umělé světlo, bracketovat kontrastní záběry u oken, exteriéry v rozptýleném světle [důkaz, Airbnb briefy]. Vertikály rovné (tilt-shift nebo korekce), kamera ve výšce hrudi, prostor uklizený, ne vyprázdněný. Lidé v interiéru jen s releasem.

## 10. Retuš a etika

- **Zákony**: Francie od 1. 10. 2017 vyžaduje u komerčních fotek modelů se změněnou postavou text „photographie retouchée“ (úprava světla štítek nevyvolá) [důkaz, Lewis Silkin, NPR]. Norsko od 1. 7. 2022 vyžaduje standardní štítek u reklamy, kde je upravený tvar těla, velikost nebo pleť [důkaz, Forbrukertilsynet]. Pro ČR jsem obdobné pravidlo nenašel [hypotéza, neověřeno].
- **Firemní standard**: CVS od 2018 neupravuje podstatně beauty fotky, které produkuje, a značí je „Beauty Mark“, upravené musí být označené [důkaz, CVS].
- **Kubův default**: smí se prach, šmouhy, dočasné vady pleti, srovnání barvy a horizontu, odstranění rušivých předmětů v pozadí. Nesmí se tvar těla, struktura pleti do plastu, výsledky (před a po), produkt a jeho množství. Ze sportovní výživy: upravená postava v reklamě na proteiny je klamání o účinku [praxe].
- Každá retuš nad rámec čištění se zapisuje do seznamu u fotky.

## 11. Práva a licence (přehled, ne právní rada)

- **Model release** potřebuje každý rozpoznatelný člověk při komerčním užití, u nezletilých podepisuje zákonný zástupce; editorial release většinou nepotřebuje, ale editorial fotka nejde přepoužít do reklamy bez releasu [praxe, Alamy, 500px]. Release může mít výluky (např. žádné léky, tabák) [praxe, PhotoShelter].
- **Property release**: rozpoznatelné soukromé budovy a interiéry, umělecká díla, značky a loga v záběru [praxe, 500px, Alamy].
- **Licence od fotografa**: definuj média (web, social organic, placený social, OOH, tisk, obal, TV), území (ČR, EU, svět), dobu a exkluzivitu. Pozor: „online“ licence často nezahrnuje placenou reklamu [praxe, Alamy]. Buyout = široká nebo trvalá práva za vyšší cenu; i u buyoutu ověřit, že kryje i modely (modelové mají vlastní usage).
- **AI úpravy** cizích fotek a obličejů modelů domluvit v licenci i releasu předem.
- Konkrétní ceny a podmínky patří do `prace/<klient>/` nebo repa klienta, ne sem.

## 12. AI fotografie

**Kdy ano**: moodboard a styleframe před focením, testy světla a castingu, koncept kampaně, pozadí a prostředí kolem reálně nafoceného produktu, záběry, které by nikdo nefotil (měřítko, nemožné situace), přiznaně. **Kdy ne**: produkt v jiné podobě, než je (pravda o produktu z `ai-production.md`), portrét skutečného zakladatele nebo týmu, jídlo, výsledky, recenze, skutečné místo vydávané za fotku.

**Proč je to riziko důvěry**: lidé AI obličeje často neodliší, v jedné studii je hodnotili jako důvěryhodnější než skutečné [důkaz, Nightingale a Farid 2022]; bílé AI obličeje byly označovány za lidské častěji než skutečné [důkaz, Miller a kol. 2023]. Takže „nikdo to nepozná“ není argument, je to důvod přiznávat.

**Věrohodnost** [praxe, Google guides, Kamali a kol.]:
- Popiš fotku jako fotograf: zdroj světla a jeho směr, objektiv a vzdálenost, výšku kamery, denní dobu, materiály, co se děje. Konkrétní foťák a film jen jako náznak barvy, ne zaklínadlo.
- Přidej nedokonalost života: lehký neklid v pozadí, nedokonalý úklid, oblečení se záhyby, pleť s póry a nerovnou barvou, mírné rozmazání pohybu.
- Jedna světelná logika, stíny podle ní. Žádné „cinematic, epic, 8k, hyperrealistic“: to tlačí do přehnaného dramatu, které je samo o sobě AI tell [důkaz, Kamali a kol.: overly dramatic or cinematic].
- Nano Banana Pro bere více referencí (zdroje uvádějí až 14, různě) a Google radí každé určit roli (póza, styl, pozadí) [důkaz, Google blog; počet sekundárně].

**Série**: nejdřív jeden schválený hero, ten jako referenční snímek pro světlo a grade dalších; stejná konverzace; měnit jednu věc na krok; postavy přes referenční list (pohledy, oblečení) se jménem v promptu; po sérii mřížka 12 kusů a audit (`ai-production.md` §5). Stejné tváře napříč různými lidmi = vrátit.

**Pravda o produktu**: produkt dodává reference nebo reálná fotka, AI dodává scénu; text a logo na obalu se vrací kompozitingem. Při jakékoli změně tvaru, barvy, velikosti nebo obsahu výsledek zahodit.

**Umělci**: žijící fotografy jmenuj klidně v moodboardu a briefu pro fotografa, v AI promptu jen při hledání směru, ve finálním promptu nikdy; tam je přelož do popisu (pravidlo v `README.md`). Příklad překladu:
- Reference v moodboardu: „jako Juergen Teller“.
- V promptu: `direct on-camera flash, slightly overexposed skin, hard shadow right behind the subject on the wall, deadpan unposed expression, ordinary everyday location, saturated true colours, subject a little off-centre, snapshot framing, no retouching`.

**Přiznání**: EU AI Act čl. 50 se uplatňuje od 2. 8. 2026: kdo zveřejní deepfake (AI obsah věrně připomínající skutečné lidi, místa, předměty nebo události, který může působit jako pravý), musí to jasně označit; u zjevně uměleckých a fikčních děl stačí lehká forma. Komise vydala dobrovolný Code of Practice s ikonou pro označení [důkaz, Komise, Orrick; detaily umístění ikony ověřit ve finálním textu]. Prakticky podle `ai-production.md` §9.

Prompt skeletony (anglicky, struktura podle `nano-banana-prompting`):

```
Brand lifestyle shot:
[Person: age, build, skin with visible pores and natural unevenness, hair, clothing in neutral tones with one accent of [brand hex]] [doing a real action: e.g. tying shoes after a run], in [real place with 3 to 4 specific details: e.g. a concrete stairwell of a Prague housing block, scuffed paint, a bike leaning on the wall].
[Product exactly as in the reference image] used naturally, [held / on the step], label partly visible, not facing the camera like a trophy.
Candid moment between poses, not looking at the camera.
[35mm] lens from [1.5] metres at chest height, [f/2.8], background softly readable.
Light: [low sun from camera left, long warm shadows, open shade fill], one light logic only.
Colour: [natural, slightly warm, true brand colours, gentle grain like 400 ISO film].
Small signs of real life: [creased fabric, dust, a stray leaf].
[4:5], subject in the middle third, calm area on the [right] for type.
No text, no logos other than the product, no extra people, no glossy skin, no cinematic haze.
```

```
Packshot series (one prompt per SKU, change only the bracketed SKU block):
SKU: [product name and flavour, exact shape, material, colour #hex, label layout from reference image].
Use the attached reference as the only source for product shape, label and colours. Do not redesign or reletter anything.
Product standing upright on a seamless [pure white #FFFFFF] background, frontal view, camera perpendicular to the front face, [100mm] lens from far back, no vanishing point.
Product fills about [80%] of the frame height, centred, same scale and camera height as the rest of the series.
Light: [one hard light from top left, crisp shadow falling right at 45 degrees / large soft box above, soft contact shadow only].
Clean, sharp edges, real material texture, subtle realistic reflections, no dust.
[1:1]. No props, no text added, no floating, no colour cast.
```

```
Founder portrait (concept or styleframe only; the final is shot for real):
A [age] [profession, e.g. baker] in [their own workplace with 3 specific details], [holding / working with the tool of the trade].
Environmental portrait, half body, looking slightly past the camera, relaxed and unposed, genuine focus not a smile for the camera.
[85mm] lens from about [3] metres, eye level, [f/2.8], workplace readable behind.
Light: [large window on the left, falling off into soft shadow on the right, a white wall bouncing a little fill].
Skin with real texture, pores, small marks, natural hair flyaways, worn work clothes.
Colour: [muted, warm neutrals, true skin tones].
[4:5], head in the upper third, space on the [left] for a headline.
No retouched or plastic skin, no studio backdrop, no extra people, no text.
```

## 13. Brief pro fotografa (jedna strana)

1. **Značka a idea stylu** jednou větou, plus foto styl (§2) jako příloha.
2. **Cíl a kanály**: co mají fotky udělat, kde poběží, formáty a orientace, safe zones.
3. **Shot list** s prioritami A, B, C a plochou pro text.
4. **Moodboard** s větou u každé reference: co brát, co ne. Tady mohou být jména žijících fotografů.
5. **Lidé, styling, lokace, rekvizity**: kdo je zajišťuje.
6. **Světlo a barva**: logika (okno, slunce, blesk), preset nebo ukázka gradu, ColorChecker ano.
7. **Produkt**: počet vzorků, co musí být čitelné, pravidla retuše.
8. **Výstupy**: počet finálů, výběr (kontaktní arch, kdo vybírá), retuš kolik kusů, RAW ano nebo ne, rozlišení, termín, pojmenování.
9. **Práva**: média, území, doba, exkluzivita, releasy modelů a míst zajišťuje kdo, AI úpravy povoleny.
10. **Schvalování**: kdo rozhoduje na place a po focení, kolik kol retuše.
Neznámé označit „k domluvě“, ne nechat prázdné.

## 14. Typické chyby a AI slop

Focení:
- Styl nikdo nenapsal, každý fotograf dodá jiný svět; knihovna se rozpadá.
- Fotí se jen na šířku, pak nejde 9:16; obličej u okraje, crop ho uřízne.
- Smíšené světlo, zelená pleť; brand barva změněná gradem.
- Stock chování: úsměv do kamery, trofejní produkt, nikdo nic nedělá.
- Packshoty řady v různých úhlech, výškách a velikostech; stín jednou je, jednou není.
- Chybí releasy, licence nekryje placený social.
AI tells (kategorie podle Kamali a kol.: anatomie, styl, funkce, fyzika, sociokulturní kontext):
- Plastová lesklá pleť, dokonalá symetrie, stejné obličeje napříč „různými“ lidmi.
- Ruce, prsty, zuby, uši, brýle; předměty, které se nedotýkají nebo nedrží (hrnek bez úchopu).
- Nemožné světlo: stíny ve dvou směrech, odraz okna, které tam není, protisvětlo bez zdroje.
- Příliš čistá scéna: žádný prach, kabel, nepořádek, vše nové; přehnaná filmová dramatika, opar, bokeh všude.
- Rozteklé nebo vymyšlené texty, cedule, etikety; cizí loga.
- Sociokulturní chyby: oblečení nebo předměty, které na daném místě a v roce nedávají smysl (české paneláky s americkými zásuvkami).
- Autoři upozorňují, že nejde koukat jen na prsty a že vodítka zastarávají s modely [důkaz, Kamali a kol.].

## 15. Kontrolní seznam

- [ ] Je jasné, proč tu je fotka a jestli má být reálná (důkaz) nebo může být AI (idea)?
- [ ] Odpovídá fotka napsanému foto stylu (světlo, barva, vzdálenost, lidé, co nikdy)?
- [ ] Jedna světelná logika, stíny sedí, barva produktu odpovídá Pantone nebo hexu?
- [ ] Produkt je pravdivý (tvar, barva, velikost, množství, text na 100 %)?
- [ ] Portrét z odstupu, bez zkreslení, pleť s texturou?
- [ ] Funguje ve všech formátech z briefu, safe zones, plocha pro text?
- [ ] Mřížka 12 kusů knihovny drží pohromadě?
- [ ] Retuš jen v povoleném rozsahu a zapsaná?
- [ ] Releasy a licence kryjí všechna média, území a dobu?
- [ ] AI: žádný tell ze §14, žádný žijící umělec ve finálním promptu, přiznání vyřešené?

## 16. Reference a kde hledat

- **Briefy a manuály značek**: Airbnb Photographer Resource Center a briefy (airbnb.com/e/…), Patagonia stories (patagonia.com/stories), standards.site a brandguidelines galerie (manuály s foto sekcí), Collins case studies.
- **Řemeslo**: ASC Shot Craft (theasc.com), Neil van Niekerk Tangents (neilvn.com), PetaPixel, Strobist (blesk), X-Rite (barva), Milanote a StudioBinder (šablony produkce).
- **Výzkum**: Getty VisualGPS (preference, s rezervou), Northwestern Kellogg a Kamali a kol. (AI tells, aktualizováno ročně), PNAS a Psychological Science (AI obličeje).
- **Právo**: Forbrukertilsynet (retuš), Komise k AI Act čl. 50 a Code of Practice, licence a releasy Alamy a 500px blogy.
- **Inspirace** (jen do moodboardu, ne do promptu): portfolia fotografů a jejich kampaní, It's Nice That, AnotherMag, Booooooom.
- Kotlíky a AI rešerše o foto trendech brát jako inspiraci, ne pravdu (`standards/podklady.md`).

## Zdroje

- Airbnb, briefy pro fotografy (homes https://www.airbnb.ca/e/homes-photo-brief, hotels https://www.airbnb.ca/e/hotels-photo-brief, services https://www.airbnb.ca/e/serv-photo-brief, experiences https://www.airbnb.ca/e/host-experiences-photo-guide-hpc, giving direction https://www.airbnb.ca/e/prc-exp-giving-direction)
- Mailchimp Design Lab a Design Week o rebrandu 2018 https://www.designweek.co.uk/issues/1-7-october-2018/mailchimp-rebrand-aims-to-unify-bran
- Patagonia, An Honest Shot https://www.patagonia.com/stories/an-honest-shot/story-133683.html
- Collins a Spotify duotone https://wearecollins.com/case-studies/spotify, https://www.transformmagazine.net/articles/2015/spotify-gets-visceral/
- Aesop, case study A Practice for Everyday Life https://apracticeforeverydaylife.com/case-studies/aesop
- Amazon Seller Central, non-white background https://sellercentral.amazon.com/gp/help/external/G75PWC4THA8J269P a clothing https://sellercentral.amazon.com/gp/help/external/G200498950
- Meta Reels safe zone (sekundárně) https://www.hopperhq.com/blog/instagram-reel-size/, https://strikesocial.com/blog/maximize-ad-visibility-and-cut-through-the-noise-with-safe-zone-guides
- Light quality, ASC https://theasc.com/blog/shot-craft/light-quality-101, Neil van Niekerk https://neilvn.com/tangents/size-and-placement-of-studio-lights/, PetaPixel shadows https://petapixel.com/shadows/
- Ward a kol., Nasal Distortion in Short-Distance Photographs, JAMA Facial Plastic Surgery 2018 (přes ScienceDaily https://www.sciencedaily.com/releases/2018/03/180301115349.htm)
- X-Rite, DNG camera profiles https://www.xrite.com/service-support/color_management_workflow_with_dng_camera_profiles, Luminous Landscape https://luminous-landscape.com/colorchecker-passport-review/
- Milanote photoshoot guide https://milanote.com/guide/photoshoot a call sheet https://milanote.com/guide/photoshoot-call-sheet, StudioBinder https://studiobinder.com/photoshoot-call-sheet-template
- Francie, štítek photographie retouchée 2017 https://www.npr.org/sections/thetwo-way/2017/09/30/554750939/france-aims-to-get-real-retouched-photos-of-models-now-require-label, https://lewissilkin.com/en/Insights/Voulez-vous-retoucher-moi-New-French-law-on-retouching-advertising-images-of-models
- Norsko, Forbrukertilsynet guideline 2022 https://www.forbrukertilsynet.no/english/the-norwegian-consumer-authoritys-guideline-on-labelling-retouched-advertising
- CVS Beauty Mark https://cvshealth.com/news/innovation/cvs-beauty-mark.html; FTC a Campbell 1970 (Britannica https://www.britannica.com/topic/advertising-fraud/Television-and-consumerism)
- Getty Images VisualGPS https://investors.gettyimages.com/news-releases/news-release-details/nearly-90-consumers-want-transparency-ai-images-finds-getty
- releases a licence: Alamy https://www.alamy.com/blog/a-guide-to-third-party-rights-in-images-and-rights-clearance, 500px https://iso.500px.com/how-to-know-when-your-photo-requires-a-property-release/, PhotoShelter https://blog.photoshelter.com/2008/06/model-and-property-releases-in/
- Nightingale a Farid, PNAS 2022 https://pmc.ncbi.nlm.nih.gov/articles/PMC8872790; Miller a kol., AI Hyperrealism, Psychological Science 2023 https://www.psychologicalscience.org/journals/psychological-science/09567976231207095/
- Kamali, Groh a kol., How to Distinguish AI-Generated Images from Authentic Photographs https://arxiv.org/abs/2406.08651v1
- Google, 7 tips Nano Banana Pro https://blog.google/products/gemini/prompting-tips-nano-banana-pro/, Google Cloud prompting guide https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- EU AI Act čl. 50 a Code of Practice https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content, Orrick https://www.orrick.com/en/Insights/2026/08/EU-AI-Act-Transparency-OBLIGATIONS-for-AI-Generated-Content-Article-50.
- Rešerše přes web search 28. 11. 2026, stránky čteny hlavně z výňatků (síť sezení), interní foto manuály Apple, Nike, Oatly a Aesop veřejně nedostupné.
