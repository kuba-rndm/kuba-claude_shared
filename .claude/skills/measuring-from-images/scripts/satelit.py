"""RUN THIS: satellite pixels to plan coordinates (surroundings, objects next to the building).

    python3 satelit.py body.json

body.json:
  {"kotva_px": [1175, 505],        pixel of a known plan point (a house corner)
   "kotva_plan": [0, 0],           that point in plan metres (x right along the ridge, y down)
   "rotace_deg": 337,              rotation of the plan frame against the north-up image
   "px_na_m": 21.1,                from the map's scale bar (pixels / metres)
   "body": {"cervene auto": [900, 340], "lampa 1": [605, 462]}}

Prints plan coordinates (m) for every named pixel. Use them only for what is visible
on the image; every item stays orientačně (old imagery, lean of tall objects, scale bar).
"""
import json
import math
import sys


def to_plan(p, a):
    r = math.radians(-a["rotace_deg"])          # image is rotated by -rotace against the plan
    ux, uy = (math.cos(r), -math.sin(r)), (math.sin(r), math.cos(r))
    dx, dy = p[0] - a["kotva_px"][0], p[1] - a["kotva_px"][1]
    s = a["px_na_m"]
    return (round(a["kotva_plan"][0] + (dx * ux[0] + dy * ux[1]) / s, 2),
            round(a["kotva_plan"][1] + (dx * uy[0] + dy * uy[1]) / s, 2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        a = json.load(open(sys.argv[1], encoding="utf-8"))
        for name, p in a["body"].items():
            x, y = to_plan(p, a)
            print(f"{name:24s} x {x:7.2f}  y {y:7.2f}")
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
