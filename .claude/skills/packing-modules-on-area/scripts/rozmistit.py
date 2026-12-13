"""RUN THIS: pack rectangular modules (solar panels, tiles, beds, stands, boxes) into one flat area
with clearance zones, in both orientations, and list near-miss slots for a human to judge.

    python3 rozmistit.py vstup.json vysledek.json [nahled.svg]

vstup.json (metres, in the plane of the area: u to the right, v "up" from the reference edge;
for a sloped roof face use true lengths on the roof, v up the slope from the eave):
{
  "plocha":   [[0, 0], [10, 0], [10, 6], [0, 6]],     outline, any simple polygon
  "okraj":    0.2,                                    clearance from every outline edge
  "modul":    {"d": 1.762, "s": 1.134, "mezera": 0.02},  long side, short side, gap between modules
  "orientace": ["vysku", "lezato"],                   optional, default both; vysku = long side along v
  "prekazky": [{"nazev": "komín", "x": 5, "y": 4, "w": 0.6, "d": 0.6, "odstup": 0.3},
               {"nazev": "stožár", "x": 2, "y": 5, "r": 0.1, "odstup": 0.5}],   box (w x d) or circle (r)
  "cary":     [{"nazev": "svod", "body": [[8, 0], [8, 6]], "odstup": 0.5}],    lines with a clearance
  "tolerance": {"hloubka": 0.15, "plocha": 0.05},     near-miss limits (default as shown)
  "cil":      12                                      optional requested count; extra modules marked
}

What it does: removes the clearance zones from the area, then fills it row by row along u, every
row centred in its free run, trying every row offset in OFFSET_STEP steps up v and keeping the
offset with the most modules (on a tie, the lowest one). Both orientations are computed; the one
with more modules is proposed, a tie goes to "vysku". A slot that does not fit but intrudes into a
zone by at most `hloubka` or only by at most `plocha` m² is a candidate "k ručnímu posouzení" with
its reason; it never counts in the headline number.

Output vysledek.json: per orientation the count, module rectangles [u, v, w, h], rows, candidates
and zones; `navrh` = the proposed orientation. With nahled.svg: a top view (area, grey zones,
modules, candidates dashed). Needs shapely (pip install shapely). Prints a short summary.
"""
import json
import sys

try:
    from shapely.geometry import LineString, Point, Polygon, box
    from shapely.ops import unary_union
except ImportError:
    sys.exit("Chybí shapely: pip install shapely")

OFFSET_STEP = 0.025   # m, row-offset search step along v
SAMPLES = 13          # sample lines across one row strip when looking for free runs
TOL_DEPTH = 0.15      # m, default near-miss depth
TOL_AREA = 0.05       # m², default near-miss area


def shape(o):
    if "r" in o:
        return Point(float(o["x"]), float(o["y"])).buffer(float(o["r"]), 24)
    w, d = float(o.get("w", 0.3)), float(o.get("d", o.get("w", 0.3)))
    x, y = float(o["x"]), float(o["y"])
    return box(x - w / 2, y - d / 2, x + w / 2, y + d / 2)


def zones(cfg):
    area = Polygon(cfg["plocha"])
    if not area.is_valid:
        sys.exit("Obrys plochy není platný polygon (protíná sám sebe?).")
    out = []
    edge = float(cfg.get("okraj", 0.2))
    out.append((f"okraj plochy ({edge:g} m)", area.difference(area.buffer(-edge, join_style=2))))
    for o in cfg.get("prekazky", []):
        z = float(o.get("odstup", 0.3))
        out.append((f"{o.get('nazev', 'překážka')} ({z:g} m)", shape(o).buffer(z)))
    for c in cfg.get("cary", []):
        z = float(c.get("odstup", 0.5))
        out.append((f"{c.get('nazev', 'čára')} ({z:g} m)", LineString(c["body"]).buffer(z)))
    return area, out


def free_intervals(region, v0, v1):
    minx, maxx = region.bounds[0] - 1, region.bounds[2] + 1
    res = None
    for k in range(SAMPLES):
        v = v0 + (v1 - v0) * k / (SAMPLES - 1)
        cut = region.intersection(LineString([(minx, v), (maxx, v)]))
        parts = [] if cut.is_empty else (cut.geoms if hasattr(cut, "geoms") else [cut])
        iv = sorted((min(c[0] for c in p.coords), max(c[0] for c in p.coords))
                    for p in parts if p.geom_type == "LineString" and p.length > 0)
        res = iv if res is None else [(max(a, c), min(b, d)) for a, b in res for c, d in iv
                                      if min(b, d) - max(a, c) > 1e-6]
        if not res:
            return []
    return res


def pack_rows(allowed, ov, vmax, w, h, g):
    rows, v = [], ov
    while v + h <= vmax + 1e-9:
        mods = []
        for a, b in free_intervals(allowed, v, v + h):
            n = int((b - a + g + 1e-9) // (w + g))
            if n <= 0:
                continue
            start = a + (b - a - (n * w + (n - 1) * g)) / 2
            for i in range(n):
                u0 = start + i * (w + g)
                if allowed.buffer(1e-6).contains(box(u0, v, u0 + w, v + h)):
                    mods.append((u0, v))
        rows.append({"v": v, "moduly": mods})
        v += h + g
    return rows


def depth(pb, allowed):
    x0, y0, x1, y1 = pb.bounds
    d = 0.0
    for i in range(9):
        for j in range(9):
            pt = Point(x0 + (x1 - x0) * i / 8, y0 + (y1 - y0) * j / 8)
            if not allowed.contains(pt):
                d = max(d, allowed.distance(pt))
    return d


def candidates(area, zs, allowed, rows, mods, w, h, g, tol):
    taken = unary_union([box(u, v, u + w, v + h) for u, v in mods]) if mods else Polygon()
    pu, pv = w + g, h + g
    vs = [r["v"] for r in rows] or [area.bounds[1]]
    vs = sorted(set([vs[0] - pv] + vs + [vs[-1] + pv]))
    ref = mods[0][0] if mods else area.bounds[0]
    k0 = int((area.bounds[0] - ref) // pu) - 1
    k1 = int((area.bounds[2] - ref) // pu) + 1
    out = []
    for v0 in vs:
        for k in range(k0, k1 + 1):
            u0 = ref + k * pu
            pb = box(u0, v0, u0 + w, v0 + h)
            if not area.contains(pb) or pb.intersection(taken).area > 1e-4:
                continue
            outside = pb.difference(allowed).area
            if outside < 1e-6:
                continue
            dp = depth(pb, allowed)
            if dp <= tol["hloubka"] + 1e-9 or outside <= tol["plocha"] + 1e-9:
                why = max(zs, key=lambda z: pb.intersection(z[1]).area)[0]
                out.append({"u": round(u0, 3), "v": round(v0, 3), "w": w, "h": h, "duvod": why,
                            "zasah_cm": round(dp * 100), "plocha_m2": round(outside, 2)})
                taken = taken.union(pb)
    return out


def layout(cfg, orient):
    m = cfg["modul"]
    long_, short, g = float(m["d"]), float(m["s"]), float(m.get("mezera", 0.02))
    w, h = (short, long_) if orient == "vysku" else (long_, short)
    area, zs = zones(cfg)
    allowed = area.difference(unary_union([z[1] for z in zs]))
    best = (0, [])
    if not allowed.is_empty:
        vmin, vmax = allowed.bounds[1], allowed.bounds[3]
        for k in range(max(1, int((h + g) / OFFSET_STEP))):
            rows = pack_rows(allowed, vmin + k * OFFSET_STEP, vmax, w, h, g)
            n = sum(len(r["moduly"]) for r in rows)
            if n > best[0]:
                best = (n, rows)
    rows = best[1]
    mods = [(u, v) for r in rows for u, v in r["moduly"]]
    tol = {"hloubka": TOL_DEPTH, "plocha": TOL_AREA, **cfg.get("tolerance", {})}
    cands = candidates(area, zs, allowed, rows, mods, w, h, g, tol)
    cil = cfg.get("cil")
    moduly = [{"id": i + 1, "u": round(u, 3), "v": round(v, 3), "w": w, "h": h,
               **({"navic": True} if cil is not None and i >= int(cil) else {})}
              for i, (u, v) in enumerate(mods)]
    return {"orientace": orient, "pocet": len(mods), "moduly": moduly,
            "rady": [{"v": round(r["v"], 3), "pocet": len(r["moduly"])} for r in rows if r["moduly"]],
            "kandidati": cands, "volna_plocha_m2": round(allowed.area, 2),
            "zony": [{"popis": z[0], "polygony": rings(z[1].intersection(area))} for z in zs]}


def rings(g):
    """Polygons as lists of rings (outer first, then holes; draw with evenodd)."""
    polys = g.geoms if hasattr(g, "geoms") else [g]
    return [[[[round(a, 3), round(b, 3)] for a, b in r.coords] for r in [p.exterior, *p.interiors]]
            for p in polys if p.geom_type == "Polygon" and not p.is_empty]


def svg(cfg, res, path):
    area, zs = zones(cfg)
    x0, y0, x1, y1 = area.bounds
    S, P = 60, 20
    W, H = (x1 - x0) * S + 2 * P, (y1 - y0) * S + 2 * P

    def pt(u, v):
        return f"{(u - x0) * S + P:.1f},{H - ((v - y0) * S + P):.1f}"   # v up on screen

    def poly(g, attrs):
        polys = g.geoms if hasattr(g, "geoms") else [g]
        return "".join(f'<polygon points="{" ".join(pt(*c) for c in p.exterior.coords)}" {attrs}/>'
                       for p in polys if p.geom_type == "Polygon" and not p.is_empty)

    lay = res["varianty"][res["navrh"]]
    body = [poly(area, 'fill="#F7F7F5" stroke="#2E3A59" stroke-width="2"')]
    body += [poly(z[1].intersection(area), 'fill="#D9D9D9" fill-opacity="0.6"') for z in zs[:1]]
    body += [poly(z[1].intersection(area), 'fill="#E8A33D" fill-opacity="0.35"') for z in zs[1:]]   # obstacle zones
    for m in lay["moduly"]:
        fill = "#9AA0B0" if m.get("navic") else "#2E3A59"
        body.append(poly(box(m["u"], m["v"], m["u"] + m["w"], m["v"] + m["h"]),
                         f'fill="{fill}" stroke="#FFFFFF" stroke-width="1"'))
    for c in lay["kandidati"]:
        body.append(poly(box(c["u"], c["v"], c["u"] + c["w"], c["v"] + c["h"]),
                         'fill="none" stroke="#2E3A59" stroke-dasharray="6 4" stroke-width="1.5"'))
    open(path, "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" '
        f'viewBox="0 0 {W:.0f} {H:.0f}">{"".join(body)}</svg>')


def main(src, dst, svg_path=None):
    cfg = json.load(open(src, encoding="utf-8"))
    orients = cfg.get("orientace", ["vysku", "lezato"])
    var = {o: layout(cfg, o) for o in orients}
    navrh = max(orients, key=lambda o: (var[o]["pocet"], o == "vysku"))
    res = {"navrh": navrh, "varianty": var}
    json.dump(res, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for o in orients:
        v = var[o]
        print(f"{o}: {v['pocet']} modulů v {len(v['rady'])} řadách, kandidáti k posouzení: {len(v['kandidati'])}"
              + ("  << návrh" if o == navrh else ""))
    if svg_path:
        svg(cfg, res, svg_path)
        print("Uloženo:", svg_path)
    return 0


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    try:
        sys.exit(main(*sys.argv[1:]))
    except (KeyError, ValueError, OSError) as exc:
        sys.exit(f"Chyba ve vstupu: {exc}")
