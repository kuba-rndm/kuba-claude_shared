"""RUN THIS: the "kdo jsme" illustration, a house with the whole klient z FVE system, Výkres style.

    python3 ekosystem.py out.svg [--bez-popisku]

Generic scene (never a customer's building): family house with panels, battery and wallbox; a
company hall with a flat roof full of panels and chargers on the parking; a smaller building
without panels that gets the hall's surplus (sharing); all connected to one distribution grid
line in front. Panels blue, technology yellow, underground connections dashed yellow, no poles
or crossarms (no religious-looking shapes). Transparent; png.py makes the PNG.
"""
import math
import sys

NAVY, NAVY2, YEL, YTINT, WALL1, WALL2, ROOF, GREY, MUTED = (
    "#253A6E", "#4A5E92", "#F89D0E", "#FDE6C2", "#E9EAF0", "#D8DCE7", "#F7F6F2", "#8A90A0", "#5B6788")
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
K = 18


OFF = [0.0, 0.0]          # translation for the object being drawn (rd() is built at the origin)


def P(x, y, z):
    x, y = x + OFF[0], y + OFF[1]
    return ((x - y) * C * K, ((x + y) * S - z) * K)


def at(dx, dy):
    OFF[0], OFF[1] = dx, dy


def poly(pts, fill, stroke=NAVY, sw=2.5, extra=""):
    return (f'<polygon points="{" ".join("%.1f,%.1f" % P(*p) for p in pts)}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linejoin="round"{extra}/>')


def line(pts, stroke, sw=2.5, extra=""):
    return (f'<polyline points="{" ".join("%.1f,%.1f" % P(*p) for p in pts)}" fill="none" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def box(x0, y0, z0, x1, y1, z1, top, s1, s2, stroke=NAVY, sw=2):
    return [poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], s1, stroke, sw),
            poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], s2, stroke, sw),
            poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top, stroke, sw)]


def gp(d, k=26):
    """Point on the grid line x + y = k at screen position d = x - y."""
    return ((k + d) / 2, (k - d) / 2, 0)


def rd(o, dash):  # noqa: C901
    """Family house with panels, inverter and battery inside, wallbox and car."""
    o.append(poly([(0, 8, 0), (10, 8, 0), (10, 8, 5), (0, 8, 5)], WALL1))
    o.append(poly([(10, 0, 0), (10, 8, 0), (10, 8, 5), (10, 4, 8), (10, 0, 5)], WALL2))
    for x0 in (5.6, 7.6):
        o.append(poly([(x0, 8, 2.0), (x0 + 1.2, 8, 2.0), (x0 + 1.2, 8, 3.6), (x0, 8, 3.6)], "#FFFFFF", NAVY, 1.8))
    o.append(poly([(10, 1.2, 0), (10, 2.4, 0), (10, 2.4, 2.6), (10, 1.2, 2.6)], "#FFFFFF", NAVY, 1.8))
    o.append(poly([(10, 2.8, 2.6), (10, 3.8, 2.6), (10, 3.8, 3.8), (10, 2.8, 3.8)], "#FFFFFF", NAVY, 1.8))
    o.append(poly([(0.8, 8, 0.3), (4.8, 8, 0.3), (4.8, 8, 3.6), (0.8, 8, 3.6)], "none", YEL, 2.5, dash))
    o.append(poly([(1.3, 8, 1.9), (2.5, 8, 1.9), (2.5, 8, 3.1), (1.3, 8, 3.1)], YTINT, YEL, 2.5))
    for i in range(3):
        z0 = 0.6 + i * 0.9
        o.append(poly([(3.0, 8, z0), (4.3, 8, z0), (4.3, 8, z0 + 0.75), (3.0, 8, z0 + 0.75)], YTINT, YEL, 2.5))
    o.append(line([(1.9, 8, 3.1), (1.9, 8, 5.0)], YEL, 2, dash))
    o.append(poly([(0, 0, 5), (10, 0, 5), (10, 4, 8), (0, 4, 8)], "#ECEAE3", NAVY, 3))
    o.append(poly([(0, 4, 8), (10, 4, 8), (10, 8, 5), (0, 8, 5)], ROOF, NAVY, 3))
    for c in range(5):
        for r in range(2):
            x0, x1 = 0.9 + c * 1.66, 0.9 + c * 1.66 + 1.56
            t0, t1 = 0.10 + r * 0.42, 0.10 + r * 0.42 + 0.39
            pt = lambda x, t: (x, 4 + 4 * t, 8 - 3 * t + 0.08)
            o.append(poly([pt(x0, t0), pt(x1, t0), pt(x1, t1), pt(x0, t1)], NAVY if r else NAVY2, "#FFFFFF", 1.6))
    # wallbox on the front wall at the left corner, car parked on the left side of the house
    o.append(poly([(0.1, 8, 1.2), (0.6, 8, 1.2), (0.6, 8, 2.2), (0.1, 8, 2.2)], YEL, NAVY, 1.8))
    car(o, -3.8, 9.0)
    a, b, c, d = P(0.35, 8.05, 1.2), P(0.2, 9.2, 0.1), P(-1.0, 9.8, 0.3), P(-1.8, 10.6, 0.8)
    o.append(f'<path d="M{a[0]:.1f},{a[1]:.1f} C{b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}" '
             f'fill="none" stroke="{YEL}" stroke-width="3.5" stroke-linecap="round"/>')

def pripojka(o):
    """Grid connection pillar on the upper right side of the house (drawn after the house)."""
    o += box(10.6, 0.3, 0, 11.4, 0.9, 1.5, "#FCD9A0", YEL, "#E58A00", stroke=NAVY, sw=1.8)

def car(o, x0, y0, along="y"):
    if along == "y":
        x1, y1 = x0 + 2.0, y0 + 4.6
        o += box(x0, y0, 0.25, x1, y1, 1.0, "#FFFFFF", "#F1F2F6", "#E3E6EE", sw=2)
        o += box(x0 + 0.25, y0 + 1.2, 1.0, x1 - 0.25, y1 - 1.3, 1.55, "#DDE2EE", "#C9D1E3", "#B9C3DA", sw=2)
        for wy in (y0 + 0.9, y1 - 0.9):
            o.append(poly([(x1 + 0.01, wy - 0.4, 0), (x1 + 0.01, wy + 0.4, 0), (x1 + 0.01, wy + 0.4, 0.5), (x1 + 0.01, wy - 0.4, 0.5)], NAVY, NAVY, 1))


def hala(o, dash, X0=14, Y0=-20, X1=30, Y1=-8, Hh=6):
    """Company hall: flat roof full of panels, parking with chargers in front."""
    o.append(poly([(X0, Y1, 0), (X1, Y1, 0), (X1, Y1, Hh), (X0, Y1, Hh)], WALL1))
    o.append(poly([(X1, Y0, 0), (X1, Y1, 0), (X1, Y1, Hh), (X1, Y0, Hh)], WALL2))
    for k in range(4):
        x = X0 + 1.5 + k * 3.6
        o.append(poly([(x, Y1, 3.4), (x + 2.4, Y1, 3.4), (x + 2.4, Y1, 4.6), (x, Y1, 4.6)], "#FFFFFF", NAVY, 1.6))
    o.append(poly([(X1, Y0 + 2, 0), (X1, Y0 + 6, 0), (X1, Y0 + 6, 4.2), (X1, Y0 + 2, 4.2)], "#FFFFFF", NAVY, 1.8))
    o.append(poly([(X0, Y0, Hh), (X1, Y0, Hh), (X1, Y1, Hh), (X0, Y1, Hh)], ROOF, NAVY, 3))
    y = Y0 + 1.0
    while y + 1.0 <= Y1 - 0.8:
        x = X0 + 0.9
        while x + 1.7 <= X1 - 0.8:
            o.append(poly([(x, y, Hh + 0.1), (x + 1.7, y, Hh + 0.1), (x + 1.7, y + 1.0, Hh + 0.35), (x, y + 1.0, Hh + 0.35)],
                          NAVY, "#FFFFFF", 1.4))
            x += 1.82
        y += 1.45
    # inverter room inside (dashed yellow) and chargers along the front wall
    o.append(poly([(X0 + 0.8, Y1, 0.4), (X0 + 3.6, Y1, 0.4), (X0 + 3.6, Y1, 2.8), (X0 + 0.8, Y1, 2.8)], YTINT, YEL, 2.5, dash))
    for k in range(3):
        cx = X0 + 6.0 + k * 3.4
        o += box(cx, Y1 + 0.4, 0, cx + 0.5, Y1 + 0.8, 1.6, "#FCD9A0", YEL, "#E58A00", stroke=NAVY, sw=1.6)
    for k, cx in enumerate((X0 + 5.6, X0 + 9.0)):
        car(o, cx, Y1 + 1.6)
        o.append(line([(cx + 0.65, Y1 + 0.8, 1.2), (cx + 0.9, Y1 + 1.4, 0.5), (cx + 1.0, Y1 + 1.8, 0.8)], YEL, 3))


def soused(o, X0=36, Y0=-28, X1=43, Y1=-21, Hh=4):
    """Smaller building without panels that gets shared electricity."""
    o.append(poly([(X0, Y1, 0), (X1, Y1, 0), (X1, Y1, Hh), (X0, Y1, Hh)], WALL1))
    o.append(poly([(X1, Y0, 0), (X1, Y1, 0), (X1, Y1, Hh), (X1, Y0, Hh + 1.2)], WALL2))
    o.append(poly([(X0, Y0, Hh + 1.2), (X1, Y0, Hh + 1.2), (X1, Y1, Hh), (X0, Y1, Hh)], ROOF, NAVY, 3))
    for k in range(2):
        x = X0 + 1.2 + k * 3.0
        o.append(poly([(x, Y1, 1.6), (x + 1.6, Y1, 1.6), (x + 1.6, Y1, 2.9), (x, Y1, 2.9)], "#FFFFFF", NAVY, 1.6))
    o.append(poly([(X1, Y0 + 2.6, 0), (X1, Y0 + 4.2, 0), (X1, Y0 + 4.2, 2.4), (X1, Y0 + 2.6, 2.4)], "#FFFFFF", NAVY, 1.6))


def build(popisky=True):
    """Grid runs diagonally from bottom left to top right (line x = GX). Family house behind the
    line, up and away from the slide text; company side in front of and lower than the line: the
    hall shares its surplus with a smaller building without PV (arrow alongside the grid)."""
    o = []
    dash = ' stroke-dasharray="10 8"'
    GX = 16
    RD = (0, -12)                       # family house offset (up, away from the slide text)
    B = (0, 5)                          # company side offset (down)
    SX = GX                             # sharing arrow runs on the grid
    at(0, 0)
    o.append(line([(GX, 36, 0), (GX, -32, 0)], "#B9C0D0", 9))
    o.append(line([(GX, 36, 0), (GX, -32, 0)], NAVY, 2.5))
    o.append(line([(11 + RD[0], 0.6 + RD[1], 0), (11 + RD[0], -11 + RD[1], 0), (GX, -11 + RD[1], 0)], YEL, 4, dash))   # L: up from the pillar, then to the grid
    at(*RD)
    rd(o, dash)
    pripojka(o)
    at(0, 0)
    o.append(line([(22, -10 + B[1], 0), (GX, -10 + B[1], 0)], YEL, 4, dash))
    o.append(line([(24, 11.5 + B[1], 0), (SX, 11.5 + B[1], 0)], YEL, 4, dash))
    s0, s1 = (SX, -10 + B[1], 0), (SX, 11.5 + B[1], 0)
    o.append(line([s0, s1], YEL, 7))
    hx, hy = P(*s1)
    ang = math.atan2(P(*s1)[1] - P(*s0)[1], P(*s1)[0] - P(*s0)[0])
    tip = [(0, 0), (-18, -8), (-18, 8)]
    pts = " ".join(f"{hx + a * math.cos(ang) - b * math.sin(ang):.1f},{hy + a * math.sin(ang) + b * math.cos(ang):.1f}" for a, b in tip)
    o.append(f'<polygon points="{pts}" fill="{YEL}"/>')
    hala(o, dash, X0=22, Y0=-16 + B[1], X1=38, Y1=-4 + B[1])
    soused(o, X0=24, Y0=8 + B[1], X1=31, Y1=15 + B[1])
    labels = []
    if popisky:
        fs = 30
        SC = K / 46

        def call(anchor, dx, dy, text, end=False, off=(0, 0)):
            at(*off)
            ax, ay = P(*anchor)
            at(0, 0)
            tx, ty = ax + dx * SC, ay + dy * SC
            w = len(text) * fs * 0.61 + 30
            bx = tx - w + 12 if end else tx - 12
            labels.extend([f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{NAVY}" stroke-width="1.2"/>',
                           f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="{YEL}" stroke="{NAVY}" stroke-width="2"/>',
                           f'<rect x="{bx:.1f}" y="{ty - fs * 1.05:.1f}" width="{w:.1f}" height="{fs * 1.45:.1f}" fill="#F6F3EC" opacity=".94"/>',
                           f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{"end" if end else "start"}" font-family="IBM Plex Mono, monospace" '
                           f'font-size="{fs}" font-weight="500" fill="{NAVY}">{text}</text>'])
        call((3.2, 4.9, 7.5), -80, -170, "panely", end=True, off=RD)
        call((1.9, 8, 2.6), -330, -230, "střídač a baterie", end=True, off=RD)
        call((0.35, 8, 1.7), -260, 330, "nabíjení auta", end=True, off=RD)
        call((33, -10, 6.3), 160, -300, "panely na hale", off=B)
        call((28.25, -3.4, 1.6), 260, 300, "nabíječky na parkovišti", off=B)
        call((SX, 2, 0), -360, 120, "sdílení přebytků", end=True, off=B)
        call((27.5, 15, 1.5), 120, 260, "budova bez FVE", off=B)
        call((GX, 33, 0), 40, 110, "distribuční síť")
    at(0, 0)
    pts = [P(*q) for q in [(GX, 36, 0), (GX, -32, 0)]]
    at(*B)
    pts += [P(*q) for q in [(24, 15, 0), (31, 8, 5.2), (22, -16, 6.4), (38, -16, 6.4), (38, -4, 0), (31, 2.2, 0)]]
    at(*RD)
    pts += [P(*q) for q in [(0, 0, 8), (10, 0, 5), (0, 8, 0), (-3.8, 13.6, 0), (11.4, 0.3, 1.5)]]
    at(0, 0)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, y0 = min(xs) - 430, min(ys) - 110
    W, H = max(xs) - min(xs) + 430 + 260, max(ys) - min(ys) + 110 + 100
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" '
            f'role="img" aria-label="Firemní hala s panely a nabíječkami sdílí přebytky do budovy bez FVE, rodinný dům s panely, '
            f'baterií a nabíjením auta, všechno připojené k distribuční síti">'
            + "\n".join(o + labels) + "</svg>")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    open(a[0], "w", encoding="utf-8").write(build("--bez-popisku" not in a))
    print("Uloženo:", a[0])
