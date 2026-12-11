"""RUN THIS: join several vysledek.json files into one pitched-roof result with layout variants.

    python3 sloucit.py spec.json vysledek.json

Needed when one job file cannot hold the roof (a second slope, a bay) or when the layout
depends on a decision (lightning conductor moved or not). spec.json:

    {"nazev": "...", "obrys": [[[x, y], ...]],            optional overrides
     "srovnani": [...], "k_overeni": [...],
     "varianty": [{"id": "a", "nazev": "...", "popis": "...",
                   "podminka": "",                          empty = buildable as things stand
                   "casti": ["v_A.json", "v_B.json"],      parts, paths next to spec.json
                   "orientace": {"C": "vysku"},            optional per face, else the part's own
                   "stin": "stin.json",                    optional {panel id: {"min": {...}}}
                   "k_overeni": [...]}]}

Recommendation: among variants without a condition the most panels win, on a tie the fewest
panels naležato (on tiles naležato means two layers of rails). plan.py shows the variants in a
dropdown. The top level of the result is the recommended variant.
"""
import json
import os
import sys


def main(src, dst):
    spec = json.load(open(src, encoding="utf-8"))
    here = os.path.dirname(os.path.abspath(src))
    load = lambda p: json.load(open(os.path.join(here, p), encoding="utf-8"))
    variants, results = [], {}
    for v in spec["varianty"]:
        parts = [load(p) for p in v["casti"]]
        res = parts[0]
        wp = float(res["panel"]["wp"])
        faces = [f for part in parts for f in part["plochy"]]
        shade = load(v["stin"]) if v.get("stin") else {}
        for f in faces:
            if "varianty" not in f:
                continue
            f["orientace"] = v.get("orientace", {}).get(f["nazev"], f["orientace"])
            for o, lay in f["varianty"].items():
                if o == f["navrh_orientace"] and shade:
                    for p in lay["panely"]:
                        if p["id"] in shade:
                            p["stin"] = shade[p["id"]]["min"]
                elif shade:
                    for p in lay["panely"]:      # shading was computed for another layout
                        p.pop("stin", None)
        chosen = [p for f in faces if f.get("vhodnost") == "ano"
                  for p in f["varianty"][f["orientace"]]["panely"] if not p.get("navic")]
        res["plochy"] = faces
        res["hrany"] = [e for part in parts for e in part["hrany"]]
        res["svody"] = [s for part in parts for s in part.get("svody", [])]
        obst = []
        for part in parts:
            obst += [o for o in part["prekazky"] if o not in obst]
        res["prekazky"] = obst
        res["souhrn"] = {"panely": len(chosen), "kwp": round(len(chosen) * wp / 1000, 2)}
        res["k_overeni"] = v.get("k_overeni", spec.get("k_overeni", res["k_overeni"]))
        results[v["id"]] = res
        variants.append({
            "id": v["id"], "nazev": v["nazev"], "popis": v.get("popis", ""),
            "podminka": v.get("podminka", ""), "panelu": len(chosen),
            "kwp": round(len(chosen) * wp / 1000, 2),
            "nalezato": sum(1 for p in chosen if p["w"] > p["h"]),
            "plochy": {f["nazev"]: {"varianty": f["varianty"], "orientace": f["orientace"],
                                    "navrh_orientace": f["navrh_orientace"]}
                       for f in faces if "varianty" in f},
            "svody": res["svody"], "k_overeni": res["k_overeni"]})
    free = [v for v in variants if not v["podminka"]] or variants
    best = max(free, key=lambda v: (v["panelu"], -v["nalezato"]))
    best["doporuceno"] = True
    best["duvod"] = ("Nejvíc panelů z variant, které jdou postavit za dnešního stavu "
                     "(při shodě vyhrává méně panelů naležato).")
    out = results[best["id"]]
    for k in ("nazev",):
        if k in spec:
            out["objekt"][k] = spec[k]
    if "obrys" in spec:
        out["strecha"]["obrys"] = spec["obrys"]
    if "srovnani" in spec:
        out["srovnani"] = spec["srovnani"]
    for k in ("lat", "lon"):                    # coordinates identify the customer
        out["objekt"].pop(k, None)
    out["varianty_rozlozeni"] = variants
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    for v in variants:
        print(f"  {v['id']}: {v['panelu']} panelů, {v['kwp']} kWp, naležato {v['nalezato']}"
              f"{' (podmíněná)' if v['podminka'] else ''}{'  <- doporučeno' if v.get('doporuceno') else ''}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
