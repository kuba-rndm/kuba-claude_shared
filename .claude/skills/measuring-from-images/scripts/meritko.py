"""RUN THIS: two independent size estimates (A from data, B from the image) and their comparison.

    python3 meritko.py meritko.json

Input (all lengths in metres, image lengths in pixels of ONE image):
{
  "reference": [                      # B: things of known size in the photo, at least 3
    {"nazev": "taška, krycí šířka", "px": 41.5, "m": 0.30},
    {"nazev": "auto, délka",        "px": 640,  "m": 4.7},
    {"nazev": "dlažba 50 cm",       "px": 69,   "m": 0.50}
  ],
  "rozmery": [                        # A vs B for the main dimensions
    {"nazev": "okap A", "data": 14.0, "zed": true, "presah": 1.0, "zdroj": "katastr", "px": 2203}
  ],
  "body": {"pocatek_px": [412, 300], "body_px": {"roh1": [412, 300], "roh2": [2615, 300]}}
}
"snimek": "3d" for an oblique 3D view from Google or Apple Maps: the scale holds for the ground,
a roof 20 m up sits closer to the camera, so ground references (car 4,5 m, parking bay 2,5 × 5 m,
lane 3,0 to 3,5 m) and roof references give two scales. Mark each reference "rovina": "teren" or
"strecha". The script then does not stop: it prints every dimension as a range from both scales
(± up to 10 %), recommends the SMALLER value for counting what fits and says "rozsah, 3D snímek" for
K ověření. Better input when it exists: Mapy.cz Letecká, top-down, with its scale bar.
"zed": true means A is an outer wall (cadastre): A is compared as data + 2 x presah
(overhang per side, from a street photo or the project). Wall without a known
overhang = stop and ask for it; the 4 % gate cannot be judged without it.
Rules:
  - at least MIN_REFS references, otherwise stop
  - A and B within DEV_OK % : use the average, rounded to ROUND m
  - more than DEV_OK % : stop, print the discrepancy table, do not rescale
"""
import json
import math
import statistics
import sys

MIN_REFS = 3
DEV_OK = 4.0
ROUND = 0.05
REF_SPREAD_WARN = 5.0   # % spread between references that deserves a warning


def main(path):
    with open(path, encoding="utf-8") as fh:
        cfg = json.load(fh)
    refs = cfg.get("reference", [])
    if len(refs) < MIN_REFS:
        print(f"ZASTAVIT: jen {len(refs)} reference měřítka, potřeba aspoň {MIN_REFS} "
              "(taška, dlažba, auto, sloupky plotu, nábytek).")
        return 2
    scales = [r["px"] / r["m"] for r in refs]
    med = statistics.median(scales)
    if cfg.get("snimek") == "3d":
        return rozsah(cfg, refs)
    print("Měřítko z fotky (B):")
    for r, s in zip(refs, scales):
        print(f"  {r['nazev']}: {s:.1f} px/m ({(s - med) / med * 100:+.1f} %)")
    kinds = {r["nazev"].split()[0].strip(",").lower() for r in refs}
    if len(kinds) < 2:
        print("  POZOR: všechny reference jsou stejného druhu. Přidat aspoň jednu jinou, ideálně "
              "v rovině měřeného povrchu (na střeše taška, okno, panel).")
    spread = (max(scales) - min(scales)) / med * 100
    print(f"  medián {med:.2f} px/m, rozptyl {spread:.1f} %")
    if spread > REF_SPREAD_WARN:
        print("  POZOR: reference se rozcházejí, vyřadit tu, která neleží v rovině střechy "
              "(auto je níž než střecha, výškové body se na šikmém snímku posouvají).")
    stop = False
    rows = []
    for d in cfg.get("rozmery", []):
        b = d["px"] / med
        a = d.get("data")
        if a is None:
            print(f"  POZOR: u rozměru {d['nazev']} chybí A, brána 4 % pro něj neproběhla.")
            rows.append((d["nazev"], None, b, None, "jen B"))
            continue
        if d.get("zed"):
            if d.get("presah") is None:
                print(f"\nZASTAVIT: {d['nazev']}: A je zeď z katastru, B je střecha s přesahem. "
                      "Zeptat se na přesah okapu (fotka z ulice, projekt), pak porovnat.")
                return 2
            a = a + 2 * float(d["presah"])
        dev = (b - a) / a * 100
        ok = abs(dev) <= DEV_OK
        use = round(((a + b) / 2) / ROUND) * ROUND if ok else None
        stop |= not ok
        rows.append((d["nazev"], a, b, dev, f"použít {use:.2f}" if ok else "NESEDÍ"))
        if not ok and d.get("zed"):
            print(f"  hypotéza {d['nazev']}: B odpovídá přesahu {(b - d['data']) / 2:.2f} m na stranu "
                  f"(zadáno {float(d['presah']):.2f}); jinak je špatně reference nebo zeď v katastru")
    if rows:
        print("\nA (data) vs B (fotka):")
        print("  rozměr | A | B | odchylka | výsledek")
        for n, a, b, dev, res in rows:
            astr = "XY" if a is None else f"{a:.2f}"
            dstr = "" if dev is None else f"{dev:+.1f} %"
            print(f"  {n} | {astr} | {b:.2f} | {dstr} | {res}")
    pts = cfg.get("body")
    if pts:
        ox, oy = pts["pocatek_px"]
        print("\nBody v metrech (x doprava, y dolů od počátku):")
        for k, (px, py) in pts["body_px"].items():
            print(f"  {k}: [{(px - ox) / med:.3f}, {(py - oy) / med:.3f}]")
    if stop:
        print("\nZASTAVIT: A a B se liší víc než o 4 %. Ukázat tabulku a hypotézu, co je změřené "
              "špatně. Nepřeškálovat celý objekt kvůli jednomu rozměru.")
        return 2
    return 0


def rozsah(cfg, refs):
    """Oblique 3D view: two scales (ground, roof), every dimension as a range, no hard stop."""
    by = {}
    for r in refs:
        by.setdefault(r.get("rovina", "teren"), []).append(r["px"] / r["m"])
    sc = {k: statistics.median(v) for k, v in by.items()}
    print("3D snímek, měřítka podle roviny:")
    for k, v in sc.items():
        print(f"  {k}: {v:.2f} px/m z {len(by[k])} referencí")
    lo, hi = min(sc.values()), max(sc.values())
    if len(sc) == 1:
        lo, hi = lo * 0.95, hi * 1.05
        print("  jen jedna rovina referencí: rozsah ±5 %, doplnit referenci na střeše (panel, okno, VZT).")
    print("\nRozměry jako rozsah (pro počet toho, co se vejde, ber menší):")
    for d in cfg.get("rozmery", []):
        a, b = d["px"] / hi, d["px"] / lo
        dat = d.get("data")
        cmp = ""
        if dat is not None:
            ref = dat + 2 * float(d.get("presah", 0)) if d.get("zed") else dat
            cmp = f" · data {ref:.2f} m " + ("v rozsahu" if a * 0.97 <= ref <= b * 1.03 else "MIMO ROZSAH, ověřit")
        print(f"  {d['nazev']}: {a:.2f} až {b:.2f} m, použít {math.floor(a / ROUND) * ROUND:.2f}{cmp}")
    print("\nK ověření: rozměry z 3D snímku jako rozsah (±{:.0f} %), počet z menší hodnoty.".format((hi - lo) / lo * 50 + 5))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        sys.exit(main(sys.argv[1]))
    except (KeyError, ValueError, ZeroDivisionError) as exc:
        sys.exit(f"Chyba ve vstupu: {exc}")
