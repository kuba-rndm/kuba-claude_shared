---
typ: nastroj
datum: 2026-11-02
zdroj: https://github.com/remotion-dev/remotion, https://github.com/remotion-dev/skills (commit c7cb2fd), https://www.remotion.dev/docs/ai/skills
jistota: stredni (cteno, nespusteno)
stav: ke zkousce na realnem pripadu
agent: 6 Motion studio
aktualizovano: 2026-11-02
---
# Remotion skills (agent 6, Motion studio)

## Co to je
- Remotion: React framework na videa kódem. Skilly udržuje přímo tým Remotion (repo remotion-dev/skills).
- 13 skillů, jádro: remotion-best-practices (router), create, markup, studio, render. Dál maps, captions, interactivity, multimedia, saas, upgrade, license.
- Skilly nevyrobí motion, naučí agenta psát správný kód: animace jen přes `useCurrentFrame` a `interpolate`, CSS transition a Tailwind animace nefungují, timing přes fps z `useVideoConfig`.
- Výchozí chování: na „udělej video" otevřít náhled (Studio), ne renderovat.
- Instalace: `npx skills add remotion-dev/skills`.

## Bezpečnost
- Převážně markdown, grep na curl, wget, eval, child_process nic nenašel.
- Riziko je v tom, co agent spouští: `npx create-video`, `npm i`, `npx remotion add` tahají balíčky z npm. Instalovat nejdřív ve workspace, ne na Macu.
- Kopie na agregátorech (claudskills, affaan-m/ecc) jsou třetí strany, nepoužívat.

## Licence
- Zdarma: jednotlivec, firma do 3 zaměstnanců, nezisk, zkoušení. Já jako OSVČ: zdarma.
- Company License nad 3 zaměstnance. Ověřit, kdyby render šel přes kreativní agentura nebo designové studio.
- Nečteno: FAQ na remotion.pro/faq (freelancer dodávající klientovi), změny v Remotion 5.0. Přečíst před první klientskou dodávkou.

## Zkouška
- Když začne identita studio interiérů nebo klient z FVE, pak jedna animace 5 až 10 s (logo reveal nebo titulek).
- Nejdřív můj tah (skica pohybu, rytmus, reference), pak agent. Strop 2 h.
- Do případovky: vstup, výstup, metrika, jedno selhání.

## Související
Stageshow (`npx skills add benjitaylor/skills`, faux UI stills, bento grids) zatím jen odkaz, poznámku dostane po vyzkoušení.
