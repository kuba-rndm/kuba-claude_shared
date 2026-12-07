"""RUN THIS: shape of the production curve of each face (step 6, offer slide).

    python3 vyroba.py vysledek.json vyroba.svg
    python3 vyroba.py vysledek_rovna.json vyroba.svg      flat roofs: the `roviny` of every block
                                                          (east-west pairs, south rows), panels per block

Clear-sky shape from sun geometry only: for 21. 6., 21. 3./9. and 21. 12., the sun
falling on the plane of each used face (cosine of incidence, a simple clear-sky
attenuation, a little diffuse light). The curve shows WHEN the roof produces, in % of
the summer peak of the strongest face. It is not a yield: kWh come from PVGIS or the
technician's model and stay XY until then. Needs objekt.lat/lon.
Colours: warm scale for light and production (analytic only, as in the dodavatel
exploration); the panels in drawings stay blue.
"""
import json
import math
import sys
from datetime import date, datetime, timedelta

sys.path.insert(0, __import__("os").path.dirname(__file__))
from stin import sun, utc_offset

DAYS = [("21. 6.", 6, "#E07B00", ""), ("21. 3. a 21. 9.", 3, "#F8C46A", ""),
        ("21. 12.", 12, "#B39B72", "8 6")]
STEP_MIN = 10
DIFFUSE = 0.12      # share of diffuse light on a clear day, relative to beam (assumption)
H0, H1 = 4, 22      # hours drawn on the x axis, local time
PAPER, NAVY, MUTED, LINE = "#F6F3EC", "#253A6E", "#5B6788", "#D9DCE4"


def poa(el, az, tilt, face_az):
    """Relative plane-of-array irradiance, clear sky."""
    if el <= 0:
        return 0.0
    z = math.radians(90 - el)
    am = 1 / max(math.cos(z), 0.05)
    beam = 0.7 ** (am ** 0.678)                      # Meinel clear-sky attenuation
    t, s = math.radians(tilt), math.radians(face_az)
    cosi = (math.cos(z) * math.cos(t) +
            math.sin(z) * math.sin(t) * math.cos(math.radians(az) - s))
    return beam * max(cosi, 0) + DIFFUSE * beam * (1 + math.cos(t)) / 2


def _plochy(res):
    """[(panels, tilt, azimuth)] for a pitched roof (vysledek.json) or flat blocks (vysledek_rovna.json)."""
    if "bloky" in res:
        out = []
        for b in res["bloky"]:
            rv = b.get("roviny") or []
            n = b.get("panely_navrh", b["panely"])
            out += [(n / len(rv), t, a) for t, a in rv] if rv else []
        return out
    tilt = res["strecha"]["sklon_deg"]
    return [(sum(1 for p in f["varianty"][f["orientace"]]["panely"] if not p.get("navic")), tilt, f["azimut"])
            for f in res["plochy"] if f.get("varianty") and f["vhodnost"] == "ano"]


def curves(res):
    lat, lon = res["objekt"]["lat"], res["objekt"]["lon"]
    faces = _plochy(res)
    out = []
    for name, m, color, dash in DAYS:
        d = date(int(res["objekt"].get("rok", 2026)), m, 21)
        off = utc_offset(d)
        pts = []
        t = datetime(d.year, d.month, d.day, H0, 0)
        while t <= datetime(d.year, d.month, d.day, H1, 0):
            el, az = sun(lat, lon, t - timedelta(hours=off))
            val = 0.0
            for n, tilt, faz in faces:
                val += n * poa(el, az, tilt, faz)
            pts.append((t.hour + t.minute / 60, val))
            t += timedelta(minutes=STEP_MIN)
        out.append((name, color, dash, pts))
    peak = max(v for _, _, _, pts in out for _, v in pts) or 1
    return [(n, c, d, [(h, v / peak) for h, v in pts]) for n, c, d, pts in out]


def _dash(dash):
    return f' stroke-dasharray="{dash}"' if dash else ""


def svg(res):
    W, H, L, R, T, B = 1200, 560, 80, 80, 40, 70      # L == R: the plot sits in the middle
    cs = curves(res)
    X = lambda h: L + (h - H0) / (H1 - H0) * (W - L - R)
    Y = lambda v: H - B - v * (H - T - B)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'role="img" aria-label="Tvar výroby během dne v létě, na jaře a v zimě">',
]
    for v in (0, .25, .5, .75, 1):
        s.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W - R}" y2="{Y(v):.1f}" stroke="{LINE}" stroke-width="1"/>')
        s.append(f'<text x="{L - 12}" y="{Y(v) + 5:.1f}" text-anchor="end" font-family="IBM Plex Mono, monospace" '
                 f'font-size="15" fill="{MUTED}">{int(v * 100)} %</text>')
    for h in range(H0, H1 + 1, 2):
        s.append(f'<text x="{X(h):.1f}" y="{H - B + 28}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
                 f'font-size="15" fill="{MUTED}">{h}:00</text>')
    for name, color, dash, pts in cs:
        d = " ".join(f"{X(h):.1f},{Y(v):.1f}" for h, v in pts)
        if not dash:
            s.append(f'<polygon points="{X(pts[0][0]):.1f},{Y(0):.1f} {d} {X(pts[-1][0]):.1f},{Y(0):.1f}" '
                     f'fill="{color}" opacity=".14"/>')
        s.append(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="4" '
                 f'stroke-linejoin="round"{_dash(dash)}/>')
    x = W / 2 - (2 * 270 + 112) / 2                  # three legend items, centred
    for name, color, dash, _ in cs:
        s.append(f'<line x1="{x}" y1="{H - 18}" x2="{x + 34}" y2="{H - 18}" stroke="{color}" stroke-width="5"'
                 f'{_dash(dash)}/>')
        s.append(f'<text x="{x + 44}" y="{H - 12}" font-family="IBM Plex Mono, monospace" font-size="16" '
                 f'fill="{NAVY}">{name}</text>')
        x += 270
    s.append("</svg>")
    return "\n".join(s)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        res = json.load(open(sys.argv[1], encoding="utf-8"))
        if res["objekt"].get("lat") is None:
            sys.exit("Chybí objekt.lat/lon: tvar výroby nejde spočítat.")
        open(sys.argv[2], "w", encoding="utf-8").write(svg(res))
        print(f"Křivka uložena: {sys.argv[2]}")
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
