"""RUN THIS: presentation drawing of a family house with a gable roof, in the brand style "Výkres"
(brandkit/ilustrace.md): true isometry, paper walls, navy line, windows filled navy, panels navy,
chimney, gutters, downpipes, roof tile courses, yellow only for technology, surroundings grey.

    python3 kresba_rd.py vysledek.json dum.json vystup_dir

Writes axonometrie.svg (the house) and axonometrie_okoli.svg (with surroundings).
Use it for the cover and the roof slide of a gable house; izometrie.py stays for hip, L and T
roofs. Panels come from vysledek.json (the confirmed layout, each face lies on its plan3d plane).

dum.json, metres, same plan frame as the job (x = east, y = south, z up), ridge along x, the
viewer stands south-west (south facade on the right, west gable on the left):
  strecha   x0, x1 (verge), y0, y1 (eaves), okap_z, hreben_y, hreben_z
  zdi       x0, x1, y0, y1
  vikyr     optional raised bay with a shed roof, flush with the south wall:
            zed_x0, zed_x1, x0, x1 (roof), y_okap, okap_z, sklon_deg
  jih       openings on the south facade: {x, sirka, z0, z1, deleni: n panes, prickа: z}
  zapad     openings on the west gable: {y, sirka, z0, z1, deleni, pricka}
  pas       optional darker field on the west gable: {y0, y1, z1}
  komin     x0, x1, y0, y1, z
  svody     lightning down conductors on the south roof: [x, ...]; hromosvod on the ridge is drawn
  pergola   x0, x1, y1, h, sloupky [x, ...]
  terasa    x0, x1, y1
  sousede   [{x, y, w, d, h, strecha}], ulice [[x, y], ...], stromy [{x, y, r, h}], plot [[x, y], ...]
Only what the drawings and photos show; sizes read from them are orientačně.
"""
import json
import math
import os
import sys

NAVY, NAVY2, SUN = "#253A6E", "#4A5E92", "#F89D0E"
PAPER, WHITE, L, R, ROOF = "#F6F3EC", "#FFFFFF", "#ECEDF2", "#DDE1EC", "#F4F5F8"
GHOST, GROUND, TILE = "#A9B1C4", "#ECE8DF", "#BCC2D4"
COS, SIN = math.cos(math.radians(30)), 0.5
K = 62.0            # px per metre


class Draw:
    def __init__(self, width_ref):
        self.o, self.w, self.pts = [], width_ref, []

    def p(self, x, y, z):
        u, v = y, self.w - x
        q = ((u - v) * COS * K, ((u + v) * SIN - z) * K)
        self.pts.append(q)
        return q

    def _s(self, pts):
        return " ".join("%.1f,%.1f" % self.p(*q) for q in pts)

    def poly(self, pts, fill=WHITE, stroke=NAVY, sw=1.7):
        self.o.append(f'<polygon points="{self._s(pts)}" fill="{fill}" stroke="{stroke}" '
                      f'stroke-width="{sw}" stroke-linejoin="round"/>')

    def line(self, pts, stroke=NAVY, sw=1.7, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.o.append(f'<polyline points="{self._s(pts)}" fill="none" stroke="{stroke}" '
                      f'stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{d}/>')

    def box(self, x0, x1, y0, y1, z0, z1, top=WHITE, west=L, south=R, stroke=NAVY, sw=1.5):
        self.poly([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], west, stroke, sw)
        self.poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], south, stroke, sw)
        self.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top, stroke, sw)

    def svg(self, pad=28):
        xs, ys = [q[0] for q in self.pts], [q[1] for q in self.pts]
        x0, y0 = min(xs) - pad, min(ys) - pad
        w, h = max(xs) - x0 + pad, max(ys) - y0 + pad
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {w:.0f} {h:.0f}" '
                f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="Axonometrie domu s panely">'
                + "".join(self.o) + "</svg>")


def plane(face):
    """z(x, y) of a roof face from three points of its plan3d ring."""
    r = face["plan3d"][0]
    a, b = r[0], r[1]
    for c in r[2:]:
        det = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(det) > 1e-6:
            break
    p = ((b[2] - a[2]) * (c[1] - a[1]) - (c[2] - a[2]) * (b[1] - a[1])) / det
    q = ((b[0] - a[0]) * (c[2] - a[2]) - (c[0] - a[0]) * (b[2] - a[2])) / det
    return lambda x, y: a[2] + p * (x - a[0]) + q * (y - a[1])


def panels(g, face):
    z = plane(face)
    for pn in face["varianty"][face["orientace"]]["panely"]:
        if pn.get("navic"):
            continue
        c = pn["plan"]
        quad = [(x, y, z(x, y) + 0.09) for x, y in c]
        g.poly([(x, y, h - 0.07) for x, y, h in quad], NAVY2, NAVY2, 1.2)    # thickness
        g.poly(quad, NAVY, WHITE, 1.6)
        # two cell lines along the long side
        a0, a1, a2, a3 = quad
        long01 = math.dist(a0[:2], a1[:2]) > math.dist(a1[:2], a2[:2])
        for t in (1 / 3, 2 / 3):
            if long01:
                e0 = [a0[i] + (a3[i] - a0[i]) * t for i in range(3)]
                e1 = [a1[i] + (a2[i] - a1[i]) * t for i in range(3)]
            else:
                e0 = [a0[i] + (a1[i] - a0[i]) * t for i in range(3)]
                e1 = [a3[i] + (a2[i] - a3[i]) * t for i in range(3)]
            g.line([e0, e1], NAVY2, 0.9)


def opening_s(g, y, x, w, z0, z1, deleni=1, pricka=None):
    """Window or door on a wall facing south (plane y = const)."""
    a, b = x - w / 2, x + w / 2
    f = y + 0.012
    g.poly([(a - .06, f, z0 - .05), (b + .06, f, z0 - .05), (b + .06, f, z1 + .06), (a - .06, f, z1 + .06)], WHITE, NAVY, 1.3)
    g.poly([(a, f, z0), (b, f, z0), (b, f, z1), (a, f, z1)], NAVY, NAVY, 1)
    for i in range(1, deleni):
        xm = a + w * i / deleni
        g.line([(xm, f, z0), (xm, f, z1)], WHITE, 2.2)
    if pricka:
        g.line([(a, f, pricka), (b, f, pricka)], WHITE, 2.2)


def opening_w(g, x, y, w, z0, z1, deleni=1, pricka=None):
    """The same on a wall facing west (plane x = const)."""
    a, b = y - w / 2, y + w / 2
    f = x - 0.012
    g.poly([(f, a - .06, z0 - .05), (f, b + .06, z0 - .05), (f, b + .06, z1 + .06), (f, a - .06, z1 + .06)], WHITE, NAVY, 1.3)
    g.poly([(f, a, z0), (f, b, z0), (f, b, z1), (f, a, z1)], NAVY, NAVY, 1)
    for i in range(1, deleni):
        ym = a + w * i / deleni
        g.line([(f, ym, z0), (f, ym, z1)], WHITE, 2.2)
    if pricka:
        g.line([(f, a, pricka), (f, b, pricka)], WHITE, 2.2)


def tree(g, t, stroke):
    x, y, r, h = t["x"], t["y"], t.get("r", 0.9), t.get("h", 3.2)
    g.line([(x, y, 0), (x, y, h - r)], stroke, 1.6)
    cx, cy = g.p(x, y, h)
    g.o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * K:.1f}" fill="{PAPER}" stroke="{stroke}" stroke-width="1.6"/>')
    g.pts += [(cx - r * K, cy - r * K), (cx + r * K, cy + r * K)]


def neighbour(g, n):
    """Grey gabled house of the surroundings, ridge along x."""
    x0, y0, x1, y1, h, rise = n["x"], n["y"], n["x"] + n["w"], n["y"] + n["d"], n["h"], n["strecha"]
    ym, zr = (y0 + y1) / 2, h + rise
    g.poly([(x0, y0, 0), (x0, y1, 0), (x0, y1, h), (x0, ym, zr), (x0, y0, h)], PAPER, GHOST, 1.4)
    g.poly([(x0, y1, 0), (x1, y1, 0), (x1, y1, h), (x0, y1, h)], PAPER, GHOST, 1.4)
    g.poly([(x0 - .2, y0 - .2, h), (x1 + .2, y0 - .2, h), (x1 + .2, ym, zr), (x0 - .2, ym, zr)], PAPER, GHOST, 1.4)
    g.poly([(x0 - .2, y1 + .2, h - .1), (x1 + .2, y1 + .2, h - .1), (x1 + .2, ym, zr), (x0 - .2, ym, zr)], PAPER, GHOST, 1.4)
    for i in range(3):
        a = x0 + (x1 - x0) * (0.18 + i * 0.27)
        g.poly([(a, y1 + .01, 1.0), (a + .8, y1 + .01, 1.0), (a + .8, y1 + .01, 2.1), (a, y1 + .01, 2.1)], PAPER, GHOST, 1.2)


def house(res, d, env):
    S, Z, V = d["strecha"], d["zdi"], d.get("vikyr")
    g = Draw(S["x1"])
    x0, x1, y0, y1, ez, ym, rz = S["x0"], S["x1"], S["y0"], S["y1"], S["okap_z"], S["hreben_y"], S["hreben_z"]
    zs = lambda y: ez + (rz - ez) * (y1 - y) / (y1 - ym)          # south slope
    zn = lambda y: ez + (rz - ez) * (y - y0) / (ym - y0)          # north slope
    TH = 0.17                                                      # visible roof thickness
    faces = {f["nazev"]: f for f in res["plochy"] if f.get("varianty") and f.get("vhodnost") == "ano"}
    bay_faces = set(d.get("plochy_vikyre", []))
    ter = d.get("terasa")

    if env:
        m = d.get("pozemek", {"x0": -3.5, "x1": 13.5, "y0": -2.5, "y1": 15.0})
        g.poly([(m["x0"], m["y0"], 0), (m["x1"], m["y0"], 0), (m["x1"], m["y1"], 0), (m["x0"], m["y1"], 0)], GROUND, GHOST, 1.2)
        for n in d.get("sousede", []):             # each stands on its own plot, never floating
            g.poly([(n["x"] - 1.8, n["y"] - 1.5, 0), (n["x"] + n["w"] + 1.8, n["y"] - 1.5, 0),
                    (n["x"] + n["w"] + 1.8, n["y"] + n["d"] + 2.4, 0), (n["x"] - 1.8, n["y"] + n["d"] + 2.4, 0)],
                   GROUND, GHOST, 1.1)
            neighbour(g, n)
        u = d.get("ulice")                         # road polygon from the situation drawing
        if u:
            g.poly([(x, y, 0) for x, y in u], "#E2E0DA", GHOST, 1.1)
        for t in d.get("stromy", []):
            if t["y"] < ym:
                tree(g, t, GHOST)
    if ter:                                                        # paving with joints
        a, b, c0, c1 = ter["x0"], ter["x1"], Z["y1"], ter["y1"]
        g.poly([(a, c0, .01), (b, c0, .01), (b, c1, .01), (a, c1, .01)], WHITE, GHOST, 1.2)
        k = a + .6
        while k < b:
            g.line([(k, c0, .02), (k, c1, .02)], GHOST, .8)
            k += .6
        k = c0 + .6
        while k < c1:
            g.line([(a, k, .02), (b, k, .02)], GHOST, .8)
            k += .6

    # north slope (almost edge-on in isometry), then the walls
    g.poly([(x0, y0, ez), (x1, y0, ez), (x1, ym, rz), (x0, ym, rz)], ROOF)
    wx0, wx1, wy0, wy1 = Z["x0"], Z["x1"], Z["y0"], Z["y1"]
    g.poly([(wx0, wy0, 0), (wx0, wy1, 0), (wx0, wy1, zs(wy1) - TH), (wx0, ym, rz - TH), (wx0, wy0, zn(wy0) - TH)], L)
    pas = d.get("pas")
    if pas:
        g.poly([(wx0 - .006, pas["y0"], 0), (wx0 - .006, pas["y1"], 0), (wx0 - .006, pas["y1"], pas["z1"]), (wx0 - .006, pas["y0"], pas["z1"])], R, NAVY, 1.1)
    g.line([(wx0 - .01, wy0, .28), (wx0 - .01, wy1, .28)], NAVY2, 1.1)            # plinth
    for o in d.get("zapad", []):
        opening_w(g, wx0 - .01, o["y"], o["sirka"], o["z0"], o["z1"], o.get("deleni", 1), o.get("pricka"))
    g.poly([(wx0, wy1, 0), (wx1, wy1, 0), (wx1, wy1, zs(wy1) - TH), (wx0, wy1, zs(wy1) - TH)], R)
    g.line([(wx0, wy1 + .01, .28), (wx1, wy1 + .01, .28)], NAVY2, 1.1)
    bay_top = V["okap_z"] if V else 0
    for o in d.get("jih", []):
        if o["z1"] <= ez:
            opening_s(g, wy1, o["x"], o["sirka"], o["z0"], o["z1"], o.get("deleni", 1), o.get("pricka"))

    # south slope: east strip, the band above the bay, west strip
    if V:
        bt = math.tan(math.radians(V["sklon_deg"]))
        zb = lambda y: V["okap_z"] + bt * (V["y_okap"] - y)
        t = (rz - ez) / (y1 - ym)
        yj = (ez + t * y1 - V["okap_z"] - bt * V["y_okap"]) / (t - bt)          # bay roof meets main roof
        parts = [(V["x1"], x1, y1), (V["x0"], V["x1"], yj), (x0, V["x0"], y1)]
    else:
        parts = [(x0, x1, y1)]

    def tiles(a, b, low):
        k = ym + .36
        while k < low - .1:
            g.line([(a, k, zs(k) + .005), (b, k, zs(k) + .005)], TILE, .9)
            k += .36

    for a, b, low in parts:
        g.poly([(a, ym, rz), (b, ym, rz), (b, low, zs(low)), (a, low, zs(low))], ROOF, ROOF, .5)
        tiles(a, b, low)
        if low == y1:                                              # eave fascia
            g.poly([(a, y1, ez), (b, y1, ez), (b, y1, ez - TH), (a, y1, ez - TH)], WHITE)
    # outline of the whole slope
    if V:
        g.line([(x0, y1, ez), (x0, ym, rz), (x1, ym, rz), (x1, y1, ez), (V["x1"], y1, ez), (V["x1"], yj, zs(yj)),
                (V["x0"], yj, zs(yj)), (V["x0"], y1, ez), (x0, y1, ez)])
    else:
        g.line([(x0, y1, ez), (x0, ym, rz), (x1, ym, rz), (x1, y1, ez), (x0, y1, ez)])
    # verge boards of the west gable give the roof its thickness
    g.poly([(x0, y1, ez), (x0, ym, rz), (x0, ym, rz - TH), (x0, y1, ez - TH)], WHITE)
    g.poly([(x0, y0, ez), (x0, ym, rz), (x0, ym, rz - TH), (x0, y0, ez - TH)], WHITE)

    def conductors():
        for sx in d.get("svody", []):
            g.line([(sx, ym, rz + .06), (sx, y1, ez + .06)], NAVY2, 1.3)

    conductors()
    for n, f in sorted(faces.items(), key=lambda kv: -max(c[0] for c in kv[1]["plan"][0])):
        if n not in bay_faces:
            panels(g, f)

    def chimney():
        c = d.get("komin")
        if not c:
            return
        low = zs(c["y1"]) - .05
        g.box(c["x0"], c["x1"], c["y0"], c["y1"], low, c["z"], WHITE, NAVY2, NAVY2)
        k = low + .2
        while k < c["z"] - .1:                                     # brick joints
            g.line([(c["x0"] - .005, c["y0"], k), (c["x0"] - .005, c["y1"], k), (c["x1"], c["y1"] + .005, k)], "#7C8DB8", .8)
            k += .18
        g.box(c["x0"] - .07, c["x1"] + .07, c["y0"] - .07, c["y1"] + .07, c["z"], c["z"] + .12)

    chimney()

    if V:
        vx0, vx1 = V["zed_x0"], V["zed_x1"]
        yb = wy1
        # west cheek of the bay, then its front wall, flush with the facade
        t = (rz - ez) / (y1 - ym)
        yc = yj
        g.poly([(vx0, yb, zs(yb)), (vx0, yb, zb(yb) - TH), (vx0, yc, zs(yc))], L)
        g.poly([(vx0, yb, ez - TH - .01), (vx1, yb, ez - TH - .01), (vx1, yb, zb(yb) - TH), (vx0, yb, zb(yb) - TH)], R, R, .5)
        g.line([(vx0, yb, ez - TH), (vx0, yb, zb(yb) - TH), (vx1, yb, zb(yb) - TH), (vx1, yb, ez - TH)])
        for o in d.get("jih", []):
            if o["z1"] > ez:
                opening_s(g, yb, o["x"], o["sirka"], o["z0"], o["z1"], o.get("deleni", 1), o.get("pricka"))
        a, b, low = V["x0"], V["x1"], V["y_okap"]
        g.poly([(a, yj, zb(yj)), (b, yj, zb(yj)), (b, low, zb(low)), (a, low, zb(low))], ROOF)
        k = yj + .36
        while k < low - .1:
            g.line([(a, k, zb(k) + .005), (b, k, zb(k) + .005)], TILE, .9)
            k += .36
        g.poly([(a, low, zb(low)), (b, low, zb(low)), (b, low, zb(low) - TH), (a, low, zb(low) - TH)], WHITE)
        g.poly([(a, low, zb(low)), (a, yj, zb(yj)), (a, yj, zb(yj) - .06), (a, low, zb(low) - TH)], WHITE)
        for n, f in faces.items():
            if n in bay_faces:
                panels(g, f)
        # gutter and downpipe of the bay roof
        g.line([(a, low + .07, zb(low) - TH), (b, low + .07, zb(low) - TH)], NAVY, 4)
        g.line([(a + .12, low + .07, zb(low) - TH), (a + .12, yb + .06, zb(low) - .55), (a + .12, yb + .06, zs(yb) + .05)], NAVY2, 3)

    # ridge tiles and the lightning conductor on the ridge with two short air terminals
    g.line([(x0, ym, rz + .03), (x1, ym, rz + .03)], NAVY, 4)
    if d.get("svody") is not None:
        g.line([(x0, ym, rz + .16), (x1, ym, rz + .16)], NAVY2, 1.1)
        for sx in d.get("svody", []):
            g.line([(sx, ym, rz), (sx, ym, rz + .75)], NAVY2, 1.4)

    # gutters and downpipes of the main roof
    spans = [(x0, V["x0"]), (V["x1"], x1)] if V else [(x0, x1)]
    for i, (a, b) in enumerate(spans):
        g.line([(a, y1 + .08, ez - TH + .02), (b, y1 + .08, ez - TH + .02)], NAVY, 5)
    for px in (wx0 + .12, wx1 - .12):
        g.line([(px, y1 + .08, ez - TH), (px, wy1 + .08, ez - .75), (px, wy1 + .08, 0)], NAVY2, 3.2)

    p = d.get("pergola")
    if p:                                                          # open frame, dark aluminium
        h, a, b, front = p["h"], p["x0"], p["x1"], p["y1"]
        T = .13
        g.box(a, a + T, wy1, front, h, h + .16, NAVY2, NAVY2, NAVY, NAVY, 1)
        for sx in p["sloupky"]:
            g.box(min(sx, b - T), min(sx, b - T) + T, front - T, front, 0, h, NAVY2, NAVY2, NAVY, NAVY, 1)
        g.box(b - T, b, wy1, front, h, h + .16, NAVY2, NAVY2, NAVY, NAVY, 1)
        g.box(a, b, front - T, front, h, h + .16, NAVY2, NAVY2, NAVY, NAVY, 1)

    if env:
        pl = d.get("plot", [])
        for (ax, ay), (bx, by) in zip(pl[:-1], pl[1:]):
            n = max(int(math.hypot(bx - ax, by - ay) / .8), 1)
            for i in range(n + 1):
                px, py = ax + (bx - ax) * i / n, ay + (by - ay) * i / n
                g.line([(px, py, 0), (px, py, .9)], GHOST, 1.2)
            for z in (.45, .88):
                g.line([(ax, ay, z), (bx, by, z)], GHOST, 1.2)
        for t in d.get("stromy", []):
            if t["y"] >= ym:
                tree(g, t, GHOST)
    return g.svg()


def main(res_path, dum_path, out):
    res = json.load(open(res_path, encoding="utf-8"))
    d = json.load(open(dum_path, encoding="utf-8"))
    os.makedirs(out, exist_ok=True)
    for name, env in (("axonometrie.svg", False), ("axonometrie_okoli.svg", True)):
        with open(os.path.join(out, name), "w", encoding="utf-8") as fh:
            fh.write(house(res, d, env))
        print("Uloženo:", os.path.join(out, name))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
