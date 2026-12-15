---
zdroj: https://exiftool.org/forum/index.php?msg=21740, https://exiftool.org/forum/index.php?msg=49300, https://exiftool.org/forum/index.php?msg=31770
jistota: střední
aktualizovano: 2026-12-13
---
# ExifTool: výběr fotek podle fotoaparátu

- Co: `exiftool -if` filtruje fotky podle libovolného EXIF tagu, typicky `$Model` (který telefon nebo foťák fotil). [důkaz: odpověď autora ExifToolu na fóru]
- Porovnání je citlivé na velikost písmen; jistější je regulární výraz `-if '$model =~ /iphone 13/i'`. [důkaz]
- Kopie bez sahání na originály: přidat `-o <cílová složka>` a `-r` pro podsložky, nejdřív zkusit na malém vzorku. [praxe, nepotvrzeno ve zdroji]
- Nic neinstalováno; nedělní učení večerního správce. ExifTool na Macu 13. 12. 2026 není nainstalovaný.
