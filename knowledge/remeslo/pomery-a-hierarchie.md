---
tema: Poměry velikostí, hierarchie a zarovnání (operativní tahák s kontrolami v kódu)
zdroj: viz Zdroje na konci; podnět Kuba 8. 12. 2026 (deset kol ladění jednostránky, komentáře „zarovnej vršek na bloky“, „zmenši text v hlavičce, aby vycházel harmonicky k nadpisu“, „zmenši body i nadpis, ať je to opticky harmonické“)
jistota: >
  střední. Vysoká: čísla systémů (Material 3, Apple, Every Layout), Butterick prostrkání verzálek a proklad, Bringhurst délka řádku, podpora CSS text-box podle Chrome a MDN. Střední: čísla Carbon (jen výtahy), poměry škál podle média a velikosti slidů (shoda více praktických zdrojů). Nízká: vztah nadpisu a doprovodného textu, pravidlo výšky verzálek (odvozeno z jednoho projektu a z geometrie, ne ze studie). Studie o délce řádku, prokladu a síle proměnných hierarchie jsou slabé nebo rozporné (sekce 7). Ověřeno 2026-12-09 proti originálům: Butterick (letterspacing, line-spacing, headings, space-above-and-below), Every Layout (axioms, modular-scale, stack), Material 3 čísla typografické škály (z tokenů, které načítá m3.material.io; text specifikace se renderuje JavaScriptem a nešel přečíst). Dál jen z výtahů vyhledávače: Carbon (carbondesignsystem.com i po opakování blokován proxy), okraje Material 3, Apple, Bringhurst přes webtypography.net, CSS text-box, Refactoring UI, NN/g, studie a ostatní zdroje mimo uvedené weby.
aktualizovano: 2026-12-09
---

# Poměry velikostí, hierarchie a zarovnání

Kdy použít: při stavbě nebo kontrole stránky, decku, plakátu nebo UI, než ji ukážeš Kubovi. Cíl: velikosti, mezery a zarovnání trefit napoprvé a **ověřit měřením**, ne okem po deseti kolech.

Navazuje na, neopakuje: `designing-visuals` (role a velikosti písma, display aspoň 4× body, proklad a prostrkání displeje, blízkost 2×), `typografie.md` §6 a §8 (škála, proklad, modulární poměry, tokeny), `kompozice-a-layout.md` §2, §3, §6, §7, §11, §13b (Gestalt, mřížky, spacing škála, optika, jednostránka). Tady jsou jen čísla, která tam chybí, vztahy mezi sousedními velikostmi a kontroly v kódu. Při rozporu platí skill.

## 1. Tahák: výchozí hodnoty

| Co | Výchozí hodnota | Štítek a zdroj |
|---|---|---|
| Body web (brand, landing) | 17 až 19 px (skill); hustá aplikace 14 až 16 px (Carbon productive 14, expressive 16; Material body large 16) | [praxe] skill; [důkaz pro systémy] Material body large 16 (ověřeno 2026-12-09 proti zdroji*); Carbon z výtahů, web nešel otevřít |
| Délka řádku | 45 až 75 znaků, ideál 66; ve více sloupcích 40 až 50 | [praxe, autorita] Bringhurst podle webtypography.net |
| Proklad body | 1,45 až 1,6 web; tisk 1,2 až 1,45 | [praxe] skill, Butterick 120 až 145 % (ověřeno 2026-12-09 proti zdroji) (`typografie.md` §8) |
| Proklad nadpisu sekce | 1,1 až 1,25 | [praxe] Material headline large 32/40 = 1,25 (ověřeno 2026-12-09 proti zdroji*) |
| Proklad displeje | 0,85 až 1,05; Material display large 57/64 = 1,12 jako horní mez | [praxe] skill; [důkaz pro hodnotu systému] Material (ověřeno 2026-12-09 proti zdroji*) |
| Prostrkání displeje | −0,02 až −0,05 em (Tailwind tight −0,025, tighter −0,05) | [praxe] skill, Google Fonts glosář, Tailwind |
| Prostrkání verzálek a kapitálek (štítky) | +0,05 až +0,12 em; minusky běžně ne (Butterick: výjimka text pod 9 pt, velké titulky spíš stáhnout) | [praxe, autorita] Butterick (ověřeno 2026-12-09 proti zdroji) |
| Prostrkání malého textu (pod 13 px) | 0 až +0,02 em; písmo s osou `opsz` nechat bez ruční korekce | [důkaz] Apple tabulka SF Pro (`typografie.md` §8) |
| Poměr škály: dashboard, hustá UI | 1,125 až 1,2 | [praxe] |
| Poměr škály: web produktu, editorial | 1,25 až 1,333 | [praxe] |
| Poměr škály: landing, deck | 1,333 až 1,5 a display mimo škálu | [praxe] |
| Poměr škály: plakát, obálka | 1,5 až 1,618 nebo dva až tři extrémy bez škály | [praxe] |
| Nadpis : body, landing | display ≥ 4× body (median dobrých webů 4,7×) | [praxe, data skillu] |
| Nadpis : body, dashboard | nadpis stránky 1,5 až 2× body (Material headline small 24 : body large 16 = 1,5) | [praxe; důkaz pro čísla Material] (ověřeno 2026-12-09 proti zdroji*) |
| Nadpis : body, deck | text 24 až 28 pt, titulek 36 až 44 pt, tedy asi 1,5×; minimum textu 24 pt (širokoúhlý slide v sále spíš 28 až 32) | [praxe, přístupnostní průvodci NYC, USC, Leeds] |
| Plakát podle vzdálenosti | výška verzálek v mm = vzdálenost v m × 3 (minimum) až × 5 až 8 (veřejnost); „2,5 cm na 3 m“ je horní konec | [norma a směrnice, výpočet] `velikost-a-mnozstvi-informaci.md` §1 |
| Sousední stupně hierarchie | aspoň 1,2× od sebe; 1 až 2 px rozdílu nikdo nepřečte jako úroveň | [praxe] Toptal, skill |
| Doprovodný text vedle velkého nadpisu | velikost body nebo o krok menší, nikdy mezistupeň; blok vysoký jako výška verzálek nadpisu (sekce 3) | [praxe, odvozeno, Kuba 8. 12.] |
| Počet velikostí na kus | 2 až 3, strop 5 | [praxe] skill, NN/g (malá, střední, velká) |
| Počet řezů | 2 až 3 (regular, medium nebo semi-bold, bold), pod 400 jen velký display | [praxe] Refactoring UI podle výtahů |
| Spacing škála web (px) | 4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192; Carbon 2, 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96, 160 | [praxe] skill; [praxe pro Carbon, střední: z přepisu tokenů, carbondesignsystem.com nešel otevřít] |
| Okraj obrazovky | telefon 16, tablet a desktop 24 a víc | [praxe] Material přes SAP Fiori; m3.material.io (window size classes) nešlo přečíst, neověřeno |
| Vnitřní ≤ vnější | padding kontejneru ≤ mezera kolem něj; mezi skupinami ≥ 2× největší mezera uvnitř | [praxe] skill, Cieden, Uxcel; opřeno o Kubovyho zákon blízkosti |
| Nadpis a jeho text | nad nadpisem ≥ 2× víc než pod ním | [praxe] skill (2×); Butterick jen směr: pod nadpisem méně než nad ním, kolem nadpisu víc než mezi odstavci, bez násobku (ověřeno 2026-12-09 proti zdroji) |
| Jedna obrazovka | landing pro cizí lidi: celé ve 1440 × 790 a 1280 × 720 | [praxe, Kuba 8. 12., `kompozice-a-layout.md` §13b] |

- **Velký monitor:** zkontrolovat i 1920 × 1080 a 2560 × 1440, ale ne v každém kole: zhruba v 80 % práce a na konci (Kuba, 9. 12. 2026). Průběžně stačí laptop a mobil. Výškově pružné bloky (flex: 1, stretch) se tam roztáhnou do prázdných ploch; obsah centrovat svisle i vodorovně a nechat kompaktní šířku (Kuba: „nemusí to být fullscreen responzivní“). [praxe, git.(osobní web) 9. 12. 2026]

## 2. Harmonie sousedních velikostí

- **Vyber velikosti ze škály, pak přeskakuj.** Škála dává kandidáty, kus používá 2 až 3 z nich s mezerou mezi sebou. Sousední role (nadpis a perex, perex a body) jsou aspoň jeden krok od sebe, nadpis a body na landing page aspoň pět až šest kroků při poměru 1,25. [praxe]
- **Proč poměr, ne rozdíl v px.** Vnímaný rozdíl velikosti je relativní (stejně jako u blízkosti), proto se škály staví násobením, ne přičítáním. 14 vs 16 px je jasný krok (1,14×), 64 vs 66 px žádný. [hypotéza pro vnímání: přímá studie pro písmo nenalezena] Every Layout násobí kvůli „harmonii“ a menším krokům (přičítání 1,5 dává moc velké skoky), argument vnímáním nepoužívá (ověřeno 2026-12-09 proti zdroji). Protiváha: Butterick modulární škálu na nadpisy odmítá („když nadpisy vypadají dobře, jsou dobře, poměr je irelevantní“; ověřeno 2026-12-09 proti zdroji). [praxe, autority se rozcházejí]
- **Ručně vybraná škála je v UI legitimní.** Refactoring UI podle výtahů odmítá čistou modulární škálu pro UI (málo hodnot, zlomky px) a dává ruční: 12, 14, 16, 18, 20, 24, 30, 36, 48 (zhruba Tailwind). Pro brand a plakát naopak méně hodnot a větší skoky. [praxe]
- **Responzivně plošší na telefonu, strmější na desktopu.** Utopia v příkladech 1,2 na 320 px a 1,25 na 1240 px; knihovna modularscale-less totéž doporučuje přes breakpointy. [praxe, nástroje]
- **„Zmenši obojí, ať je to harmonické“ (Kuba 8. 12.):** když nadpis i body působí hrubě, nepomůže zmenšit jen jedno; drž poměr a zmenši celou škálu (jedna proměnná: základ). Na webu: změnit `--step-0`, ne jednotlivé velikosti. [praxe]
- **Kontrola:** seřaď všechny použité velikosti, spočítej poměr každé dvojice sousedů. Poměr pod 1,15 mezi různými rolemi = sloučit do jedné velikosti nebo odsunout. Víc než 5 unikátních velikostí = chyba systému. [praxe]

## 3. Text vedle velkého nadpisu a zarovnání vršků

Nejčastější Kubova oprava 8. 12.: doprovodný text u nadpisu byl moc velký a nevycházel k nadpisu. Pravidla:
- **Velikost:** body nebo o krok menší (u nadpisu 64 px vyšlo 14 px, tedy asi 0,22 velikosti nadpisu). Nikdy mezistupeň mezi body a nadpisem: druhý středně velký prvek soutěží s nadpisem. [praxe, jeden projekt]
- **Výška bloku = výška verzálek nadpisu** (jednořádkový nadpis). Vrch prvního řádku textu na výšce verzálek nadpisu, účaří posledního řádku na účaří nadpisu. Počet řádků odvoď: `(n − 1) × proklad_textu + verzálka_textu ≈ verzálka_nadpisu`. Příklad: nadpis 64 px, verzálka asi 0,7 em = 45 px; text 14/20 px, verzálka 10 px: n = 3 řádky (2 × 20 + 10 = 50, blízko 45). Když to nevychází, uprav proklad nebo velikost textu o krok, ne nadpis. [praxe, odvozeno z geometrie; výška verzálek písma se liší 0,65 až 0,75 em, změřit]
- **Víceřádkový nadpis:** text zarovnat na účaří posledního řádku nadpisu, nebo na vrch verzálek prvního; nikdy na střed boxu. [praxe]
- **Vršky bloků na jednu linii.** Bloky ve sloupcích začínají na stejné y (od výšky verzálek u textu, od hrany u obrázku a pole); vrch záhlaví sedí na mřížce bloků pod ním: nadpis přesně na šířku sloupce nebo na jeho hranu, doprovodný text nad dalším sloupcem (`kompozice-a-layout.md` §13b). [praxe]
- **Měř od viditelného písma.** CSS `text-box: trim-both cap alphabetic` ořízne řádkový box na verzálky a účaří (Chrome a Edge 133, Safari 18.2; Firefox nejednoznačně, MDN: není Baseline). Kde chybí, layout funguje dál, jen méně přesně; Chrome guide doporučuje `cap alphabetic` jako výchozí a `ex` tam, kde jde o minusky. [důkaz pro podporu a chování]
- **Optická korekce zůstává:** kulatá a šikmá první písmena displeje vystrčit doleva asi 0,05 em, kulaté tvary přetahují 1 až 3 % (skill, `kompozice-a-layout.md` §11). Na malých velikostech a v dlouhém textu se nekoriguje, není to vidět. [praxe]

## 4. Hierarchie: velikost, řez, barva, prostor

- **Žádné pevné pořadí síly proměnných z výzkumu jsem nenašel.** Nejblíž je disertace z Waikato (párová srovnání sedmi způsobů zvýraznění, tisk i obrazovka; z výtahu jde o kombinace tučného s větší velikostí), detail nečten. NN/g: hierarchii dělá rozdíl prvku proti okolí (hodnota a sytost), ne jeho barva sama; barvu nikdy jako jediný signál. [důkaz slabý pro pořadí, autorita pro barvu]
- **Pracovní pořadí:** prostor a pozice, pak velikost, pak kontrast tónu, pak řez, barva jako výjimka (Hoffmann ve Smashing izoluje šest proměnných: prostor, řez, velikost, velikost a řez, barva, interpunkce). Každý stupeň se liší aspoň ve dvou proměnných (`kompozice-a-layout.md` §3). [praxe]
- **Zdůrazni tím, že ztlumíš ostatní.** Když hlavní prvek nevyniká, nejdřív ubrat konkurenci (tlumenější inkoust, menší velikost), až pak zvětšovat hlavní. Druhořadý text tlumit barvou nebo velikostí, ne řezem pod 400. Na barevném pozadí ne šedá, ale odstín pozadí nebo bílá s nižší sytostí. [praxe] Refactoring UI podle výtahů
- **Velké nemusí být tučné.** Polovina silných hero sekcí je regular (skill). Nadpis v textovém dokumentu naopak jen mírně větší a tučný: Butterick: zvětšit jen o nejmenší viditelný krok, u textu 12 pt nadpis 12,5 až 13 pt, ne 14 až 15; u tučného nadpisu zkusit velikost o půl až jeden bod snížit; nejlepší zvýraznění je prostor nad a pod (ověřeno 2026-12-09 proti zdroji). To platí pro dokument, ne pro plakát nebo landing. [praxe, autorita]
- **Prázdno jako hierarchie:** malý prvek v prázdnu vyhraje nad velkým v davu (`kompozice-a-layout.md` §3). Než zvětšíš, zkus přidat prostor kolem. [praxe]
- **Počet úrovní:** v jednom pohledu 3 úrovně (malá, střední, velká; NN/g). Čtvrtá jen v dokumentu s mezititulky. [praxe]

## 5. Mřížka, sloupce a účaří

- **Výška pole = celý počet řádků textu** a šířka pole = šířka sloupce (Müller-Brockmann, výňatek z Grid Systems). Mezera mezi poli jeden nebo dva řádky je praxe, v knize neověřeno. Příklad postupu: sloupec 42 řádků rozdělit na 7 polí po 6 řádcích. [důkaz pro princip, praxe pro čísla]
- **Every Layout svazuje poměr s prokladem:** proklad body 1,5, a proto poměr škály 1,5; výchozí mezera Stack 1,5 rem (jeden řádek), větší 3 rem; svislé mezery se odvozují od výšky řádku (ověřeno 2026-12-09 proti zdroji). Na webu stačí tento rytmus, přesnou účaří síť nevynucovat. [praxe, autorita]
- **Levé hrany:** každý blok začíná na hraně sloupce; víc než 2 až 3 různé levé hrany na obrazovce = chyba (skill: kotevní linie). [praxe]
- **Délka řádku ve sloupci** řídí počet sloupců (`kompozice-a-layout.md` §6), ne naopak.

## 6. Čeština (lokální doplněk)

Detail v `typografie.md` §9. Při kontrole stránky skriptem hlídat: nezlomitelná mezera za k, s, v, z, o, u, a, i; „ “ místo " a “ ”; mezera mezi číslem a jednotkou, „5 %“; diakritika nesmí narážet do řádku nad ní při prokladu pod 1,0 (displej). [důkaz, ČSN přes výtahy]

## 7. Co je slabě doložené nebo sporné

- **Délka řádku:** Dyson a kol.: na obrazovce se řádky kolem 100 znaků čtou stejně rychle nebo rychleji, čtenáři ale preferují 45 až 72 a za nejsnazší hodnotí kolem 55. Rozsah 45 až 75 je tedy hlavně pohodlí a preference, ne rychlost. [důkaz, rozporný]
- **Proklad:** Chaparro a kol. 2004: proklad výkon čtení neovlivnil, jen preferenci; Ling a van Schaik 2007: větší proklad zlepšil vizuální vyhledávání (ne čtení); Rello a kol. 2016 bez vlivu na fixace. Rozsahy prokladu jsou praxe, ne výsledek studií. [důkaz slabý]
- **Poměry škál podle média:** konvence nástrojů a systémů, ne studie. „Harmonie“ hudebních intervalů je metafora (`kompozice-a-layout.md` §5). [praxe]
- **Síla proměnných hierarchie** (velikost vs. řez vs. barva): bez spolehlivého pořadí (sekce 4). [neověřeno]
- **Text vedle nadpisu (sekce 3)** a poměr 0,22: jeden projekt plus geometrie. Ověřit na dalších zakázkách a upravit. [hypotéza]
- **Pravidlo „vnitřní ≤ vnější“:** autora jsem nenašel; je to návrhová konvence opřená o Gestalt blízkost. [praxe]
- **Velikost písma podle vzdálenosti:** zdroje se liší (1 palec na 10 stop, 1 palec na 40 stop, 25 mm na 10 m); NIST TN 1180 (1983) existuje, obsah neověřen. Pro plakát brát jako start, pro signage normu. [praxe, rozporné]
- **Material 3 prostrkání a hranice tříd obrazovek:** nedohledáno z primárního zdroje (m3.material.io se renderuje JavaScriptem, text specifikace nešel přečíst).
- **\* Čísla Material 3** (57/64, 45/52, 36/44, 32/40, 28/36, 24/32, body 16/24, 14/20, label large 14/20) ověřena 2026-12-09 proti typografickým tokenům, které m3.material.io samo načítá (CSS proměnné `--mio-theme-v2-*`), ne proti textu specifikace; shodují se s výtahy. Prostrkání tam je 0, což nemusí odpovídat specifikaci.

## 8. Jak ověřit v kódu

Hotový souhrn hlavních kontrol je `scripts/web-preflight.js` (vložit do javascript_tool ve vestavěném prohlížeči na každé šířce 1440, 1024 a 390; pro jednu obrazovku i 1280 × 720). Jednotlivé kontroly níže jdou spustit stejně (nebo v Playwrightu přes `page.evaluate`, když je nainstalovaný). Každá kontrola vrací čísla; výsledek zapsat do kritiky, ne „vypadá dobře“.

1. **Znaky na řádek** (cíl 45 až 75, perex do 45, nadpis 20 až 30):
   ```js
   [...document.querySelectorAll('p, li')].map(el => {
     const r = document.createRange(); r.selectNodeContents(el);
     const lines = [...r.getClientRects()].reduce((m, x) => (m[Math.round(x.top)] = 1, m), {});
     const n = Object.keys(lines).length;
     return { t: el.textContent.slice(0, 30), cpl: Math.round(el.textContent.length / n), lines: n };
   });
   ```
2. **Škála velikostí:** posbírat `getComputedStyle(el).fontSize` u všech viditelných textových prvků, unikátní hodnoty seřadit, vypsat poměry sousedů. Chyba: víc než 5 velikostí, poměr sousedů pod 1,15, hodnota mimo zapsanou škálu.
3. **Proklad podle role:** `lineHeight / fontSize` pro body (1,45 až 1,6), nadpisy (1,1 až 1,25), display (0,85 až 1,12).
4. **Prostrkání:** `letterSpacing` v em; verzálkové štítky (`text-transform: uppercase`) aspoň +0,05 em, display nad 48 px ≤ 0.
5. **Mezery ze škály a blízkost:** pro sourozence ve skupině spočítat `next.top − prev.bottom`; každá mezera musí být hodnota škály; mezera mezi skupinami ≥ 2× největší mezera uvnitř; padding kontejneru ≤ mezera kolem něj.
6. **Levé hrany a vršky:** posbírat `getBoundingClientRect().left` všech bloků, zaokrouhlit, spočítat unikátní hodnoty (cíl 2 až 3 kotevní linie, odchylka do 1 px). Vršky bloků v jedné řadě: shodné `top` (u textu po `text-box` trim nebo po odečtení rozdílu výšky řádku a verzálek).
7. **Text vedle nadpisu:** výška verzálek z canvasu, `ctx.font = getComputedStyle(h).font; ctx.measureText('H').actualBoundingBoxAscent`; porovnat s výškou bloku doprovodného textu (od vrchu verzálek prvního řádku po účaří posledního), tolerance asi 10 %.
8. **Jedna obrazovka:** `document.documentElement.scrollHeight <= innerHeight` v každém cílovém viewportu; `scrollWidth <= innerWidth` (žádný vodorovný posun) na telefonu.
9. **Čeština:** regex na textové uzly `/(^|\s)([ksvzouaiKSVZOUAI])\s/` (běžná mezera po jednopísmenné předložce) a `/["“”]/` (špatné uvozovky); každý nález opravit `&nbsp;` a „ “.
10. **Squint:** screenshot zmenšit na 10 % nebo rozmazat a vypsat pořadí 1, 2, 3, kam jde oko (`kompozice-a-layout.md` §9).

## Zdroje

Původně vše z výtahů vyhledávače. 2026-12-09 ověřeno proti originálům: practicaltypography.com, every-layout.dev, čísla škály Material 3 z m3.material.io (https://m3.material.io/styles/typography/type-scale-tokens, tokeny stránky). Carbon a ostatní weby stále jen z výtahů, před citací klientovi ověřit.

- Bringhurst, délka řádku 45 až 75, ideál 66, více sloupců 40 až 50: https://webtypography.net/2.1.2
- Butterick, prostrkání verzálek 5 až 12 %: https://practicaltypography.com/letterspacing.html; nadpisy a prostor nad a pod: https://practicaltypography.com/headings.html, https://practicaltypography.com/space-above-and-below.html; proklad 120 až 145 %: https://practicaltypography.com/line-spacing.html
- Material 3 type scale (display large 57/64, headline large 32/40, body large 16/24, label large 14): https://developer.android.com/develop/ui/compose/designsystems/material3, https://docs.rs/crate/bevy_material_ui/latest/source/src/typography.rs; okraje 16 a 24 dp: https://www.sap.com/design-system/fiori-design-android/v25-4/foundations/adaptive-layout/window-size-classes, https://m2.material.io/design/layout
- Apple HIG Typography (Dynamic Type tabulka v `typografie.md`): https://developer.apple.com/design/human-interface-guidelines/typography
- IBM Carbon: typografie (productive 14 px, expressive 16 px): https://carbondesignsystem.com/elements/typography/overview/, https://carbondesignsystem.com/elements/typography/type-sets/; spacing: https://carbondesignsystem.com/elements/spacing/overview/, https://carbonkivy.readthedocs.io/en/latest/_modules/carbonkivy/theme/size_tokens/
- Every Layout: https://every-layout.dev/rudiments/axioms/, https://every-layout.dev/rudiments/modular-scale/, https://every-layout.dev/layouts/stack/
- Tim Brown, More Meaningful Typography a Modular Scale: https://alistapart.com/article/more-meaningful-typography, https://modularscale.com/, https://github.com/ointt/modularscale-less
- Utopia: https://npmjs.com/package/utopia-core-scss, https://utopia.fyi/blog/clamp/
- Refactoring UI (výtahy): https://rjseymour66.github.io/webdev/refactoring-ui/, https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886, https://refactoringui.com/
- Vnitřní ≤ vnější: https://cieden.com/book/sub-atomic/spacing/spacing-best-practices, https://app.uxcel.com/courses/design-systems-intro/spacing-sizing-803/managing-internal-and-external-spacing-0940
- Hierarchie: NN/g https://www.nngroup.com/articles/visual-hierarchy-ux-definition/, https://www.nngroup.com/articles/principles-visual-design/; Hoffmann, Smashing 2022 https://www.smashingmagazine.com/2022/10/typographic-hierarchies/; Toptal https://www.toptal.com/designers/typography/typographic-hierarchy; Waikato disertace researchcommons.waikato.ac.nz (repozitář univerzity Waikato)
- Prostrkání displeje: https://fonts.google.com/knowledge/glossary/tracking_letter_spacing, https://tailwindcss.com/docs/letter-spacing
- Optické zarovnání a text-box: https://developer.chrome.com/docs/modern-web-guidance/guides/visual-design/precise-text-alignment, https://developer.chrome.com/blog/css-text-box-trim, https://developer.mozilla.org/en-US/docs/Web/CSS/text-box, https://caniuse.com/css-text-box-trim, https://pangrampangram.com/blogs/journal/optical-vs-mathematical-alignment
- Müller-Brockmann, pole a řádky: https://neugraphic.com/muller-brockmann/muller-brockmann-text2.html, https://readymag.com/almanac/grid/theory
- Délka řádku, studie: Dyson 2004, Behaviour & IT, doi 10.1080/01449290410001715714 (https://stu.westga.edu/~ssynan1/literacy/Dyson.pdf); Dyson a Kipping https://journals.uc.edu/index.php/vl/article/view/5671; souhrn https://oreilly.com/library/view/100-things-every/9780132658638/ch18.html
- Proklad, studie: Chaparro a kol. 2004 https://works.bepress.com/barbara-chaparro/115; Ling a van Schaik 2007 https://www.bohrium.com/paper-details/the-influence-of-line-spacing-and-text-alignment-on-visual-search-of-web-pages/811996588963528704-4314
- Slidy: https://www.nyc.gov/site/mopd/publications/guides/accessible-slidedecks-guide.page, https://sc.edu/about/offices_and_divisions/digital-accessibility/toolbox/documents_pdfs/microsoft_powerpoint/other_tips_powerpoint/, https://digitalaccessibility.leeds.ac.uk/how-to-create-accessible-content/documents-presentations/create-accessible-powerpoint-presentations
- Velikost podle vzdálenosti: https://www.signs.com/blog/?p=16381, https://www.studiomatrx.org/students/wayfinding-and-environmental-graphics/legibility-size-and-viewing-distance, https://www.nist.gov/node/1756276

