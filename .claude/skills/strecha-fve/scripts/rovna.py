"""RUN THIS: flat roofs (bytové domy, haly) with an east-west ballast system, step 3 and 4.

    python3 rovna.py rovna.json vysledek_rovna.json svg_dir [--rozmisteni III=20,I=40,IV=42]
                     [--volba III=vz-y,I=vz-y,IV=vz-y] [--potvrzeni potvrzeni.json]

With --rozmisteni it also writes blok_<X>_navrh.svg with only the proposed panels, and
blok_<X>_navrh_sirka.svg (turned to landscape when taller than wide, for the card).
--volba sets the layout per block (from the confirmed plan); otherwise the north rule picks it.
--potvrzeni takes the saved plan confirmation (`potvrzeni/plan` written to a JSON file) and replaces
both: `rozlozeni` sets the layout, `panely` trims each block, `rozmisteni` (cells [x, y, w, h, n] per
block from a hand edit) replaces the computed layout, `panel.wp` sets the panel power. Every block in
vysledek_rovna.json then has `potvrzeno` and `rucne`; run this before any drawing, card, deck or visual.

Two layouts on a flat roof (technik klienta, klient z FVE):
- vz (východ-západ): a "stříška" of two panels back to back, each tilted 10 to 15°, one facing east
  (jihovýchod, severovýchod), the other west. The ridge runs north-south. Dense, low, even output.
- jih: single panels tilted 10 to 15° facing south (jihovýchod, jihozápad), rows run east-west,
  rows spaced so they do not shade each other in winter. Fewer panels, more kWh per panel.
Which one fits depends on the building's orientation and the roof proportions: the tool computes
both on both axes (vz-x, vz-y, jih-x, jih-y), recommends one by the north rule and the plan lets
the technician switch before confirming. Without `sever_deg` nothing is recommended: the plan says
the direction is unknown and someone must pick it.

rovna.json:
{"objekt": {"nazev": "...", "lat": 50.07, "lon": 14.46, "presnost": "..."},
 "panel": {"typ": "AIKO-A485-MCE54Mb", "d": 1.762, "s": 1.134, "wp": 485},
 "system": {"nazev": "východ-západ 10° (orientačně)", "sklon_deg": 10, "hreben_mezera": 0.10,
            "ulicka": 0.40, "mezera": 0.02,
            "zdroj": "orientační hustota; rozteče, zatížení a ballast spočítá K2 Base"},
 "bloky": [{"nazev": "III", "popis": "...", "atika_z": 21.0,
            "obrys": [[x, y], ...],           metres, inside face of the parapet, y down
            "odstup_atika": 1.0,              edge zone from the parapet, m
            "odstup_prekazka": 0.6,           around technical equipment, m
            "prekazky": [{"nazev": "VZT", "x0":, "y0":, "x1":, "y1":, "vyska": 1.5,
                          "rotace_deg": 38}],   optional: turned around its centre; or "obrys": [[x, y], ...];
                                              "typ": "nezname" = unknown grey object (dashed, K ověření)
            "vyrazeno": [{"x0":, ..., "duvod": "terasa, veřejný provoz"}],   left out on purpose, hatched
            "sklon_deg": 2,                   roof slope: checked against the ballast system
            "fasada": {...}, "nastavby": [...]   drawing only, passed through (fasady_rovna.py)
            "sever_deg": 0,                   north in the drawing: clockwise angle from drawing-up to the
                                              north arrow (read it from the sheet's arrow or satellite)
            "rozlozeni": "vz-y"}],            optional fixed layout; otherwise north rule / --volba
 "scena": {...}}                      drawing only (surroundings, view, site layout), passed through
 "system": {..., "jih": {"sklon_deg": 15, "vyska_slunce_deg": 15}}   south rows: tilt and the sun
            height that must clear the row in front (orientačně, K2 Base / supplier decides)

Every number that does not come from the drawing is orientačně and goes to `k_overeni`:
the edge zone, the aisles and the row pitch depend on the mounting system and wind load
(K2 Base or the supplier's calculation decides). Output: panels per block, kWp, free
area, and one SVG per block (top view, navy panels, grey equipment, dashed zones).
"""
import json
import math
import os
import sys

try:
    from shapely.geometry import Polygon, box
    from shapely.ops import unary_union
except ImportError:
    sys.exit("Chybí shapely: pip install shapely --break-system-packages")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from izometrie_rovna import prekazka_body  # noqa: E402

NAVY, NAVY2, GREY, GREY_FILL, MUTED, LINE = "#253A6E", "#4A5E92", "#8A90A0", "#ECE9E1", "#5B6788", "#D9DCE4"
VOLBA = {}          # block -> layout key from --volba (the confirmed plan)


def rozmery(pan, sysm, typ):
    """Depth of one row unit (across the row) and the row pitch for a layout type."""
    if typ == "jih":
        j = sysm.get("jih", {})
        t = math.radians(j.get("sklon_deg", 15))
        depth = pan["s"] * math.cos(t)
        gap = pan["s"] * math.sin(t) / math.tan(math.radians(j.get("vyska_slunce_deg", 15)))
        return depth, depth + gap
    t = math.radians(sysm.get("sklon_deg", 10))
    depth = 2 * pan["s"] * math.cos(t) + sysm.get("hreben_mezera", 0.10)
    return depth, depth + sysm.get("ulicka", 0.40)


def pack(free, pan, sysm, along, typ="vz"):
    """Best of several row offsets: rows start at the edge zone, then shifted in 0,2 m steps."""
    pitch = rozmery(pan, sysm, typ)[1]
    best = []
    k = 0
    while k * 0.2 < pitch:
        cand = _pack(free, pan, sysm, along, k * 0.2, typ)
        if len(cand) > len(best):
            best = cand
        k += 1
    return best


def _pack(free, pan, sysm, along, off, typ="vz"):
    """Rows laid across the free area: vz = east and west panel back to back, jih = single panels."""
    d = pan["d"]
    depth, pitch = rozmery(pan, sysm, typ)
    step = d + sysm.get("mezera", 0.02)
    minx, miny, maxx, maxy = free.bounds
    out = []
    if along == "x":           # rows run along x, the double-row depth is along y
        y = miny + off
        while y + depth <= maxy + 1e-9:
            x = minx
            while x + d <= maxx + 1e-9:
                cell = box(x, y, x + d, y + depth)
                if free.contains(cell):
                    out.append((x, y, d, depth))
                    x += step
                else:
                    x += 0.1
            y += pitch
    else:
        x = minx + off
        while x + depth <= maxx + 1e-9:
            y = miny
            while y + d <= maxy + 1e-9:
                cell = box(x, y, x + depth, y + d)
                if free.contains(cell):
                    out.append((x, y, depth, d))
                    y += step
                else:
                    y += 0.1
            x += pitch
    return out          # vz: each item = one east + one west panel; jih: one panel


def az(sever, smer):
    """Azimuth (from north, clockwise) of a drawing direction: +x right, -x, +y down, -y up."""
    base = {"-y": 0, "+x": 90, "+y": 180, "-x": 270}[smer]
    return (base - sever) % 360


def odchylka(a, cil):
    return abs((a - cil + 180) % 360 - 180)


def popis_rozlozeni(key):
    typ, osa = key.split("-")
    return ("východ-západ" if typ == "vz" else "jih") + (", řady podél " + osa)


def blok(b, pan, sysm):
    roof = Polygon(b["obrys"])
    inner = roof.buffer(-b.get("odstup_atika", 1.0), join_style=2)
    obst = [Polygon(prekazka_body(o)) for o in b.get("prekazky", []) + b.get("nastavby", []) + b.get("vyrazeno", [])]
    obst += [Polygon([(e["x"] + e.get("r", 2.0) * math.cos(k * math.pi / 12), e["y"] + e.get("r", 2.0) * math.sin(k * math.pi / 12))
                      for k in range(24)]) for e in b.get("strecha_prvky", [])]     # domes, sculptures
    blocked = unary_union([o.buffer(b.get("odstup_prekazka", 0.6), join_style=2) for o in obst]) if obst else None
    free = inner.difference(blocked) if blocked is not None else inner
    sever = b.get("sever_deg")
    var = {}
    for typ in ("vz", "jih"):
        for osa in ("x", "y"):
            units = pack(free, pan, sysm, osa, typ)
            per = 2 if typ == "vz" else 1
            faces = ("+y", "-y") if osa == "x" else ("+x", "-x")
            v = {"typ": typ, "smer_rad": osa, "dvojice": units, "jednotka": per, "panely": per * len(units),
                 "kwp": round(per * len(units) * pan["wp"] / 1000, 2), "popis": popis_rozlozeni(f"{typ}-{osa}")}
            if sever is not None:
                azs = [az(sever, f) for f in faces]
                if typ == "vz":
                    v["roviny"] = [[sysm.get("sklon_deg", 10), round(a)] for a in azs]
                    v["odchylka"] = round(min(odchylka(azs[0], 90), odchylka(azs[0], 270)))
                else:
                    f = min(faces, key=lambda f: odchylka(az(sever, f), 180))
                    v["k_jihu"] = f
                    v["roviny"] = [[sysm.get("jih", {}).get("sklon_deg", 15), round(az(sever, f))]]
                    v["odchylka"] = round(odchylka(az(sever, f), 180))
            if typ == "jih" and v.get("odchylka", 0) > 45:
                continue                     # rows that would face east or west are not a south layout
            var[f"{typ}-{osa}"] = v
    if sever is not None:
        typ0 = b.get("typ", sysm.get("typ_vychozi", "vz"))
        doporuceno = min((k for k in var if k.startswith(typ0)), key=lambda k: (var[k]["odchylka"], -var[k]["panely"]))
    else:
        doporuceno = None
    key = b.get("rozlozeni") or VOLBA.get(b["nazev"]) or doporuceno or max(
        (k for k in var if k.startswith("vz")), key=lambda k: var[k]["panely"])
    ch = var[key]
    n = ch["panely"]
    return {"nazev": b["nazev"], "popis": b.get("popis", ""), "atika_z": b.get("atika_z"),
            "plocha_m2": round(roof.area, 1), "volna_m2": round(free.area, 1),
            "rozlozeni": key, "doporuceno": doporuceno, "sever_deg": sever,
            "typ": ch["typ"], "smer_rad": ch["smer_rad"], "jednotka": ch["jednotka"], "dvojice": ch["dvojice"],
            "k_jihu": ch.get("k_jihu"), "roviny": ch.get("roviny"),
            "panely": n, "kwp": ch["kwp"],
            "varianty": {k: v["panely"] for k, v in var.items()},
            "rozlozeni_varianty": var,
            "obrys": b["obrys"], "prekazky": b.get("prekazky", []),
            "zona": [list(p) for p in inner.exterior.coords] if not inner.is_empty else [],
            **{k: b[k] for k in ("fasada", "nastavby", "strecha_prvky", "vyrazeno", "sklon_deg", "atika_vyska", "stin_okoli") if k in b}}


def kontroly(r, b, sysm):
    """Roof checks that go to K ověření: slope for ballast, field longer than the system's max
    block, unknown objects, excluded areas. Limits from the K2 rules in assets/k2."""
    out = []
    sk = b.get("sklon_deg")
    if sk is not None and r["typ"] == "vz" and sk > 3:
        out.append(f"Blok {r['nazev']}: sklon střechy {sk}°. D-Dome bez kotvení jen do 3°, se zátěží do 5° (návod K2); "
                   + ("nad 5° tento systém nejde, jiný systém nebo kotvení." if sk > 5 else "ověřit podle výpočtu K2 Base."))
    if r["dvojice"]:
        xs = [x for x, _, w, _ in r["dvojice"]] + [x + w for x, _, w, _ in r["dvojice"]]
        ys = [y for _, y, _, d in r["dvojice"]] + [y + d for _, y, _, d in r["dvojice"]]
        lim = 16.0 if r["typ"] == "vz" else 15.0
        dx, dy = max(xs) - min(xs), max(ys) - min(ys)
        if max(dx, dy) > lim:
            nx, ny = math.ceil(dx / lim), math.ceil(dy / lim)
            out.append(f"Blok {r['nazev']}: pole {dx:.1f} × {dy:.1f} m je větší než max. blok systému {lim:.0f} × {lim:.0f} m, "
                       f"potřebuje dilatace, zhruba {nx} × {ny} polí (přesné dělení K2 Base).")
    for q in b.get("prekazky", []):
        if q.get("typ") == "nezname":
            out.append(f"Blok {r['nazev']}: neznámý objekt na střeše ({q.get('nazev', 'šedá plocha')}), co to je a jak je vysoký, ověřit na místě.")
    for q in b.get("vyrazeno", []):
        out.append(f"Blok {r['nazev']}: plocha vyřazena ({q.get('duvod', 'bez důvodu')}), potvrdit se zákazníkem.")
    return out


def navrh(r, n):
    """Copy of a block result limited to n panels (whole east-west pairs, first rows first)."""
    key = (lambda q: (q[1], q[0])) if r["smer_rad"] == "x" else (lambda q: (q[0], q[1]))
    per = r.get("jednotka", 2)
    pairs = sorted(r["dvojice"], key=key)[: n // per]
    out = dict(r, dvojice=pairs, panely=per * len(pairs))
    out["kwp"] = round(out["panely"] * r["kwp"] / r["panely"], 2) if r["panely"] else 0
    return out


def potvrdit(r, potv, pan):
    """Apply the saved plan confirmation (`potvrzeni/plan` as JSON) to one block result.
    rozmisteni[block] = cells [x, y, w, h, n] from the plan editor (hand-edited layout) replaces the
    computed units; otherwise panely[block] trims the computed layout like --rozmisteni does."""
    cells = (potv.get("rozmisteni") or {}).get(r["nazev"])
    if cells:
        units = [tuple(c[:4]) for c in cells]
        n = sum(int(c[4]) if len(c) > 4 else r.get("jednotka", 2) for c in cells)
        out = dict(r, dvojice=units, panely=n, kwp=round(n * pan["wp"] / 1000, 2), rucne=True)
    else:
        n = (potv.get("panely") or {}).get(r["nazev"])
        out = navrh(r, int(n)) if n is not None and int(n) < r["panely"] else dict(r)
        out["kwp"] = round(out["panely"] * pan["wp"] / 1000, 2)
        out["rucne"] = False
    out["potvrzeno"] = True
    return out


def na_sirku(r):
    """Copy of a block result turned 90° counter-clockwise when it is taller than wide (landscape
    pages in the card). Geometry, layout direction and the north arrow turn with it; text stays level."""
    xs = [p[0] for p in r["obrys"]]
    ys = [p[1] for p in r["obrys"]]
    if max(ys) - min(ys) <= max(xs) - min(xs):
        return r
    X = max(xs)
    pt = lambda p: [p[1], X - p[0]]
    out = dict(r, obrys=[pt(p) for p in r["obrys"]], zona=[pt(p) for p in r.get("zona", [])],
               prekazky=[dict(q, x0=q["y0"], x1=q["y1"], y0=X - q["x1"], y1=X - q["x0"],
                              **({"obrys": [pt(p) for p in q["obrys"]]} if q.get("obrys") else {}))
                         for q in r.get("prekazky", [])],
               dvojice=[(y, X - x - w, h, w) for x, y, w, h in r["dvojice"]],
               smer_rad={"x": "y", "y": "x"}[r["smer_rad"]], otoceno=True)
    if r.get("k_jihu"):
        out["k_jihu"] = {"+x": "-y", "-x": "+y", "+y": "+x", "-y": "-x"}[r["k_jihu"]]
    if r.get("sever_deg") is not None:
        out["sever_deg"] = (r["sever_deg"] - 90) % 360
    return out


def svg(r, pan):
    xs = [p[0] for p in r["obrys"]]
    ys = [p[1] for p in r["obrys"]]
    m, S = 1.6, 34
    x0, y0 = min(xs) - m, min(ys) - m
    W, H = (max(xs) - min(xs) + 2 * m) * S + (90 if r.get("sever_deg") is not None else 0), (max(ys) - min(ys) + 2 * m) * S
    X = lambda x: (x - x0) * S
    Y = lambda y: (y - y0) * S
    P = lambda pts: " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" '
         f'role="img" aria-label="Střecha bloku {r["nazev"]}: {r["panely"]} panelů">',
         f'<polygon points="{P(r["obrys"])}" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>']
    if r["zona"]:
        o.append(f'<polygon points="{P(r["zona"])}" fill="none" stroke="{NAVY2}" stroke-width="1.5" stroke-dasharray="8 6"/>')
    for q in r.get("vyrazeno", []):        # excluded on purpose (terrace, public area): hatched, with the reason
        pts = prekazka_body(q)
        o.append(f'<polygon points="{P(pts)}" fill="#EEEEEA" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="4 4"/>')
        cx, cy = sum(x for x, _ in pts) / len(pts), sum(y for _, y in pts) / len(pts)
        o.append(f'<text x="{X(cx):.1f}" y="{Y(cy):.1f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
                 f'font-size="16" fill="{MUTED}">{q.get("duvod", "vyřazeno")}</text>')
    for q in r["prekazky"]:
        nez = q.get("typ") == "nezname"         # unknown object: dashed, goes to K ověření
        o.append(f'<polygon points="{P(prekazka_body(q))}" fill="{"none" if nez else GREY_FILL}" stroke="{GREY}" '
                 f'stroke-width="1.5"{" stroke-dasharray=\"8 5\"" if nez else ""}/>')
    jih = r.get("typ") == "jih"
    for x, y, w, h in r["dvojice"]:
        o.append(f'<rect x="{X(x):.1f}" y="{Y(y):.1f}" width="{w * S:.1f}" height="{h * S:.1f}" fill="{NAVY2 if jih else NAVY}" '
                 f'stroke="#FFFFFF" stroke-width="2"/>')
        if jih:                         # thick line on the low edge = the side the panel faces
            f = r.get("k_jihu") or "+y"
            seg = {"+y": (x, y + h, x + w, y + h), "-y": (x, y, x + w, y), "+x": (x + w, y, x + w, y + h), "-x": (x, y, x, y + h)}[f]
            o.append(f'<line x1="{X(seg[0]):.1f}" y1="{Y(seg[1]):.1f}" x2="{X(seg[2]):.1f}" y2="{Y(seg[3]):.1f}" '
                     f'stroke="{NAVY}" stroke-width="4"/>')
        elif r["smer_rad"] == "x":       # ridge between the east and west panel
            o.append(f'<line x1="{X(x):.1f}" y1="{Y(y + h / 2):.1f}" x2="{X(x + w):.1f}" y2="{Y(y + h / 2):.1f}" '
                     f'stroke="#FFFFFF" stroke-width="1.5"/>')
        else:
            o.append(f'<line x1="{X(x + w / 2):.1f}" y1="{Y(y):.1f}" x2="{X(x + w / 2):.1f}" y2="{Y(y + h):.1f}" '
                     f'stroke="#FFFFFF" stroke-width="1.5"/>')
    if r.get("sever_deg") is not None:      # north arrow, top right, outside the roof
        cx, cy, rr = W - 44, 110, 22
        a = math.radians(r["sever_deg"])
        tip = (cx + rr * math.sin(a), cy - rr * math.cos(a))
        l = (cx + 7 * math.cos(a), cy + 7 * math.sin(a))
        rt = (cx - 7 * math.cos(a), cy - 7 * math.sin(a))
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.5"/>'
                 f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {l[0]:.1f},{l[1]:.1f} {rt[0]:.1f},{rt[1]:.1f}" fill="{NAVY}"/>'
                 f'<text x="{tip[0]:.1f}" y="{tip[1] - 6:.1f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
                 f'font-size="16" font-weight="500" fill="{NAVY}">S</text>')
    bx0, bx1, by1 = min(xs), max(xs), max(ys)
    o.append(f'<line x1="{X(bx0):.1f}" y1="{Y(by1 + .8):.1f}" x2="{X(bx1):.1f}" y2="{Y(by1 + .8):.1f}" stroke="{NAVY2}" stroke-width="1.5"/>')
    o.append(f'<text x="{(X(bx0) + X(bx1)) / 2:.1f}" y="{Y(by1 + .8) + 22:.1f}" text-anchor="middle" '
             f'font-family="IBM Plex Mono, monospace" font-size="18" fill="{NAVY}">'
             + f'{bx1 - bx0:.2f}'.replace(".", ",") + ' m</text>')
    o.append(f'<text x="{X(bx0):.1f}" y="{Y(min(ys) - .6):.1f}" font-family="IBM Plex Mono, monospace" font-size="18" '
             f'fill="{MUTED}">blok {r["nazev"]} · {r["panely"]} panelů · {str(r["kwp"]).replace(".", ",")} kWp · '
             f'{"jih" if r.get("typ") == "jih" else "východ-západ"}{" · otočeno na šířku, sever podle šipky" if r.get("otoceno") else ""}</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    a = sys.argv[1:]
    roz = {}
    if "--rozmisteni" in a:
        i = a.index("--rozmisteni")
        roz = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in a[i + 1].split(",")}
        a = a[:i] + a[i + 2:]
    if "--volba" in a:
        i = a.index("--volba")
        VOLBA.update(kv.split("=") for kv in a[i + 1].split(","))
        a = a[:i] + a[i + 2:]
    potv = None
    if "--potvrzeni" in a:
        i = a.index("--potvrzeni")
        potv = json.load(open(a[i + 1], encoding="utf-8"))
        a = a[:i] + a[i + 2:]
        VOLBA.update({k: v for k, v in (potv.get("rozlozeni") or {}).items() if v})
    if len(a) != 3:
        sys.exit(__doc__)
    sys.argv = [sys.argv[0]] + a
    try:
        cfg = json.load(open(sys.argv[1], encoding="utf-8"))
        pan, sysm = cfg["panel"], cfg["system"]
        if potv and (potv.get("panel") or {}).get("wp"):       # panel from the confirmation wins
            pan = dict(pan, wp=potv["panel"]["wp"],
                       **({"typ": potv["panel"]["typ"]} if potv["panel"].get("typ") not in (None, "", "XY") else {}))
        res = {"objekt": cfg["objekt"], "panel": pan, "system": sysm,
               "bloky": [blok(b, pan, sysm) for b in cfg["bloky"]],
               "k_overeni": cfg.get("k_overeni", []),
               **({"scena": cfg["scena"]} if cfg.get("scena") else {})}
        if potv:
            res["bloky"] = [potvrdit(r, potv, pan) for r in res["bloky"]]
            res["potvrzeni"] = {k: potv.get(k) for k in ("kdy", "verze_planu", "varianta", "postup", "postup_nazev", "upraveno")}
            roz.update({r["nazev"]: r["panely"] for r in res["bloky"] if not r.get("rucne")})
        os.makedirs(sys.argv[3], exist_ok=True)
        for r in res["bloky"]:
            open(os.path.join(sys.argv[3], f"blok_{r['nazev']}.svg"), "w", encoding="utf-8").write(svg(r, pan))
            for k, v in r["rozlozeni_varianty"].items():      # one drawing per layout, for the plan's switch
                rv = dict(r, **{kk: v.get(kk) for kk in ("typ", "smer_rad", "jednotka", "dvojice", "k_jihu", "panely", "kwp")})
                open(os.path.join(sys.argv[3], f"blok_{r['nazev']}__{k}.svg"), "w", encoding="utf-8").write(svg(rv, pan))
            if r.get("rucne"):                                   # hand-edited in the plan: draw as confirmed
                open(os.path.join(sys.argv[3], f"blok_{r['nazev']}_navrh.svg"), "w", encoding="utf-8").write(svg(r, pan))
                open(os.path.join(sys.argv[3], f"blok_{r['nazev']}_navrh_sirka.svg"), "w", encoding="utf-8").write(
                    svg(na_sirku(r), pan))
            elif r["nazev"] in roz:
                open(os.path.join(sys.argv[3], f"blok_{r['nazev']}_navrh.svg"), "w", encoding="utf-8").write(
                    svg(navrh(r, roz[r["nazev"]]), pan))
                open(os.path.join(sys.argv[3], f"blok_{r['nazev']}_navrh_sirka.svg"), "w", encoding="utf-8").write(
                    svg(na_sirku(navrh(r, roz[r["nazev"]])), pan))
            print(f"Blok {r['nazev']}: {r['panely']} panelů, {r['kwp']} kWp ({r['rozlozeni']}"
                  f"{', doporučeno ' + r['doporuceno'] if r['doporuceno'] else ', BEZ SEVERU: směr vybrat v plánku'}), "
                  f"volná plocha {r['volna_m2']} m² z {r['plocha_m2']} m²; "
                  + ", ".join(f"{k} {n}" for k, n in r["varianty"].items()))
        for r, b in zip(res["bloky"], cfg["bloky"]):
            res["k_overeni"] += kontroly(r, b, sysm)
        bez = [r["nazev"] for r in res["bloky"] if r["sever_deg"] is None]
        if bez:
            res["k_overeni"].append(f"Chybí sever u bloků {', '.join(bez)}: směr řad vybrat v plánku podle šipky na výkresu nebo satelitu.")
        json.dump(res, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
