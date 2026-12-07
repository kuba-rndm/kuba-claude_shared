"""RUN THIS: yearly and monthly production in kWh for the offer (step 6, slides vyroba and mesice),
from PVGIS per roof face, minus the shade of obstacles and surroundings.

    python3 vynos.py vysledek.json vynos.json [--okoli stin_okoli.json] [--cache dir]
    python3 vynos.py vysledek_rovna.json vynos.json [...]      flat roofs: every block's `roviny`

Per plane (face of a pitched roof, east or west half of a flat-roof block): PVGIS PVcalc for 1 kWp
at the plane's tilt and azimuth (pvgis.py, cached next to vynos.json in `pvgis/`), times kWp.
Shade (stin_rok.py): per panel and month the share of beam light that obstacles take; times the
plane's beam share from PVGIS = share of energy lost. Distant hills are already in PVGIS.

Obstacles:
- pitched roofs: chimneys, masts and other `prekazky` with a height (vypocet.py exports them);
- flat roofs: the parapet (`atika_z`, roof surface = atika_z - `atika_vyska`, default 0,3 m),
  every `prekazky` item with `vyska` above the roof surface;
- both: `stin_okoli` (job file, block, or --okoli): neighbouring houses and trees as
  {"nazev", "obrys": [[x, y], ...]} or {"nazev", "x", "y", "r"}, with "vrchol_z" (top above the
  same ground as the roof heights) and "zdroj". A zdroj with "odhad" goes to k_overeni.

Output: per plane and total kWh per year and month, shade loss in %, the year-to-year range
(PVGIS SD_y), the source line for the slide, `model_rd` (paste into model_rd.py's `vyroba`) and
`bilance` (vynos_kwh_kwp and monthly shares for bilance.py). Prints a short summary.
"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pvgis  # noqa: E402
import stin_rok  # noqa: E402

PANEL_BASE = 0.15        # flat roofs: low panel edge above the roof surface, m (orientačně)
ATIKA_VYSKA = 0.3        # flat roofs: parapet above the roof surface when not given, m (odhad)
MES = ["led", "úno", "bře", "dub", "kvě", "čvn", "čvc", "srp", "zář", "říj", "lis", "pro"]


def okoli_prisms(items, k_overeni):
    out = []
    for o in items:
        if "obrys" in o:
            pr = {"obrys": [tuple(p) for p in o["obrys"]], "z": float(o["vrchol_z"])}
        else:
            pr = stin_rok.cylinder(float(o["x"]), float(o["y"]), float(o.get("r", 2.0)), float(o["vrchol_z"]))
        pr["nazev"] = o.get("nazev", "okolí")
        pr["okoli"] = True
        out.append(pr)
        if "odhad" in str(o.get("zdroj", "odhad")):
            k_overeni.append(f"Stín okolí: {pr['nazev']} výška {o['vrchol_z']} m je odhad ({o.get('zdroj', 'bez zdroje')}). "
                             "Ověřit na místě nebo z fotky.")
    return out


def planes_pitched(res):
    """[{nazev, tilt, az, panels: [corners], rot}] for the used faces of a pitched roof."""
    tilt = res["strecha"]["sklon_deg"]
    out = []
    for f in res["plochy"]:
        if not f.get("varianty") or f["vhodnost"] != "ano":
            continue
        pan = [p for p in f["varianty"][f["orientace"]]["panely"] if not p.get("navic")]
        if not pan:
            continue
        if any("roh3d" not in p for p in pan):
            sys.exit("vysledek.json je ze staré verze vypocet.py (chybí roh3d): spusť vypocet.py znovu.")
        out.append({"nazev": f["nazev"], "tilt": tilt, "az": f["azimut"], "rohy": [p["roh3d"] for p in pan],
                    "rot": res.get("rot", 0.0), "prekazky": res.get("stin_prekazky", [])})
    return out


def _flat_panels(b, z0, k_overeni):
    """Corners of every panel of a block in the drawing frame, grouped by plane index."""
    tilt_vz = b["roviny"][0][0]
    groups = [[] for _ in b["roviny"]]
    t = math.radians(tilt_vz)
    for cell in b["dvojice"]:
        x, y, w, h = cell[:4]
        if b["typ"] == "vz":
            # ridge in the middle of the unit; roviny[0] faces +y (osa x) or +x (osa y)
            if b["smer_rad"] == "x":
                half = h / 2
                rise = half * math.tan(t)
                # +y half: low edge at y + h, high at the middle
                groups[0].append([(x, y + h, z0), (x + w, y + h, z0), (x + w, y + half, z0 + rise), (x, y + half, z0 + rise)])
                groups[1].append([(x, y, z0), (x + w, y, z0), (x + w, y + half, z0 + rise), (x, y + half, z0 + rise)])
            else:
                half = w / 2
                rise = half * math.tan(t)
                groups[0].append([(x + w, y, z0), (x + w, y + h, z0), (x + half, y + h, z0 + rise), (x + half, y, z0 + rise)])
                groups[1].append([(x, y, z0), (x, y + h, z0), (x + half, y + h, z0 + rise), (x + half, y, z0 + rise)])
        else:
            k = b.get("k_jihu") or ("+y" if b["smer_rad"] == "x" else "+x")
            rise = (h if k[1] == "y" else w) * math.tan(t)
            if k == "+y":
                c = [(x, y + h, z0), (x + w, y + h, z0), (x + w, y, z0 + rise), (x, y, z0 + rise)]
            elif k == "-y":
                c = [(x, y, z0), (x + w, y, z0), (x + w, y + h, z0 + rise), (x, y + h, z0 + rise)]
            elif k == "+x":
                c = [(x + w, y, z0), (x + w, y + h, z0), (x, y + h, z0 + rise), (x, y, z0 + rise)]
            else:
                c = [(x, y, z0), (x, y + h, z0), (x + w, y + h, z0 + rise), (x + w, y, z0 + rise)]
            groups[0].append(c)
    return groups


def planes_flat(res, k_overeni):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from izometrie_rovna import prekazka_body
    out = []
    for b in res["bloky"]:
        if not b.get("roviny") or b.get("atika_z") is None or b.get("sever_deg") is None:
            k_overeni.append(f"Blok {b['nazev']}: chybí roviny, atika_z nebo sever_deg, výroba se nespočítala.")
            continue
        av = b.get("atika_vyska")
        if av is None:
            av = ATIKA_VYSKA
            k_overeni.append(f"Blok {b['nazev']}: výška atiky nad střechou {str(av).replace('.', ',')} m je odhad "
                             "(stín atiky). Změřit.")
        roof_z = float(b["atika_z"]) - float(av)
        z0 = roof_z + PANEL_BASE
        prek = [{"nazev": "atika", "obrys": [tuple(p) for p in b["obrys"]], "z": float(b["atika_z"])}]
        for q in b.get("prekazky", []) + b.get("nastavby", []):
            if q.get("vyska"):
                prek.append({"nazev": q.get("nazev", "prvek"), "obrys": prekazka_body(q),
                             "z": roof_z + float(q["vyska"])})
        n_units = b.get("panely_navrh", b["panely"]) // b.get("jednotka", 2)
        bb = dict(b, dvojice=b["dvojice"][:n_units] if n_units else b["dvojice"])
        groups = _flat_panels(bb, z0, k_overeni)
        for (tilt, az), rohy in zip(b["roviny"], groups):
            if rohy:
                out.append({"nazev": f"{b['nazev']} {pvgis_smer(az)}", "tilt": tilt, "az": az, "rohy": rohy,
                            "rot": -float(b["sever_deg"]), "prekazky": prek,
                            "okoli": b.get("stin_okoli", [])})
    return out


def pvgis_smer(az):
    names = ["S", "SV", "V", "JV", "J", "JZ", "Z", "SZ"]
    return names[round(az / 45) % 8]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("vysledek")
    ap.add_argument("vystup")
    ap.add_argument("--okoli")
    ap.add_argument("--cache")
    ap.add_argument("--rok", type=int, default=2026, help="year for the sun table (the shape barely changes)")
    a = ap.parse_args()
    res = json.load(open(a.vysledek, encoding="utf-8"))
    lat, lon = res["objekt"].get("lat"), res["objekt"].get("lon")
    if lat is None or lon is None:
        sys.exit("Chybí objekt.lat/lon: výroba zůstává XY.")
    cache = a.cache or os.path.join(os.path.dirname(os.path.abspath(a.vystup)), "pvgis")
    k_overeni = []
    flat = "bloky" in res
    planes = planes_flat(res, k_overeni) if flat else planes_pitched(res)
    okoli = list(res.get("stin_okoli", []))
    if a.okoli:
        okoli += json.load(open(a.okoli, encoding="utf-8"))
    wp = float(res["panel"]["wp"])
    suns = {}
    rows, stazeno = [], set()
    modelled = set()
    for pl in planes:
        prisms = [dict(o) for o in pl["prekazky"]] + okoli_prisms(okoli + pl.get("okoli", []), k_overeni)
        modelled |= {o["nazev"] if o.get("nazev") in ("atika",) or o.get("okoli") else "prvky na střeše"
                     for o in prisms}
        if pl["rot"] not in suns:
            suns[pl["rot"]] = stin_rok.sun_table(lat, lon, a.rok, pl["rot"])
        losses = [stin_rok.panel_loss(c, pl["tilt"], pl["az"], prisms, suns[pl["rot"]]) for c in pl["rohy"]]
        n = len(pl["rohy"])
        beam_loss = [sum(l[m] for l in losses) / n for m in range(12)]
        pv = pvgis.pvcalc(lat, lon, pl["tilt"], pl["az"], cache)
        share = pvgis.beam_share(lat, lon, pl["tilt"], pl["az"], cache)
        stazeno.add(pv["stazeno"])
        kwp = n * wp / 1000
        bez = [kwp * e for e in pv["mesice"]]
        s_m = [b * (1 - beam_loss[m] * share[m]) for m, b in enumerate(bez)]
        worst = max(sum(l[m] * share[m] * pv["mesice"][m] for m in range(12)) / pv["rok"] for l in losses)
        rows.append({"nazev": pl["nazev"], "sklon": pl["tilt"], "azimut": pl["az"], "panely": n, "kwp": round(kwp, 2),
                     "kwh_kwp_bez_stinu": round(pv["rok"]), "mesice": [round(x) for x in s_m],
                     "rok": round(sum(s_m)), "rok_bez_stinu": round(sum(bez)),
                     "ztrata_stin_pct": round(100 * (1 - sum(s_m) / sum(bez)), 1),
                     "nejhorsi_panel_pct": round(100 * worst, 1),
                     "sd_rok": round(kwp * pv["sd_rok"])})
        if worst > 0.05:
            k_overeni.append(f"{pl['nazev']}: nejstíněnější panel ztrácí asi {round(100 * worst)} % za rok. "
                             "Zvážit optimizéry nebo samostatný MPPT (radou v plánu, ne položkou ceny).")
    if not rows:
        sys.exit("Žádná plocha s panely: výroba zůstává XY.")
    mes = [sum(r["mesice"][m] for r in rows) for m in range(12)]
    rok, bez = sum(mes), sum(r["rok_bez_stinu"] for r in rows)
    kwp = sum(r["kwp"] for r in rows)
    sd = sum(r["sd_rok"] for r in rows)
    st = sorted(x for x in stazeno if x)
    zdroj = f"{pvgis.ZDROJ}, staženo {st[-1] if st else '?'}"
    stin_txt = "stín odečten (odhad z modelu: " + ", ".join(sorted(m for m in modelled if m)) + ")" \
        if modelled else "stín nepočítán (žádné překážky)"
    out = {
        "zdroj": zdroj, "stin": stin_txt,
        "radek_slide": f"Odhad: {pvgis.ZDROJ}, {stin_txt.split(' (')[0]}.",
        "co_model_nepocita": "rozptýlené světlo zakryté blízkými překážkami, vzájemný stín řad, elektrický "
                             "vliv částečně zastíněného panelu, stárnutí panelů",
        "plochy": rows,
        "celkem": {"kwp": round(kwp, 2), "rok": rok, "rok_bez_stinu": bez,
                   "ztrata_stin_pct": round(100 * (1 - rok / bez), 1) if bez else 0,
                   "rozsah_mezi_roky": [rok - sd, rok + sd], "kwh_kwp": round(rok / kwp) if kwp else 0,
                   "mesice": mes},
        "model_rd": {"vyroba": [{"nazev": r["nazev"], "kwp": r["kwp"],
                                 "mesice": [round(x / r["kwp"], 1) for x in r["mesice"]],
                                 "zdroj": zdroj + ", " + stin_txt} for r in rows]},
        "bilance": {"vynos_kwh_kwp": round(rok / kwp) if kwp else 0,
                    "mesice": [round(100 * x / rok, 2) for x in mes] if rok else []},
        "k_overeni": k_overeni,
    }
    json.dump(out, open(a.vystup, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{zdroj}; {stin_txt}")
    for r in rows:
        print(f"  {r['nazev']}: {r['panely']} ks, {r['kwp']} kWp, {r['rok']} kWh/rok "
              f"(bez stínu {r['rok_bez_stinu']}, stín -{r['ztrata_stin_pct']} %, nejhorší panel -{r['nejhorsi_panel_pct']} %)")
    c = out["celkem"]
    print(f"Celkem {c['kwp']} kWp: {rok} kWh/rok ({c['kwh_kwp']} kWh/kWp), stín -{c['ztrata_stin_pct']} %, "
          f"mezi roky {c['rozsah_mezi_roky'][0]} až {c['rozsah_mezi_roky'][1]}")
    print("Měsíce:", " ".join(f"{n} {x}" for n, x in zip(MES, mes)))
    for k in k_overeni:
        print("K ověření:", k)


if __name__ == "__main__":
    main()
