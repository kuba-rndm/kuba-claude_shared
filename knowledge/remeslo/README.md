---
tema: Knihovna řemesla
zdroj: Kuba, zadání 28. 11. 2026 („musíme si dělat knihovnu postupů, pravidel, best practices a konkrétních art directions“)
jistota: vysoká (účel a struktura)
aktualizovano: 2026-12-10
---

# Knihovna řemesla

Účel: když projekt potřebuje médium, které zrovna neděláme (animace, 3D, olejomalba, riso…), Claude má kam sáhnout a ví, jak to udělat na úrovni dobrého studia. Pravidla jsou tu dopředu, ne až na zakázce. Strategie a idea dál patří do `brand-studio`, obecné vizuální řemeslo do `designing-visuals`; tady je hloubka po médiích a hotové směry.

## Jak to používat
- **Web, rozcestník, dashboard, UI:** nejdřív skill `designing-visuals` (volba rejstříku a pre-flight), knihovna až pro hloubku.
- Před prací v médiu z tabulky otevři jeho poznámku (jen tu jednu): nejdřív sekci „Rychlá cesta podle úkolu“, pak jen sekce, které úkol potřebuje. Celou poznámku jen u nového média nebo velké dodávky (manuál, celý systém). Pravidla klienta a rozhodnutí v jeho repu mají přednost.
- Hledáš konkrétní look (styl, paleta, prompt)? Nejdřív `smery/`. Když sedí, vezmi ho a uprav na značku; když ne, postav nový a po schválení ho sem ulož.
- **Umělci a reference (hybrid, Kuba 28. 11. 2026):** žijící autory klidně v zadání a moodboardu. V AI promptu jejich jméno jen při hledání směru (interní moodboard, rychlé průzkumné kolo). Finální a klientské výstupy: jméno nikdy, místo něj popis stylu a konkrétních věcí (technika, světlo, paleta, kompozice, proporce, textura, éra) plus reference z našich schválených pokusů. Věta „nekopíruj 1:1“ v promptu nestačí, modely ji drží slabě. Mrtvé mistry jde jmenovat pro techniku.
- Každá Kubova oprava výstupu v daném médiu = úprava poznámky nebo směru ve stejné session.

## Média
| Poznámka | Co pokrývá |
|---|---|
| `motion.md` | motion identita, animace loga, easing a časování, kinetická typografie, web, sociální video, AI video |
| `3d.md` | produktové a obalové rendery, 3D brand worlds, 3D typo, světlo a materiály, AI a 3D, brief pro 3D artistu |
| `malba-a-tradicni-media.md` | olejomalba, kvaš, akvarel, riso, linoryt, uhel: řemeslo, AI chyby, prompty, hybridní postupy |
| `fotografie.md` | foto styl značky, art direction focení, světlo, ořezy pro formáty, packshot, lifestyle a portrét, retuš a práva, AI fotografie |
| `ilustrace.md` | ilustrační systém značky, konceptuální ilustrace, postavy a maskoti, spoty a ikony, škálování, AI série |
| `ilustrace-styly.md` | katalog 28 stylů digitální ilustrace: poznávací znaky, co komunikují, kde fungují, výroba, popis do promptu, AI chyby, odkazy na ukázky |
| `galerie-ilustraci.md` | galerie 50 vyzkoušených looků: odkaz na ukázku a ověřený prompt u každého; zásobník variant, ne menu |
| `generativni-ilustrace.md` | programatická ilustrace a animace: 18 stylů (mj. spirograf, fraktály, ASCII, dithering, bublinky, proudové pole, atraktor), inspirace a generativní identity značek, jak z nich udělat systém značky, nástroje a export; živé skici v `generativni/skicy.html` |
| `lettering.md` | wordmark a logotyp, konstrukce a optické korekce, česká diakritika, ruční looky, AI jen na průzkum, licence písem |
| `kolaz.md` | koláž a mixed media: historie jako nástroje, principy, poctivá textura, zdroje a práva, výroba, systém, pohyb, AI |
| `obalove-materialy.md` | materiály, tiskové technologie, zušlechtění, barva a nátisky, předtisková příprava, čárové kódy, PPWR a recyklovatelnost, spolupráce s tiskárnou |
| `tisk-a-predtisk.md` | tisková data: profily (FOGRA39, 51, 52), TAC, RGB vs CMYK, sytá černá a přetisk, spadávka a bezpečný okraj podle 7 českých tiskáren, PDF/X a boxy, minima linek a textu, Pantone, podklady pro parciální lak, fólii, ražbu a výsek, nátisk, kontrolní seznam, vlastní pipeline (HTML, Figma) |
| `tiskove-techniky-a-materialy.md` | volba techniky (ofset, digitál, sítotisk, riso, knihtisk, velkoformát), papíry a gramáže, FSC a Modrý anděl, laser, CNC frézování, plotr a polepy (litá vs kalandrovaná fólie), kašírování a bannery, 3D tisk, merch, otázky na dodavatele |
| `typografie.md` | výběr a párování písma pro značku, systém rolí, česká typografická pravidla, tisk a obrazovka, variabilní písma, čitelnost podle studií, typografický manuál |
| `kompozice-a-layout.md` | Gestalt prakticky, hierarchie a váha, rovnováha, proporce (zlatý řez a třetiny bez mýtů), mřížky a jejich odvození, spacing systém, okraje, pohyb oka, optické korekce, adaptace na formáty |
| `pomery-a-hierarchie.md` | operativní tahák: výchozí čísla (velikosti, poměry škál podle média, proklad, prostrkání, mezery), harmonie sousedních velikostí, text vedle velkého nadpisu, zarovnání vršků, kontroly v kódu (Playwright) |
| `svycarsky-grid-fotokniha.md` | švýcarský styl a modulární mřížka u fotoknihy: okraje, závěsné linky, měřítko, párování a sekvence fotek, co dělá layout monotónní |
| `socialni-site.md` | formáty Instagramu (4:5, 3:4, profilová mřížka 3:4), karusely, bezpečné zóny Reels a Stories, LinkedIn, Threads, X, písmo na telefonu, šablonový systém značky, přístupnost, kontrola před publikací |
| `minimalisticka-infografika.md` | minimalistická infografika a micrographics na tiskovině: odpočty a sbírání (Isotype), měřidla a stupnice, datové panely, 10 referencí (NASA manuál, Aicher, Tufte, Braun, SBB, OP-1…), principy a minimum velikostí v tisku |
| `prezentace-podklady.md` | prezentace a decky: opakované Kubovy opravy s počty výskytů, struktury, které fungovaly, rozpory mezi pravidly; zdroj pro skill `making-presentations` |

Související jinde: `../branding/Ilustrace a motion, poučení z praxe.md`, `../branding/motion-explainer.md`, `../branding/naive-design.md`, `../nastroje/Motion/Remotion skills.md`, skilly `designing-visuals`, `nano-banana-prompting`, `ai-video-prompting`.

- `ai-znaky-v-prispevcich.md`: 12 znaků AI vzhledu v postech a slidech (Blažek) mapovaných na naše pravidla, test na Kubových textech; rychlý screen před odesláním.

## Další média (doplnit, až budou potřeba nebo při volné kapacitě)
piktogramy a ikonografie, data vizualizace pro web a dashboardy (tisková infografika už je), prostor a interiér (signage a čitelnost na dálku už jsou ve `velikost-a-mnozstvi-informaci.md`).

## Směry (`smery/`)
Kurátorované art directions: hotový look s pravidly, paletou, promptem a známými chybami. Šablona a seznam v `smery/README.md`.
