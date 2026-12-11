"""RUN THIS: roof model, panel layouts, candidates, shading and the
comparison with measurements, from one job file.

    python3 vypocet.py zakazka.json vysledek.json

The job file format is documented in references/zakazka.md. The result is
read by plan.py (plan artifact) and montaz.py (installation card).
Exit code 2 = the input needs a decision from the user (the reason is
printed and stored in vysledek.json under "zastavit").
"""
import json
import math
import statistics
import sys
from datetime import date

from roof import Roof
from panely import layout, lightning_edges, _plan_coords
from stin import shading_minutes, cylinders

DEV_OK = 4.0          # % : measured vs model within this = agrees (brief: 4 %)
HYP_MATCH = 3.0       # % : a partial length this close explains a bad measurement
# provisional, confirm with Vasek: deviation from south (deg) per suitability
SUIT_OK = 100         # |odklon| <= 100: vhodna
SUIT_RES = 135        # 100 < |odklon| <= 135: rezerva (computed, not counted)


def main(src, dst):
    with open(src, encoding="utf-8") as fh:
        cfg = json.load(fh)
    auto_check = []
    if "hromosvod" not in cfg:
        auto_check.append("Hromosvod nezadán: počítáno s vedením na všech hřebenech a nárožích "
                          "(odstup 0,5 m). Ověřit podle fotky nebo na místě.")
    if "okap_z" not in cfg.get("strecha", {}):
        auto_check.append("Výška okapu nezadána: model počítá s 3,0 m (jen pro stín a kresbu). XY.")
    if cfg.get("objekt", {}).get("lat") is None:
        auto_check.append("Chybí souřadnice: stín komína a stožárů se nepočítal.")
    cfg.setdefault("hromosvod", {"hrany": "auto"})
    cfg.setdefault("prekazky", [])
    cfg.setdefault("panel", {"typ": "AIKO-A485-MCE54Mb", "d": 1.762, "s": 1.134,
                             "wp": 485, "mezera": 0.02})
    roof = Roof(cfg["strecha"])
    obj = cfg.get("objekt", {})
    lat, lon = obj.get("lat"), obj.get("lon")
    year = int(obj.get("rok", date.today().year))
    plochy_cfg = cfg.get("plochy", {})
    orient_cfg = cfg.get("orientace", {})

    faces = []
    for f in roof.faces:
        suit = plochy_cfg.get(f.name) or _suitability(f.odklon)
        item = {
            "nazev": f.name, "id": f.id, "azimut": round(f.azimuth),
            "smer": compass(f.azimuth),
            "odklon": round(f.odklon), "pudorys_m2": round(f.plan_area, 1),
            "ve_sklonu_m2": round(f.true_area, 1), "vhodnost": suit,
            "bok": f.strana_v_obraze == "bok",
            "plan": _ring(f.poly),
            "plan3d": [[[_r(x), _r(y), _r(f.zp(x, y))] for x, y in p.exterior.coords]
                       for p in (f.poly.geoms if hasattr(f.poly, "geoms") else [f.poly])],
            "vyska_ve_sklonu": round(face_height(roof, f), 2),
        }
        # the face in its own plane, for the dimensioned face view in the plan
        item["uv"] = [[_r(u), _r(v)] for u, v in f.poly_uv().exterior.coords]
        from panely import _plan_shape
        item["prekazky_uv"] = []
        for o in cfg["prekazky"]:
            shp = _plan_shape(o)
            if shp.intersects(f.poly):
                g = f.geom_to_uv(shp.intersection(f.poly))
                item["prekazky_uv"].append({"nazev": o.get("nazev", o["typ"]),
                                            "uv": [[_r(u), _r(v)] for u, v in g.exterior.coords]})
        if suit != "ne":
            lay = {o: layout(f, roof, cfg, o) for o in ("vysku", "lezato")}
            auto = "vysku" if lay["vysku"]["pocet"] >= lay["lezato"]["pocet"] else "lezato"
            item["navrh_orientace"] = auto
            item["orientace"] = orient_cfg.get(f.name, auto)
            # hand-edited layout saved by the plan editor: [[u, v, w, h], ...] in face metres
            hand = cfg.get("rozmisteni", {}).get(f.name)
            if hand is not None:
                lay[item["orientace"]] = hand_layout(f, lay[item["orientace"]], hand)
            item["varianty"] = lay
            for l in lay.values():             # 3D corners for the year-round shading (vynos.py)
                for p in l["panely"]:
                    p["roh3d"] = [[_r(x), _r(y), _r(f.zp(x, y) + 0.1)] for x, y in
                                  (f.from_uv(u, v) for u, v in
                                   ((p["u"], p["v"]), (p["u"] + p["w"], p["v"]),
                                    (p["u"] + p["w"], p["v"] + p["h"]), (p["u"], p["v"] + p["h"])))]
            item["po_odstupech_m2"] = round(lay[auto]["volna_m2"], 1)
            if lat is not None and lon is not None:
                for o, l in lay.items():
                    sh = shading_minutes(roof, f, l["panely"], cfg["prekazky"], lat, lon, year)
                    for p in l["panely"]:
                        p["stin"] = sh.get(p["id"], {})
        faces.append(item)

    edges = [{"id": e.id, "druh": e.label, "pudorys": round(e.plan_len, 2),
              "skutecna": round(e.true_len, 2), "plan": [list(map(_r, c)) for c in e.line.coords],
              "hromosvod": False} for e in roof.edges]
    lit = {e.id for e in lightning_edges(roof, cfg["hromosvod"])}
    for e in edges:
        e["hromosvod"] = e["id"] in lit

    comparison, stop = compare(roof, cfg, faces)
    wp = float(cfg["panel"]["wp"])
    counted = [f for f in faces if f["vhodnost"] == "ano"]
    n = sum(sum(1 for p in f["varianty"][f["orientace"]]["panely"] if not p.get("navic"))
            for f in counted)
    out = {
        "objekt": obj, "panel": cfg["panel"], "strecha": {
            "sklon_deg": roof.slope, "okap_z": roof.okap_z, "rotace_deg": roof.rot,
            "obrys": _ring(roof.outline), "steny": cfg["strecha"].get("steny"),
            "krytina": cfg["strecha"].get("krytina"),
        },
        "plochy": faces, "hrany": edges, "prekazky": cfg["prekazky"],
        "svody": cfg["hromosvod"].get("svody", []),
        "srovnani": comparison, "zastavit": stop,
        "souhrn": {"panely": n, "kwp": round(n * wp / 1000, 2)},
        "k_overeni": cfg.get("k_overeni", []) + auto_check,
        "stin_spocitan": lat is not None and lon is not None,
        # for vynos.py: obstacles as prisms in the plan frame, drawing rotation, surroundings
        "stin_prekazky": [{"nazev": "", "obrys": [[_r(cx + r * math.cos(k * math.pi / 8)),
                                                   _r(cy + r * math.sin(k * math.pi / 8))] for k in range(16)],
                           "z": _r(zt)} for cx, cy, r, _, zt in cylinders(roof, cfg["prekazky"])],
        "rot": roof.rot,
        "stin_okoli": cfg.get("stin_okoli", []),
        "dron": cfg.get("dron"),
        "okoli": cfg.get("okoli", []),
        "prostredi": cfg.get("prostredi", []),
        "potvrzeni": cfg.get("potvrzeni"),
        "presnost": obj.get("presnost", "XY"),
    }
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    _report(out)
    return 2 if stop else 0


def hand_layout(face, base, cells):
    """The computed layout with its panels replaced by the confirmed hand-edited ones."""
    panels = []
    for i, (u, v, w, h) in enumerate(sorted(cells, key=lambda c: (round(c[1], 3), c[0])), 1):
        p = {"u": u, "v": v, "w": w, "h": h, "id": f"{face.name}{i}"}
        p["plan"] = _plan_coords(face, p)
        panels.append(p)
    rows = []
    for p in panels:
        row = next((r for r in rows if abs(r["v"] - p["v"]) < .005), None)
        if row:
            row["pocet"] += 1
        else:
            rows.append({"v": p["v"], "pocet": 1, "od_rohu": round(p["u"] - face.poly_uv().bounds[0], 2)})
    return dict(base, panely=panels, pocet=len(panels), kandidati=[], rady=rows, upraveno=True)


DIRS = ["S", "SSV", "SV", "VSV", "V", "VJV", "JV", "JJV",
        "J", "JJZ", "JZ", "ZJZ", "Z", "ZSZ", "SZ", "SSZ"]


def compass(az):
    return DIRS[int((az % 360) / 22.5 + 0.5) % 16]


def _suitability(odklon):
    a = abs(odklon)
    return "ano" if a <= SUIT_OK else ("rezerva" if a <= SUIT_RES else "ne")


def compare(roof, cfg, faces):
    """Measured edges vs model. Never rescales: a single bad edge is reported
    with a hypothesis, the model stays."""
    rows = []
    for m in cfg.get("mereni", []):
        key, val = m["hrana"], float(m["hodnota"])
        model, plan = _model_value(roof, key)
        if model is None:
            rows.append({"hrana": key, "mereno": val, "model": None, "odchylka": None,
                         "zdroj": m.get("zdroj", ""), "stav": "neznámá hrana"})
            continue
        dev = (model - val) / val * 100
        rows.append({"hrana": key, "popis": m.get("popis", key), "mereno": val,
                     "model": round(model, 2), "pudorys": plan,
                     "odchylka": round(dev, 1), "zdroj": m.get("zdroj", ""),
                     "stav": "sedí" if abs(dev) <= DEV_OK else "nesedí"})
    stop = None
    good = [r for r in rows if r["odchylka"] is not None]
    bad = [r for r in good if r["stav"] == "nesedí"]
    if good:
        med = statistics.median([r["model"] / r["mereno"] for r in good])
        if abs(med - 1) * 100 > DEV_OK and len(bad) > len(good) / 2:
            stop = (f"Většina měření se liší od modelu o {abs(med - 1) * 100:.0f} % stejným směrem. "
                    "Měřítko modelu je asi špatně: zkontrolovat reference měřítka, ne jednotlivé hrany.")
        elif bad:
            for r in bad:
                r["hypoteza"] = _hypothesis(roof, cfg, r)
            stop = ("Nesedí " + ", ".join(r["hrana"] for r in bad)
                    + ". Model se NEpřeškáluje, ostatní hrany sedí. Ukázat tabulku nesrovnalostí "
                      "a nechat přeměřit.")
    return rows, stop


def _model_value(roof, key):
    """'A.okap', 'A|D' (true length), 'A.vyska' (slope height of face A)."""
    if key.endswith(".vyska"):
        f = roof.by_name.get(key[:-6])
        if not f:
            return None, None
        return face_height(roof, f), None
    e = roof.edge_by_id.get(key) or roof.edge_by_id.get("|".join(sorted(key.split("|"))))
    if not e:
        return None, None
    return e.true_len, (round(e.plan_len, 2) if e.kind in ("naroz", "uzlabi") else None)


def face_height(roof, f):
    """Slope height eave to ridge, as measured on site. If the face has a ridge
    (horizontal top edge), its distance from the eave; otherwise the apex."""
    tops = [e for e in roof.edges if f in e.faces and e.kind == "hreben"]
    if tops:
        return max(f.to_uv(*e.line.coords[0])[1] for e in tops)
    return max(v for u, v in f.poly_uv().exterior.coords)


def _hypothesis(roof, cfg, row):
    """Look for a partial length on the same edge that matches the measured value:
    between its endpoints, vertices of other edges and down-conductor crossings."""
    if row["hrana"].endswith(".vyska"):
        hp = row["model"] * roof.cos           # plan distance eave to ridge
        if hp < row["mereno"]:
            ang = math.degrees(math.acos(hp / row["mereno"]))
            return (f"Při správném obrysu odpovídá {_cz(row['mereno'])} m sklonu {ang:.0f}° "
                    f"místo {roof.slope:.0f}°. Ověřit sklon a vzdálenost okap až hřeben.")
        return ("Naměřená výška je kratší než půdorysná vzdálenost okap až hřeben, "
                "takže chyba je v obrysu nebo v měření. Přeměřit okap až hřeben.")
    e = roof.edge_by_id.get(row["hrana"])
    if not e:
        return "Hranu nelze rozložit, ověřit měření na místě."
    from shapely.geometry import LineString, Point
    # named points along the edge; a corner where a valley or hip starts is
    # named after it, because that is how people describe where they measured
    prio = {"svod": 0, "úžlabí": 1, "nároží": 2, "hřeben": 3, "štít": 4, "okap": 5, "roh": 6}
    pts = []

    def add(pt, name):
        for k, (q, n) in enumerate(pts):
            if q.distance(pt) < 0.05:
                if prio[name] < prio[n]:
                    pts[k] = (q, name)
                return
        pts.append((pt, name))

    add(Point(e.line.coords[0]), "roh")
    add(Point(e.line.coords[-1]), "roh")
    for o in roof.edges:
        if o is e:
            continue
        for c in (o.line.coords[0], o.line.coords[-1]):
            if e.line.distance(Point(c)) < 0.05:
                add(Point(c), o.label)
    for s in cfg.get("hromosvod", {}).get("svody", []):
        x = LineString(s["body"]).intersection(e.line.buffer(0.3))
        if not x.is_empty:
            add(e.line.interpolate(e.line.project(x.centroid)), "svod")
    names = [n for _, n in pts]
    pts = [q for q, _ in pts]
    best = None
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            a, b = e.line.project(pts[i]), e.line.project(pts[j])
            d = abs(a - b) * (e.true_len / e.plan_len if e.plan_len else 1)
            if d < 0.3:
                continue
            dev = abs(d - row["mereno"]) / row["mereno"] * 100
            if dev <= HYP_MATCH and (best is None or dev < best[0]):
                best = (dev, names[i], names[j], d)
    if best:
        return (f"Naměřená hodnota odpovídá úseku {best[1]} až {best[2]} ({_cz(best[3])} m). "
                f"Pravděpodobně se neměřila celá hrana. Přeměřit roh až roh.")
    return (f"Ostatní hrany dávají {_cz(row['model'])} m. Úsek, který by vysvětlil "
            f"{_cz(row['mereno'])} m, jsem nenašel. Přeměřit na místě.")


def _ring(poly):
    polys = poly.geoms if hasattr(poly, "geoms") else [poly]
    return [[list(map(_r, c)) for c in p.exterior.coords] for p in polys]


def _cz(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def _r(x):
    return round(x, 3)


def _report(out):
    print(f"Plochy: {len(out['plochy'])}, panely celkem {out['souhrn']['panely']} "
          f"({out['souhrn']['kwp']} kWp)")
    for f in out["plochy"]:
        if "varianty" in f:
            v = f["varianty"]
            print(f"  {f['nazev']}: {f['vhodnost']}, odklon {f['odklon']}, "
                  f"na výšku {v['vysku']['pocet']} (+?{len(v['vysku']['kandidati'])}), "
                  f"naležato {v['lezato']['pocet']} (+?{len(v['lezato']['kandidati'])}), "
                  f"návrh {f['navrh_orientace']}")
        else:
            print(f"  {f['nazev']}: nevhodná, odklon {f['odklon']}")
    for r in out["srovnani"]:
        print(f"  {r['hrana']}: měřeno {r['mereno']}, model {r['model']}, "
              f"{r['odchylka']} % {r['stav']}")
    if out["zastavit"]:
        print("ZASTAVIT:", out["zastavit"])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        sys.exit(main(sys.argv[1], sys.argv[2]))
    except (KeyError, ValueError) as exc:
        sys.exit(f"Chyba ve vstupu: {exc}. Formát viz references/zakazka.md.")
