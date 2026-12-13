"""RUN THIS: yearly and monthly production in kWh of PV planes, from PVGIS, minus the shade of
obstacles. One plane = one tilt and azimuth (a roof face, the east or west half of a flat field).

    python3 vynos.py vstup.json vynos.json [--cache dir]

vstup.json (frame: x east, y south, z up, metres from one ground level; see stin_rok.py):
{
  "lat": 50.087, "lon": 14.421, "rok": 2025,        rok = year for the sun table (any recent year)
  "rot": 0,                                          compass azimuth of the plan's up (0 = north up)
  "roviny": [{"nazev": "jih", "sklon": 35, "azimut": 180, "kwp": 4.85,
              "panely": [[[x, y, z], [x, y, z], [x, y, z], [x, y, z]], ...]}],   corners, optional
  "prekazky": [{"nazev": "komín", "obrys": [[x, y], ...], "z": 9.5, "zdroj": "fotka, odhad"},
               {"nazev": "strom", "x": 4, "y": -6, "r": 2.5, "z": 12, "zdroj": "odhad"}]
}
Without `panely` or `prekazky` the plane gets no shade loss (PVGIS only).

Per plane: PVGIS PVcalc for 1 kWp (pvgis.py, cached in --cache, default ./pvgis next to
vynos.json) times kWp; shade: stin_rok.py share of beam light lost per panel and month, times the
plane's beam share from PVGIS = share of energy lost. Distant hills are already in PVGIS.

Output: per plane and total kWh per month and year, shade loss %, the year-to-year spread (PVGIS
SD_y), a source line for slides (`radek_zdroje`) and `k_overeni`: every obstacle whose zdroj says
"odhad", and every panel losing over 5 % a year. Prints a short summary.
NETWORK: pvgis.py sends the coordinates to the EU JRC (see its docstring); PVGIS_OFFLINE=1 uses
the cache only.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pvgis  # noqa: E402
import stin_rok  # noqa: E402

PANEL_WARN = 0.05   # yearly loss of one panel that goes to k_overeni


def obstacles(cfg):
    out = []
    for o in cfg.get("prekazky", []):
        if "obrys" in o:
            out.append({"obrys": [tuple(p) for p in o["obrys"]], "z": float(o["z"])})
        else:
            out.append(stin_rok.cylinder(float(o["x"]), float(o["y"]), float(o["r"]), float(o["z"])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vstup")
    ap.add_argument("vystup")
    ap.add_argument("--cache")
    a = ap.parse_args()
    cfg = json.load(open(a.vstup, encoding="utf-8"))
    cache = a.cache or os.path.join(os.path.dirname(os.path.abspath(a.vystup)), "pvgis")
    lat, lon = float(cfg["lat"]), float(cfg["lon"])
    obs = obstacles(cfg)
    suns = stin_rok.sun_table(lat, lon, int(cfg.get("rok", 2025)), float(cfg.get("rot", 0))) \
        if obs else None
    k_overeni = [f"výška nebo poloha překážky {o.get('nazev', '?')}: {o['zdroj']}"
                 for o in cfg.get("prekazky", []) if "odhad" in str(o.get("zdroj", ""))]
    roviny, tot_m, tot_bez, sd2, dates = [], [0.0] * 12, 0.0, 0.0, set()
    for r in cfg["roviny"]:
        pv = pvgis.pvcalc(lat, lon, float(r["sklon"]), float(r["azimut"]), cache)
        dates.add(pv["stazeno"])
        kwp = float(r["kwp"])
        loss_m = [0.0] * 12
        if obs and r.get("panely"):
            beam = pvgis.beam_share(lat, lon, float(r["sklon"]), float(r["azimut"]), cache)
            per = [stin_rok.panel_loss(c, float(r["sklon"]), float(r["azimut"]), obs, suns) for c in r["panely"]]
            loss_m = [sum(p[m] for p in per) / len(per) * beam[m] for m in range(12)]
            for i, p in enumerate(per, 1):
                yl = sum(p[m] * beam[m] * pv["mesice"][m] for m in range(12)) / pv["rok"]
                if yl > PANEL_WARN:
                    k_overeni.append(f"{r['nazev']}, panel {i}: stín bere {yl * 100:.0f} % ročně, zvážit optimizér nebo jiné místo")
        mes = [pv["mesice"][m] * kwp * (1 - loss_m[m]) for m in range(12)]
        bez = pv["rok"] * kwp
        roviny.append({"nazev": r["nazev"], "kwp": kwp, "mesice": [round(x) for x in mes],
                       "rok": round(sum(mes)), "bez_stinu": round(bez),
                       "ztrata_stin_pct": round((1 - sum(mes) / bez) * 100, 1) if bez else 0})
        tot_m = [tot_m[m] + mes[m] for m in range(12)]
        tot_bez += bez
        sd2 += (pv["sd_rok"] * kwp) ** 2
    rok = sum(tot_m)
    stin = "stín odečten" if obs else "bez stínu okolí"
    res = {"roviny": roviny,
           "celkem": {"mesice": [round(x) for x in tot_m], "rok": round(rok),
                      "ztrata_stin_pct": round((1 - rok / tot_bez) * 100, 1) if tot_bez else 0,
                      "rozsah_mezi_roky": round(2 * sd2 ** 0.5)},
           "radek_zdroje": f"Odhad: {pvgis.ZDROJ}, {stin}.",
           "stazeno": sorted(d for d in dates if d), "k_overeni": k_overeni}
    json.dump(res, open(a.vystup, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for r in roviny:
        print(f"{r['nazev']}: {r['kwp']} kWp, {r['rok']} kWh/rok, stín {r['ztrata_stin_pct']} %")
    print(f"Celkem {res['celkem']['rok']} kWh/rok, roky se liší asi o ± {res['celkem']['rozsah_mezi_roky'] // 2} "
          f"(rozsah_mezi_roky {res['celkem']['rozsah_mezi_roky']} = celé pásmo). {res['radek_zdroje']}")
    for k in k_overeni:
        print("K ověření:", k)
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    try:
        sys.exit(main())
    except (KeyError, ValueError, OSError, RuntimeError) as exc:
        sys.exit(f"Chyba: {exc}")
