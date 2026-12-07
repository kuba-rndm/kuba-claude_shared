"""RUN THIS: vector drawings for the offer from the SAME roof model (step 5).

    python3 izometrie.py vysledek.json vystup_dir [--pohled 210] [--bez-panelu] [--prostredi] [--bez-popisku]
                         [--podstavec]

Writes into vystup_dir:
  izometrie.svg   axonometric view from the azimuth --pohled (deg, where the
                  viewer stands; default: south-west of the best face)
  pudorys.svg     clean top-down plan for the offer (no zones, no labels of rules)
Art direction (klient z FVE, decided 30. 10. 2026): navy line on paper, panels
ALWAYS blue (navy, the far side of the ridge #4A5E92), yellow only for
technology. Walls come from strecha.steny (cadastre) or the roof outline.
Everything drawn exists in the model: no invented windows, no surroundings.
--prostredi also writes izometrie_prostredi.svg with the `prostredi` items of the job
(street, pavement, trees, lamps, cars, fence, annex with terrace, chimneys, windows and
doors on walls). Only what is on the satellite image or the photos, positions from
`satelit.py`, everything orientačně. The clean izometrie.svg stays the default.
--podstavec puts the scene on a white plinth with a hatched section edge ("model na podstavci"),
for the cover of a building without photographed surroundings: the cover is never a bare mass.
The script warns when the cover drawing has neither okolí, prostředí nor a plinth.
No background: the SVGs are transparent, the slide or page gives the paper.
"""
import json
import math
import os
import sys

PAPER, NAVY, NAVY2, WALL, LINE = "#F6F3EC", "#253A6E", "#4A5E92", "#E9EAF0", "#253A6E"
# dodavatel axonometry look (B2B canvas 30. 10.): white ground, light grey walls in two
# tones, warm white roof, navy line, numbered yellow callouts, dimension lines
BG, ROOF, WALL2, SUN = "#FFFFFF", "#F7F6F2", "#D8DCE7", "#F89D0E"
GREY, GREY_FILL = "#8A90A0", "#ECE9E1"   # surroundings: third, quiet layer
ELEV = 30          # viewing elevation, degrees
SCALE = 28         # px per metre in the output
PANEL_LIFT = 0.12  # panels sit this far above the roof plane, m


def proj(p, rot, az_view):
    """Plan point (x right, y down, z up) to 2D. The viewer stands at az_view."""
    x, y, z = p
    # image frame -> east/north
    a = math.radians(rot)
    e = x * math.cos(a) - y * math.sin(a)
    n = -x * math.sin(a) - y * math.cos(a)
    # rotate so that the viewer looks along +depth
    b = math.radians(az_view)
    right = -e * math.cos(b) + n * math.sin(b)       # viewer's right hand
    toward = e * math.sin(b) + n * math.cos(b)      # positive = toward the viewer
    el = math.radians(ELEV)
    return (right, -(z * math.cos(el) - toward * math.sin(el))), -toward


def iso(res, az_view, panels=True, env=False, labels=True):
    rot = res["strecha"]["rotace_deg"]
    polys = []   # (depth, points2d, fill, stroke)
    walls = res["strecha"].get("steny") or res["strecha"]["obrys"][0]
    zt = res["strecha"]["okap_z"] - 0.25
    # visible walls from the shared helper (geom3d), with its self-check
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import geom3d as G
    gv = G.ViewFn(lambda q: proj(q, rot, az_view))
    for w in G.steny(walls, gv):
        p0, p1 = w["a"], w["b"]
        quad = [(p0[0], p0[1], 0), (p1[0], p1[1], 0), (p1[0], p1[1], zt), (p0[0], p0[1], zt)]
        pts, ds = zip(*(proj(q, rot, az_view) for q in quad))
        polys.append((sum(ds) / 4 - 50, pts, WALL if w["ton"] == "L" else WALL2, LINE))     # walls under roof
    G.kontrola_stop(walls, 0, zt, gv, "obvodové zdi")
    # gable ends: fill between the wall top and the rake of every face edge
    # that lies on the outline and rises (gable rakes)
    from shapely.geometry import Point, Polygon as SPoly
    outline = SPoly(res["strecha"]["obrys"][0]).boundary
    for f in res["plochy"]:
        for ring in f["plan3d"]:
            for a3, b3 in zip(ring[:-1], ring[1:]):
                mid = Point((a3[0] + b3[0]) / 2, (a3[1] + b3[1]) / 2)
                if abs(a3[2] - b3[2]) > 0.05 and outline.distance(mid) < 0.02:
                    quad = [(a3[0], a3[1], zt), (a3[0], a3[1], a3[2]),
                            (b3[0], b3[1], b3[2]), (b3[0], b3[1], zt)]
                    if res["strecha"].get("steny"):       # gable wall at the wall line, not the verge
                        xs_w = [w[0] for w in res["strecha"]["steny"]]
                        ys_w = [w[1] for w in res["strecha"]["steny"]]
                        quad = [(min(max(x, min(xs_w)), max(xs_w)), min(max(y, min(ys_w)), max(ys_w)), z)
                                for x, y, z in quad]
                    pts, ds = zip(*(proj(q, rot, az_view) for q in quad))
                    polys.append((sum(ds) / 4, pts, WALL2, LINE))
    walls_p = list(polys)
    groups = []   # each face with its own panels, painted far to near
    for f in res["plochy"]:
        items = []
        depth = 0.0
        for ring in f["plan3d"]:
            pts, ds = zip(*(proj(q, rot, az_view) for q in ring))
            items.append((pts, ROOF, LINE))
            depth = sum(ds) / len(ds)
        if panels and f.get("varianty") and f["vhodnost"] == "ano":
            lay = f["varianty"][f["orientace"]]
            far = abs(((f["azimut"] - az_view) + 180) % 360 - 180) > 90
            for p in lay["panely"]:
                if p.get("navic"):
                    continue
                q3 = [(c[0], c[1], _zface(f, c) + PANEL_LIFT) for c in p["plan"]]
                pts, _ = zip(*(proj(q, rot, az_view) for q in q3))
                items.append((pts, NAVY2 if far else NAVY, "#FFFFFF"))
                # cell lines across the long side, like the dodavatel drawing
                a0, a1, a2, a3 = q3
                long_is_01 = math.dist(a0[:2], a1[:2]) > math.dist(a1[:2], a2[:2])
                for k in range(1, 6):
                    t = k / 6
                    if long_is_01:
                        e0 = [a0[i] + (a1[i] - a0[i]) * t for i in range(3)]
                        e1 = [a3[i] + (a2[i] - a3[i]) * t for i in range(3)]
                    else:
                        e0 = [a1[i] + (a2[i] - a1[i]) * t for i in range(3)]
                        e1 = [a0[i] + (a3[i] - a0[i]) * t for i in range(3)]
                    (x0, y0), _ = proj(e0, rot, az_view)
                    (x1, y1), _ = proj(e1, rot, az_view)
                    items.append(("line", (x0, y0, x1, y1), "#FFFFFF"))
        # roof windows and other flat obstacles on this face, as an outline on the roof
        for o in res.get("prekazky", []):
            if o.get("typ") != "okno" or not _on_face(f, o):
                continue
            w, d = float(o["w"]) / 2, float(o["d"]) / 2
            q3 = [(o["x"] + a, o["y"] + b, _zface(f, (o["x"] + a, o["y"] + b)) + 0.03)
                  for a, b in ((-w, -d), (w, -d), (w, d), (-w, d))]
            pts, _ = zip(*(proj(q, rot, az_view) for q in q3))
            items.append((pts, PAPER, LINE))
        groups.append((depth, items))
    # surroundings (neighbour half of a semi-detached house, garage...):
    # built with the same roof model, drawn grey, never navy or yellow
    for o in res.get("okoli", []):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from roof import Roof
        r = Roof(dict(o, rotace_deg=rot))
        ring = list(r.outline.exterior.coords)
        for i in range(len(ring) - 1):
            p0, p1 = ring[i], ring[i + 1]
            quad = [(p0[0], p0[1], 0), (p1[0], p1[1], 0), (p1[0], p1[1], r.okap_z), (p0[0], p0[1], r.okap_z)]
            pts, ds = zip(*(proj(q, rot, az_view) for q in quad))
            walls_p.append((sum(ds) / 4 - 50, pts, GREY_FILL, GREY))
        for e in r.edges:
            if e.kind == "stit":
                (x0, y0), (x1, y1) = e.line.coords[0], e.line.coords[-1]
                quad = [(x0, y0, r.okap_z), (x0, y0, r.z(x0, y0)), (x1, y1, r.z(x1, y1)), (x1, y1, r.okap_z)]
                pts, ds = zip(*(proj(q, rot, az_view) for q in quad))
                walls_p.append((sum(ds) / 4, pts, GREY_FILL, GREY))
        for f in r.faces:
            ring3 = [(x, y, f.zp(x, y)) for x, y in f.poly.exterior.coords]
            pts, ds = zip(*(proj(q, rot, az_view) for q in ring3))
            groups.append((sum(ds) / len(ds), [(pts, GREY_FILL, GREY)]))
    walls_p.sort(key=lambda t: -t[0])     # far first
    if env:
        ground, back, openings, annex, front, chimneys = _env(res, rot, az_view)
        groups += chimneys
    elif any(o["typ"] in ("vikyr", "komin") for o in res.get("prostredi", [])):
        # the clean view still shows what is part of the building: dormers and chimneys
        building = dict(res, prostredi=[o for o in res["prostredi"] if o["typ"] in ("vikyr", "komin")])
        groups += _env(building, rot, az_view)[5]
    groups.sort(key=lambda g: -g[0])      # far first
    polys = walls_p + [(0, pts, fl, st) for _, items in groups for pts, fl, st in items]
    if env:
        polys = ground + back + walls_p + annex + \
            [(0, pts, fl, st) for _, items in groups for pts, fl, st in items] + openings + front
    if PODSTAVEC:
        polys = _podstavec(res, rot, az_view) + polys
    extra = _annotations(res, rot, az_view, env)
    if not labels:
        extra["calls"] = []
    return _svg(polys, "Axonometrie domu s panely" + (" a okolím" if env else ""), bg=None, extra=extra)


PODSTAVEC = False


def _podstavec(res, rot, az):
    """White plinth under the house and its okolí, hatched section on the visible sides."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import geom3d as G
    pts = [tuple(p[:2]) for p in (res["strecha"].get("steny") or res["strecha"]["obrys"][0])]
    from roof import Roof
    for o in res.get("okoli", []):
        pts += [tuple(p[:2]) for p in Roof(dict(o, rotace_deg=rot)).outline.exterior.coords]
    for o in res.get("prostredi", []):
        pts += [tuple(p[:2]) for p in o.get("body", [])]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, y0, x1, y1 = min(xs) - 4, min(ys) - 4, max(xs) + 4, max(ys) + 4
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    gv = G.ViewFn(lambda q: proj(q, rot, az))
    d = 1.2
    out = []
    for w in G.steny(ring, gv):
        (ax, ay), (bx, by) = w["a"], w["b"]
        q, dd = zip(*(proj(c, rot, az) for c in [(ax, ay, -d), (bx, by, -d), (bx, by, 0), (ax, ay, 0)]))
        out.append((0, q, "#E6E3DA", LINE))
        n = max(2, int(math.dist(w["a"], w["b"]) / 0.8))
        for i in range(1, n):
            u, u2 = i / n, min(1, i / n + 0.04)
            (pa, _), (pb, _) = proj((ax + (bx - ax) * u, ay + (by - ay) * u, -d), rot, az), \
                proj((ax + (bx - ax) * u2, ay + (by - ay) * u2, 0), rot, az)
            out.append((0, "line", (pa[0], pa[1], pb[0], pb[1]), GREY))
    top, _ = zip(*(proj((x, y, 0), rot, az) for x, y in ring))
    out.append((0, top, "#FFFFFF", LINE))
    G.kontrola_stop(ring, -d, 0, gv, "podstavec")
    return out


# ---- environment layer (--prostredi) -------------------------------------------------
ROAD, PAVE, GRASS = "#E2E0DA", "#EEEDE8", "#F1F1EC"
TREE = "#E4E7DF"


def _q(pts3, rot, az):
    pts, ds = zip(*(proj(q, rot, az) for q in pts3))
    return pts, sum(ds) / len(ds)


def _box(x0, y0, x1, y1, z0, z1, rot, az, tones, top, stroke):
    """Axis-aligned box in plan coordinates: visible sides and the top, far to near."""
    out = []
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    sides = [((x0, y0), (x1, y0), (0, -1)), ((x1, y0), (x1, y1), (1, 0)),
             ((x1, y1), (x0, y1), (0, 1)), ((x0, y1), (x0, y0), (-1, 0))]
    for (ax, ay), (bx, by), (nx, ny) in sides:
        mx, my = (ax + bx) / 2, (ay + by) / 2
        _, da = proj((mx, my, 0), rot, az)
        (sx, _), db = proj((mx + nx, my + ny, 0), rot, az)
        (sx0, _), _ = proj((mx, my, 0), rot, az)
        if db >= da:
            continue
        pts, d = _q([(ax, ay, z0), (bx, by, z0), (bx, by, z1), (ax, ay, z1)], rot, az)
        out.append((d, pts, tones[0] if sx < sx0 else tones[1], stroke))
    out.sort(key=lambda t: -t[0])
    pts, d = _q([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], rot, az)
    out.append((d, pts, top, stroke))
    return out


def _roof_z(res, x, y):
    from shapely.geometry import Point, Polygon as SP
    for f in res["plochy"]:
        if SP([c[:2] for c in f["plan"][0]]).buffer(0.01).contains(Point(x, y)):
            return _zface(f, (x, y))
    return res["strecha"]["okap_z"]


def _env(res, rot, az):
    """Ground, background, wall openings, annex, foreground and chimney groups."""
    from shapely.geometry import Polygon as SP
    ground, back, openings, annex, front, chimneys = [], [], [], [], [], []
    house = SP(res["strecha"].get("steny") or res["strecha"]["obrys"][0])
    hc = house.centroid
    _, dh = proj((hc.x, hc.y, 0), rot, az)
    zt = res["strecha"]["okap_z"] - 0.25

    def place(items, x, y):
        _, d = proj((x, y, 0), rot, az)
        (back if d > dh else front).extend(items)

    for o in res.get("prostredi", []):
        t = o["typ"]
        if t in ("silnice", "chodnik", "trava"):
            fill = {"silnice": ROAD, "chodnik": PAVE, "trava": GRASS}[t]
            pts, d = _q([(x, y, 0) for x, y in o["body"]], rot, az)
            ground.append((d, pts, fill, "none"))
            if t == "silnice" and o.get("osa"):
                (xa, ya), (xb, yb) = o["osa"]
                n = int(math.hypot(xb - xa, yb - ya) / 3)
                for i in range(n):
                    a0, a1 = i / n, (i + .5) / n
                    p0, _ = proj((xa + (xb - xa) * a0, ya + (yb - ya) * a0, 0), rot, az)
                    p1, _ = proj((xa + (xb - xa) * a1, ya + (yb - ya) * a1, 0), rot, az)
                    ground.append((0, "line", (p0[0], p0[1], p1[0], p1[1]), "#FFFFFF"))
        elif t == "strom":
            x, y, r, h = o["x"], o["y"], o.get("r", 2.0), o.get("h", 6.0)
            (bx, by), _ = proj((x, y, 0), rot, az)
            (tx, ty), _ = proj((x, y, h - r), rot, az)
            k = 18
            crown = [(tx + r * math.cos(2 * math.pi * i / k), ty + r * 0.92 * math.sin(2 * math.pi * i / k))
                     for i in range(k)]
            place([(0, "line", (bx, by, tx, ty), GREY), (0, crown, TREE, GREY)], x, y)
        elif t == "lampa":
            x, y, h = o["x"], o["y"], o.get("h", 6.0)
            (bx, by), _ = proj((x, y, 0), rot, az)
            (tx, ty), _ = proj((x, y, h), rot, az)
            ax, ay = o.get("rameno", (0, 0.9))
            (hx, hy), _ = proj((x + ax, y + ay, h), rot, az)
            place([(0, "line", (bx, by, tx, ty), GREY), (0, "line", (tx, ty, hx, hy), GREY),
                   (0, [(hx - .25, hy - .05), (hx + .25, hy - .05), (hx + .2, hy + .12), (hx - .2, hy + .12)],
                    GREY_FILL, GREY)], x, y)
        elif t == "auto":
            x, y = o["x"], o["y"]
            L, W = (4.3, 1.8) if o.get("smer", "x") == "x" else (1.8, 4.3)
            body = _box(x - L / 2, y - W / 2, x + L / 2, y + W / 2, 0.25, 0.9, rot, az,
                        (GREY_FILL, "#E2E3E6"), "#F4F4F2", GREY)
            l2, w2 = (L * .5, W * .86) if L > W else (L * .86, W * .5)
            cab = _box(x - l2 / 2, y - w2 / 2, x + l2 / 2, y + w2 / 2, 0.9, 1.45, rot, az,
                       (GREY_FILL, "#E2E3E6"), "#F4F4F2", GREY)
            place(body + cab, x, y)
        elif t == "plot":
            pts3 = o["body"]
            h = o.get("h", 1.2)
            items = []
            for (xa, ya), (xb, yb) in zip(pts3[:-1], pts3[1:]):
                ln = math.hypot(xb - xa, yb - ya)
                n = max(int(ln / 0.6), 1)
                for i in range(n + 1):
                    xs, ys = xa + (xb - xa) * i / n, ya + (yb - ya) * i / n
                    (p0, _), (p1, _) = proj((xs, ys, 0), rot, az), proj((xs, ys, h), rot, az)
                    items.append((0, "line", (p0[0], p0[1], p1[0], p1[1]), GREY))
                for z in (0.1, h):
                    (p0, _), (p1, _) = proj((xa, ya, z), rot, az), proj((xb, yb, z), rot, az)
                    items.append((0, "line", (p0[0], p0[1], p1[0], p1[1]), GREY))
            mx, my = pts3[len(pts3) // 2]
            place(items, mx, my)
        elif t == "pergola":      # open frame on posts: x0, y0, x1, y1, h, posts [[x, y], ...]
            x0, y0, x1, y1, h = o["x0"], o["y0"], o["x1"], o["y1"], o["h"]
            items = []
            line = lambda a, b: (proj(a, rot, az)[0], proj(b, rot, az)[0])
            for px, py in o.get("sloupky", [(x0, y1), (x1, y1)]):
                (a0, b0) = line((px, py, 0), (px, py, h))
                items.append((0, "rail", (a0[0], a0[1], b0[0], b0[1]), NAVY))
            ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            for (xa, ya), (xb, yb) in zip(ring, ring[1:] + ring[:1]):
                for z in (h, h + 0.18):
                    (a0, b0) = line((xa, ya, z), (xb, yb, z))
                    items.append((0, "rail", (a0[0], a0[1], b0[0], b0[1]), NAVY))
            front += items
        elif t == "pristavek":
            x0, y0, x1, y1, h = o["x0"], o["y0"], o["x1"], o["y1"], o["h"]
            annex += _box(x0, y0, x1, y1, 0, h, rot, az, (WALL, WALL2), ROOF, LINE)
            for edge in o.get("zabradli", []):
                a, b = {"s": ((x0, y0), (x1, y0)), "v": ((x1, y0), (x1, y1)),
                        "j": ((x1, y1), (x0, y1)), "z": ((x0, y1), (x0, y0))}[edge]
                ln = math.hypot(b[0] - a[0], b[1] - a[1])
                n = max(int(ln / 0.25), 1)
                for i in range(n + 1):
                    xs, ys = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
                    (p0, _), (p1, _) = proj((xs, ys, h), rot, az), proj((xs, ys, h + 1.0), rot, az)
                    annex.append((0, "rail", (p0[0], p0[1], p1[0], p1[1]), NAVY))
                (p0, _), (p1, _) = proj((a[0], a[1], h + 1.0), rot, az), proj((b[0], b[1], h + 1.0), rot, az)
                annex.append((0, "rail", (p0[0], p0[1], p1[0], p1[1]), NAVY))
        elif t == "vikyr":
            # wall dormer / raised bay: walls up to its own eave, hipped toward the front
            # (the side facing `predek`), ridge running back into the main roof
            x0, y0, x1, y1, zo = o["x0"], o["y0"], o["x1"], o["y1"], o["okap_z"]
            tt = math.tan(math.radians(o.get("sklon_deg", res["strecha"]["sklon_deg"])))
            xc, half = (x0 + x1) / 2, (x1 - x0) / 2
            zm = res["strecha"]["okap_z"]
            tm = math.tan(math.radians(res["strecha"]["sklon_deg"]))
            yi = y1 - (zo - zm) / tm            # where the main roof meets the dormer eave
            walls_d = [[(x0, y1, zm - 0.25), (x1, y1, zm - 0.25), (x1, y1, zo), (x0, y1, zo)],
                       [(x0, y1, zm), (x0, y1, zo), (x0, yi, zo)],
                       [(x1, y1, zm), (x1, y1, zo), (x1, yi, zo)]]
            wl = []
            for k, q in enumerate(walls_d):
                pts, d = _q(q, rot, az)
                nx = (0, -1, 1)[k] if k else 0
                n2 = (nx, 0) if k else (0, 1)
                _, da = proj(((x0 + x1) / 2 if not k else q[0][0], y1, 0), rot, az)
                _, db = proj((((x0 + x1) / 2 if not k else q[0][0]) + n2[0], y1 + n2[1], 0), rot, az)
                if db < da:
                    wl.append((pts, WALL if k == 0 else WALL2, LINE))
            zr = zo + tt * half
            yr = y1 - half                      # where the front hip meets the ridge
            faces3 = [
                [(x0, y0, zo), (x0, y1, zo), (xc, yr, zr), (xc, y0, zr)],
                [(x1, y1, zo), (x1, y0, zo), (xc, y0, zr), (xc, yr, zr)],
                [(x0, y1, zo), (x1, y1, zo), (xc, yr, zr)]]
            vis = []
            for q in faces3:
                pts, d = _q(q, rot, az)
                vis.append((d, pts, ROOF, LINE))
            vis.sort(key=lambda t: -t[0])
            _, dv = proj((xc, yr, zo), rot, az)
            chimneys.append((dv - 50, wl + [(pts, fl, st) for _, pts, fl, st in vis]))
        elif t == "komin":
            x0, y0, x1, y1 = o["x0"], o["y0"], o["x1"], o["y1"]
            z0 = min(_roof_z(res, x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)))
            b = _box(x0, y0, x1, y1, z0 - 0.3, o["z"], rot, az, (WALL, WALL2), WALL2, LINE)
            _, d = proj(((x0 + x1) / 2, (y0 + y1) / 2, z0), rot, az)
            chimneys.append((d, [(pts, fl, st) for _, pts, fl, st in b]))
        elif t in ("okno", "dvere", "garaz"):
            x, y, s, z0, z1 = o["x"], o["y"], o["sirka"], o["z0"], o["z1"]
            if o.get("osa", "y") == "y":
                nx = 1 if x > hc.x else -1
                q = [(x + nx * .03, y - s / 2, z0), (x + nx * .03, y + s / 2, z0),
                     (x + nx * .03, y + s / 2, z1), (x + nx * .03, y - s / 2, z1)]
                n2 = (nx, 0)
            else:
                ny = 1 if y > hc.y else -1
                q = [(x - s / 2, y + ny * .03, z0), (x + s / 2, y + ny * .03, z0),
                     (x + s / 2, y + ny * .03, z1), (x - s / 2, y + ny * .03, z1)]
                n2 = (0, ny)
            _, da = proj((x, y, 0), rot, az)
            _, db = proj((x + n2[0], y + n2[1], 0), rot, az)
            if db >= da:
                continue
            pts, d = _q(q, rot, az)
            openings.append((d, pts, "#FFFFFF", LINE))
            if t == "okno":       # glazing bar
                (a0, _), (a1, _) = proj(tuple((q[0][i] + q[1][i]) / 2 for i in range(3)), rot, az), \
                    proj(tuple((q[3][i] + q[2][i]) / 2 for i in range(3)), rot, az)
                openings.append((0, "rail", (a0[0], a0[1], a1[0], a1[1]), LINE))
            elif t == "garaz":
                for k in range(1, 6):
                    za = z0 + (z1 - z0) * k / 6
                    (a0, _), (a1, _) = proj((q[0][0], q[0][1], za), rot, az), proj((q[1][0], q[1][1], za), rot, az)
                    openings.append((0, "rail", (a0[0], a0[1], a1[0], a1[1]), LINE))
    return ground, back, openings, annex, front, chimneys


def _wall_tone(p0, p1, poly, rot, az_view):
    """Light or dark grey by how the wall faces the viewer; None = facing away."""
    from shapely.geometry import Point
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    n = math.hypot(dx, dy) or 1
    nx, ny = dy / n, -dx / n
    if poly.contains(Point(mx + nx * 0.05, my + ny * 0.05)):
        nx, ny = -nx, -ny
    (ax, ay), da = proj((mx, my, 0), rot, az_view)
    (bx, by), db = proj((mx + nx, my + ny, 0), rot, az_view)
    if db >= da:          # outward normal points away from the viewer
        return None
    return WALL if bx < ax else WALL2


def _annotations(res, rot, az_view, env=False):
    """Numbered yellow callouts and dimension lines, in drawing units (m)."""
    out = []
    faces = [f for f in res["plochy"] if f.get("varianty") and f["vhodnost"] == "ano"]
    calls = []
    letters = iter("ABCDEFGH")
    for f in faces:
        lay = f["varianty"][f["orientace"]]
        n = sum(1 for p in lay["panely"] if not p.get("navic"))
        ring = f["plan3d"][0]
        cx = sum(c[0] for c in ring[:-1]) / (len(ring) - 1)
        cy = sum(c[1] for c in ring[:-1]) / (len(ring) - 1)
        calls.append(((cx, cy, _zface(f, (cx, cy)) + 0.15), next(letters),
                      f"plocha {f['nazev']}, {n} panelů {('na výšku' if f['orientace'] == 'vysku' else 'naležato')}"))
    for o in res.get("prekazky", []):
        for f in faces:
            if _on_face(f, o):
                calls.append(((o["x"], o["y"], _zface(f, (o["x"], o["y"])) + 0.05), next(letters),
                              o.get("nazev", o["typ"])))
    for o in res.get("okoli", []):
        r0 = o["obdelniky"][0]
        calls.append(((r0["x"] + r0["w"] / 2, r0["y"] + r0["h"] * 0.8, 1.5), next(letters),
                      o.get("popis", "okolí")))
    # dimension lines along the two outline edges nearest to the viewer, at ground level
    outline = res["strecha"]["obrys"][0]
    if res["strecha"].get("bez_kot"):      # roof-outline dimensions read as house size: switch off
        outline = []
    edges = []
    for p0, p1 in zip(outline[:-1], outline[1:]):
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0)
        edges.append((proj(mid, rot, az_view)[1], p0, p1))
    edges.sort(key=lambda e: e[0])
    from shapely.geometry import Polygon as SP, Point as SPt
    op = SP(outline) if outline else None
    for _, p0, p1 in edges[:2]:
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        ln = math.hypot(dx, dy)
        nx, ny = dy / ln, -dx / ln
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        if op.contains(SPt(mx + nx * .1, my + ny * .1)):
            nx, ny = -nx, -ny
        off = 1.4
        for o in res.get("prostredi", []) if env else []:   # dimension outside an annex
            if o["typ"] == "pristavek":
                from shapely.geometry import box as _bx, LineString as _LS
                b = _bx(o["x0"], o["y0"], o["x1"], o["y1"])
                if b.distance(_LS([p0, p1])) < 0.05:
                    off = max(off, 1.4 + max(abs((c[0] - mx) * nx + (c[1] - my) * ny)
                                             for c in b.exterior.coords))
        a = proj((p0[0] + nx * off, p0[1] + ny * off, 0), rot, az_view)[0]
        b = proj((p1[0] + nx * off, p1[1] + ny * off, 0), rot, az_view)[0]
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        if ang > 90 or ang < -90:
            a, b, ang = b, a, ang - 180 if ang > 0 else ang + 180
        out.append(f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="{NAVY}" stroke-width="0.04"/>')
        for q in (a, b):
            out.append(f'<line x1="{q[0] - .25 * math.cos(math.radians(ang + 60)):.2f}" y1="{q[1] - .25 * math.sin(math.radians(ang + 60)):.2f}" '
                       f'x2="{q[0] + .25 * math.cos(math.radians(ang + 60)):.2f}" y2="{q[1] + .25 * math.sin(math.radians(ang + 60)):.2f}" stroke="{NAVY}" stroke-width="0.04"/>')
        mxp, myp = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        out.append(f'<text x="{mxp:.2f}" y="{myp:.2f}" dy="0.65" transform="rotate({ang:.1f} {mxp:.2f} {myp:.2f})" '
                   f'text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="0.5" fill="{NAVY}">'
                   + f'{ln:.2f}'.replace(".", ",") + ' m</text>')
    return {"calls": [(proj(p, rot, az_view)[0], l, t) for p, l, t in calls], "svg": out}


def _zface(f, c):
    # z of a plan point on face f: interpolate from the 3D ring (planar face)
    r = f["plan3d"][0]
    (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = _three(r)
    det = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
    if abs(det) < 1e-9:
        return z0
    a = ((c[0] - x0) * (y2 - y0) - (x2 - x0) * (c[1] - y0)) / det
    b = ((x1 - x0) * (c[1] - y0) - (c[0] - x0) * (y1 - y0)) / det
    return z0 + a * (z1 - z0) + b * (z2 - z0)


def _on_face(f, o):
    from shapely.geometry import Point, Polygon as SPoly
    return SPoly([c[:2] for c in f["plan"][0]]).contains(Point(o["x"], o["y"]))


def _three(r):
    p0 = r[0]
    for i in range(1, len(r)):
        for j in range(i + 1, len(r)):
            a, b = r[i], r[j]
            if abs((a[0] - p0[0]) * (b[1] - p0[1]) - (b[0] - p0[0]) * (a[1] - p0[1])) > 0.5:
                return p0, a, b
    return r[0], r[1], r[2]


def pudorys(res):
    polys = []
    for f in res["plochy"]:
        for ring in f["plan"]:
            polys.append((0, [tuple(c) for c in ring], "#FFFFFF", LINE))
        if f.get("varianty") and f["vhodnost"] == "ano":
            for p in f["varianty"][f["orientace"]]["panely"]:
                if not p.get("navic"):
                    polys.append((1, [tuple(c) for c in p["plan"]], NAVY, "#FFFFFF"))
    for o in res.get("prekazky", []):
        if o.get("typ") == "okno" and "w" in o:
            w, d = float(o["w"]) / 2, float(o["d"]) / 2
            polys.append((2, [(o["x"] - w, o["y"] - d), (o["x"] + w, o["y"] - d),
                              (o["x"] + w, o["y"] + d), (o["x"] - w, o["y"] + d)], PAPER, LINE))
    return _svg(polys, "Půdorys střechy s panely", north=res["strecha"]["rotace_deg"])


def _svg(polys, label, north=None, bg=None, extra=None):
    core = [t for t in polys if t[1] not in ("line", "rail")]
    xs = [p[0] for _, pts, fl, _ in core for p in pts]
    ys = [p[1] for _, pts, fl, _ in core for p in pts]
    m = 1.5
    x0, y0, x1, y1 = min(xs) - m, min(ys) - m, max(xs) + m, max(ys) + m
    if extra and extra["calls"]:
        x0, x1 = x0 - 10, x1 + 10    # room for the callout texts on both sides
        y1 += 1.5
    w, h = (x1 - x0) * SCALE, (y1 - y0) * SCALE
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {y0:.2f} {x1 - x0:.2f} {y1 - y0:.2f}" '
           f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{label}">',
           ] + ([f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="{bg}"/>'] if bg else [])
    for _, pts, fill, stroke in polys:
        if pts in ("line", "rail"):
            xa, ya, xb, yb = fill
            if stroke == "#FFFFFF" and pts == "line":
                sw, op = 0.012, ".55"
            elif stroke == GREY:
                sw, op = 0.035, "1"
            else:
                sw, op = 0.03, "1"
            out.append(f'<line x1="{xa:.3f}" y1="{ya:.3f}" x2="{xb:.3f}" y2="{yb:.3f}" stroke="{stroke}" '
                       f'stroke-width="{sw}" opacity="{op}"/>')
            continue
        if stroke == "none":
            out.append(f'<polygon points="{" ".join(f"{a:.3f},{b:.3f}" for a, b in pts)}" fill="{fill}"/>')
            continue
        sw = 0.035 if stroke in ("#FFFFFF", GREY) else 0.05
        out.append(f'<polygon points="{" ".join(f"{a:.3f},{b:.3f}" for a, b in pts)}" '
                   f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
    if extra:
        out += extra["svg"]
        cx = (x0 + x1) / 2
        calls = sorted(extra["calls"], key=lambda c: c[0][1])
        side = {True: [], False: []}
        for c in calls:
            side[c[0][0] < cx].append(c)
        for left, items in side.items():
            for i, ((ax, ay), letter, text) in enumerate(items):
                ty = y0 + 1.2 + i * (y1 - y0 - 2) / max(len(items), 1)
                tx = x0 + 0.6 if left else x1 - 0.6
                tw = len(text) * 0.26                 # mono 0.42 em: ~0.26 m per character
                bx = tx + (tw + 0.6 if left else -tw - 0.6)
                out.append(f'<line x1="{ax:.2f}" y1="{ay:.2f}" x2="{bx:.2f}" y2="{ty:.2f}" stroke="{NAVY}" stroke-width="0.035"/>')
                out.append(f'<circle cx="{ax:.2f}" cy="{ay:.2f}" r="0.09" fill="{NAVY}"/>')
                out.append(f'<line x1="{tx:.2f}" y1="{ty + .12:.2f}" x2="{bx:.2f}" y2="{ty + .12:.2f}" stroke="{NAVY}" stroke-width="0.03"/>')
                out.append(f'<circle cx="{bx:.2f}" cy="{ty:.2f}" r="0.36" fill="{SUN}" stroke="{NAVY}" stroke-width="0.04"/>')
                out.append(f'<text x="{bx:.2f}" y="{ty + .16:.2f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
                           f'font-size="0.42" fill="{NAVY}">{letter}</text>')
                out.append(f'<text x="{tx:.2f}" y="{ty - .05:.2f}" text-anchor="{"start" if left else "end"}" '
                           f'font-family="IBM Plex Mono, monospace" font-size="0.42" fill="{NAVY}">{text}</text>')
    if north is not None:
        a = math.radians(-north)
        cx, cy = x1 - 1.0, y0 + 1.0
        tip = (cx + math.sin(a) * 0.7, cy - math.cos(a) * 0.7)
        out.append(f'<line x1="{cx:.2f}" y1="{cy:.2f}" x2="{tip[0]:.2f}" y2="{tip[1]:.2f}" '
                   f'stroke="{NAVY}" stroke-width="0.06"/><circle cx="{tip[0]:.2f}" cy="{tip[1]:.2f}" '
                   f'r="0.1" fill="{NAVY}"/>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    try:
        with open(a[0], encoding="utf-8") as fh:
            res = json.load(fh)
        os.makedirs(a[1], exist_ok=True)
        PODSTAVEC = "--podstavec" in a
        if not PODSTAVEC and not res.get("okoli") and not ("--prostredi" in a and res.get("prostredi")):
            print("Pozn.: kresba bez okolí, prostředí i podstavce. Na titulek ji nedávej holou: "
                  "doplň okoli/prostredi z fotek, nebo --podstavec.")
        if "--pohled" in a:
            view = float(a[a.index("--pohled") + 1])
        else:
            faces = [f for f in res["plochy"] if f.get("varianty") and f["vhodnost"] == "ano"]
            main = max(faces, key=lambda f: f["varianty"][f["orientace"]]["pocet"]) if faces else None
            view = (main["azimut"] + 30) % 360 if main else 210
        with open(os.path.join(a[1], "izometrie.svg"), "w", encoding="utf-8") as fh:
            fh.write(iso(res, view, panels="--bez-panelu" not in a))
        if "--bez-popisku" in a:     # for slides: callouts are unreadable at slide scale
            with open(os.path.join(a[1], "izometrie_cista.svg"), "w", encoding="utf-8") as fh:
                fh.write(iso(res, view, panels="--bez-panelu" not in a, labels=False))
        if "--prostredi" in a:
            if not res.get("prostredi"):
                sys.exit("--prostredi: v zakázce chybí `prostredi` (viz references/zakazka.md).")
            with open(os.path.join(a[1], "izometrie_prostredi.svg"), "w", encoding="utf-8") as fh:
                fh.write(iso(res, view, panels="--bez-panelu" not in a, env=True))
            if "--bez-popisku" in a:
                with open(os.path.join(a[1], "izometrie_prostredi_cista.svg"), "w", encoding="utf-8") as fh:
                    fh.write(iso(res, view, panels="--bez-panelu" not in a, env=True, labels=False))
        with open(os.path.join(a[1], "pudorys.svg"), "w", encoding="utf-8") as fh:
            fh.write(pudorys(res))
        print(f"Uloženo: izometrie.svg (pohled z {view:.0f}°), pudorys.svg do {a[1]}")
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
