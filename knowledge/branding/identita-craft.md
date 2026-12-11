---
tema: Craft identity, měkká pravidla, typografie, zátěžový test, logo s AI
zdroj: Nate Parrott (Claude Design, 7/2026), emilkowalski/skills, Apple UI typography, Google Labs DESIGN.md; rešerše claude/05
jistota: střední (praxe a syntéza, v Kubově praxi zatím neotestováno)
aktualizovano: 2026-11-28
---

# Identita: craft

## Princip
Bez design systému dostaneš průměr internetu (Inter, fialové gradienty, bento karty). Systém = tvrdé hodnoty + měkká pravidla sepsaná slovy.

## Tvrdé hodnoty
Barvy se sémantickými rolemi a pravidly použití, typografie (rodiny, řezy, škála, proklad, prostrkání), spacing a grid, radiusy, komponenty.

## Měkká pravidla
Psát jako brief pro talentovaného, ale doslovného juniora. Co zůstane implicitní, vyplní výchozí AI estetika. Procedurálně, ne přídavnými jmény. Příklady:
- akcent max 8 až 12 % plochy
- titulky krátké a sebevědomé, text klidný
- ostré a geometrické, nikdy měkké a hravé (nebo naopak)
- vzdušný, nebo hustý a informační
- fotografie: světlo, hloubka ostrosti, co nikdy (stock úsměvy)
- zakázané fonty a vzory

## Typografie podle velikosti
- Velké titulky záporné prostrkání a těsný proklad, malý text mírně kladné prostrkání a volnější proklad. Jedna hodnota pro všechno je někde špatně.
- Hierarchie z řezu, velikosti a prokladu jako sady.
- Vždy ověřit českou diakritiku (Ř Ů Č, kapitálky).

## Zátěžový test identity (před uzavřením craftu)
Dlouhý český název a claim, jednoslovný název, Ř Ů Č v kapitálkách, logo na 16 px, mono, tmavé a rušné pozadí, extrémní formáty (970x90, story 9:16). Co se rozbije, řeší pravidlo v DESIGN.md.

## Explorace s AI (Parrott)
- Brief vymyslet mimo počítač. Říct, jak to má vypadat (fonty, barvy, moodboard).
- Chtít deset variant, pak remix ("B + kus D, pět riffů").
- Wireframy, když nezáleží na věrnosti. Poslední míle ručně.
- Začít jedním klíčovým kusem (plakát, obal, hero), ne celou stránkou.

## Logo
- Claude Design na logo ne. Claude Code umí čisté SVG se strukturovaným postupem: interview, 5 až 25 konceptů vedle sebe, zpřesnění, export (16 a 32 px, dark/light/mono).
- Existující logo vždy jako soubor, ne popis.
- Logo, lettering a wordmark: Claude dodává hotové návrhy a kritiku podle `knowledge/remeslo/lettering.md`; když chce Kuba udělat první tah sám, řekne to (CLAUDE.md, How to work 4).

## Logo jako vektor, okraje, obrázky na slidech (Branding, listopad 2026)
- Logo jako instance jedné vektorové komponenty, ne znak firemního fontu: glyf se rozbije u každého bez fontu. (Kuba rozhodl) Vedle textu: výška x loga = výška x písma, stejné účaří, mezera asi čtvrtina velikosti písma, poměry zapsat. Po přepnutí ze záskokového fontu zkontrolovat znovu. (postup Clauda, vysoká)
- Dvě rodiny okrajů: obrazovka, zeď a papír = kratší strana ÷ 15 (1920 → 72), telefon = desetina šířky (1080 → 108). Zóny platformy jako zamknutá vrstva navíc, grid stejný. Pro sociální formáty na zkoušku; ořezy Instagramu před použitím ověřit u platformy. (střední)
- Obrázky na textových slidech: velké (asi 400 až 460 px), různě velké, volně přes okraj, jeden shluk na slide. Malé rozházené a šedé dlaždice ne, 31 buněk bylo moc, 14 fungovalo. Obrázek s významem dát tam, kde něco znamená. (Kuba schválil směr)
- Hero objekt na bílou objednat rovnou jako výřez. Maska a zvednutá expozice je provizorium a patří do poznámky. (střední, návrh Clauda)

## DESIGN.md
- Až po schválení jádra identity, dřív zakonzervuje průměr. Do té doby stačí `brand-context.md`.
- Formát Google Labs (YAML tokeny + próza), lint: `npx @google/design.md lint DESIGN.md`. Šablona v brand-studio skillu.
- Obsah: tokeny per úroveň, big idea a signature device, barvy jako pravidlo, typografie s diakritikou, layout, fotografie, voice ("jsme X, ne Y"), motion jen když značka hýbe, 5 nejpravděpodobnějších chyb, 2 až 3 nepřekročitelná pravidla, Known Gaps.

## Dvě větve jedné značky
Když má značka dva projevy (studio a jeho AI větev, mateřská značka a sub-brand), kit i návrhy stavět podle té, pro kterou se dělá, tokeny z jejího živého CSS. Společný kit, který míchá oba styly, je chyba. (Branding, 12. 11. 2026, Kuba: "AI web je mnohem víc refined")

## Kde AI ano a kde ne
Ano: explorace layoutů, aplikace systému na formáty, prototypy, manuál jako živé HTML, varianty pro prezentaci.
Ne nebo opatrně: značka a logo, finální typografická rozhodnutí, finální fotografie bez art direction.
