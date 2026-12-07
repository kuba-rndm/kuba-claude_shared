---
tema: Soft 3D (matný render), kurátorovaný směr s ověřeným promptem
zdroj: katalog `../ilustrace-styly.md` (styl 21), vlastní generování Gemini 3.1 Flash Image přes Figmu 28. a 29. 11. 2026
jistota: střední (prompt ověřený jedním generováním na testovacím námětu, na zakázce nevyzkoušeno)
aktualizovano: 2026-11-30
---

# Soft 3D (matný render)

**Look v jedné větě:** měkké zaoblené tvary, matný povrch s jemnou nerovností (otisky prstů), měkké světlo, sytá jednoduchá paleta, „mačkatelnost“.
**Co komunikuje:** hravost, chuť, dotek, přístupnost.
**Kdy ano / kdy ne:** FMCG, sladkosti, děti, app, social, animace; nejvíc zaplavený AI styl, bez vlastní tvarové abecedy splývá.
**Ukázka (vygenerovaná):** (soukromý Figma soubor) autorů:** Burn & Broad pro Nike, 3D s texturou hlíny (https://www.itsnicethat.com/news/burn-and-broad-nike-kids-never-done-playing-graphic-design-131022) [ověřeno ve vyhledávání]; Hudson Christie pro Clay, sponzorovaný obsah (https://www.itsnicethat.com/articles/clay-illustration-sponsored-content-130826) [ověřeno ve vyhledávání]; Lovers, My/Mochi (https://www.itsnicethat.com/news/lovers-my-mochi-advertising-220721) [ověřeno ve vyhledávání].

## Prompt (ověřený)
```
soft matte 3D render of [SUBJECT], smooth rounded simplified forms, pastel palette, subtle ambient occlusion, soft global illumination, clean modern 3D illustration look, isolated on a pure white background with a soft shadow, three quarter side view. Subject: [SUBJECT AND ACTION]. Square composition. No text, no letters, no logos, no watermark.
```
Model: Gemini 3.1 Flash Image (Nano Banana rodina), 1:1. Pravidla promptu: `.claude/skills/nano-banana-prompting/SKILL.md`. Když je v námětu obchod nebo kavárna, dopsat „the sign is blank“.

## Úpravy na značku
Pastel nahradit paletou značky ve stejné světlosti. Hrozí generický 3D look aplikací: držet jeden materiál, jedno světlo a vlastní proporce postavy.

## Výroba bez AI looku
skutečná plastelína a foto (Hudson Christie), nebo Blender (subdivision, displacement pro otisky, SSS). Nedokonalost řídit: otisky, švy, prach. Detail v `3d.md`.

## Známé chyby a pojistky
lesklý plast místo hlíny, dokonale symetrické tvary, všechno „cute“ se stejnýma očima, gradientové pozadí.

## Historie
- 28. až 29. 11. 2026: ukázka v sadě 50 stylů, vybráno Claudem mezi nejlepší (Kuba: „ulož ty nejlepší“). Na zakázce zatím nepoužito.
