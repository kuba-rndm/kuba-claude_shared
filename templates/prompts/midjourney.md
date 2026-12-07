---
zdroj: Vault inbox, záložka Osobní (sběr 26. 11. 2026), příručka z 25. 2. 2025
jistota: střední (parametry z tehdejší verze Midjourney, dnes ověřit)
aktualizovano: 2026-11-29
---

# Pravidla pro prompty do Midjourney

Pro Nano Banana a další generátory platí vlastní skilly (`nano-banana-prompting`). Tady jen Midjourney.

- Prompt vždy anglicky, jako jeden kopírovatelný řádek v bloku kódu.
- Pořadí: typ obrazu (studio photograph, oil painting, 3D render) → subjekt → technika (světlo, kompozice, perspektiva) → styl a nálada → parametry. Nejdůležitější slovo na začátek.
- Barvy jako název plus HEX. Raději popsat, co chci, než co nechci.
- Varianty změnou klíčových prvků (úhel, světlo, kompozice), ne přepisováním všeho.
- Osvědčené výchozí parametry: `--ar 3:2`, `--chaos` kolem 40.
- Úspěšné prompty ukládat do knihovny podle účelu a měnit jen vybrané segmenty.

```text
hyper-detailed [medium] of [subject], [color scheme with hex], [composition], [lighting], [mood], [style reference] --ar 3:2 --chaos 40 --stylize 100
```
