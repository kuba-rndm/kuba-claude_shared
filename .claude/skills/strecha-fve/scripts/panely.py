"""Panel layout on one roof face with clearance zones. Read by vypocet.py.

Everything is computed in the FACE PLANE (true metres on the roof):
u runs along the eave to the right (standing at the eave, looking up-slope),
v runs up the slope from the eave (v = 0).

Rules (binding, from the pilotni-rd pilot, see references/pravidla.md):
  ZONE_EDGE   0.2 m from every edge of the face
  ZONE_LIGHT  0.5 m from lightning protection (ridges, hips, down
              conductors) and from air terminals
  ZONE_OBST   0.3 m from chimneys and vents
A panel that does not fit, but intrudes into a zone by at most TOL_DEPTH or
only with a corner of at most TOL_AREA, is a candidate "k rucnimu posouzeni".
"""
import math
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

ZONE_EDGE = 0.20
ZONE_LIGHT = 0.50
ZONE_OBST = 0.30
TOL_DEPTH = 0.15
TOL_AREA = 0.05
OFFSET_STEP = 0.025   # step of the row-offset search up the slope, m
SAMPLES = 13          # horizontal sample lines per row strip
ZONE_BY_TYPE = {"komin": ZONE_OBST, "odvetrani": ZONE_OBST, "okno": ZONE_OBST, "vikyr": ZONE_OBST,
                "jimac": ZONE_LIGHT, "antena": ZONE_LIGHT, "stozar": ZONE_LIGHT}


def forbidden_zones(face, roof, hromosvod, prekazky, relax=0.0):
    """Labelled forbidden shapes in the face plane. relax shrinks every zone
    (used to look for candidates)."""
    zones = []
    fuv = face.poly_uv()
    # edge zone: everything outside the inset face
    inset = fuv.buffer(-(ZONE_EDGE - relax), join_style=2)
    zones.append(("okraj plochy (0,2 m)", fuv.difference(inset)))
    # lightning conductors on roof edges
    for e in lightning_edges(roof, hromosvod):
        if face not in e.faces:
            continue
        ln = face.geom_to_uv(e.line)
        zones.append((f"hromosvod na hraně {e.label} (0,5 m)", ln.buffer(ZONE_LIGHT - relax)))
    # down conductors and other conductors drawn as plan polylines
    for s in hromosvod.get("svody", []):
        ln = LineString(s["body"])
        part = ln.intersection(face.poly.buffer(0.01))
        if part.is_empty:
            continue
        zones.append(("svod hromosvodu (0,5 m)",
                      face.geom_to_uv(part).buffer(ZONE_LIGHT - relax)))
    # point obstacles
    for o in prekazky:
        shape = _plan_shape(o)
        if not shape.intersects(face.poly.buffer(ZONE_LIGHT)):
            continue
        zone = float(o.get("odstup", ZONE_BY_TYPE.get(o["typ"], ZONE_OBST)))
        label = f"{o.get('nazev', o['typ'])} ({_cz(zone)} m)"
        zones.append((label, face.geom_to_uv(shape).buffer(max(zone - relax, 0.0))))
    return zones


def lightning_edges(roof, hromosvod):
    sel = hromosvod.get("hrany", "auto")
    skip = set(hromosvod.get("bez", []))
    if sel == "auto":
        es = [e for e in roof.edges if e.kind in ("hreben", "naroz")]
    elif sel == "zadne":
        es = []
    else:
        es = [roof.edge_by_id[i] for i in sel]
    return [e for e in es if e.id not in skip]


def layout(face, roof, cfg, orientation):
    """Strict layout + candidates for one orientation ('vysku' or 'lezato')."""
    p = cfg["panel"]
    long_, short = float(p["d"]), float(p["s"])
    g = float(p.get("mezera", 0.02))
    w, h = (short, long_) if orientation == "vysku" else (long_, short)
    zones = forbidden_zones(face, roof, cfg["hromosvod"], cfg["prekazky"])
    fuv = face.poly_uv()
    allowed = fuv.difference(unary_union([z[1] for z in zones]))
    best = None
    if not allowed.is_empty:
        vmin, vmax = allowed.bounds[1], allowed.bounds[3]
        steps = max(1, int((h + g) / OFFSET_STEP))
        for k in range(steps):
            ov = vmin + k * OFFSET_STEP
            rows = _pack_rows(allowed, ov, vmax, w, h, g)
            n = sum(len(r["panels"]) for r in rows)
            # most panels; on a tie the layout that sits lowest on the roof
            if best is None or n > best[0]:
                best = (n, rows)
    rows = best[1] if best else []
    panels = []
    for r in rows:
        for (u0, v0) in r["panels"]:
            panels.append({"u": u0, "v": v0, "w": w, "h": h})
    for i, pn in enumerate(panels, 1):
        pn["id"] = f"{face.name}{i}"
        pn["plan"] = _plan_coords(face, pn)
    cands = _candidates(face, roof, cfg, rows, panels, w, h, g, allowed, fuv)
    target = cfg.get("cile", {}).get(face.name)
    if target is not None:
        for pn in panels[int(target):]:
            pn["navic"] = True
    # label position: the point of the face farthest from panels and edges
    from shapely.ops import polylabel
    blocked = [Polygon(q["plan"]) for q in panels + cands] + \
        [_plan_shape(o).buffer(0.3) for o in cfg["prekazky"]]
    free = face.poly.difference(unary_union(blocked))
    if free.geom_type == "MultiPolygon":
        free = max(free.geoms, key=lambda q: q.area)
    lbl = polylabel(free, 0.05) if not free.is_empty and free.geom_type == "Polygon" \
        else face.poly.representative_point()
    return {
        "stitek": [round(lbl.x, 2), round(lbl.y, 2)],
        "orientace": orientation,
        "panely": panels,
        "kandidati": cands,
        "pocet": len(panels),
        "volna_m2": allowed.area,
        "rady": [{"v": r["v"], "pocet": len(r["panels"]),
                  "od_rohu": _from_corner(fuv, r)} for r in rows if r["panels"]],
        "zony": [{"popis": z[0], "plan": _poly_plan(face, z[1]), "uv": _poly_uv(face, z[1])}
                 for z in zones],
    }


def _pack_rows(allowed, ov, vmax, w, h, g):
    rows = []
    v = ov
    while v + h <= vmax + 1e-9:
        ivals = _free_intervals(allowed, v, v + h)
        panels = []
        for a, b in ivals:
            n = int((b - a + g + 1e-9) // (w + g))
            if n <= 0:
                continue
            used = n * w + (n - 1) * g
            start = a + (b - a - used) / 2           # centred in its run
            for i in range(n):
                u0 = start + i * (w + g)
                if allowed.buffer(1e-6).contains(box(u0, v, u0 + w, v + h)):
                    panels.append((u0, v))
        rows.append({"v": v, "panels": panels, "grid": (w, g)})
        v += h + g
    return rows


def _free_intervals(region, v0, v1):
    """u-intervals where a full-height strip [v0, v1] lies inside region."""
    minx, maxx = region.bounds[0] - 1, region.bounds[2] + 1
    res = None
    for k in range(SAMPLES):
        v = v0 + (v1 - v0) * k / (SAMPLES - 1)
        cut = region.intersection(LineString([(minx, v), (maxx, v)]))
        iv = _intervals(cut)
        res = iv if res is None else _intersect(res, iv)
        if not res:
            return []
    return res


def _intervals(geom):
    out = []
    if geom.is_empty:
        return out
    parts = geom.geoms if hasattr(geom, "geoms") else [geom]
    for p in parts:
        if p.geom_type == "LineString" and p.length > 0:
            xs = [c[0] for c in p.coords]
            out.append((min(xs), max(xs)))
    return sorted(out)


def _intersect(a, b):
    out = []
    for x0, x1 in a:
        for y0, y1 in b:
            lo, hi = max(x0, y0), min(x1, y1)
            if hi - lo > 1e-6:
                out.append((lo, hi))
    return out


def _candidates(face, roof, cfg, rows, panels, w, h, g, allowed, fuv):
    """Slots next to the strict layout that intrude a little into a zone."""
    zones = forbidden_zones(face, roof, cfg["hromosvod"], cfg["prekazky"])
    taken = unary_union([box(p["u"], p["v"], p["u"] + w, p["v"] + h) for p in panels]) \
        if panels else Polygon()
    pitch_u, pitch_v = w + g, h + g
    row_vs = [r["v"] for r in rows]
    if not row_vs:
        if allowed.is_empty:
            return []
        row_vs = [fuv.bounds[1] + ZONE_EDGE]
    row_vs = sorted(set([row_vs[0] - pitch_v] + row_vs + [row_vs[-1] + pitch_v]))
    ref_u = panels[0]["u"] if panels else fuv.bounds[0]
    umin, umax = fuv.bounds[0], fuv.bounds[2]
    out = []
    for v0 in row_vs:
        k0 = math.floor((umin - ref_u) / pitch_u)
        k1 = math.ceil((umax - ref_u) / pitch_u)
        for k in range(k0, k1 + 1):
            u0 = ref_u + k * pitch_u
            pb = box(u0, v0, u0 + w, v0 + h)
            if not fuv.contains(pb) or pb.intersection(taken).area > 1e-4:
                continue
            outside = pb.difference(allowed)
            area = outside.area
            if area < 1e-6:
                continue          # fully inside: the strict search missed it, ignore
            depth = _depth(pb, allowed)
            if depth <= TOL_DEPTH + 1e-9 or area <= TOL_AREA + 1e-9:
                reason = max(zones, key=lambda z: pb.intersection(z[1]).area)[0]
                c = {"u": u0, "v": v0, "w": w, "h": h, "duvod": reason,
                     "zasah_cm": round(depth * 100), "plocha_m2": round(area, 2)}
                c["plan"] = _plan_coords(face, c)
                out.append(c)
                taken = taken.union(pb)
    for i, c in enumerate(out, 1):
        c["id"] = f"?{face.name}{i}"
    return out


def _depth(pb, allowed):
    """Largest distance of a panel point from the allowed region."""
    x0, y0, x1, y1 = pb.bounds
    d = 0.0
    n = 9
    for i in range(n):
        for j in range(n):
            pt = Point(x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * j / (n - 1))
            if not allowed.contains(pt):
                d = max(d, allowed.distance(pt))
    return d


def _from_corner(fuv, row):
    """Distance of the first panel of a row from the left end of the eave."""
    ring = list(fuv.exterior.coords)
    eave_left = min(u for u, v in ring if abs(v) < 0.02) if any(abs(v) < 0.02 for u, v in ring) \
        else fuv.bounds[0]
    return round(row["panels"][0][0] - eave_left, 2)


def _plan_coords(face, p):
    pts = [(p["u"], p["v"]), (p["u"] + p["w"], p["v"]),
           (p["u"] + p["w"], p["v"] + p["h"]), (p["u"], p["v"] + p["h"])]
    return [list(map(lambda q: round(q, 3), face.from_uv(*q))) for q in pts]


def _poly_plan(face, g):
    g = g.intersection(face.poly_uv())
    if g.is_empty:
        return []
    polys = g.geoms if hasattr(g, "geoms") else [g]
    out = []
    for p in polys:
        if p.geom_type != "Polygon" or p.area < 1e-4:
            continue
        out.append([[round(c, 3) for c in face.from_uv(*q)] for q in p.exterior.coords])
    return out


def _poly_uv(face, g):
    g = g.intersection(face.poly_uv())
    if g.is_empty:
        return []
    polys = g.geoms if hasattr(g, "geoms") else [g]
    # each polygon as a list of rings: exterior first, then holes (draw with evenodd)
    return [[[[round(u, 3), round(v, 3)] for u, v in ring.coords]
             for ring in [p.exterior] + list(p.interiors)]
            for p in polys if p.geom_type == "Polygon" and p.area > 1e-4]


def _plan_shape(o):
    if "r" in o:
        return Point(float(o["x"]), float(o["y"])).buffer(float(o["r"]), 24)
    w, d = float(o.get("w", 0.3)), float(o.get("d", o.get("w", 0.3)))
    x, y = float(o["x"]), float(o["y"])
    return box(x - w / 2, y - d / 2, x + w / 2, y + d / 2)


def _cz(x):
    return f"{x:.1f}".replace(".", ",")
