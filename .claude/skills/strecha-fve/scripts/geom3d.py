"""Shared 3D helpers for every drawing of the skill: outward normals, which walls the viewer
sees, painter order and a self-check. Do not compute wall normals by hand in a drawing script:
import this module (tested by test_geom3d.py, run it after any change here).

Plan coordinates: x to the right, y DOWN (as on drawings and in rovna.json), z up, metres.
`sever_deg` = clockwise angle of north from "up" on the drawing (0 = north up).
`az` = where the viewer stands, compass degrees (135 = from the south-east, 315 = from the
north-west).

    v = View(az=315)                     # general axonometry, 30° elevation
    v = View.iso()                       # the fixed look of izometrie_rovna / fasady_rovna
    v.p(x, y, z) -> (sx, sy)             # screen point (sy grows downwards)
    v.near(x, y) -> float                # bigger = closer to the viewer
    steny(poly, v)                       # visible walls, far to near, with normal and tone
    kontrola(poly, z0, z1, v)            # [] or a list of errors; call it, stop on errors

Isolate one part when someone reports a visual error (numbers first, then the fix):
    python3 geom3d.py vysledek_rovna.json --blok A [--pohled 315] [--prekazka 2]
prints every wall of that outline with its outward normal, compass side, visible or not, and
the self-check, and writes izolace.svg with only that prism.

and missed the front ones, because the normal's sign depended on the winding of the outline.
Here the normal is checked against the polygon itself (a point just outside must be outside),
so the winding does not matter.
"""
import math


def plocha(pts):
    """Signed shoelace area in plan coordinates (sign depends on winding)."""
    n = len(pts)
    return sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) / 2


def uvnitr(pt, pts):
    """Point in polygon (ray casting), boundary counts as unknown/either."""
    x, y = pt
    ins = False
    n = len(pts)
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        if (y0 > y) != (y1 > y):
            xc = x0 + (y - y0) * (x1 - x0) / (y1 - y0)
            if xc > x:
                ins = not ins
    return ins


def cisty(pts):
    """Drop a repeated closing point and zero-length edges."""
    p = [tuple(map(float, q[:2])) for q in pts]
    if len(p) > 1 and math.dist(p[0], p[-1]) < 1e-9:
        p = p[:-1]
    out = []
    for q in p:
        if not out or math.dist(out[-1], q) > 1e-9:
            out.append(q)
    return out


def normaly(pts):
    """Unit outward normal of every edge i -> i+1, independent of the winding.
    The sign comes from the area and is then verified edge by edge with a point test."""
    pts = cisty(pts)
    n = len(pts)
    ccw = plocha(pts) > 0
    out = []
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[(i + 1) % n]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy)
        nx, ny = (dy / L, -dx / L) if ccw else (-dy / L, dx / L)
        mx, my = (ax + bx) / 2, (ay + by) / 2
        e = min(0.01, L / 100)
        if uvnitr((mx + nx * e, my + ny * e), pts) and not uvnitr((mx - nx * e, my - ny * e), pts):
            nx, ny = -nx, -ny          # self-intersecting or odd input: trust the point test
        out.append((nx, ny))
    return out


class View:
    """Parallel projection seen from compass azimuth `az`.
    hs, vs, zs scale the horizontal, depth and height axes on screen."""

    def __init__(self, az=135.0, sever_deg=0.0, elev=30.0, k=1.0, hs=None, vs=None, zs=None):
        self.az, self.sever, self.k = az, sever_deg, k
        el = math.radians(elev)
        self.hs = 1.0 if hs is None else hs
        self.vs = math.sin(el) if vs is None else vs
        self.zs = math.cos(el) if zs is None else zs
        s = math.radians(sever_deg)
        self.east = (math.cos(s), math.sin(s))           # unit east in plan coords (y down)
        self.north = (math.sin(s), -math.cos(s))
        b = math.radians(az)
        # horizontal unit vector from the scene toward the viewer, plan coords
        self.toward = (self.east[0] * math.sin(b) + self.north[0] * math.cos(b),
                       self.east[1] * math.sin(b) + self.north[1] * math.cos(b))
        # viewer's right hand: facing f = -toward, right of f in y-down coords is (-f_y, f_x)
        self.right = (self.toward[1], -self.toward[0])

    @classmethod
    def iso(cls, k=9.0, az=135.0, sever_deg=0.0):
        """The look of the flat-roof drawings: 30° isometric, heights unscaled."""
        c = math.cos(math.radians(30))
        return cls(az=az, sever_deg=sever_deg, k=k, hs=c / math.sqrt(0.5), vs=0.5 / math.sqrt(0.5), zs=1.0)

    def near(self, x, y, z=0.0):
        return x * self.toward[0] + y * self.toward[1]

    def p(self, x, y, z=0.0):
        r = x * self.right[0] + y * self.right[1]
        t = self.near(x, y)
        return (r * self.hs * self.k, (t * self.vs - z * self.zs) * self.k)

    @property
    def v3(self):
        """3D direction toward the viewer (plan x, plan y, up), for faces that are not vertical."""
        return (self.toward[0] * self.zs, self.toward[1] * self.zs, self.vs)

    def vidi3(self, n3):
        v = self.v3
        return n3[0] * v[0] + n3[1] * v[1] + n3[2] * v[2] > 1e-9

    def vidi(self, nrm):
        """True when a vertical face with this outward normal faces the viewer."""
        return nrm[0] * self.toward[0] + nrm[1] * self.toward[1] > 1e-6

    def ton(self, nrm):
        """'L' for faces turned to the viewer's left, 'P' for the right (two wall tones)."""
        return "L" if nrm[0] * self.right[0] + nrm[1] * self.right[1] < 0 else "P"


class ViewFn:
    """Adapter for scripts with their own projection fn(p3) -> ((sx, sy), depth), smaller depth
    = closer (izometrie.py). Gives the same interface as View so steny() and kontrola() work."""

    def __init__(self, fn):
        self.fn = fn
        (ox, _), d0 = fn((0.0, 0.0, 0.0))
        self._d0, self._x0 = d0, ox

    def p(self, x, y, z=0.0):
        return self.fn((x, y, z))[0]

    def near(self, x, y, z=0.0):
        return -self.fn((x, y, 0.0))[1]

    def vidi(self, nrm):
        return self.fn((nrm[0], nrm[1], 0.0))[1] < self._d0 - 1e-9

    def ton(self, nrm):
        return "L" if self.fn((nrm[0], nrm[1], 0.0))[0][0] < self._x0 else "P"


def steny(pts, view):
    """Visible walls of a prism with this outline, far to near:
    [{"i", "a", "b", "n", "ton", "near"}]."""
    pts = cisty(pts)
    out = []
    for i, nrm in enumerate(normaly(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        if view.vidi(nrm):
            out.append({"i": i, "a": a, "b": b, "n": nrm, "ton": view.ton(nrm),
                        "near": view.near((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)})
    return sorted(out, key=lambda w: w["near"])


def kvadr(pts, z0, z1, view):
    """Faces of a vertical prism: visible walls (far to near) and the top.
    [(kind, screen_points, tone_or_None, near)] in painting order."""
    pts = cisty(pts)
    out = []
    for w in steny(pts, view):
        (ax, ay), (bx, by) = w["a"], w["b"]
        out.append(("stena", [view.p(ax, ay, z0), view.p(bx, by, z0), view.p(bx, by, z1), view.p(ax, ay, z1)],
                    w["ton"], w["near"]))
    out.append(("strop", [view.p(x, y, z1) for x, y in pts], None,
                sum(view.near(x, y) for x, y in pts) / len(pts)))
    return out


def normala3(face, stred):
    """Newell normal of a planar 3D face, turned away from the solid's centre."""
    n = [0.0, 0.0, 0.0]
    m = len(face)
    for i in range(m):
        (x0, y0, z0), (x1, y1, z1) = face[i], face[(i + 1) % m]
        n[0] += (y0 - y1) * (z0 + z1)
        n[1] += (z0 - z1) * (x0 + x1)
        n[2] += (x0 - x1) * (y0 + y1)
    L = math.sqrt(sum(c * c for c in n)) or 1
    n = [c / L for c in n]
    c = [sum(p[i] for p in face) / m for i in range(3)]
    if sum((c[i] - stred[i]) * n[i] for i in range(3)) < 0:
        n = [-c_ for c_ in n]
    return tuple(n)


def teleso(faces, view):
    """Faces of a CONVEX solid (lists of (x, y, z)) in painting order: hidden faces first, then
    visible ones far to near. [(face, screen_points, visible, normal)]."""
    pts = [p for f in faces for p in f]
    st = [sum(p[i] for p in pts) / len(pts) for i in range(3)]
    out = []
    for f in faces:
        n = normala3(f, st)
        vis = view.vidi3(n)
        near = sum(view.near(p[0], p[1]) for p in f) / len(f) + sum(p[2] for p in f) / len(f) * 1e-3
        out.append((vis, near, f, [view.p(*p) for p in f], n))
    out.sort(key=lambda t: (t[0], t[1]))
    return [(f, sp, vis, n) for vis, _, f, sp, n in out]


def poradi(items, key=lambda t: t[0]):
    """Painter order far to near for (near, ...) tuples; near = View.near of the item's
    centre (use the centre of the footprint, never a corner)."""
    return sorted(items, key=key)


def kontrola(pts, z0, z1, view, tol=0.5):
    """Self-check after drawing a prism: every visible wall's top edge must lie on the NEAR
    edge of the roof outline on screen (just below it = outside the roof, just above = inside),
    and every hidden wall's top edge on the far edge. Returns a list of errors (Czech)."""
    pts = cisty(pts)
    top = [view.p(x, y, z1) for x, y in pts]
    err = []
    nrms = normaly(pts)
    for i, nrm in enumerate(nrms):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        if math.dist(a, b) < 0.05:
            continue
        # screen direction of the wall going down: project the bottom of the wall
        t = 0.5
        mx, my = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        sx, sy = view.p(mx, my, z1)
        # probe a little toward the outward normal on screen (at roof level)
        ox, oy = view.p(mx + nrm[0] * 0.05, my + nrm[1] * 0.05, z1)
        dx, dy = ox - sx, oy - sy
        L = math.hypot(dx, dy) or 1
        if abs(dy) / L < 0.05:
            continue                  # edge seen exactly side-on, nothing to test
        below = uvnitr((sx, sy + tol), top)
        above = uvnitr((sx, sy - tol), top)
        if view.vidi(nrm) and (below or not above):
            err.append(f"stěna {i} ({a[0]:.2f},{a[1]:.2f})→({b[0]:.2f},{b[1]:.2f}) je viditelná, ale její horní hrana "
                       f"neleží na bližší hraně střechy")
        if not view.vidi(nrm) and above and not below:
            err.append(f"stěna {i} ({a[0]:.2f},{a[1]:.2f})→({b[0]:.2f},{b[1]:.2f}) je skrytá, ale leží na bližší hraně střechy")
    return err


def kontrola_stop(pts, z0, z1, view, nazev=""):
    """kontrola() that stops the script with the errors (use it in drawing scripts)."""
    e = kontrola(pts, z0, z1, view)
    if e:
        raise SystemExit("Kontrola stěn selhala" + (f" ({nazev})" if nazev else "") + ":\n  " + "\n  ".join(e))


if __name__ == "__main__":
    import json
    import sys
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    R = json.load(open(a[0], encoding="utf-8"))
    nm = a[a.index("--blok") + 1] if "--blok" in a else R["bloky"][0]["nazev"]
    az = float(a[a.index("--pohled") + 1]) if "--pohled" in a else 135.0
    b = next(x for x in R["bloky"] if x["nazev"] == nm)
    v = View.iso(9.0, az=az)
    pts = b["obrys"]
    h = (b.get("atika_z") or 10) * 0.6
    if "--prekazka" in a:
        sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
        from izometrie_rovna import prekazka_body
        pts = prekazka_body(b["prekazky"][int(a[a.index("--prekazka") + 1])])
        h = 1.5
    pts = cisty(pts)
    vis = {w["i"] for w in steny(pts, v)}
    print(f"blok {nm}, pohled z {az:.0f}°, vinutí {'kladné' if plocha(pts) > 0 else 'záporné'}")
    print("stěna  od → do                     normála        strana  vidět")
    for i, n in enumerate(normaly(pts)):
        A, B = pts[i], pts[(i + 1) % len(pts)]
        e = n[0] * v.east[0] + n[1] * v.east[1]
        s_ = n[0] * v.north[0] + n[1] * v.north[1]
        side = ("S" if s_ > 0.5 else "J" if s_ < -0.5 else "") + ("V" if e > 0.5 else "Z" if e < -0.5 else "")
        print(f"{i:>4}  ({A[0]:6.2f},{A[1]:6.2f}) → ({B[0]:6.2f},{B[1]:6.2f})  ({n[0]:+.2f},{n[1]:+.2f})  {side:>5}   {'ano' if i in vis else 'ne'}")
    err = kontrola(pts, 0, h, v)
    print("kontrola:", "OK" if not err else "\n  " + "\n  ".join(err))
    body = []
    for kind, sp, ton, _ in kvadr(pts, 0, h, v):
        fill = "#F7F6F2" if kind == "strop" else ("#E9EAF0" if ton == "L" else "#D8DCE7")
        body.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in sp)}" fill="{fill}" stroke="#253A6E"/>')
    xs = [float(t.split(",")[0]) for q in body for t in q.split('"')[1].split()]
    ys = [float(t.split(",")[1]) for q in body for t in q.split('"')[1].split()]
    open("izolace.svg", "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{min(xs) - 20:.0f} {min(ys) - 20:.0f} {max(xs) - min(xs) + 40:.0f} '
        f'{max(ys) - min(ys) + 40:.0f}" width="{max(xs) - min(xs) + 40:.0f}">' + "".join(body) + "</svg>")
    print("Uloženo: izolace.svg")
    sys.exit(1 if err else 0)
