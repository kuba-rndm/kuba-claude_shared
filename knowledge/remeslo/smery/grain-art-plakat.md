---
tema: Prompt na plakátovou ilustraci postavy z fotky (flat geometric, zrno)
zdroj: @blazek.design, Notion „Grain Art“ (socialmind.notion.site), staženo 28. 11. 2026; [praxe] autora, inspirace, ne ověřená metoda
jistota: nízká (u nás nevyzkoušeno)
aktualizovano: 2026-11-28
---

# Grain Art plakát z fotky

Pro GPT Image 2 nebo Nano Banana, fotka jako reference, generovat 3 až 4 varianty. Fotka: celá postava nebo do pasu, čisté světlo, čitelná silueta.

Proč funguje (struktura, kterou stojí za to přenést i do jiných promptů): zamkne formát, určí stavebnici tvarů místo detailů z fotky, dá pevnou paletu v hex, řekne co nechceš, a hlídá známou chybu (různá barva kůže na rukou).

```
Create a finished editorial character poster inspired by the uploaded reference image. Preserve the recognizable identity, hairstyle, clothing details, pose, and important visual characteristics of the subject while translating them into a sophisticated flat geometric illustration.

FORMAT LOCK
Vertical 3:4 composition. Edge-to-edge warm off-white paper background. One standalone poster. Clean editorial layout.

CHARACTER
One adult character constructed from a few oversized asymmetric geometric shapes. Slightly exaggerated proportions, small head, elongated capsule-like limbs, simple mitten-style hands, and one oversized [OBJECT] integrated naturally into the pose and silhouette. Preserve the subject's recognizable appearance while simplifying details into graphic shapes.

STYLE
Flat geometric illustration, asymmetric proportions, crisp color blocks, soft airbrushed shading, subtle dark-to-color spray gradients where shapes overlap, fine print grain, delicate stippling mostly inside darker areas, refined contemporary editorial poster aesthetic.

FACE & EXPRESSION
Minimal black cut-paper facial features: simple crescent eyes and minimal mouth. The emotion should be communicated primarily through the character's full-body gesture and silhouette rather than detailed facial expression.

PALETTE
Warm off-white #F3F1EB, near-black #10100F, hot pink #F553D2, warm red #F42726, cobalt #293EA1, emerald #13785D. Keep colors flat and graphic with controlled soft gradients only where forms overlap.

Keep the character and oversized object as the main visual focus. Use generous negative space and a balanced editorial arrangement. The object should visibly affect the overall silhouette and feel integrated into the character's pose.

NEGATIVE PROMPT
No extra text, logos, outlined cartoon style, glossy 3D, realistic skin, photorealism, coarse canvas texture, busy background, extra limbs, distorted anatomy, excessive facial detail, photorealistic shading, random objects, clutter, watermark.

Keep the head and both hands in one consistent skin tone.
```

## Úpravy
- **Předmět:** vždy dosadit konkrétní věc (kamera, hrnek, notebook). Bez toho si AI vymyslí vlastní.
- **Paleta:** hex nahradit brandem, držet 5 až 6 barev. Pozor na náš zákaz krémového podkladu s terakotou (`designing-visuals`): off-white podklad ber jen s jasnou, plnou paletou, ne s rezavým akcentem.
- **Formát:** 4:5 feed, 9:16 stories, 1:1 profilovka.
- **Podobnost:** `Minimal black cut-paper facial features` → `simplified but recognizable facial features`.

## Ladění ve stejné konverzaci
```
Same style, same palette and same proportions as before, now use this new photo as the reference.
Make the person more recognizable. Keep the flat geometric style, but the face and hairstyle should clearly match the reference photo.
Use one consistent skin tone for the face, both arms and both hands.
Replace the oversized object with [OBJECT]. Keep everything else exactly the same.
Simplify further: fewer shapes, bigger color blocks, more negative space.
Give me 4 variations with different poses and oversized objects, all in exactly this style.
```

Série: první povedený výstup přikládat jako referenci. Kontrolovat ruce, boty a předměty navíc.
