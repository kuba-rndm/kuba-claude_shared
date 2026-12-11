---
tema: Sociální sítě, formáty a šablony postů pro značku (Instagram, LinkedIn, Threads, X)
zdroj: viz Zdroje na konci (Meta developer docs a LinkedIn Help čtené 30. 11. 2026; zbytek sekundární zprávy a průvodci nástrojů)
jistota: "střední; limity z oficiálních dokumentací vysoká; profilová mřížka 3:4 a 3:4 fotky vysoká až střední (oznámení A. Mosseriho přes zpravodajské weby); bezpečné zóny 9:16 střední až nízká (Meta je kreslí v diagramu, čísla jen ze sekundárních zdrojů, které se rozcházejí); šablonový systém praxe"
aktualizovano: 2026-11-30
---

# Sociální sítě: formáty a šablony postů

## Rychlá cesta podle úkolu

Přečti jen řádek svého úkolu a uvedené sekce; celou poznámku jen při stavbě šablonového systému od nuly.

| Úkol | Čti |
|---|---|
| Šablony postů pro novou značku (systém) | §2, §3, §7, §8, §11 |
| Jeden post nebo karusel na Instagram | §2, §3, §4, §11 |
| Reels nebo Stories (obálka, text v obraze) | §5, §3 (obálka v mřížce), `motion.md` §7 |
| LinkedIn karusel (PDF) nebo post | §6, §7, §4 |
| Kapitola "sociální sítě" v manuálu | §8, §9, §10 |
| Kontrola cizích šablon nebo hotového postu | §10, §11 |

Navazuje na, neopakuje: `kompozice-a-layout.md` (mřížky, §12 adaptace na formáty), `typografie.md` (škála, čitelnost), `fotografie.md` (ořezy), `motion.md` §7 (krátké video, první vteřiny, smyčka, exporty), skill `designing-visuals`.

## 1. Jak s čísly zacházet

- Specifikace sítí se mění několikrát ročně a oficiální stránky je často neuvádějí (Meta kreslí bezpečné zóny jen v diagramu, LinkedIn nemá pixelovou specifikaci pro dokumenty). Každé číslo tu má zdroj a datum; před velkou dodávkou ověř v aplikaci nebo v Ads Manageru. [praxe]
- Rozlišuj: **co síť přijme** (limit, [důkaz]) a **co se doporučuje navrhovat** (konvence, [praxe]). Návrh dělej v konvenci, limity jen kontroluj.
- Organické posty a reklamy mají jiná pravidla; reklamní bezpečné zóny jsou přísnější a dobře poslouží jako konzervativní výchozí stav i pro organiku. [praxe]

## 2. Instagram: formáty

| Formát | Navrhovat v | Poznámka |
|---|---|---|
| Fotka a karusel na výšku | 4:5, 1080 × 1350 px | výchozí volba pro feed [praxe, shoda průvodců] |
| Fotka na výšku z telefonu | 3:4, 1080 × 1440 px | Instagram podporuje 3:4 bez ořezu od 29. 5. 2025 (A. Mosseri na Threads, přes 9to5Mac) [důkaz, sekundárně]. Publikační API dál uvádí rozsah 4:5 až 1.91:1 a max. šířku 1440 px (Meta developer docs, čteno 30. 11. 2026), takže plánovací nástroje 3:4 nemusí vzít. [důkaz] |
| Čtverec | 1:1, 1080 × 1080 px | dál funguje, ale v mřížce 3:4 přijde o boky (§3) |
| Na šířku | 1.91:1, 1080 × 566 px | ve feedu malé, pro značku málokdy [praxe] |
| Reels, Stories | 9:16, 1080 × 1920 px | bezpečné zóny §5 |

Limit karuselu: 20 fotek nebo videí, zvýšeno z 10 v srpnu 2024 (oznámení Instagramu 8. 8. 2024, přes MacRumors) a stejně v API. [důkaz]

## 3. Profilová mřížka 3:4

- Od ledna 2025 má profil obdélníkové dlaždice 3:4 místo čtverců (oznámil A. Mosseri, testováno od srpna 2024; PetaPixel, Android Authority). Celý post se po otevření zobrazí bez ořezu; ořez se týká jen náhledu v mřížce. [důkaz, sekundárně]
- **Co z formátu zbude v dlaždici** (středový ořez, výpočet z poměrů) [výpočet]:
  - 4:5 (1080 × 1350): dlaždice 1013 × 1350, z každé strany zmizí asi 34 px. Skoro nic, proto je 4:5 nejbezpečnější.
  - 1:1 (1080 × 1080): dlaždice 810 × 1080, z každé strany zmizí 135 px. Text a logo u boků se uříznou.
  - 9:16 (1080 × 1920): dlaždice 1080 × 1440, nahoře i dole zmizí 240 px. Titulek obálky Reelu dej do středního pásu.
  - 3:4: beze ztráty.
- **Upravit náhled:** u postu tři tečky, Upravit, Upravit náhled (Adjust Preview); posunutím zvolíš výřez dlaždice. Popisují Buffer (26. 2. 2025) a Kapwing (30. 12. 2025). [praxe, sekundárně]
- **Pravidlo pro šablony:** text, obličeje a logo drž ve středním výřezu 3:4 (u 4:5 asi 1012 px šířky); Buffer navíc radí střední čtverec 1080 × 1080 pro lidi, kterým se ještě ukazuje stará mřížka. [praxe]
- **Mřížku navrhuj jako celek:** ve Figmě 3 sloupce dlaždic 3:4 s mezerou, posledních 9 až 12 postů plus 3 nové; kontroluj rytmus barev a rubrik a to, jestli profil čte jako jedna značka. Skládačky přes víc dlaždic (jeden obraz rozřezaný na 3 nebo 9 postů) se rozbijí každým dalším postem a ve feedu nedávají smysl; jen jako jednorázová akce. [praxe]

## 4. Karusely

- První snímek je obálka: rozhoduje, jestli se lidé posunou dál. Jedna věta slibu nebo otázky, velké písmo, jasný signál, že pokračuje (šipka, rozpůlený prvek přes hranu snímku, číslo 1/7). [praxe]
- Poměr celého karuselu určuje první snímek; ostatní se mu přizpůsobí (shoda průvodců, Meta to nepíše). Všechny snímky dělej ve stejném poměru. [praxe]
- Jedna myšlenka na snímek, poslední snímek s pointou nebo výzvou a značkou. Prvek přes hranu snímků (pás, linka, fotka) vede oko dál; spoj kontroluj v náhledu, ne na plátně. [praxe]
- LinkedIn karusel je PDF dokument (§6); stejná šablona může sloužit oběma sítím, když je v 4:5 nebo 1:1.

## 5. Reels a Stories: bezpečné zóny

- **Čísla (sekundární, rozcházejí se):** pro reklamy v 9:16 se nejčastěji uvádí nahoře 14 %, dole 35 %, po stranách 6 %; na 1080 × 1920 to dělá asi 270 px nahoře, 672 px dole, 65 px po stranách (Billo 12. 11. 2026, FirstPier, Lilach Bullock: všichni píší, že Meta od března 2026 sjednotila zónu pro Stories a Reels). Starší průvodci uvádějí pro Stories 14 % nahoře a 20 % (asi 340 px) dole. [střední až nízká]
- **Výchozí pravidlo pro šablony:** navrhuj podle přísnější verze (270 / 672 / 65 px). Titulky, logo a CTA patří do pole asi 950 × 980 px uprostřed nad spodní třetinou; obličej a produkt můžou zasahovat výš i níž. Před publikací přilož overlay a pusť si to na telefonu s UI. [praxe]
- Obálka Reelu: počítej se třemi výřezy najednou: 9:16 v přehrávači, 3:4 v mřížce (§3), a ve feedu se Reel může ukázat ořezaný na 4:5 (sekundární). Titulek obálky do středu, kde se všechny překrývají. [praxe]
- Délky, první vteřiny, titulky a smyčka: `motion.md` §7.

## 6. LinkedIn, Threads, X

**LinkedIn**
- Limity obrázků: max. 100 MB a 36 megapixelů; JPEG, PNG, GIF, WEBP (LinkedIn Help, "Image sharing", čteno 30. 11. 2026). [důkaz]
- Dokument (karusel): PDF, PPT(X), DOC(X), max. 100 MB a 300 stran, jeden na post; po nahrání nejde dokument upravit, jen popis nebo smazat celý post (LinkedIn Help ve výpisu vyhledávání, shoda nástrojů Ayrshare, Sked). Návštěvníci si ho můžou stáhnout jako PDF. [důkaz, sekundárně]
- Rozměry: LinkedIn pixelovou specifikaci pro posty ani dokumenty nezveřejňuje; konvence je 1080 × 1350 (4:5) nebo 1080 × 1080 pro dokument a 1200 × 1200 pro jeden obrázek. [praxe]
- Publikum čte na desktopu i telefonu: šablonu kontroluj v obou. Víc textu snese, hierarchie ale musí zůstat čitelná v náhledu feedu. [praxe]

**Threads**
- API: karusel 2 až 20 položek, obrázky JPEG nebo PNG, max. 8 MB, poměr nejvýš 10:1, min. šířka 320 px (Meta developer docs, Threads Posts, čteno 30. 11. 2026). V aplikaci uvádějí některé průvodce limit 10 fotek; neověřeno. [důkaz pro API]
- Konvence 4:5, 1080 × 1350; šablony z Instagramu jdou přímo převzít. [praxe]

**X**
- Jen sekundární zdroje (nápovědu X jsem neotevřel): jeden obrázek 16:9, 1200 × 675 px; vysoké obrázky se v časové ose ořízne náhled; alt text až 1000 znaků a po zveřejnění nejde upravit. [nízká až střední]
- Pro značku: náhled 16:9 s textem uprostřed, nebo 4:5 s vědomím, že náhled ukáže jen výřez. [praxe]

## 7. Písmo na malé obrazovce

- **Přepočet z Apple HIG** [výpočet]: plátno 1080 px se na běžném iPhonu (šířka 393 pt) zobrazí v měřítku asi 0,36. Apple uvádí 17 pt jako výchozí velikost textu a 11 pt jako minimum (HIG, Typography). Na plátně 1080 px to odpovídá asi **47 px** pro pohodlné čtení a **30 px** jako absolutní minimum (poznámka pod čarou, právní text). Titulek obálky má být výrazně větší.
- V mřížce profilu je dlaždice široká asi třetinu displeje, měřítko asi 0,12: aby titulek obálky měl v mřížce aspoň 11 pt, potřebuje na plátně kolem **90 px a víc**. [výpočet] Obálky rubrik proto stojí na jednom velkém slově nebo čísle.
- Dva až tři stupně velikosti na snímek, ne pět; kontrast váhy větší než na webu. Krátké řádky (do 20 až 30 znaků u titulků). Ověřuj na telefonu, ne na monitoru (`motion.md` §5 platí i pro statiku). [praxe]
- Čeština: počítej s delšími slovy a diakritikou nad versálkami; šablonu otestuj na nejdelším reálném titulku, ne na lorem ipsum. [praxe]

## 8. Šablonový systém značky

- **Začni rubrikami, ne šablonami.** Sepiš 4 až 6 typů obsahu, které značka opravdu publikuje (novinka, tip nebo návod, citát, produkt, lidé a zákulisí, akce). Každá rubrika dostane jednu až dvě šablony s pevnou rolí; víc typů znamená, že systém nikdo neudrží. [praxe]
- **Konstanty a proměnné.** Konstanty drží značku: mřížka a okraje (stejné na všech formátech, odvozené z §3 a §5), písmo a škála, pozice loga nebo podpisu, barevný systém. Proměnné dávají pestrost: fotka, barva pozadí z palety, kompozice v rámci mřížky, ilustrace. Pravidlo: jedna až dvě proměnné na post, zbytek stojí. [praxe]
- **Konzistence vs. pestrost.** Mřížka profilu má číst jako jedna značka, ale ne jako tapeta. Střídej rubriky a hodnoty (světlý, tmavý, foto, typo) podle jednoduchého rytmu a zkontroluj ho v náhledu mřížky (§3). [praxe]
- **Logo na každém postu?** Na vlastním profilu ho identifikuje avatar; logo na snímku má smysl u obsahu, který se sdílí dál (karusely, citáty, Reels), a malé, v konstantní pozici. [praxe]
- **Obálky:** jeden vzor na rubriku (barva nebo prvek, který rubriku pozná z mřížky), velký titulek dle §7, signál pokračování u karuselů. [praxe]
- **Výroba:** ve Figmě komponenty s proměnnými (text, obrázek, barevný režim), auto layout, aby delší text nerozbil kompozici; jeden master na rubriku ve všech formátech (4:5, 9:16, 1:1). Pro klienta, který si posty dělá sám, předat šablony v nástroji, kde je opravdu bude používat (Canva, Figma), a otestovat je na jeho reálném obsahu. [praxe]
- **Do manuálu:** rubriky s ukázkou, konstanty (mřížka, bezpečné zóny, škála písma, pozice loga), co se smí měnit, dvě až tři ukázky špatného použití, kontrolní seznam z §11. [praxe]

## 9. Přístupnost

- **Kontrast:** text na plátně podle WCAG 2.2, 1.4.3: aspoň 4,5:1, velký text (od 24 px CSS nebo 18,66 px tučně) 3:1. Na fotce text nikdy přímo přes rušné místo; podklad, ztmavení nebo plocha. [důkaz pro poměry, praxe pro fotky]
- **Alt text:** sítě neumí označit obrázek jako dekorativní, takže alt text patří ke každému obrázku (Mass.gov, Social Media Post Accessibility). Popsat obsah a přepsat text, který je v obraze; ne název souboru, ne "obrázek". Automaticky generovaný alt text je jen start. Limity podle sekundárních zdrojů: X 1000 znaků, Instagram uváděno 100 i 1000 (rozpor, ověř v aplikaci), LinkedIn neověřeno. [důkaz pro princip, nízká pro limity]
- **Text v obraze ≠ text postu.** Hlavní sdělení napiš i do popisku; čtečka text v obrázku nepřečte. [praxe]
- **Video:** titulky vždy (ztlumené přehrávání i neslyšící), ve střední zóně podle §5; otevřené titulky v obraze, nebo automatické titulky platformy po kontrole přepisu. [praxe]
- **Popisek:** hashtagy v PascalCase (#BrandDesignPraha), emoji střídmě a na konec, protože je čtečka čte nahlas (Berkeley DAP, Boise State). [praxe, univerzitní průvodci]
- Žádné blikání víc než 3krát za sekundu (WCAG 2.3.1, viz `motion.md`). [důkaz]

## 10. Typické chyby

- Šablona navržená na monitoru: na telefonu nečitelný text, v mřížce nečitelná obálka.
- Text a logo u boků 1:1 nebo nahoře a dole 9:16, které uřízne mřížka 3:4 nebo UI Reelu.
- Titulky a CTA ve spodních 35 % Reelu pod popiskem a tlačítky.
- Deset typů šablon, které po měsíci nikdo nepoužívá; nebo jedna šablona, ze které je tapeta.
- Celý text jen v obrázku, prázdný popisek a žádný alt text.
- Karusel, kde první snímek neříká, proč posunout; různé poměry snímků.
- Rozřezaná "puzzle" mřížka, která se rozpadne dalším postem.
- Šablona testovaná na lorem ipsum: české titulky přetečou nebo se zlomí do čtyř řádků.
- Zastaralá čísla z blogu bez data; overlay z jiné sítě.

## 11. Kontrola před publikací

- [ ] Správný formát pro síť (§2, §6); export 1080 px na šířku, sRGB, JPEG nebo PNG (u textu a ploch PNG).
- [ ] Mřížka: náhled 3:4 zkontrolovaný, případně upravený přes Upravit náhled; obálka čte v dlaždici.
- [ ] Reels a Stories: overlay bezpečné zóny přiložen; text, logo a CTA mimo horních 14 %, spodních 35 % a bočních 6 %.
- [ ] Prohlédnuto na telefonu: nejmenší text čitelný na délku paže (§7).
- [ ] Kontrast textu 4,5:1 (velký 3:1), nic důležitého přes rušnou fotku.
- [ ] Alt text u každého obrázku; hlavní sdělení i v popisku; video s titulky.
- [ ] Karusel: stejný poměr všech snímků, obálka s důvodem posunout, poslední snímek s pointou a značkou.
- [ ] Čeština: korektura, diakritika, nezlomené předložky na konci řádku (`typografie.md` §9).
- [ ] Šablona sedí do systému rubrik; jedna až dvě proměnné, ostatní konstanty.
- [ ] Práva k fotkám, hudbě a fontům (licence fontu pro sociální sítě a video).

## Zdroje

- Meta for Developers, Instagram Platform, IG User Media (rozsah poměru 4:5 až 1.91:1, max. šířka 1440 px, 8 MB, karusel do 20): https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media (čteno 30. 11. 2026)
- Meta for Developers, Threads Posts (karusel 2 až 20, JPEG a PNG, 8 MB, 10:1, min. 320 px): https://developers.facebook.com/docs/threads/posts/ (přes vyhledávání, 30. 11. 2026)
- Meta Business Help, Text overlays and safe zones for Stories and Reels ads: https://www.facebook.com/business/help/980593475366490 (otevřen jen titulek, obsah vyžaduje JS)
- LinkedIn Help, Image sharing (100 MB, 36 MP, formáty): https://www.linkedin.com/help/linkedin/answer/a564109 (čteno 30. 11. 2026); dokumenty v postu (100 MB, 300 stran): https://www.linkedin.com/help/linkedin/answer/97459 (jen výpis vyhledávání)
- 9to5Mac, Instagram changes standard photo aspect ratio (3:4, 29. 5. 2025): https://9to5mac.com/2025/05/29/instagram-changes-standard-photo-aspect-ratio/ (čteno)
- PetaPixel, Instagram swaps square profile grids for rectangles (23. 1. 2025): https://petapixel.com/2025/01/23/instagram-swaps-square-profile-grids-for-rectangles/ (přes vyhledávání, stránka blokovaná); Android Authority, rectangular profile grid
- MacRumors, Instagram now allows up to 20 photos and videos (8. 8. 2024): https://www.macrumors.com/2024/08/08/instagram-20-photos-carousel-posts/ (přes vyhledávání)
- Buffer, Instagram's grid just changed (26. 2. 2025): https://buffer.com/resources/instagram-grid/ (čteno; uvádí dlaždici 4:5, což odporuje ostatním zdrojům i oznámení 3:4)
- Kapwing, Instagram's new grid layout (30. 12. 2025): https://www.kapwing.com/resources/instagrams-new-grid-layout-size-and-dimensions-2025/ (čteno)
- Billo, Meta Ads Safe Zones: 2026 unified creative updates (12. 11. 2026): https://billo.app/blog/meta-ads-safe-zones (čteno); FirstPier, Instagram ad safe zones; Lilach Bullock, Instagram Reels safe zone (přes vyhledávání)
- Sendible, Superprofile, Oktopost: LinkedIn rozměry a dokumenty (přes vyhledávání, konvence)
- Sked Social, Metricool: X rozměry (přes vyhledávání)
- Apple Human Interface Guidelines, Typography (výchozí 17 pt, minimum 11 pt): https://developer.apple.com/design/human-interface-guidelines/typography
- W3C WCAG 2.2, 1.4.3 Contrast (Minimum) a 2.3.1 Three Flashes: https://www.w3.org/TR/WCAG22/
- Mass.gov, Social Media Post Accessibility: https://www.mass.gov/info-details/social-media-post-accessibility; UC Berkeley DAP, Social media accessibility basics: https://dap.berkeley.edu/social-media/social-media-accessibility-basics; Boise State, Social media content accessibility checklist (vše přes vyhledávání)
- Sprout Social, Buffer support: limity alt textu (přes vyhledávání, rozcházejí se)
