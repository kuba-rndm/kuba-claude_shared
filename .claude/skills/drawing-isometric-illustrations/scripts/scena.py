"""RUN THIS: isometric SVG of a simple scene (buildings, neighbours, roof boxes, flat items such as
panels, paving or a terrace) from one JSON, with walls, painter order and the self-check from
geom3d.py.

    python3 scena.py scena.json out.svg

scena.json (plan metres: x right, y DOWN, z up; see geom3d.py):
{
  "pohled": 135,                  where the viewer stands, compass degrees (default 135, from SE)
  "sever_deg": 0,                 north on the plan, clockwise from up (default 0)
  "meritko": 14,                  px per metre (default 14)
  "styl": {"cara": "#2B2B2B"},    optional overrides of STYL below
  "hmoty": [                      vertical prisms; a rectangle may carry a gable roof
    {"nazev": "dům", "obrys": [[0, 0], [12, 0], [12, 8], [0, 8]], "z0": 0, "z1": 6,
     "role": "objekt",            objekt | okoli (grey neighbours, street furniture) | technika
     "strecha": {"typ": "sedlo", "hreben_z": 9, "osa": "x"}},      optional, rectangles only
    {"nazev": "soused", "obrys": [...], "z0": 0, "z1": 7, "role": "okoli"},
    {"nazev": "komín", "na": "dům", "obrys": [...], "z0": 7.2, "z1": 10}    drawn right after its host
  ],
  "plochy": [                     flat polygons drawn right after the prism they lie on
    {"na": "dům", "body": [[x, y, z], ...], "role": "panel"}       panel | technika | povrch
  ]
}
Painter order: prisms far to near by the centre of their footprint; a prism with "na" (chimney,
roof box) is drawn right after its host and its flats, so put it on the slope facing the viewer
(on the far slope its base would show through the ridge). Two prisms that overlap
on screen AND interlock in depth (one wraps around the other) can still sort wrong: split the
bigger one. Transparent background, no text: captions belong to the slide or page. png.py
makes a 2x PNG. Draw only what the photos or plans show.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom3d as G  # noqa: E402

STYL = {  # neutral defaults; pass the house or client palette in "styl"
    "cara": "#2B2B2B", "stena_l": "#EDEDED", "stena_p": "#DCDCDC", "strop": "#F7F7F5",
    "strecha": "#C9CCD3", "strecha_stin": "#AEB2BC",
    "okoli_cara": "#B5B5B5", "okoli_vypln": "#F3F3F3",
    "panel": "#2E3A59", "panel_cara": "#FFFFFF", "technika": "#E8A33D", "povrch": "#E6E2D8",
}


def pts_attr(sp):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in sp)


def gable(h, v):
    """Faces of a rectangular house with a gable roof as convex solids: walls box and roof prism."""
    xs = [p[0] for p in h["obrys"]]
    ys = [p[1] for p in h["obrys"]]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    z1, zr = float(h["z1"]), float(h["strecha"]["hreben_z"])
    if h["strecha"].get("osa", "x") == "x":
        ym = (y0 + y1) / 2
        a, b = (x0, ym, zr), (x1, ym, zr)
        faces = [[(x0, y0, z1), (x1, y0, z1), b, a], [(x1, y1, z1), (x0, y1, z1), a, b],
                 [(x0, y0, z1), a, (x0, y1, z1)], [(x1, y0, z1), (x1, y1, z1), b],
                 [(x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (x1, y0, z1)]]
    else:
        xm = (x0 + x1) / 2
        a, b = (xm, y0, zr), (xm, y1, zr)
        faces = [[(x0, y0, z1), a, b, (x0, y1, z1)], [(x1, y1, z1), b, a, (x1, y0, z1)],
                 [(x0, y0, z1), (x1, y0, z1), a], [(x1, y1, z1), (x0, y1, z1), b],
                 [(x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (x1, y0, z1)]]
    return G.teleso(faces, v)


def draw_prism(h, v, st, k):
    okoli = h.get("role") == "okoli"
    line = st["okoli_cara"] if okoli else st["cara"]
    out = []
    G.kontrola_stop(h["obrys"], float(h.get("z0", 0)), float(h["z1"]), v, h.get("nazev", ""))
    for kind, sp, ton, _ in G.kvadr(h["obrys"], float(h.get("z0", 0)), float(h["z1"]), v):
        if okoli:
            fill = st["okoli_vypln"]
        elif h.get("role") == "technika":
            fill = st["technika"]
        else:
            fill = st["strop"] if kind == "strop" else (st["stena_l"] if ton == "L" else st["stena_p"])
        if kind == "strop" and h.get("strecha"):
            continue
        out.append(f'<polygon points="{pts_attr(sp)}" fill="{fill}" '
                   f'stroke="{line}" stroke-width="1.2" stroke-linejoin="round"/>')
    if h.get("strecha", {}).get("typ") == "sedlo":
        if len(G.cisty(h["obrys"])) != 4:
            raise SystemExit(f"{h.get('nazev', '')}: sedlová střecha jen na obdélníku")
        for f, sp, vis, n in gable(h, v):
            if not vis or n[2] < -0.5:
                continue
            fill = st["okoli_vypln"] if okoli else (st["strecha"] if v.ton((n[0], n[1])) == "L" else st["strecha_stin"])
            if abs(n[2]) < 1e-6 and not okoli:   # gable triangle is a wall
                fill = st["stena_l"] if v.ton((n[0], n[1])) == "L" else st["stena_p"]
            out.append(f'<polygon points="{pts_attr(sp)}" fill="{fill}" '
                       f'stroke="{line}" stroke-width="1.2" stroke-linejoin="round"/>')
    return out


def draw_flat(p, v, st, k):
    role = p.get("role", "povrch")
    fill = {"panel": st["panel"], "technika": st["technika"]}.get(role, st["povrch"])
    stroke = st["panel_cara"] if role == "panel" else st["cara"]
    sp = [v.p(*q) for q in p["body"]]
    return [f'<polygon points="{pts_attr(sp)}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="1" stroke-linejoin="round"/>']


def build(sc):
    st = {**STYL, **sc.get("styl", {})}
    k = float(sc.get("meritko", 14))
    v = G.View.iso(k, az=float(sc.get("pohled", 135)), sever_deg=float(sc.get("sever_deg", 0)))
    hmoty = sc.get("hmoty", [])

    def near(h):
        xs, ys = zip(*[q[:2] for q in h["obrys"]])
        return v.near((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)

    body = []
    for p in sc.get("plochy", []):          # ground items without a host go first
        if not any(p.get("na") == h.get("nazev") for h in hmoty if not h.get("na")):
            body += draw_flat(p, v, st, k)
    for h in sorted([h for h in hmoty if not h.get("na")], key=near):
        body += draw_prism(h, v, st, k)
        for p in sc.get("plochy", []):
            if p.get("na") == h.get("nazev"):
                body += draw_flat(p, v, st, k)
        for c in sorted([c for c in hmoty if c.get("na") == h.get("nazev")], key=near):
            body += draw_prism(c, v, st, k)
    nums = [float(t) for b in body for pair in b.split('points="')[1].split('"')[0].split() for t in pair.split(",")]
    xs, ys = nums[0::2], nums[1::2]
    m = 10
    x0, y0, w, h = min(xs) - m, min(ys) - m, max(xs) - min(xs) + 2 * m, max(ys) - min(ys) + 2 * m
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" '
            f'viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}">' + "".join(body) + "</svg>")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        svg = build(json.load(open(sys.argv[1], encoding="utf-8")))
    except (KeyError, ValueError, OSError) as exc:
        sys.exit(f"Chyba ve vstupu: {exc}")
    open(sys.argv[2], "w", encoding="utf-8").write(svg)
    print("Uloženo:", sys.argv[2])
