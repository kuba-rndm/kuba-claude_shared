---
tema: Kurátorované art directions, seznam a šablona
zdroj: Kuba, zadání 28. 11. 2026
jistota: vysoká (struktura)
aktualizovano: 2026-11-30
---

# Směry

Jeden soubor = jeden look, který jde vzít a upravit na značku. Sem patří i směry, které vzniknou na zakázce a Kuba je schválí (bez klientských dat, jen look).

| Směr | Look | Médium a nástroj | Stav |
|---|---|---|---|
| `grain-art-plakat.md` | plochá geometrická postava z fotky, zrno a tečkování, editorial plakát | AI obraz (GPT Image 2, Nano Banana) | převzato od @blazek.design, u nás nevyzkoušeno |
| `plochy-vektor-negativni-prostor.md` | Plochý vektor s negativním prostorem | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `geometricky-bauhaus.md` | Geometrický (Bauhaus, švýcarský) | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `riso-dvoubarevne.md` | Riso emulace | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `sitotisk-plakat.md` | Sítotisk look (gig poster) | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `drevoryt-digitalni.md` | Dřevoryt, linoryt a rytina digitálně | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `papirovy-rez.md` | Papírový řez a vrstvy | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `izometrie-pribehova.md` | Izometrie (dobře udělaná vs clip art) | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `konceptualni-editorial.md` | Konceptuální editorial (vizuální metafora, i jako koláž) | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `modelina-jednoducha.md` | Soft 3D a clay (jednoduchá modelína) | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `soft-3d-matny.md` | Soft 3D (matný render) | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |
| `low-poly.md` | Low poly | AI obraz (Gemini 3.1 Flash Image) | vybráno, nevyzkoušeno na zakázce |

Stav: `nevyzkoušeno`, `vyzkoušeno` (s datem a projektem), `schváleno Kubou`, `vyřazeno` (s důvodem).

## Šablona směru
```
---
tema: <název směru, jedna věta co to je>
zdroj: <odkud, kdo, datum; převzaté označit jako inspiraci>
jistota: <nízká, dokud nevyzkoušeno>
aktualizovano: <YYYY-MM-DD>
---

# <Název>

**Look v jedné větě:**
**Kdy ano / kdy ne:** (typ značky, kanál, tón)
**Reference:** odkazy na obrázky (neukládat binárky do gitu)

## Pravidla looku
formát, stavebnice tvarů nebo záběru, materiál a povrch, světlo, paleta (role a hex), typografie k tomu, kompozice

## Prompt nebo postup
(celý, v code bloku; placeholdery [TAKHLE])

## Úpravy na značku
co měnit a jak, co nechat být

## Známé chyby a pojistky
co model nebo řemeslník kazí a jak to hlídat

## Historie
datum, projekt, výsledek, Kubova reakce
```
