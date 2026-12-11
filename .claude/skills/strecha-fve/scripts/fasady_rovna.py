"""RUN THIS: cover axonometry of flat-roof buildings, the building in its setting.

    python3 fasady_rovna.py vysledek_rovna.json out.svg [--rozmisteni III=20,I=40,IV=42]
            [--rozlozeni "IV=0,-6;I=26,-4;III=6,26"] [--pohled 315] [--scena scena.json] [--bez-popisku]

CATCH THE CHARACTER OF THE HOUSE, shapes first. From the photos: (1) the silhouette and massing
(proportions, heights, setbacks, towers, roof shapes, what stands out of the block) as masses;
(2) the 3 to 6 things people recognise it by (a striking balcony, a bay window, a wavy cornice, a
colonnade, brick bands, a dome) on the walls. The keys below are a toolbox, not a menu: anything it
lacks is built from `tvar` or a mass, simplified (size and shape roughly), but present. A key element missing on the cover is an error. Nothing is added that the
photos do not show: no default balconies, greenery, street or trees; a facade with no photo stays
a clean mass. Say "zjednodušeně, počty oken schematicky" in the caption.

The cover is never a bare mass without context: give `scena.okoli` (neighbours, buildings without
PV) or `scena.ulice`; with neither, the scene stands on a plinth ("model na podstavci") on its own.

Per block in rovna.json (passed through rovna.py):
  "fasada": {"patra": 6 | "vyska_patra": 3.0,
             "okna": "zadna" | "mala" | "velka" | "pasova",      default "zadna"
             "parter": "plny" | "sklo" | "kolonada" | "sloupy",   default "plny"; sloupy = open ground floor
             "vyska_parteru": 4.5, "rozted": 3.0 (window bay / column pitch, m),
             "pasy": [{"z0": 0, "z1": 4.5, "barva": "cihla" | "omitka" | "tmava" | "#hex"}],
             "balkony": false, "zelen": false,                  a regular grid of balconies (panelák)
             "vlna": 0.6, "vlny": 2,                             wavy rows of windows (amplitude m)
             "prvky": [                                          KEY ELEMENTS, one by one, simplified:
               {"typ": "balkon", "strana": "j", "od": 4, "do": 8, "patra": [3, 4] | "vse",
                "hloubka": 1.4, "zabradli": "plne" | "sklo" | "pruty", "zelen": false},
               {"typ": "lodzie", "strana": "j", "od": 2, "do": 5, "patra": "vse"},
               {"typ": "rimsa", "z": 18, "vyska": 0.5, "vylozeni": 0.3, "vlna": 0.6, "vlny": 2, "strany": ["j", "z"]},
               {"typ": "vstup", "strana": "j", "od": 6, "do": 8, "vyska": 3.5, "stricha": true},
               {"typ": "arkyr", "strana": "j", "od": 4, "do": 8, "z0": 4.5, "z1": 15, "hloubka": 1.2},
               {"typ": "tvar", "strana": "j", "body": [[u, z], ...], "hloubka": 0.3, "barva": "cihla",
                "otvor": [[u, z], ...]}]                         ANY other shape, simplified
             (a gable, an arch, a portal frame, a sign, a fin): when the catalogue lacks it, build it
             with "tvar" or a mass in scena.okoli; never leave a key shape out;
             od/do = metres from the LEFT end of that wall seen from outside; "stena": i picks the
             edge i of the outline when a side has more walls (default: the longest one);
             "steny": {"j": {...}, "s": {...}}}                 overrides per side (s, v, j, z = outward
                                                                normal's compass side)
  "strecha_prvky": [{"typ": "kupole" | "socha", "x": 4, "y": 3, "r": 2, "vyska": 3, "drat": true}]
             dome or sculpture on the roof (drat = see-through wire frame)
  "nastavby": [{"obrys": [[x, y], ...] | "x0":, "y0":, "x1":, "y1":, "vyska": 3.0, "fasada": {...}}]
             setback floor or roof structure as a real mass (rovna.py also keeps panels off it)

Top level "scena" in rovna.json (or --scena file), site metres, plan y down, north up unless
"sever_deg":
  "pohled": 135                       where the viewer stands, compass degrees (show the street side)
  "rozlozeni": {"I": [0, 0], "II": [30, 4]}     block offsets on the site
  "podstavec": true                   model on a plinth (forced when there is no okoli and no ulice)
  "okoli": [{"typ": "blok" | "sedlo" | "valba" | "vez" | "valec",
             "obrys": [[x, y], ...] | "x0":, "y0":, "x1":, "y1": | "cx":, "cy":, "r":,
             "vyska": 12, "z0": 0,          z0 > 0 = a mass on columns (bridge), "sloupy": true
             "vlastni": true,               part of the customer's building without PV: building colours
             "fasada": {...}, "zelena_strecha": true (sports pitch, green roof),
             "hreben": 4.0 (sedlo, valba: ridge height above the eaves), "jehlan": 8 (vez: spire),
             "profil": [[z, r], ...] (valec: radius by height, a tapering tower),
             "vyska_kresby": 9,             drawn lower so it does not hide the roof (say so)
             "antena": true}]
  "ulice": {"strana": "j", "odstup": 2, "sirka": 10, "auta": 4, "stromy": 0, "koleje": false}
  "stromy": [[x, y], ...]
  "plochy": [{"typ": "voda" | "trava" | "chodnik", "body": [[x, y], ...]}]    river, lawn, pavement

Walls and solids come from geom3d.py; every prism runs the wall self-check and the script stops
on an error (fix the geometry, never the check). Technical slides keep izometrie_rovna.py.
"""
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom3d as G  # noqa: E402
import izometrie_rovna as IR  # noqa: E402

poly = IR.poly
NAVY, NAVY2, YEL = IR.NAVY, IR.NAVY2, IR.YELLOW
W1, W2, ROOF = "#E9EAF0", "#D8DCE7", "#F7F6F2"
GLASS, DARK = "#C9D1E3", "#9AA3B8"
GREEN, GREEN2, LEAF = "#A9CBB0", "#8DB89A", "#6E9F7C"
GROUND, STREET, OKOLI, OKOLI_F, OKOLI_F2, OKOLI_T = "#ECE9E1", "#E2DED4", "#8A90A0", "#E4E3DE", "#D9D8D2", "#F0EFEA"
PLINTH, PLINTH2 = "#FFFFFF", "#E6E3DA"
BARVY = {"cihla": ("#D9B9A6", "#CBA894"), "omitka": ("#EFE8D8", "#E3DBC8"), "tmava": ("#B9BDC9", "#A8ADBB")}
V = 0.6          # vertical scale (atika 21 m draws as 12.6 m)
K = 9.0


def _strana(nrm, view):
    """Compass side (s, v, j, z) a wall faces, from its outward normal."""
    e = nrm[0] * view.east[0] + nrm[1] * view.east[1]
    n = nrm[0] * view.north[0] + nrm[1] * view.north[1]
    if abs(n) >= abs(e):
        return "s" if n > 0 else "j"
    return "v" if e > 0 else "z"


def _fasada(f, strana):
    f = dict(f or {})
    over = (f.pop("steny", None) or {}).get(strana) or {}
    f.update(over)
    return f


def _wall_pt(view, A, B, nrm):
    L = math.dist(A, B)
    ux, uy = (B[0] - A[0]) / L, (B[1] - A[1]) / L
    return L, (lambda u, z, n=0.0: view.p(A[0] + ux * u + nrm[0] * n, A[1] + uy * u + nrm[1] * n, z))


def dekor(A, B, z0, z1, nrm, f, view, seed=0):
    """Facade elements of one visible wall. z in drawing units (already × V)."""
    if not f:
        return _parapet(A, B, z1, nrm, view)
    L, pt = _wall_pt(view, A, B, nrm)
    o = []
    vp = f.get("vyska_patra", 3.0) * V
    gf = f.get("vyska_parteru", 4.5) * V if f.get("parter", "plny") != "plny" or f.get("vyska_parteru") else vp
    for band in f.get("pasy", []):
        c = band.get("barva", "omitka")
        fill = BARVY.get(c, (c, c))[0]
        a, b = z0 + band["z0"] * V, min(z0 + band["z1"] * V, z1)
        o.append(poly([pt(0, a), pt(L, a), pt(L, b), pt(0, b)], fill, NAVY, 0.8))
    rozted = f.get("rozted", 3.0)
    parter = f.get("parter", "plny")
    if parter == "sklo":
        o.append(poly([pt(0.4, z0 + 0.25), pt(L - 0.4, z0 + 0.25), pt(L - 0.4, z0 + gf - 0.3), pt(0.4, z0 + gf - 0.3)], GLASS, NAVY, 1.0))
        u = 0.4
        while u < L - 0.4:
            o.append(poly([pt(u, z0), pt(u + 0.3, z0), pt(u + 0.3, z0 + gf), pt(u, z0 + gf)], NAVY, NAVY, 0.5))
            u += rozted
    elif parter in ("kolonada", "sloupy"):
        o.append(poly([pt(0.3, z0), pt(L - 0.3, z0), pt(L - 0.3, z0 + gf - 0.25), pt(0.3, z0 + gf - 0.25)],
                      DARK if parter == "sloupy" else "#B4BBCB", NAVY, 0.8))
        n = max(1, int(round((L - 0.6) / rozted)))
        for i in range(n + 1):
            u = 0.3 + i * (L - 0.6) / n
            o.append(poly([pt(u - 0.25, z0, 0.05), pt(u + 0.25, z0, 0.05), pt(u + 0.25, z0 + gf, 0.05), pt(u - 0.25, z0 + gf, 0.05)],
                          W1, NAVY, 0.8))
    if parter != "plny":
        o.append(poly([pt(0, z0 + gf - 0.12), pt(L, z0 + gf - 0.12), pt(L, z0 + gf + 0.06), pt(0, z0 + gf + 0.06)], NAVY2, NAVY, 0.5))
    okna = f.get("okna", "zadna")
    zt = z1 - 0.5
    if f.get("patra"):
        nfl = int(f["patra"]) - (1 if parter != "plny" else 0)
        vp = max(0.5, (zt - (z0 + gf if parter != "plny" else z0)) / max(nfl, 1))
    base = z0 + (gf if parter != "plny" else 0)
    nfl = max(0, int((zt - base + 0.05) // vp))
    bays = max(1, int((L - 1.0) // rozted))
    step = (L - 1.0) / bays
    if okna == "pasova":
        for fl in range(nfl):
            a = base + fl * vp
            o.append(poly([pt(0.5, a + 0.3 * vp), pt(L - 0.5, a + 0.3 * vp), pt(L - 0.5, a + 0.75 * vp), pt(0.5, a + 0.75 * vp)],
                          GLASS, NAVY, 0.8))
    elif okna == "velka":
        for b in range(bays):
            u0, u1 = 0.5 + b * step + step * 0.12, 0.5 + (b + 1) * step - step * 0.12
            a, c = base + 0.3 * V, zt - 0.3 * V
            o.append(poly([pt(u0, a), pt(u1, a), pt(u1, c), pt(u0, c)], GLASS, NAVY, 0.9))
            for k in range(1, max(2, int((c - a) / (1.6 * V)))):
                zz = a + (c - a) * k / max(2, int((c - a) / (1.6 * V)))
                o.append(f'<line x1="{pt(u0, zz)[0]:.1f}" y1="{pt(u0, zz)[1]:.1f}" x2="{pt(u1, zz)[0]:.1f}" y2="{pt(u1, zz)[1]:.1f}" '
                         f'stroke="{NAVY}" stroke-width=".5"/>')
            um = (u0 + u1) / 2
            o.append(f'<line x1="{pt(um, a)[0]:.1f}" y1="{pt(um, a)[1]:.1f}" x2="{pt(um, c)[0]:.1f}" y2="{pt(um, c)[1]:.1f}" '
                     f'stroke="{NAVY}" stroke-width=".5"/>')
    elif okna == "mala":
        amp, nv = f.get("vlna", 0) * V, f.get("vlny", 2)
        for fl in range(nfl):
            a = base + fl * vp
            for b in range(bays):
                u0 = 0.5 + b * step + step * 0.25
                u1 = u0 + step * 0.5
                dz = amp * math.sin(2 * math.pi * nv * (u0 + u1) / 2 / L + fl * 0.9) if amp else 0
                o.append(poly([pt(u0, a + 0.25 * vp + dz), pt(u1, a + 0.25 * vp + dz), pt(u1, a + 0.78 * vp + dz),
                               pt(u0, a + 0.78 * vp + dz)], "#FFFFFF", NAVY, 0.9))
    if f.get("balkony"):
        for fl in range(nfl - 1, -1, -1):
            zb = base + fl * vp
            for b in range(bays):
                if (b + fl + seed) % 3:
                    continue
                u0, u1 = 0.5 + b * step + 0.15, 0.5 + (b + 1) * step - 0.15
                p, zr = 1.3, zb + 1.0 * V
                o.append(poly([pt(u0, zb), pt(u1, zb), pt(u1, zb, p), pt(u0, zb, p)], "#F4F3EF", NAVY, 0.9))
                o.append(poly([pt(u0, zb - 0.15, p), pt(u1, zb - 0.15, p), pt(u1, zb, p), pt(u0, zb, p)], "#FFFFFF", NAVY, 0.9))
                rail = GREEN if f.get("zelen") else "#E9EAF0"
                o.append(poly([pt(u0, zb, p), pt(u1, zb, p), pt(u1, zr, p), pt(u0, zr, p)], rail, NAVY, 0.9, ' fill-opacity=".85"'))
                if f.get("zelen") and (b * 7 + fl * 3 + seed) % 2 == 0:
                    cx, cy = pt(u0 + (u1 - u0) * 0.4, zr + 0.35, p - 0.2)
                    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{K * 0.4:.1f}" fill="{LEAF}" stroke="{NAVY}" stroke-width=".6"/>')
    return o + _parapet(A, B, z1, nrm, view)


def _parapet(A, B, z1, nrm, view):
    L, pt = _wall_pt(view, A, B, nrm)
    return [poly([pt(0, z1 - 0.5), pt(L, z1 - 0.5), pt(L, z1), pt(0, z1)], "#FFFFFF", NAVY, 0.9)]


def _zleva(A, B, nrm):
    """Wall as seen from outside: (left end, unit vector to the right, length)."""
    L = math.dist(A, B)
    r = (nrm[1], -nrm[0])
    if (B[0] - A[0]) * r[0] + (B[1] - A[1]) * r[1] < 0:
        A, B = B, A
    return A, ((B[0] - A[0]) / L, (B[1] - A[1]) / L), L


def _patro_z(f, k):
    """Base height (drawing units) of floor k, 1 = ground floor."""
    vp = f.get("vyska_patra", 3.0)
    gf = f.get("vyska_parteru", vp)
    return 0.0 if k <= 1 else (gf + (k - 2) * vp) * V


def _patra(e, f, z1):
    if e.get("patra") in (None, "vse"):
        n, k = [], 2
        while _patro_z(f, k) + f.get("vyska_patra", 3.0) * V <= z1 - 0.4:
            n.append(k)
            k += 1
        return n
    return list(e["patra"])


def prvky(A, B, z0, z1, nrm, f, view, strana, nejdelsi=True, idx=None):
    """Key elements of the house on one visible wall, drawn simplified but present: balconies,
    loggias, cornices (also wavy), entrances, bay windows. Positions `od`/`do` in metres from
    the LEFT end of the wall as seen from the street. Returns [(near, svg)]."""
    P0, (ux, uy), L = _zleva(A, B, nrm)
    nx, ny = nrm
    pt = lambda u, z, n=0.0: view.p(P0[0] + ux * u + nx * n, P0[1] + uy * u + ny * n, z)
    out = []
    vp = f.get("vyska_patra", 3.0) * V
    for e in f.get("prvky", []) + [dict(a, typ="arkyr") for a in f.get("arkyr", [])]:
        t = e.get("typ")
        side = e.get("strana")
        sides = e.get("strany")
        if t == "rimsa":
            if sides and strana not in sides:
                continue
        elif side != strana or (e.get("stena") is not None and e["stena"] != idx) or (e.get("stena") is None and not nejdelsi):
            continue
        u0, u1 = max(0.0, e.get("od", 0.0)), min(L, e.get("do", L))
        g = []
        if t == "balkon":
            d = e.get("hloubka", 1.4)
            for k in _patra(e, f, z1):
                zb = z0 + _patro_z(f, k)
                zr = zb + 1.0 * V
                g.append(poly([pt(u0, zb), pt(u1, zb), pt(u1, zb, d), pt(u0, zb, d)], "#F4F3EF", NAVY, 0.9))
                g.append(poly([pt(u0, zb - 0.2, d), pt(u1, zb - 0.2, d), pt(u1, zb, d), pt(u0, zb, d)], "#FFFFFF", NAVY, 0.9))
                z = e.get("zabradli", "plne")
                fill = {"plne": "#FFFFFF", "sklo": GLASS, "pruty": "none"}.get(z, "#FFFFFF")
                for uu in (u0, u1):
                    g.append(poly([pt(uu, zb, 0), pt(uu, zb, d), pt(uu, zr, d), pt(uu, zr, 0)], fill, NAVY, 0.8,
                                  ' fill-opacity=".85"' if z == "sklo" else ""))
                g.append(poly([pt(u0, zb, d), pt(u1, zb, d), pt(u1, zr, d), pt(u0, zr, d)], fill, NAVY, 1.0,
                              ' fill-opacity=".85"' if z == "sklo" else ""))
                if z == "pruty":
                    n = max(2, int((u1 - u0) / 0.25))
                    for i in range(n + 1):
                        a, b = pt(u0 + (u1 - u0) * i / n, zb, d), pt(u0 + (u1 - u0) * i / n, zr, d)
                        g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{NAVY}" stroke-width=".7"/>')
                if e.get("zelen"):
                    cx, cy = pt((u0 + u1) / 2, zr + 0.3, d - 0.3)
                    g.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{K * 0.45:.1f}" fill="{LEAF}" stroke="{NAVY}" stroke-width=".6"/>')
            out.append((view.near(*P0) + 0.5, g))
        elif t == "lodzie":
            for k in _patra(e, f, z1):
                zb = z0 + _patro_z(f, k)
                g.append(poly([pt(u0, zb + 0.05), pt(u1, zb + 0.05), pt(u1, zb + vp - 0.2), pt(u0, zb + vp - 0.2)], DARK, NAVY, 0.9))
                g.append(poly([pt(u0, zb), pt(u1, zb), pt(u1, zb + 1.0 * V), pt(u0, zb + 1.0 * V)], "#FFFFFF", NAVY, 0.9))
            out.append((view.near(*P0) + 0.1, g))
        elif t == "rimsa":
            z = z0 + e.get("z", z1 / V - 0.5) * V
            hgt, vy = e.get("vyska", 0.5) * V, e.get("vylozeni", 0.3)
            amp, nv = e.get("vlna", 0) * V, e.get("vlny", 2)
            n = 24 if amp else 1
            us = [u0 + (u1 - u0) * i / n for i in range(n + 1)]
            zz = lambda u: z + (amp * math.sin(2 * math.pi * nv * u / L) if amp else 0)
            top = [pt(u, zz(u) + hgt, vy) for u in us]
            bot = [pt(u, zz(u), vy) for u in reversed(us)]
            g.append(poly(top + bot, "#FFFFFF", NAVY, 1.0))
            out.append((view.near(*P0) + 0.2, g))
        elif t == "vstup":
            hv = e.get("vyska", 3.5) * V
            g.append(poly([pt(u0 - 0.3, z0), pt(u1 + 0.3, z0), pt(u1 + 0.3, z0 + hv + 0.4), pt(u0 - 0.3, z0 + hv + 0.4)], "#FFFFFF", NAVY, 1.0))
            g.append(poly([pt(u0, z0), pt(u1, z0), pt(u1, z0 + hv), pt(u0, z0 + hv)], DARK, NAVY, 1.0))
            if e.get("stricha"):
                d = e.get("hloubka", 1.2)
                zs = z0 + hv + 0.5
                g.append(poly([pt(u0 - 0.4, zs), pt(u1 + 0.4, zs), pt(u1 + 0.4, zs, d), pt(u0 - 0.4, zs, d)], "#F4F3EF", NAVY, 0.9))
            out.append((view.near(*P0) + 0.1, g))
        elif t == "tvar":
            # any shape the house is known by and the catalogue lacks (arch, gable, sign, frame,
            # canopy, fin): a polygon drawn on the wall in (u, z) metres, pushed out by `hloubka`
            d = e.get("hloubka", 0.3)
            body = [(u, z0 + z * V) for u, z in e["body"]]
            fill = BARVY.get(e.get("barva", ""), (e.get("barva") or "#FFFFFF",))[0] if e.get("barva") else "#FFFFFF"
            if d > 0.01:
                for (ua, za), (ub, zb) in zip(body, body[1:] + body[:1]):
                    g.append(poly([pt(ua, za), pt(ub, zb), pt(ub, zb, d), pt(ua, za, d)], "#E9EAF0", NAVY, 0.7))
            g.append(poly([pt(u, z, d) for u, z in body], fill, NAVY, 1.0))
            if e.get("otvor"):
                g.append(poly([pt(u, z, d + 0.01) for u, z in [(a, z0 + b * V) for a, b in e["otvor"]]], DARK, NAVY, 0.8))
            out.append((view.near(*P0) + 0.3, g))
        elif t == "arkyr":
            d = e.get("hloubka", 1.2)
            p0 = (P0[0] + ux * u0, P0[1] + uy * u0)
            p1 = (P0[0] + ux * u1, P0[1] + uy * u1)
            pts = [p0, p1, (p1[0] + nx * d, p1[1] + ny * d), (p0[0] + nx * d, p0[1] + ny * d)]
            za, zb = z0 + e.get("z0", 0) * V, z0 + e.get("z1", z1 / V) * V
            g = prizma(pts, za, zb, view, {"okna": e.get("okna", "mala"), "rozted": 1.6, "vyska_patra": f.get("vyska_patra", 3.0)},
                       W1, W2, NAVY)
            if e.get("z0", 0) > 0.5:       # on piers
                for c in (pts[2], pts[3]):
                    q = [(c[0] - nx * .3 - ux * .2, c[1] - ny * .3 - uy * .2), (c[0] - ux * .2, c[1] - uy * .2),
                         (c[0] + ux * .2, c[1] + uy * .2), (c[0] - nx * .3 + ux * .2, c[1] - ny * .3 + uy * .2)]
                    g = prizma(q, z0, za, view, None, W1, W2, NAVY) + g
            out.append((view.near(*pts[2]), g))
    return out


def kupole(e, ox, oy, h, view):
    """Dome, sculpture or rounded roof structure: hemisphere of radius r (or a flattened one
    with `vyska`); `drat`: true draws only the wire frame (a see-through sculpture)."""
    cx, cy, r = e["x"] + ox, e["y"] + oy, e.get("r", 2.0)
    hv = e.get("vyska", r) * V
    prof = [(h + hv * math.sin(math.pi / 2 * i / 6), r * math.cos(math.pi / 2 * i / 6) + 0.05) for i in range(7)]
    if e.get("drat"):
        o = []
        n = 12
        for k in range(n):
            a = 2 * math.pi * k / n
            pts = [view.p(cx + rr * math.cos(a), cy + rr * math.sin(a), z) for z, rr in prof]
            o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{NAVY2}" stroke-width="1"/>')
        for z, rr in prof[:-1:2]:
            ring = [view.p(cx + rr * math.cos(2 * math.pi * k / 24), cy + rr * math.sin(2 * math.pi * k / 24), z) for k in range(24)]
            o.append(poly(ring, "none", NAVY2, 0.8))
        return o
    return valec(cx, cy, prof, view, W1, W2, ROOF, NAVY)


def prizma(pts, z0, z1, view, fasada, c1, c2, stroke, top=ROOF, sw=1.4, nazev=""):
    """A vertical prism with optional facade on its visible walls; runs the wall self-check."""
    o = []
    for w in G.steny(pts, view):
        A, B = w["a"], w["b"]
        o.append(poly([view.p(A[0], A[1], z0), view.p(B[0], B[1], z0), view.p(B[0], B[1], z1), view.p(A[0], A[1], z1)],
                      c1 if w["ton"] == "L" else c2, stroke, sw))
        if fasada is not None:
            s = _strana(w["n"], view)
            f = _fasada(fasada, s)
            o += dekor(A, B, z0, z1, w["n"], f, view)
    o.append(poly([view.p(x, y, z1) for x, y in G.cisty(pts)], top, stroke, sw + 0.6))
    G.kontrola_stop(pts, z0, z1, view, nazev)
    return o


def teleso(faces, view, c1, c2, top, stroke, sw=1.2):
    o = []
    for f, sp, vis, n in G.teleso(faces, view):
        if n[2] > 0.3:
            fill = top
        else:
            fill = c1 if view.ton((n[0], n[1])) == "L" else c2
        o.append(poly(sp, fill, stroke, sw))
    return o


def _obrys(o):
    if o.get("obrys"):
        return [tuple(p) for p in o["obrys"]]
    return [(o["x0"], o["y0"]), (o["x1"], o["y0"]), (o["x1"], o["y1"]), (o["x0"], o["y1"])]


def strecha_sedlo(pts, ze, hreben, view, valba, c1, c2, top, stroke):
    """Gable (sedlo) or hipped (valba) roof on a rectangle; ridge along the long side."""
    (x0, y0), (x1, y1) = (min(p[0] for p in pts), min(p[1] for p in pts)), (max(p[0] for p in pts), max(p[1] for p in pts))
    zr = ze + hreben
    if x1 - x0 >= y1 - y0:
        ym = (y0 + y1) / 2
        i = (y1 - y0) / 2 if valba else 0
        r0, r1 = (x0 + i, ym, zr), (x1 - i, ym, zr)
        faces = [[(x0, y0, ze), (x1, y0, ze), r1, r0], [(x1, y1, ze), (x0, y1, ze), r0, r1],
                 [(x0, y1, ze), (x0, y0, ze), r0], [(x1, y0, ze), (x1, y1, ze), r1],
                 [(x0, y0, ze), (x1, y0, ze), (x1, y1, ze), (x0, y1, ze)]]
    else:
        xm = (x0 + x1) / 2
        i = (x1 - x0) / 2 if valba else 0
        r0, r1 = (xm, y0 + i, zr), (xm, y1 - i, zr)
        faces = [[(x0, y1, ze), (x0, y0, ze), r0, r1], [(x1, y0, ze), (x1, y1, ze), r1, r0],
                 [(x0, y0, ze), (x1, y0, ze), r0], [(x1, y1, ze), (x0, y1, ze), r1],
                 [(x0, y0, ze), (x1, y0, ze), (x1, y1, ze), (x0, y1, ze)]]
    o = []
    for f, sp, vis, n in G.teleso(faces, view):
        if abs(n[2]) > 0.99:
            continue
        gable = abs(n[2]) < 0.05
        o.append(poly(sp, (c1 if view.ton((n[0], n[1])) == "L" else c2) if gable else top, stroke, 1.1))
    return o


def valec(cx, cy, profil, view, c1, c2, top, stroke, okna=False, n=28):
    """Cylinder or tapering tower: profil [(z, r), ...] bottom to top (z already × V)."""
    o = []
    for (za, ra), (zb, rb) in zip(profil, profil[1:]):
        ring = lambda z, r: [(cx + r * math.cos(2 * math.pi * k / n), cy + r * math.sin(2 * math.pi * k / n), z) for k in range(n)]
        A, B = ring(za, ra), ring(zb, rb)
        faces = []
        for k in range(n):
            q = [A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]]
            mx, my = (q[0][0] + q[1][0]) / 2 - cx, (q[0][1] + q[1][1]) / 2 - cy
            L = math.hypot(mx, my) or 1
            if view.vidi((mx / L, my / L)):
                faces.append((view.near(mx + cx, my + cy), q, (mx / L, my / L)))
        for _, q, nrm in sorted(faces, key=lambda t: t[0]):
            o.append(poly([view.p(*c) for c in q], c1 if view.ton(nrm) == "L" else c2, stroke, 0.6))
            if okna:
                h = q[3][2] - q[0][2]
                fl = max(1, int(h / (3.0 * V)))
                for i in range(fl):
                    t0, t1 = (i + .3) / fl, (i + .75) / fl
                    w = [tuple(q[0][j] + (q[1][j] - q[0][j]) * .25 for j in range(2)), tuple(q[0][j] + (q[1][j] - q[0][j]) * .75 for j in range(2))]
                    z0 = q[0][2] + h * t0
                    z1 = q[0][2] + h * t1
                    o.append(poly([view.p(w[0][0], w[0][1], z0), view.p(w[1][0], w[1][1], z0),
                                   view.p(w[1][0], w[1][1], z1), view.p(w[0][0], w[0][1], z1)], "#FFFFFF", stroke, 0.5))
    zt, rt = profil[-1]
    o.append(poly([view.p(cx + rt * math.cos(2 * math.pi * k / n), cy + rt * math.sin(2 * math.pi * k / n), zt) for k in range(n)],
                  top, stroke, 1.2))
    return o


def strom(x, y, view, s=1.0):
    bx, by = view.p(x, y, 0)
    tx, ty = view.p(x, y, 6.5 * s)
    r = 2.0 * s * K
    o = [f'<ellipse cx="{bx + r * 0.6:.1f}" cy="{by + r * 0.25:.1f}" rx="{r * 1.1:.1f}" ry="{r * 0.45:.1f}" fill="#D2D1CC" opacity=".7"/>',
         f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx:.1f}" y2="{by - 2.2 * s * K:.1f}" stroke="{OKOLI}" stroke-width="2"/>']
    base_y = by - 2.0 * s * K
    pts = [(bx - r, base_y - r * 0.2), (bx - r * 0.45, base_y + r * 0.3), (bx + r * 0.45, base_y + r * 0.3), (bx + r, base_y - r * 0.2)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        o.append(f'<polygon points="{x0:.1f},{y0:.1f} {x1:.1f},{y1:.1f} {tx:.1f},{ty:.1f}" fill="#DCDFD3" stroke="{OKOLI}" stroke-width="1"/>')
    return o


def auto(x, y, smer, view):
    L, W = (4.3, 1.8) if smer == "x" else (1.8, 4.3)
    body = [(x - L / 2, y - W / 2), (x + L / 2, y - W / 2), (x + L / 2, y + W / 2), (x - L / 2, y + W / 2)]
    l2, w2 = (L * .5, W * .86) if L > W else (L * .86, W * .5)
    cab = [(x - l2 / 2, y - w2 / 2), (x + l2 / 2, y - w2 / 2), (x + l2 / 2, y + w2 / 2), (x - l2 / 2, y + w2 / 2)]
    return prizma(body, 0.15, 0.8, view, None, OKOLI_F, OKOLI_F2, OKOLI, "#F4F4F2", 0.8) + \
        prizma(cab, 0.8, 1.3, view, None, OKOLI_F, OKOLI_F2, OKOLI, "#F4F4F2", 0.8)


def okoli_items(o, view, ox=0.0, oy=0.0):
    """[(near, svg)] for one surrounding mass."""
    vl = o.get("vlastni")
    c1, c2, top, st = (W1, W2, ROOF, NAVY) if vl else (OKOLI_F, OKOLI_F2, OKOLI_T, OKOLI)
    if o.get("zelena_strecha"):
        top = GREEN
    z0 = o.get("z0", 0) * V
    h = (o.get("vyska_kresby") or o.get("vyska", 10)) * V
    t = o.get("typ", "blok")
    out = []
    if t == "valec":
        cx, cy = o["cx"] + ox, o["cy"] + oy
        prof = [(z * V, r) for z, r in o.get("profil", [[0, o["r"]], [o.get("vyska", 10), o["r"]]])]
        g = valec(cx, cy, prof, view, c1, c2, top, st, okna=bool((o.get("fasada") or {}).get("okna", "zadna") != "zadna"))
        return [(view.near(cx, cy), g)]
    pts = [(x + ox, y + oy) for x, y in _obrys(o)]
    g = []
    if z0 > 0 and o.get("sloupy", True):
        cs = G.cisty(pts)
        for c in cs:
            mx = sum(p[0] for p in cs) / len(cs)
            my = sum(p[1] for p in cs) / len(cs)
            d = math.hypot(mx - c[0], my - c[1]) or 1
            q = (c[0] + (mx - c[0]) / d * 0.8, c[1] + (my - c[1]) / d * 0.8)
            col = [(q[0] - .3, q[1] - .3), (q[0] + .3, q[1] - .3), (q[0] + .3, q[1] + .3), (q[0] - .3, q[1] + .3)]
            g += prizma(col, 0, z0, view, None, c1, c2, st, c2, 0.8)
    roof_z = z0 + h
    fas = o.get("fasada") if vl or o.get("fasada") else None
    g += prizma(pts, z0, roof_z, view, fas if fas is not None else ({} if vl else None), c1, c2, st, top, 1.2,
                o.get("nazev", t))
    if t in ("sedlo", "valba"):
        g += strecha_sedlo(pts, roof_z, o.get("hreben", 4.0) * V, view, t == "valba", c1, c2, OKOLI_T if not vl else ROOF, st)
    if t == "vez" and o.get("jehlan"):
        cs = G.cisty(pts)
        cx, cy = sum(p[0] for p in cs) / len(cs), sum(p[1] for p in cs) / len(cs)
        apex = (cx, cy, roof_z + o["jehlan"] * V)
        faces = [[(a[0], a[1], roof_z), (b[0], b[1], roof_z), apex] for a, b in zip(cs, cs[1:] + cs[:1])]
        faces.append([(x, y, roof_z) for x, y in cs])
        g += teleso(faces, view, c1, c2, top, st)
    if o.get("antena"):
        cs = G.cisty(pts)
        cx, cy = sum(p[0] for p in cs) / len(cs), sum(p[1] for p in cs) / len(cs)
        for dx in (-1.5, 0, 1.5):
            a, b = view.p(cx + dx, cy, roof_z), view.p(cx + dx, cy, roof_z + 4 * V)
            g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{st}" stroke-width="1.5"/>')
    cs = G.cisty(pts)
    return [(sum(view.near(*p) for p in cs) / len(cs), g)]


def blok(b, ox, oy, limit, popisky, seed, view):
    pts = [(x + ox, y + oy) for x, y in b["obrys"]]
    h = (b.get("atika_z") or 10) * V
    f = b.get("fasada")
    items = []
    walls = G.steny(pts, view)
    for w in walls:
        A, B = w["a"], w["b"]
        items.append(poly([view.p(A[0], A[1], 0), view.p(B[0], B[1], 0), view.p(B[0], B[1], h), view.p(A[0], A[1], h)],
                          W1 if w["ton"] == "L" else W2, NAVY, 1.5))
        s = _strana(w["n"], view)
        items += dekor(A, B, 0, h, w["n"], _fasada(f, s), view, seed) if f else _parapet(A, B, h, w["n"], view)
        if f:
            nej = all(math.dist(A, B) >= math.dist(o["a"], o["b"]) - 1e-6 for o in walls if _strana(o["n"], view) == s)
            for _, g in sorted(prvky(A, B, 0, h, w["n"], _fasada(f, s), view, s, nej, w["i"]), key=lambda t: t[0]):
                items += g
    items.append(poly([view.p(x, y, h) for x, y in G.cisty(pts)], ROOF, NAVY, 2.2))
    G.kontrola_stop(pts, 0, h, view, f"blok {b.get('nazev', '')}")
    things = []
    for q in b.get("prekazky", []):
        if q.get("vyska", 1.5) <= 0:
            continue  # line on the roof (e.g. lightning conductor): counts in rovna.py, not drawn
        body = [(x + ox, y + oy) for x, y in IR.prekazka_body(q)]
        z1 = h + min(q.get("vyska", 1.5), 2.0) * 0.8
        g = prizma(body, h, z1, view, None, "#DCD8CE", "#CFCBC0", OKOLI, "#ECE9E1", 1.0, q.get("nazev", "prekážka"))
        things.append((sum(view.near(*c) for c in body) / len(body), g))
    for nst in b.get("nastavby", []):
        body = [(x + ox, y + oy) for x, y in _obrys(nst)]
        g = prizma(body, h, h + nst.get("vyska", 3.0) * V, view, nst.get("fasada") or {}, W1, W2, NAVY, ROOF, 1.3, "nástavba")
        things.append((sum(view.near(*c) for c in body) / len(body), g))
    for e in b.get("strecha_prvky", []):
        if e.get("typ", "kupole") in ("kupole", "socha"):
            things.append((view.near(e["x"] + ox, e["y"] + oy), kupole(e, ox, oy, h, view)))
    things += IR.panely(b, ox, oy, h, view, limit, sw=0.8, t=0.3)
    for _, g in sorted(things, key=lambda t: t[0]):
        items.extend(g)
    lab = None
    if popisky:
        top = min(pts, key=lambda c: view.p(c[0], c[1], h)[1])
        ax, ay = view.p(top[0], top[1], h)
        cnt = limit if limit is not None else b["panely"]
        lab = (ax, ay, f'blok {b["nazev"]} · {cnt} panelů')
    return items, lab, pts, h


def podstavec(x0, y0, x1, y1, view):
    """Model on a plinth: a white slab with a hatched section edge on its visible sides."""
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    d = 2.2
    o = []
    for w in G.steny(pts, view):
        A, B = w["a"], w["b"]
        q = [view.p(A[0], A[1], -d), view.p(B[0], B[1], -d), view.p(B[0], B[1], 0), view.p(A[0], A[1], 0)]
        o.append(poly(q, PLINTH2, NAVY, 1.4))
        L = math.dist(A, B)
        n = int(L / 1.2)
        for i in range(1, n):
            u = i / n
            p0 = view.p(A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, -d)
            p1 = view.p(A[0] + (B[0] - A[0]) * min(1, u + 0.05), A[1] + (B[1] - A[1]) * min(1, u + 0.05), 0)
            o.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{OKOLI}" stroke-width=".7"/>')
    o.append(poly([view.p(x, y, 0) for x, y in pts], PLINTH, NAVY, 1.6))
    G.kontrola_stop(pts, -d, 0, view, "podstavec")
    return o


def ulice(u, bx0, by0, bx1, by1, view):
    """Street along one side of the site bounds: carriageway, optional tram tracks, cars, trees.
    Returns (ground items, [(near, svg)] for cars and trees)."""
    s, od, w = u.get("strana", "j"), u.get("odstup", 2.0), u.get("sirka", 10.0)
    if s == "j":
        r = (bx0 - 6, by1 + od, bx1 + 6, by1 + od + w)
    elif s == "s":
        r = (bx0 - 6, by0 - od - w, bx1 + 6, by0 - od)
    elif s == "v":
        r = (bx1 + od, by0 - 6, bx1 + od + w, by1 + 6)
    else:
        r = (bx0 - od - w, by0 - 6, bx0 - od, by1 + 6)
    x0, y0, x1, y1 = r
    g = [poly([view.p(x0, y0), view.p(x1, y0), view.p(x1, y1), view.p(x0, y1)], STREET, "#C9CDD8", 1)]
    along_x = s in ("j", "s")
    if u.get("koleje"):
        for off in (-1.5, -0.1, 0.9, 2.3):
            if along_x:
                a, b = view.p(x0, (y0 + y1) / 2 + off), view.p(x1, (y0 + y1) / 2 + off)
            else:
                a, b = view.p((x0 + x1) / 2 + off, y0), view.p((x0 + x1) / 2 + off, y1)
            g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{OKOLI}" stroke-width="1"/>')
    else:
        if along_x:
            a, b = view.p(x0, (y0 + y1) / 2), view.p(x1, (y0 + y1) / 2)
        else:
            a, b = view.p((x0 + x1) / 2, y0), view.p((x0 + x1) / 2, y1)
        g.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#FFFFFF" stroke-width="3" stroke-dasharray="18 14"/>')
    obj = []
    n = int(u.get("auta", 0))
    for i in range(n):
        t = (i + 0.5) / max(n, 1)
        if along_x:
            x, y = x0 + 6 + (x1 - x0 - 12) * t, (y0 + 1.6) if s == "j" else (y1 - 1.6)
        else:
            x, y = (x0 + 1.6) if s == "v" else (x1 - 1.6), y0 + 6 + (y1 - y0 - 12) * t
        obj.append((view.near(x, y), auto(x, y, "x" if along_x else "y", view)))
    m = int(u.get("stromy", 0))
    for i in range(m):
        t = (i + 0.5) / max(m, 1)
        if along_x:
            x, y = x0 + 4 + (x1 - x0 - 8) * t, y1 - 1.0 if s == "j" else y0 + 1.0
        else:
            x, y = x1 - 1.0 if s == "v" else x0 + 1.0, y0 + 4 + (y1 - y0 - 8) * t
        obj.append((view.near(x, y), strom(x, y, view, 0.9)))
    return g, obj, r


def build(R, roz, popisky, offs=None, az=None, scena=None):
    sc = dict(R.get("scena") or {})
    sc.update(scena or {})
    view = G.View.iso(K, az=az if az is not None else sc.get("pohled", 135.0), sever_deg=sc.get("sever_deg", 0.0))
    bl = {b["nazev"]: b for b in R["bloky"]}
    if not offs:
        offs = {k: tuple(v) for k, v in (sc.get("rozlozeni") or {}).items()}
    if not offs:
        offs, ox = {}, 0.0
        for n in sorted(bl, key=lambda n: -(bl[n].get("atika_z") or 0)):
            offs[n] = (ox, 0.0)
            ox += max(p[0] for p in bl[n]["obrys"]) + 12
    groups, labs, allp = [], [], []
    for i, nm in enumerate(bl):
        b = bl[nm]
        ox, oy = offs.get(nm, (0.0, 0.0))
        it, lab, pts, h = blok(b, ox, oy, roz.get(nm) if roz else None, popisky, i, view)
        cs = G.cisty(pts)
        groups.append((sum(view.near(*p) for p in cs) / len(cs), it))
        if lab:
            labs.append(lab)
    okoli = sc.get("okoli") or []
    for o in okoli:
        groups += okoli_items(o, view)
    bx = [x + offs.get(n, (0, 0))[0] for n in bl for x, _ in bl[n]["obrys"]]
    by = [y + offs.get(n, (0, 0))[1] for n in bl for _, y in bl[n]["obrys"]]
    for o in okoli:
        if o.get("typ") == "valec":
            bx += [o["cx"] - o["r"], o["cx"] + o["r"]]
            by += [o["cy"] - o["r"], o["cy"] + o["r"]]
        else:
            bx += [p[0] for p in _obrys(o)]
            by += [p[1] for p in _obrys(o)]
    gx0, gy0, gx1, gy1 = min(bx) - 6, min(by) - 6, max(bx) + 6, max(by) + 6
    under = []
    u = sc.get("ulice")
    if u:
        g, obj, r = ulice(u, min(bx), min(by), max(bx), max(by), view)
        gx0, gy0, gx1, gy1 = min(gx0, r[0]), min(gy0, r[1]), max(gx1, r[2]), max(gy1, r[3])
        groups += obj
    else:
        g = []
    for x, y in sc.get("stromy", []):
        groups.append((view.near(x, y), strom(x, y, view)))
        gx0, gy0, gx1, gy1 = min(gx0, x - 3), min(gy0, y - 3), max(gx1, x + 3), max(gy1, y + 3)
    plinth = sc.get("podstavec") or (not okoli and not u)
    if plinth:
        if not sc.get("podstavec"):
            print("Pozn.: bez okolí a ulice kreslím model na podstavci (titulek nesmí být holá hmota bez kontextu).")
        under = podstavec(gx0, gy0, gx1, gy1, view)
    else:
        under = [poly([view.p(gx0, gy0), view.p(gx1, gy0), view.p(gx1, gy1), view.p(gx0, gy1)], GROUND, "#C9CDD8", 1)]
    under += g
    for pl in sc.get("plochy", []):
        fill = {"voda": "#DCE6F2", "trava": "#E4EBDD", "chodnik": "#EEEDE8"}.get(pl.get("typ"), GROUND)
        under.append(poly([view.p(x, y) for x, y in pl["body"]], fill, "#C9CDD8", 1))
    body = under + [i for _, gg in sorted(groups, key=lambda t: t[0]) for i in gg]
    lab_items, boxes = [], []
    for ax, ay, t in sorted(labs, key=lambda l: l[1]):
        lx, ly = ax, ay - 60
        while any(abs(lx - bx_) < (len(t) + len(bt)) * 7.2 and abs(ly - by_) < 34 for bx_, by_, bt in boxes):
            ly -= 36                      # keep callouts from covering each other
        boxes.append((lx, ly, t))
        lab_items += [f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{lx:.1f}" y2="{ly + 8:.1f}" stroke="{YEL}" stroke-width="2"/>',
                      f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="5" fill="{YEL}"/>',
                      f'<rect x="{lx - len(t) * 7.2:.1f}" y="{ly - 22:.1f}" width="{len(t) * 14.4:.1f}" height="30" fill="#F6F3EC" opacity=".9"/>',
                      f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="22" fill="{NAVY}">{t}</text>']
        allp += [(lx - len(t) * 7.2, ly - 30), (lx + len(t) * 7.2, ly)]
    for it in body:
        allp += [tuple(map(float, s.split(","))) for s in re.findall(r"(-?\d+\.?\d*,-?\d+\.?\d*)", it)]
    xs, ys = [a for a, _ in allp], [b for _, b in allp]
    m = 30
    x0, y0 = min(xs) - m, min(ys) - m
    W, H = max(xs) - min(xs) + 2 * m, max(ys) - min(ys) + 2 * m
    popis = ("Axonometrie budovy s panely na střeše" + (", s okolím" if okoli or u else ", model na podstavci"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" '
            f'role="img" aria-label="{popis}">' + "\n".join(body + lab_items) + "</svg>")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    roz = {}
    if "--rozmisteni" in a:
        roz = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in a[a.index("--rozmisteni") + 1].split(",")}
    offs = None
    if "--rozlozeni" in a:
        offs = {kv.split("=")[0]: tuple(float(v) for v in kv.split("=")[1].split(","))
                for kv in a[a.index("--rozlozeni") + 1].split(";")}
    az = float(a[a.index("--pohled") + 1]) if "--pohled" in a else None
    sc = json.load(open(a[a.index("--scena") + 1], encoding="utf-8")) if "--scena" in a else None
    R = json.load(open(a[0], encoding="utf-8"))
    open(a[1], "w", encoding="utf-8").write(build(R, roz, "--bez-popisku" not in a, offs, az, sc))
    print("Uloženo:", a[1])
