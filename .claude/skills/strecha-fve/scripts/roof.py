"""Roof model: hip, gable and L/T roofs built from overlapping rectangles.

Read by vypocet.py, not run on its own.

Coordinates: metres in the plan (top-down) view, x to the right, y DOWN,
exactly like the drone image after it has been scaled to metres. z is up.
The rectangles are the ROOF OUTLINE including the overhang, so z at every
eave equals `okap_z`.

Method (from the pilot): inside one rectangle the roof is the hip roof of
that rectangle, height = tan(slope) * distance to its nearest eave edge.
Over the union of rectangles the roof is the MAXIMUM of the rectangles that
contain the point. That gives valleys at the joints of an L or T for free.
Edges listed in `stity` (gables) are not eaves: no slope rises from them.
"""
import math
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union

SIDES = ("top", "right", "bottom", "left")
BIG = 1e4          # half size of the clipping box for half-planes, metres
EPS = 1e-6
MIN_EDGE = 0.05    # edges shorter than this (m) are ignored as noise
TOL = 0.01         # snapping tolerance (m) when finding shared edges


class Rect:
    def __init__(self, d):
        self.id = d["id"]
        self.x0, self.y0 = float(d["x"]), float(d["y"])
        self.x1, self.y1 = self.x0 + float(d["w"]), self.y0 + float(d["h"])
        self.stity = set(d.get("stity", []))
        bad = self.stity - set(SIDES)
        if bad:
            raise ValueError(f"{self.id}: neznámá strana štítu {bad}, povolené {SIDES}")
        if len(self.stity) == 4:
            raise ValueError(f"{self.id}: všechny strany jsou štíty, střecha nemá okap")
        self.poly = box(self.x0, self.y0, self.x1, self.y1)

    def eaves(self):
        return [s for s in SIDES if s not in self.stity]

    def dist_coef(self, side):
        """Distance to an edge as a*x + b*y + c (valid inside the rectangle)."""
        return {"top": (0, 1, -self.y0), "bottom": (0, -1, self.y1),
                "left": (1, 0, -self.x0), "right": (-1, 0, self.x1)}[side]

    def dist(self, side, x, y):
        a, b, c = self.dist_coef(side)
        return a * x + b * y + c

    def height(self, x, y):
        return min(self.dist(s, x, y) for s in self.eaves())


def halfplane(a, b, c):
    """Polygon {a*x + b*y + c >= 0} clipped to a big box."""
    poly = box(-BIG, -BIG, BIG, BIG)
    n = math.hypot(a, b)
    if n < EPS:
        return poly if c >= 0 else Polygon()
    # point on the line and direction along it
    px, py = -a * c / n ** 2, -b * c / n ** 2
    dx, dy = -b / n, a / n
    p1 = (px - dx * 3 * BIG, py - dy * 3 * BIG)
    p2 = (px + dx * 3 * BIG, py + dy * 3 * BIG)
    p3 = (p2[0] + a / n * 3 * BIG, p2[1] + b / n * 3 * BIG)
    p4 = (p1[0] + a / n * 3 * BIG, p1[1] + b / n * 3 * BIG)
    return poly.intersection(Polygon([p1, p2, p3, p4]))


def _clean(geom):
    # opening (shrink then grow) removes zero-area slivers left where two
    # planes tie exactly; mitre joins keep the corners sharp
    geom = geom.buffer(-1e-3, join_style=2).buffer(1e-3, join_style=2)
    if geom.is_empty:
        return geom
    if geom.geom_type == "GeometryCollection":
        geom = unary_union([g for g in geom.geoms if g.area > EPS])
    return geom


class Roof:
    """Builds faces and edges. All lengths in metres, angles in degrees."""

    def __init__(self, spec):
        self.slope = float(spec["sklon_deg"])
        self.t = math.tan(math.radians(self.slope))
        self.cos = math.cos(math.radians(self.slope))
        self.okap_z = float(spec.get("okap_z", 3.0))
        # azimuth (deg clockwise from north) of the image UP direction
        self.rot = float(spec.get("rotace_deg", 0.0))
        self.rects = [Rect(r) for r in spec["obdelniky"]]
        if not self.rects:
            raise ValueError("strecha.obdelniky je prázdné")
        self.outline = _clean(unary_union([r.poly for r in self.rects]))
        self.names = spec.get("nazvy_ploch", {})
        self._build_faces()
        self._build_edges()

    # ---- height field ----
    def z(self, x, y):
        hs = [r.height(x, y) for r in self.rects
              if r.x0 - EPS <= x <= r.x1 + EPS and r.y0 - EPS <= y <= r.y1 + EPS]
        return self.okap_z + self.t * max(hs) if hs else None

    # ---- faces ----
    def _build_faces(self):
        raw = {}
        for r in self.rects:
            for s in r.eaves():
                a, b, c = r.dist_coef(s)
                reg = r.poly
                for s2 in r.eaves():        # this edge is the nearest one in r
                    if s2 == s:
                        continue
                    a2, b2, c2 = r.dist_coef(s2)
                    reg = reg.intersection(halfplane(a2 - a, b2 - b, c2 - c))
                for o in self.rects:         # and beats every other rectangle
                    if o is r:
                        continue
                    beat = [halfplane(a - oa, b - ob, c - oc)
                            for oa, ob, oc in (o.dist_coef(k) for k in o.eaves())]
                    allowed = unary_union([box(-BIG, -BIG, BIG, BIG).difference(o.poly)]
                                          + [h.intersection(o.poly) for h in beat])
                    reg = reg.intersection(allowed)
                reg = _clean(reg)
                if reg.is_empty or reg.area < 0.01:
                    continue
                # coplanar faces of different rectangles merge (same eave line)
                key = (s, round(c, 3), a, b)
                raw.setdefault(key, []).append((r, s, reg))
        self.faces = []
        for key, parts in raw.items():
            r, s, _ = parts[0]
            reg = _clean(unary_union([p[2] for p in parts]))
            fid = f"{r.id}.{s}"
            self.faces.append(Face(self, fid, r, s, reg))
        # deterministic order: by azimuth, then area
        self.faces.sort(key=lambda f: (round(f.azimuth) % 360, -f.plan_area))
        for f in self.faces:
            f.name = self.names.get(f.id, f.id)
        self.by_name = {f.name: f for f in self.faces}

    # ---- edges ----
    def _build_edges(self):
        """Walk every face polygon segment by segment. A segment on the outline
        is an eave (both ends at eave height) or a gable rake; any other segment
        is shared with a neighbouring face and classified as ridge, hip or valley."""
        out = self.outline.boundary
        pieces = {}
        for f in self.faces:
            ring = f.poly.simplify(TOL).exterior.coords
            for p0, p1 in zip(ring[:-1], ring[1:]):
                seg = LineString([p0, p1])
                if seg.length < MIN_EDGE:
                    continue
                mid = seg.interpolate(0.5, normalized=True)
                if out.distance(mid) < TOL:
                    z0, z1 = f.zp(*p0), f.zp(*p1)
                    level = abs(z0 - z1) < 0.02
                    if level and abs(z0 - self.okap_z) < 0.02:
                        kind = "okap"
                    elif level:
                        kind = "hreben"      # high edge of a shed roof
                    else:
                        kind = "stit"        # gable rake
                    pieces.setdefault((kind, (f,)), []).append(seg)
                    continue
                for g in self.faces:
                    if g is not f and g.poly.boundary.distance(mid) < TOL:
                        pair = tuple(sorted((f, g), key=lambda q: q.name))
                        pieces.setdefault(("int", pair), []).append(seg)
                        break
        self.edges = []
        seen = set()
        for (kind, faces), segs in pieces.items():
            key = (kind, tuple(q.name for q in faces))
            if kind == "int":
                # each shared edge is found from both faces: keep one copy
                if key in seen:
                    continue
                seen.add(key)
                ln = _merge_lines(segs)
                kind = self._classify(faces[0], faces[1], ln)
                self.edges.append(Edge(self, kind, list(faces), ln))
            else:
                # an outline side of one face: separate collinear runs stay apart
                for ln in _collinear_groups(segs):
                    self.edges.append(Edge(self, kind, list(faces), ln))
        # unique ids (a face can have two gable rakes)
        count = {}
        for e in self.edges:
            count[e.id] = count.get(e.id, 0) + 1
        idx = {}
        for e in self.edges:
            if count[e.id] > 1:
                idx[e.id] = idx.get(e.id, 0) + 1
                e.id = f"{e.id}{idx[e.id]}"
        self.edge_by_id = {e.id: e for e in self.edges}

    def _classify(self, f, g, ln):
        (x0, y0), (x1, y1) = ln.coords[0], ln.coords[-1]
        z0, z1 = self.z(x0, y0), self.z(x1, y1)
        if abs(z0 - z1) < 0.02:
            return "hreben"
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy)
        nx, ny = -dy / n * 0.05, dx / n * 0.05
        for sx in (1, -1):
            px, py = mx + sx * nx, my + sx * ny
            if g.poly.contains(Point(px, py)):
                # f's plane extended into g: above g = convex = hip
                return "naroz" if f.zp(px, py) > g.zp(px, py) + 1e-4 else "uzlabi"
        return "naroz"

    def azimuth_of(self, dx, dy):
        """Azimuth of an image-frame direction (x right, y down)."""
        a = math.degrees(math.atan2(dx, -dy))
        return (self.rot + a) % 360


class Face:
    INWARD = {"top": (0, 1), "bottom": (0, -1), "left": (1, 0), "right": (-1, 0)}

    def __init__(self, roof, fid, rect, side, poly):
        self.roof, self.id, self.side, self.poly = roof, fid, side, poly
        self.rect = rect
        self.n = self.INWARD[side]                   # up-slope direction in plan
        self.tdir = (-self.n[1], self.n[0])          # to the right, facing up-slope
        a, b, c = rect.dist_coef(side)
        self._abc = (a, b, c)
        # origin: a point on the eave line
        if side == "top":
            self.o = (0.0, rect.y0)
        elif side == "bottom":
            self.o = (0.0, rect.y1)
        elif side == "left":
            self.o = (rect.x0, 0.0)
        else:
            self.o = (rect.x1, 0.0)
        down = (-self.n[0], -self.n[1])
        self.azimuth = roof.azimuth_of(*down)
        self.plan_area = poly.area
        self.true_area = poly.area / roof.cos
        self.name = fid

    @property
    def odklon(self):
        """Deviation from south, positive = to the west."""
        d = (self.azimuth - 180 + 540) % 360 - 180
        return d

    @property
    def strana_v_obraze(self):
        """'bok' when the face slopes sideways in the image (eave vertical)."""
        return "bok" if self.side in ("left", "right") else "cela"

    def zp(self, x, y):
        a, b, c = self._abc
        return self.roof.okap_z + self.roof.t * (a * x + b * y + c)

    def to_uv(self, x, y):
        """Plan point -> face plane (u along eave to the right, v up-slope, true m)."""
        px, py = x - self.o[0], y - self.o[1]
        u = px * self.tdir[0] + py * self.tdir[1]
        v = (px * self.n[0] + py * self.n[1]) / self.roof.cos
        return u, v

    def from_uv(self, u, v):
        vp = v * self.roof.cos
        x = self.o[0] + u * self.tdir[0] + vp * self.n[0]
        y = self.o[1] + u * self.tdir[1] + vp * self.n[1]
        return x, y

    def poly_uv(self):
        return _map_poly(self.poly, self.to_uv)

    def geom_to_uv(self, g):
        return _map_geom(g, self.to_uv)

    def geom_from_uv(self, g):
        return _map_geom(g, self.from_uv)


class Edge:
    LABEL = {"okap": "okap", "stit": "štít", "hreben": "hřeben",
             "naroz": "nároží", "uzlabi": "úžlabí"}

    def __init__(self, roof, kind, faces, line):
        self.roof, self.kind, self.faces, self.line = roof, kind, faces, line
        names = sorted(f.name for f in faces)
        self.id = f"{names[0]}.{kind}" if len(faces) == 1 else f"{names[0]}|{names[1]}"
        self.plan_len = line.length
        (x0, y0), (x1, y1) = line.coords[0], line.coords[-1]
        dz = (roof.z(x0, y0) or roof.okap_z) - (roof.z(x1, y1) or roof.okap_z)
        self.true_len = math.sqrt(self.plan_len ** 2 + dz ** 2)

    @property
    def label(self):
        return self.LABEL[self.kind]


def _collinear(c, tol=1e-3):
    (x0, y0), (x1, y1) = c[0], c[-1]
    n = math.hypot(x1 - x0, y1 - y0)
    if n < EPS:
        return True
    return all(abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / n < tol for x, y in c)


def _collinear_groups(segs):
    """Group outline segments that lie on one straight line and merge each group."""
    groups = []
    for sg in segs:
        (x0, y0), (x1, y1) = sg.coords
        for gr in groups:
            if _collinear(list(gr[0].coords) + [(x0, y0), (x1, y1)], tol=TOL):
                gr.append(sg)
                break
        else:
            groups.append([sg])
    return [_merge_lines(gr) for gr in groups]


def _merge_lines(lines):
    pts = [p for l in lines for p in l.coords]
    if len(pts) < 2:
        return lines[0]
    best = max(((a, b) for a in pts for b in pts),
               key=lambda ab: math.hypot(ab[0][0] - ab[1][0], ab[0][1] - ab[1][1]))
    return LineString(best)


def _map_poly(p, fn):
    if p.geom_type == "MultiPolygon":
        from shapely.geometry import MultiPolygon
        return MultiPolygon([_map_poly(q, fn) for q in p.geoms])
    return Polygon([fn(*c) for c in p.exterior.coords],
                   [[fn(*c) for c in r.coords] for r in p.interiors])


def _map_geom(g, fn):
    from shapely import transform
    import numpy as np

    def tf(arr):
        return np.array([fn(x, y) for x, y in arr])
    return transform(g, tf)
