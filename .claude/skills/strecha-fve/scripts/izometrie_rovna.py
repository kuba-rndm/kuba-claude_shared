"""RUN THIS: flat roofs, schematic axonometry of the blocks from rovna.py, for slides and canvas.

    python3 izometrie_rovna.py vysledek_rovna.json out.svg [--rozmisteni III=20,I=40,IV=42] [--vyska 0.35]
            [--pohled 135] [--na-miste] [--bez-popisku]

Without --na-miste the blocks stand side by side in the order of `bloky` (NOT their real site
positions; say "schematicky" in the caption). --na-miste places them by `scena.rozlozeni` of
vysledek_rovna.json (offsets in metres, see fasady_rovna.py), so the reader can tell which block is
which. Heights come from `atika_z` × --vyska (default 0.35, so tall buildings do not turn into
needles; say "výšky zkráceně"). --pohled = where the viewer stands in compass degrees (default 135,
from the south-east). Panels navy, equipment grey, callouts in yellow with the block name and panel
count. With --rozmisteni only that many panels per block are drawn (the first rows), so the picture
matches the proposal, not the capacity. Walls come from geom3d.py (visible walls only, self-check
stops the script when a wall is drawn from the inside). Transparent SVG; png.py makes the PNG.
"""
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom3d as G  # noqa: E402

NAVY, NAVY2, WALL1, WALL2, ROOF, GREY, GREY_FILL, YELLOW, MUTED = (
    "#253A6E", "#4A5E92", "#E9EAF0", "#D8DCE7", "#F7F6F2", "#8A90A0", "#ECE9E1", "#F89D0E", "#5B6788")
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
K = 9.0
_ISO = G.View.iso(K)


def P(x, y, z, k=K):
    """Old fixed view from the south-east (kept for callers); new code uses a geom3d.View."""
    return ((x - y) * C * k, ((x + y) * S - z) * k)


def poly(pts, fill, stroke=NAVY, sw=1.5, extra=""):
    return (f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{extra}/>')


def box3(x0, y0, x1, y1, z0, z1, k, top, side1, side2, stroke, sw=1, view=None, rot=0.0):
    """Box on the roof (technology), optionally turned by rot degrees around its centre."""
    v = view or _ISO
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    a = math.radians(rot)
    pts = [(cx + (x - cx) * math.cos(a) - (y - cy) * math.sin(a), cy + (x - cx) * math.sin(a) + (y - cy) * math.cos(a))
           for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    o = []
    for kind, sp, ton, _ in G.kvadr(pts, z0, z1, v):
        o.append(poly(sp, top if kind == "strop" else (side1 if ton == "L" else side2), stroke, sw))
    return o


def prekazka_body(q):
    """Outline of an obstacle: `obrys` polygon, or x0..y1 turned by `rotace_deg`."""
    if q.get("obrys"):
        return [tuple(p) for p in q["obrys"]]
    cx, cy = (q["x0"] + q["x1"]) / 2, (q["y0"] + q["y1"]) / 2
    a = math.radians(q.get("rotace_deg", 0))
    return [(cx + (x - cx) * math.cos(a) - (y - cy) * math.sin(a), cy + (x - cx) * math.sin(a) + (y - cy) * math.cos(a))
            for x, y in ((q["x0"], q["y0"]), (q["x1"], q["y0"]), (q["x1"], q["y1"]), (q["x0"], q["y1"]))]


def panely(b, ox, oy, h, view, limit, sw=1.0, t=0.32):
    """[(near, [svg])] for the block's panels (vz pairs or jih singles), navy."""
    key = (lambda q: (q[1], q[0])) if b["smer_rad"] == "x" else (lambda q: (q[0], q[1]))
    pairs = sorted(b["dvojice"], key=key)[: (limit // b.get("jednotka", 2) if limit is not None else None)]
    p = view.p
    out = []
    for x, y, w, d in pairs:
        x += ox
        y += oy
        near = view.near(x + w / 2, y + d / 2)
        if b.get("typ") == "jih":     # single panel, low edge on the side it faces
            f = b.get("k_jihu") or "+y"
            low = {"+y": lambda px, py: py > y + d / 2, "-y": lambda px, py: py < y + d / 2,
                   "+x": lambda px, py: px > x + w / 2, "-x": lambda px, py: px < x + w / 2}[f]
            q = [(x, y), (x + w, y), (x + w, y + d), (x, y + d)]
            out.append((near, [poly([p(px, py, h + .05 if low(px, py) else h + t) for px, py in q], NAVY2, "#FFFFFF", sw)]))
            continue
        if b["smer_rad"] == "x":      # ridge along x at y + d/2
            ym = y + d / 2
            a_ = [(x, y, h + .05), (x + w, y, h + .05), (x + w, ym, h + t), (x, ym, h + t)]
            b_ = [(x, ym, h + t), (x + w, ym, h + t), (x + w, y + d, h + .05), (x, y + d, h + .05)]
            na, nb = (0, -1), (0, 1)
        else:
            xm = x + w / 2
            a_ = [(x, y, h + .05), (xm, y, h + t), (xm, y + d, h + t), (x, y + d, h + .05)]
            b_ = [(xm, y, h + t), (x + w, y, h + .05), (x + w, y + d, h + .05), (xm, y + d, h + t)]
            na, nb = (-1, 0), (1, 0)
        # the half turned away from the viewer is the lighter navy
        fa = NAVY if view.vidi(na) else NAVY2
        fb = NAVY if view.vidi(nb) else NAVY2
        out.append((near, [poly([p(*c) for c in a_], fa, "#FFFFFF", sw), poly([p(*c) for c in b_], fb, "#FFFFFF", sw)]))
    return out


def blok_svg(b, ox, h, k, limit, popisky, view=None, oy=0.0):
    v = view or _ISO
    pts = [(x + ox, y + oy) for x, y in b["obrys"]]
    items = []
    for kind, sp, ton, _ in G.kvadr(pts, 0, h, v):
        if kind == "stena":
            items.append(poly(sp, WALL1 if ton == "L" else WALL2, NAVY, 1.5))
        else:
            items.append(poly(sp, ROOF, NAVY, 2.5))
    G.kontrola_stop(pts, 0, h, v, f"blok {b.get('nazev', '')}")
    zona = b.get("zona") or []
    if zona:
        items.append(poly([v.p(x + ox, y + oy, h) for x, y in zona], "none", NAVY2, 1, ' stroke-dasharray="6 5"'))
    things = []
    for q in b.get("prekazky", []):
        if q.get("vyska", 1.5) <= 0:
            continue  # zero-height line (lightning conductor): not drawn
        z1 = h + min(q.get("vyska", 1.5), 2.0)
        body = [(x + ox, y + oy) for x, y in prekazka_body(q)]
        g = []
        for kind, sp, ton, _ in G.kvadr(body, h, z1, v):
            g.append(poly(sp, GREY_FILL if kind == "strop" else ("#DCD8CE" if ton == "L" else "#CFCBC0"), GREY, 1))
        things.append((sum(v.near(*c) for c in body) / len(body), g))
    things += panely(b, ox, oy, h, v, limit)
    for _, g in sorted(things, key=lambda t: t[0]):
        items.extend(g)
    if popisky:
        top = min(pts, key=lambda c: v.p(c[0], c[1], h)[1])
        ax, ay = v.p(top[0], top[1], h)
        cnt = limit if limit is not None else b["panely"]
        lx, ly = ax, ay - 70
        items.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{lx:.1f}" y2="{ly + 10:.1f}" stroke="{YELLOW}" stroke-width="2"/>')
        items.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{YELLOW}"/>')
        items.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
                     f'font-size="22" fill="{NAVY}">blok {b["nazev"]} · {cnt} panelů</text>')
    return items


def build(R, roz, vyska, popisky, az=135.0, na_miste=False):
    v = G.View.iso(K, az=az)
    bl = R["bloky"]
    offs = {}
    rl = (R.get("scena") or {}).get("rozlozeni") or {}
    if na_miste and rl:
        offs = {b["nazev"]: tuple(rl.get(b["nazev"], (0, 0))) for b in bl}
    else:
        ox = 0.0
        for b in bl:
            offs[b["nazev"]] = (ox, 0.0)
            ox += max(p[0] for p in b["obrys"]) + 14
    groups = []
    for b in bl:
        h = (b.get("atika_z") or 10) * vyska
        lim = roz.get(b["nazev"]) if roz else None
        ox, oy = offs[b["nazev"]]
        cx = sum(x for x, _ in b["obrys"]) / len(b["obrys"]) + ox
        cy = sum(y for _, y in b["obrys"]) / len(b["obrys"]) + oy
        groups.append((v.near(cx, cy), blok_svg(b, ox, h, K, lim, popisky, v, oy)))
    out = [i for _, g in sorted(groups, key=lambda t: t[0]) for i in g]
    nums = [tuple(map(float, s.split(","))) for it in out for s in re.findall(r"(-?\d+\.?\d*,-?\d+\.?\d*)", it)]
    nums += [(float(a), float(b)) for it in out for a, b in re.findall(r'x="(-?[\d.]+)" y="(-?[\d.]+)"', it)]
    xs = [a for a, _ in nums]
    ys = [b for _, b in nums]
    m = 40
    x0, y0 = min(xs) - m - (120 if popisky else 0), min(ys) - m - (30 if popisky else 0)
    W, H = max(xs) - min(xs) + 2 * m + (240 if popisky else 0), max(ys) - min(ys) + 2 * m + (30 if popisky else 0)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" '
            f'role="img" aria-label="Schematická axonometrie střech s panely">' + "\n".join(out) + "</svg>")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    roz = {}
    if "--rozmisteni" in a:
        roz = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in a[a.index("--rozmisteni") + 1].split(",")}
    vyska = float(a[a.index("--vyska") + 1]) if "--vyska" in a else 0.35
    az = float(a[a.index("--pohled") + 1]) if "--pohled" in a else 135.0
    try:
        R = json.load(open(a[0], encoding="utf-8"))
        svg = build(R, roz, vyska, "--bez-popisku" not in a, az, "--na-miste" in a)
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
    open(a[1], "w", encoding="utf-8").write(svg)
    print(f"Uloženo: {a[1]} (pohled z {az:.0f}°)")
