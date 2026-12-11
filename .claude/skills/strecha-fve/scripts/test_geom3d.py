"""RUN THIS after any change to geom3d.py or a drawing script:  python3 test_geom3d.py
Exit code 1 and a list of failures when something is wrong."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom3d as G  # noqa: E402

FAIL = []


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)


def strany(pts, view):
    """Compass sides of the visible walls (s, v, j, z) for an axis-aligned outline, north up."""
    out = set()
    for w in G.steny(pts, view):
        nx, ny = w["n"]
        if ny < -0.5:
            out.add("s")
        elif ny > 0.5:
            out.add("j")
        elif nx > 0.5:
            out.add("v")
        elif nx < -0.5:
            out.add("z")
    return out


KVADR = [(0, 0), (12, 0), (12, 8), (0, 8)]                       # clockwise on screen (y down)
L_TVAR = [(0, 0), (6, 0), (6, 4), (10, 4), (10, 10), (0, 10)]    # notch at the north-east


def obe_vinuti(pts):
    return [pts, list(reversed(pts))]


SZ, JV, JZ = G.View(az=315), G.View(az=135), G.View(az=225)

for p in obe_vinuti(KVADR):
    ok(strany(p, SZ) == {"s", "z"}, f"kvádr od SZ: čekám s+z, mám {strany(p, SZ)}")
    ok(strany(p, JV) == {"j", "v"}, f"kvádr od JV: čekám j+v, mám {strany(p, JV)}")
    ok(strany(p, JZ) == {"j", "z"}, f"kvádr od JZ: čekám j+z, mám {strany(p, JZ)}")
    ok(len(G.steny(p, SZ)) == 2, "kvádr od SZ: přesně dvě stěny")

for p in obe_vinuti(L_TVAR):
    vis = G.steny(p, SZ)
    ok(len(vis) == 3, f"L od SZ: čekám 3 viditelné stěny (sever, vnitřní sever, západ), mám {len(vis)}")
    ok(strany(p, SZ) == {"s", "z"}, f"L od SZ: jen severní a západní stěny, mám {strany(p, SZ)}")
    ok(strany(p, JV) == {"j", "v"}, f"L od JV: jen jižní a východní stěny, mám {strany(p, JV)}")

# VZT box turned 38°: exactly two front walls from any oblique view
a = math.radians(38)
ctv = [(math.cos(a) * x - math.sin(a) * y + 5, math.sin(a) * x + math.cos(a) * y + 5)
       for x, y in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
for v in (SZ, JV, JZ, G.View(az=45)):
    for p in obe_vinuti(ctv):
        ok(len(G.steny(p, v)) == 2, f"natočená VZT od {v.az:.0f}°: čekám 2 stěny, mám {len(G.steny(p, v))}")

# north not up: a box drawn with sever_deg 90 (north to the right) seen from the north-west
ok(len(G.steny(KVADR, G.View(az=315, sever_deg=90))) == 2, "sever_deg 90: dvě stěny")
nv = {w["n"] for w in G.steny(KVADR, G.View(az=315, sever_deg=90))}
ok((1.0, 0.0) in {(round(x, 3), round(y, 3)) for x, y in nv}, "sever_deg 90: viditelná stěna k severu = k +x")

# convex solids: a cube shows exactly three faces (two walls and the top) from above
kost = [[(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
        [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
        [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)]]
for v in (SZ, JV, G.View.iso()):
    vis = [f for f, _, s, _ in G.teleso(kost, v) if s]
    ok(len(vis) == 3, f"krychle od {v.az:.0f}°: čekám 3 viditelné plochy, mám {len(vis)}")
    ok(any(all(p[2] == 1 for p in f) for f in vis), "krychle: horní plocha musí být vidět")

# the self-check passes on correct geometry and catches flipped normals
for v in (SZ, JV, G.View.iso()):
    for p in obe_vinuti(KVADR) + obe_vinuti(L_TVAR) + obe_vinuti(ctv):
        e = G.kontrola(p, 0, 10, v)
        ok(not e, f"kontrola hlásí chybu na správném tvaru od {v.az:.0f}°: {e[:1]}")

_orig = G.normaly
G.normaly = lambda pts: [(-x, -y) for x, y in _orig(pts)]     # simulate the old sign bug
ok(bool(G.kontrola(KVADR, 0, 10, SZ)), "kontrola nepoznala obrácené normály (kvádr)")
ok(bool(G.kontrola(L_TVAR, 0, 10, SZ)), "kontrola nepoznala obrácené normály (L)")
G.normaly = _orig

# drawing scripts use the helper and pass the self-check on an L block with technology
try:
    import fasady_rovna as FR
    import izometrie_rovna as IR
    blok = {"nazev": "T", "atika_z": 12, "obrys": [list(q) for q in L_TVAR], "smer_rad": "y", "typ": "vz",
            "jednotka": 2, "dvojice": [[1, 1, 2.3, 1.8]], "panely": 2,
            "prekazky": [{"x0": 1, "y0": 6, "x1": 3, "y1": 8, "vyska": 1.5}]}
    R = {"bloky": [blok]}
    for az in (135, 315, 225, 45):
        IR.build(R, {}, 0.35, True, az=az)
        FR.build(R, {}, True, az=az)
except SystemExit as exc:
    FAIL.append(f"kreslicí skript zastavil kontrolu: {exc}")

if FAIL:
    print("SELHALO:\n  " + "\n  ".join(FAIL))
    sys.exit(1)
print("OK: geom3d (kvádr, L, natočená VZT, sever_deg, kontrola, izometrie_rovna, fasady_rovna)")
