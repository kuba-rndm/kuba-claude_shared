"""PVGIS v5.3 (EU JRC) for one plane, with a cache in the work folder. Read by vynos.py.

NETWORK: sends latitude, longitude, tilt and azimuth to re.jrc.ec.europa.eu (public EU service, no
key, no account). Coordinates of a private house identify it: round them (3 decimals is about
100 m and changes the yield by well under 1 %) when the exact spot does not matter.

    python3 pvgis.py lat lon tilt azimuth [cache_dir]      prints kWh/kWp per month and year

PVcalc gives the yield per kWp of a grid-connected system: monthly E_m, yearly E_y and SD_y
(year-to-year spread), SARAH3 satellite radiation 2005 to 2023, terrain horizon from PVGIS's
own elevation model (usehorizon=1, about 90 m grid: hills, not buildings or trees).
seriescalc with components=1 gives hourly beam and diffuse light on the plane; only the monthly
beam share Gb(i) / G(i) is kept, vynos.py needs it to turn the shaded beam into lost kWh.

Azimuth here is from north, clockwise (180 = south); PVGIS aspect is 0 = south, -90 = east.
Every response is saved as JSON with the download date; a later run reuses it, so a deck can be
rebuilt offline and the numbers stay the same. Set PVGIS_OFFLINE=1 to fail instead of fetching.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import date

API = "https://re.jrc.ec.europa.eu/api/v5_3/"
LOSS = 14                 # % system loss, PVGIS default (cables, inverter, dirt)
YEARS = (2014, 2023)      # seriescalc period for the beam share (the last 10 years of SARAH3)
ZDROJ = f"PVGIS v5.3 (EU JRC), ztráty {LOSS} %"


def aspect(azimuth):
    """Skill azimuth (0 = north, clockwise) to PVGIS aspect (0 = south, 90 = west, -90 = east)."""
    return round((azimuth - 180 + 540) % 360 - 180)


def _get(cache_dir, name, endpoint, params):
    path = os.path.join(cache_dir, name)
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    if os.environ.get("PVGIS_OFFLINE"):
        raise RuntimeError(f"PVGIS v cache chybí: {path}")
    url = API + endpoint + "?" + urllib.parse.urlencode(dict(params, outputformat="json"))
    with urllib.request.urlopen(url, timeout=60) as r:
        data = json.load(r)
    data["_stazeno"] = date.today().isoformat()
    data["_url"] = url
    os.makedirs(cache_dir, exist_ok=True)
    json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    return data


def _key(lat, lon, tilt, asp):
    return f"{lat:.4f}_{lon:.4f}_t{round(tilt)}_a{asp}"


def pvcalc(lat, lon, tilt, azimuth, cache_dir):
    """{'mesice': kWh/kWp x12, 'rok': kWh/kWp, 'sd_rok': kWh/kWp, 'stazeno': date}."""
    asp = aspect(azimuth)
    d = _get(cache_dir, f"pvcalc_{_key(lat, lon, tilt, asp)}_l{LOSS}.json", "PVcalc",
             {"lat": lat, "lon": lon, "peakpower": 1, "loss": LOSS, "angle": round(tilt),
              "aspect": asp, "usehorizon": 1, "mountingplace": "free"})
    fx = d["outputs"]
    return {"mesice": [m["E_m"] for m in fx["monthly"]["fixed"]],
            "rok": fx["totals"]["fixed"]["E_y"], "sd_rok": fx["totals"]["fixed"]["SD_y"],
            "stazeno": d.get("_stazeno")}


def beam_share(lat, lon, tilt, azimuth, cache_dir):
    """Monthly share of beam light in all light on the plane, 12 values 0..1."""
    asp = aspect(azimuth)
    name = f"podil_primeho_{_key(lat, lon, tilt, asp)}_{YEARS[0]}-{YEARS[1]}.json"
    path = os.path.join(cache_dir, name)
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))["podil"]
    if os.environ.get("PVGIS_OFFLINE"):
        raise RuntimeError(f"PVGIS v cache chybí: {path}")
    url = API + "seriescalc?" + urllib.parse.urlencode(
        {"lat": lat, "lon": lon, "angle": round(tilt), "aspect": asp, "startyear": YEARS[0],
         "endyear": YEARS[1], "components": 1, "usehorizon": 1, "outputformat": "json"})
    with urllib.request.urlopen(url, timeout=120) as r:
        rows = json.load(r)["outputs"]["hourly"]
    b, g = [0.0] * 12, [0.0] * 12
    for row in rows:
        m = int(row["time"][4:6]) - 1
        b[m] += row["Gb(i)"]
        g[m] += row["Gb(i)"] + row["Gd(i)"] + row["Gr(i)"]
    podil = [round(b[m] / g[m], 4) if g[m] else 0 for m in range(12)]
    os.makedirs(cache_dir, exist_ok=True)
    json.dump({"podil": podil, "_stazeno": date.today().isoformat(), "_url": url},
              open(path, "w", encoding="utf-8"))
    return podil


def horizon(lat, lon, cache_dir):
    """PVGIS terrain horizon [(azimuth from north, height deg)], for drawings and checks."""
    d = _get(cache_dir, f"horizont_{lat:.4f}_{lon:.4f}.json", "printhorizon", {"lat": lat, "lon": lon})
    return [((p["A"] + 180) % 360, p["H_hor"]) for p in d["outputs"]["horizon_profile"]]


if __name__ == "__main__":
    if len(sys.argv) not in (5, 6):
        sys.exit(__doc__)
    lat, lon, tilt, az = map(float, sys.argv[1:5])
    cache = sys.argv[5] if len(sys.argv) == 6 else "pvgis"
    r = pvcalc(lat, lon, tilt, az, cache)
    print(f"{ZDROJ}, staženo {r['stazeno']}: {r['rok']:.0f} kWh/kWp za rok (± {r['sd_rok']:.0f} mezi roky)")
    print("Měsíce:", " ".join(f"{x:.0f}" for x in r["mesice"]))
    print("Podíl přímého světla:", " ".join(f"{x:.2f}" for x in beam_share(lat, lon, tilt, az, cache)))
