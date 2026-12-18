---
zdroj: "X @OdinLovis (Lovis Odin, creative engineer ve fal), asi 45 posledních postů 4. až 17. 12. 2026, a jeho GitHub github.com/lovisdotio; čteno Strýčkem 17. 12. 2026"
jistota: nizka
aktualizovano: 2026-12-17
---
# Lovis Odin (X), výpisky

Proč: z jeho postu na Cloud Lab vedla cesta ke skillu motion2code, nejcennější položce běhu (zalozky-2026-12-17). Videa jsem nepřehrával, čtu text postů a README rep.

## Kdo to je
Creative engineer ve fal (platforma na generativní modely). Denně publikuje otevřená dema: hry, simulace, filmy z generativních modelů. Porota Chroma Awards 2. ročník. Hodně „modelu X jsem dal úkol Y“, ale s otevřeným kódem, což je u AI účtů vzácné.

## Repa (github.com/lovisdotio), otevřená
- **motion2code** [praxe]: skill pro coding agenty (Claude Code, Codex, Cursor...). Z videa motion designu postaví inline SVG s jednou GSAP timeline, seekovatelné po snímcích, smyčka bez švu; ke každé ukázce `compare.html` (zdroj a kód vedle sebe synchronně). U nahrávek webů a appek staví skutečný interaktivní web s ScrollTrigger. Ukázky: kinetická typografie 10 s za 24 KB, match cuty, replay festivalového webu. Zdrojová videa generoval MiniMax H3 Max na fal. Živě: fal-motion-in-code.vercel.app.
- **cloud-lab** [praxe]: objemová mračna ve WebGL 2, 8 rodin mraků krát 7 světel, forma nezávislá na světle, žádný build ani závislosti.
- **living-forest**: stromy podle článků o růstu a pohybu ve větru (javor, 42 438 listů, zátěž větví).
- **video-to-game**: generativní model nejdřív vyrobí video hry, Claude z něj postaví hratelnou hru v three.js (assety a zvuky z fal). Jeho věta: Claude sám originální hru nevymyslí, video mu dá nápad.
- další: low-sun (závodní hra ve stylu Burnout, běží v mobilu), workflow ComfyUI obrázek na LoRA, NanoBananaLoraDatasetGenerator, falsprite.

## Postupy z postů
- **Video jako zadání pro kód** [praxe]: místo popisu nechat model vygenerovat video, jak to má vypadat, a agent ho přestaví v kódu a kontroluje proti němu. Stejný vzorec jako „reference do čísel“ (poznatky 9), jen pro pohyb.
- **Z vědeckých článků knihovna** [praxe]: „převeď články o rozptylu světla v mracích na WebGL knihovnu“. Model si napsal vlastní engine bez knihoven; autor z toho věští „adaptivní enginy na projekt“ [hypotéza].
- **3D objekt** [praxe]: Nano Banana 3 vygeneruje postavu ve 4 pohledech (zepředu, zleva, zezadu, zprava), Tripo 3.5 multiview z nich udělá detailní model.
- **Agent staví svět živě** [praxe]: na AWS re:Invent agent 5 dní rozšiřoval mapu podle voleb návštěvníků (166 míst, 4 873 dlaždic, 488 výtvorů).
- **Film podle knihy**: 10minutový film podle Buzzatiho Tatarské pouště, návod v threadu (tartar-steppe.vercel.app, neotevřeno).
- Doporučuje sledovat @gokayfem (1 000 animovaných shaderů za 24 hodin, open source).

## Pro Kubu
- motion2code je kandidát na motion část předávky značky: logo animace a kinetická typografie jako malý editovatelný soubor místo MP4. Stojí za jeden pokus na reálném projektu (kavárna, designové studio).
- „Video jako zadání“ jde použít i u identity: vygenerovat pohyb, postavit ho v kódu, porovnat vedle sebe.
- Nebrat: hype kolem konkrétních modelů a jeho „je mi líto 3D designérů“.

Souvisí: [reference/ai-design-nastroje-a-postupy.md](../reference/ai-design-nastroje-a-postupy.md), [reference/poznatky.md](../reference/poznatky.md) (bod 9).
