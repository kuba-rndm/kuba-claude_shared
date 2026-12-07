"""RUN THIS: energy balance per odběrné místo (OM) from a 15-minute load profile, step 7.

    python3 bilance.py bilance.json vysledek_bilance.json [svg_dir]

bilance.json:
{"profil": "profil.csv",                 15-min CSV: column t (local time) + one column per EAN, kW
 "lat": 50.07, "lon": 14.46, "rok": 2025,
 "vynos_kwh_kwp": 900,                   from vynos.py (`bilance` block); 900 only offline, ODHAD
 "mesice": [3,5,8,11.5,13,13,13.5,12,9,6,3.5,2.5],   % of the year per month, vynos.py `bilance`
 "orientace": "vz10" | "jih30",          east-west 10° or south 30°, only the day shape
 "cena_nakup": 8.7, "cena_vykup": 1.0,   Kč/kWh, same VAT mode; vykup is an ODHAD unless given
 "baterie": {"ucinnost": 0.9, "c_rate": 0.5, "dod": 0.9},
 "rozptyl": 0.45,                        day-to-day weather spread (0 = every day clear)
 "varianty": [{"id": "v1", "nazev": "...", "om": [{"ean": "123456", "nazev": "...", "kwp": 20, "kwh": 20,
                                                   "roviny": [[10, 90], [10, 270]]}]}]}
                                         roviny (optional) = `roviny` of the block from rovna.py

What it is and is not:
- The load profile is the measured period repeated over the year (weekday and weekend shape per
  EAN). No seasonal change of common-area load is known, so none is added: say so.
- PV: the sun position for every 15 minutes gives the day shape, months are scaled to
  `mesice`, and each day gets a random clearness factor (seeded, mean 1) so batteries do not
  look better than they are. Not a PVGIS run: the output is ODHAD and the k_overeni list says so.
- No sharing between OM. Each OM uses its own PV and its own battery; the rest is sold.
- Battery charges only from PV surplus and discharges only into its own OM's load.
Output: per variant and OM yearly production, used on site (direct + from battery), sold,
coverage of consumption, benefit in Kč, battery cycles; monthly sums; typical summer and winter day.
With svg_dir: mesice_<id>.svg (production vs consumption per month) and den_<id>.svg (July day).
"""
import csv
import datetime as dt
import json
import math
import os
import random
import sys
from zoneinfo import ZoneInfo

NAVY, NAVY2, YELLOW, MUTED, LINE = "#253A6E", "#4A5E92", "#F89D0E", "#5B6788", "#D9DCE4"
TZ = ZoneInfo("Europe/Prague")


def nacti_profil(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    eans = [c for c in rows[0] if c not in ("t", "total")]
    shape = {e: {0: [[] for _ in range(96)], 1: [[] for _ in range(96)]} for e in eans}
    for r in rows:
        t = dt.datetime.fromisoformat(r["t"])
        wk = 1 if t.weekday() >= 5 else 0
        k = t.hour * 4 + t.minute // 15
        for e in eans:
            shape[e][wk][k].append(float(r[e] or 0))
    return {e: {w: [sum(v) / len(v) if v else 0 for v in shape[e][w]] for w in (0, 1)} for e in eans}


def slunce(t_utc, lat, lon):
    """Elevation and azimuth (deg, azimuth from north clockwise), NOAA-style approximation."""
    n = t_utc.timetuple().tm_yday
    h = t_utc.hour + t_utc.minute / 60
    g = 2 * math.pi / 365 * (n - 1 + (h - 12) / 24)
    eq = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g)
                   - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    dec = (0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g)
           + 0.000907 * math.sin(2 * g) - 0.002697 * math.cos(3 * g) + 0.00148 * math.sin(3 * g))
    tst = h * 60 + eq + 4 * lon
    ha = math.radians(tst / 4 - 180)
    la = math.radians(lat)
    cz = math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(ha)
    zen = math.acos(max(-1, min(1, cz)))
    az = math.degrees(math.atan2(math.sin(ha), math.cos(ha) * math.sin(la) - math.tan(dec) * math.cos(la))) + 180
    return 90 - math.degrees(zen), az % 360


def poa(el, az, planes):
    """Relative plane-of-array irradiance: beam on each plane + simple diffuse, averaged."""
    if el <= 0:
        return 0.0
    s = math.sin(math.radians(el))
    beam = s ** 0.3          # clear-sky beam weakens at low sun (air mass), rough
    out = 0
    for tilt, paz in planes:
        ti, za = math.radians(tilt), math.radians(90 - el)
        cosi = math.cos(za) * math.cos(ti) + math.sin(za) * math.sin(ti) * math.cos(math.radians(az - paz))
        out += beam * max(0, cosi) + 0.25 * s * (1 + math.cos(ti)) / 2
    return out / len(planes)


def pv_rok(cfg, planes=None):
    """kW per kWp for every 15 minutes of the year, local time keys (date, slot).
    planes = [(tilt, azimuth), ...] from rovna.py (`roviny` of the block); default from `orientace`."""
    if not planes:
        planes = [(10, 90), (10, 270)] if cfg.get("orientace", "vz10") == "vz10" else [(30, 180)]
    rok, lat, lon = cfg["rok"], cfg["lat"], cfg["lon"]
    rnd = random.Random(7)
    spread = cfg.get("rozptyl", 0.45)
    raw = {}
    d = dt.date(rok, 1, 1)
    while d.year == rok:
        k = max(0.05, rnd.gauss(1, spread)) if spread else 1
        prof = []
        for slot in range(96):
            lt = dt.datetime(d.year, d.month, d.day, slot // 4, (slot % 4) * 15 + 7, tzinfo=TZ)
            el, az = slunce(lt.astimezone(dt.timezone.utc), lat, lon)
            prof.append(poa(el, az, planes) * k)
        raw[d] = prof
        d += dt.timedelta(days=1)
    total = cfg["vynos_kwh_kwp"]
    shares = cfg["mesice"]
    ssum = sum(shares)
    for m in range(1, 13):
        days = [x for x in raw if x.month == m]
        e = sum(sum(raw[x]) for x in days) / 4
        target = total * shares[m - 1] / ssum
        f = target / e if e else 0
        for x in days:
            raw[x] = [v * f for v in raw[x]]
    return raw


def simuluj(load, pv, kwp, kwh, bat, ceny):
    eff = bat.get("ucinnost", 0.9)
    cap = kwh * bat.get("dod", 0.9)
    pmax = kwh * bat.get("c_rate", 0.5)
    soc = 0.0
    sum_ = {"vyroba": 0, "spotreba": 0, "primo": 0, "z_baterie": 0, "prodej": 0, "nakup": 0, "nabito": 0}
    mes = {m: {"vyroba": 0, "spotreba": 0, "vlastni": 0, "prodej": 0} for m in range(1, 13)}
    dny = {}
    for day, prof in pv.items():
        shape = load[1 if day.weekday() >= 5 else 0]
        trace = []
        for s in range(96):
            p, l = prof[s] * kwp, shape[s]
            direct = min(p, l)
            surplus, deficit = p - direct, l - direct
            ch = min(surplus, pmax, (cap - soc) / (eff ** 0.5) * 4) if cap else 0
            soc += ch * (eff ** 0.5) / 4
            dis = min(deficit, pmax, soc * (eff ** 0.5) * 4) if cap else 0
            soc -= dis / (eff ** 0.5) / 4
            sell, buy = surplus - ch, deficit - dis
            for k, v in (("vyroba", p), ("spotreba", l), ("primo", direct), ("z_baterie", dis),
                         ("prodej", sell), ("nakup", buy), ("nabito", ch)):
                sum_[k] += v / 4
            m = mes[day.month]
            m["vyroba"] += p / 4
            m["spotreba"] += l / 4
            m["vlastni"] += (direct + dis) / 4
            m["prodej"] += sell / 4
            trace.append((round(p, 2), round(l, 2), round(direct + dis, 2), round(soc, 2)))
        dny[day.isoformat()] = trace
    vl = sum_["primo"] + sum_["z_baterie"]
    r = {k: round(v) for k, v in sum_.items()}
    r.update({"vlastni": round(vl),
              "podil_vlastni_z_vyroby": round(vl / sum_["vyroba"] * 100) if sum_["vyroba"] else 0,
              "pokryti_spotreby": round(vl / sum_["spotreba"] * 100) if sum_["spotreba"] else 0,
              "cykly": round(sum_["nabito"] / cap) if cap else 0,
              "prinos_kc": round(vl * ceny["nakup"] + sum_["prodej"] * ceny["vykup"]),
              "mesice": {m: {k: round(v) for k, v in x.items()} for m, x in mes.items()}})
    return r, dny


def legenda(W, T, items):
    """Legend top right: (kind, colour, label); kind rect, line or dash."""
    o, x = [], W - 20
    for kind, col, lab in reversed(items):
        x -= len(lab) * 13.2
        o.append(f'<text x="{x:.0f}" y="{T - 6}" font-family="IBM Plex Mono, monospace" font-size="22" fill="{MUTED}">{lab}</text>')
        x -= 34
        if kind == "rect":
            o.append(f'<rect x="{x:.0f}" y="{T - 24}" width="24" height="18" fill="{col}"/>')
        elif kind == "hatch":
            o.append(f'<rect x="{x:.0f}" y="{T - 24}" width="24" height="18" fill="url(#srafa)"/>')
        elif kind == "line":
            o.append(f'<line x1="{x:.0f}" x2="{x + 24:.0f}" y1="{T - 14}" y2="{T - 14}" stroke="{col}" stroke-width="4"/>')
        else:
            o.append(f'<rect x="{x:.0f}" y="{T - 24}" width="24" height="18" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="6 4"/>')
        x -= 36
    return "\n".join(o)


def svg_mesice(v, W=1500, H=560):
    ms = "led úno bře dub kvě čvn čvc srp zář říj lis pro".split()
    data = [v["mesice"][m] for m in range(1, 13)]
    top = max(max(d["vyroba"], d["spotreba"]) for d in data) * 1.1
    L, B, T = 90, H - 60, 30
    sx = (W - L - 20) / 12
    Y = lambda x: B - (B - T) * x / top
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'aria-label="Výroba a spotřeba po měsících, {v["nazev"]}">']
    step = 10 ** int(math.log10(top)) / 2
    g = 0
    while g <= top:
        o.append(f'<line x1="{L}" x2="{W - 20}" y1="{Y(g):.0f}" y2="{Y(g):.0f}" stroke="{LINE}" stroke-width="1"/>')
        o.append(f'<text x="{L - 12}" y="{Y(g) + 8:.0f}" text-anchor="end" font-family="IBM Plex Mono, monospace" '
                 f'font-size="22" fill="{MUTED}">{g / 1000:.0f}</text>')
        g += step
    for i, d in enumerate(data):
        x = L + i * sx + sx * 0.18
        bw = sx * 0.3
        o.append(f'<rect x="{x:.0f}" y="{Y(d["spotreba"]):.0f}" width="{bw:.0f}" height="{B - Y(d["spotreba"]):.0f}" fill="{NAVY}"/>')
        o.append(f'<rect x="{x + bw + 4:.0f}" y="{Y(d["vyroba"]):.0f}" width="{bw:.0f}" height="{B - Y(d["vyroba"]):.0f}" fill="{YELLOW}"/>')
        o.append(f'<rect x="{x + bw + 4:.0f}" y="{Y(d["vlastni"]):.0f}" width="{bw:.0f}" height="{B - Y(d["vlastni"]):.0f}" '
                 f'fill="none" stroke="{NAVY}" stroke-width="3" stroke-dasharray="6 4"/>')
        o.append(f'<text x="{x + bw:.0f}" y="{B + 34}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
                 f'font-size="22" fill="{MUTED}">{ms[i]}</text>')
    o.append(f'<text x="{L}" y="{T - 6}" font-family="IBM Plex Mono, monospace" font-size="22" fill="{MUTED}">MWh</text>')
    o.append(legenda(W, T, [("rect", NAVY, "spotřeba"), ("rect", YELLOW, "výroba"), ("dash", NAVY, "využito v domě")]))
    o.append("</svg>")
    return "\n".join(o)


def svg_den(trace, label, W=1500, H=560):
    top = max(max(p, l) for p, l, _, _ in trace) * 1.1 or 1
    L, B, T = 90, H - 60, 30
    sx = (W - L - 20) / 96
    X = lambda s: L + s * sx
    Y = lambda x: B - (B - T) * x / top
    pts = lambda i: " ".join(f"{X(s):.1f},{Y(tr[i]):.1f}" for s, tr in enumerate(trace))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-label="{label}">']
    g, step = 0, 5 if top < 40 else 10
    while g <= top:
        o.append(f'<line x1="{L}" x2="{W - 20}" y1="{Y(g):.0f}" y2="{Y(g):.0f}" stroke="{LINE}" stroke-width="1"/>')
        o.append(f'<text x="{L - 12}" y="{Y(g) + 8:.0f}" text-anchor="end" font-family="IBM Plex Mono, monospace" '
                 f'font-size="22" fill="{MUTED}">{g}</text>')
        g += step
    # klient z FVE style (klient, 5. 11.): yellow = výroba spotřebovaná hned, hatched = přebytek nad spotřebou
    # (nabije baterii, zbytek se sdílí nebo prodá), blue = večer z baterie
    d = [min(p, l) for p, l, _, _ in trace]
    u = [max(dd, used) for dd, (_, _, used, _) in zip(d, trace)]
    poly = lambda top_, bot: (" ".join(f"{X(s):.1f},{Y(v):.1f}" for s, v in enumerate(top_))
                              + " " + " ".join(f"{X(s):.1f},{Y(v):.1f}" for s, v in reversed(list(enumerate(bot)))))
    o.append('<defs><pattern id="srafa" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<line x1="0" y1="0" x2="0" y2="12" stroke="{NAVY2}" stroke-width="2.5"/></pattern></defs>')
    o.append(f'<polygon points="{poly(d, [0] * 96)}" fill="#FDE6C2"/>')
    o.append(f'<polygon points="{poly(u, d)}" fill="#BCD3E0"/>')
    o.append(f'<polygon points="{poly([p for p, _, _, _ in trace], d)}" fill="url(#srafa)" opacity=".75"/>')
    o.append(f'<polyline points="{pts(0)}" fill="none" stroke="{YELLOW}" stroke-width="4"/>')
    o.append(f'<polyline points="{pts(1)}" fill="none" stroke="{NAVY}" stroke-width="4"/>')
    for h in range(0, 25, 3):
        o.append(f'<text x="{X(min(h * 4, 95)):.0f}" y="{B + 34}" text-anchor="{"end" if h == 24 else "middle"}" font-family="IBM Plex Mono, monospace" '
                 f'font-size="22" fill="{MUTED}">{h}:00</text>')
    o.append(f'<text x="{L}" y="{T - 6}" font-family="IBM Plex Mono, monospace" font-size="22" fill="{MUTED}">kW</text>')
    o.append(legenda(W, T, [("line", NAVY, "spotřeba"), ("line", YELLOW, "výroba"), ("rect", "#BCD3E0", "z baterie"),
                            ("hatch", NAVY2, "přebytek: baterie a sdílení")]))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    try:
        cfg = json.load(open(sys.argv[1], encoding="utf-8"))
        base = os.path.dirname(os.path.abspath(sys.argv[1]))
        load = nacti_profil(os.path.join(base, cfg["profil"]))
        pv = pv_rok(cfg)
        PV = {}
        ceny = {"nakup": cfg["cena_nakup"], "vykup": cfg.get("cena_vykup", 0)}
        ts = [r["t"] for r in csv.DictReader(open(os.path.join(base, cfg["profil"]), encoding="utf-8"))]
        d0, d1 = dt.datetime.fromisoformat(min(ts)), dt.datetime.fromisoformat(max(ts))
        out = {"predpoklady": {k: cfg.get(k) for k in ("vynos_kwh_kwp", "mesice", "orientace", "cena_nakup",
                                                       "cena_vykup", "baterie", "rozptyl")},
               "obdobi": f"{d0.day}. {d0.month}. {d0.year} až {d1.day}. {d1.month}. {d1.year}".replace(f" {d0.year} až", " až")
               if d0.year == d1.year else f"{d0.day}. {d0.month}. {d0.year} až {d1.day}. {d1.month}. {d1.year}",
               "rocni_spotreba_ean": {e: round((sum(load[e][0]) * 5 + sum(load[e][1]) * 2) / 4 * 365 / 7)
                                      for e in load},
               "varianty": []}
        for var in cfg["varianty"]:
            res, tot_day = [], None
            for om in var["om"]:
                pl = tuple(tuple(x) for x in om["roviny"]) if om.get("roviny") else None
                if pl and pl not in PV:
                    PV[pl] = pv_rok(cfg, list(pl))
                r, dny = simuluj(load[om["ean"]], PV[pl] if pl else pv, om["kwp"], om.get("kwh", 0), cfg.get("baterie", {}), ceny)
                r.update({"ean": om["ean"], "nazev": om.get("nazev", om["ean"]), "kwp": om["kwp"], "kwh": om.get("kwh", 0)})
                res.append(r)
                day = dny[f"{cfg['rok']}-07-16"]
                tot_day = day if tot_day is None else [tuple(a + b for a, b in zip(x, y)) for x, y in zip(tot_day, day)]
            keys = ("vyroba", "spotreba", "primo", "z_baterie", "vlastni", "prodej", "nakup", "prinos_kc")
            soucet = {k: sum(r[k] for r in res) for k in keys}
            soucet["kwp"] = sum(r["kwp"] for r in res)
            soucet["kwh"] = sum(r["kwh"] for r in res)
            soucet["podil_vlastni_z_vyroby"] = round(soucet["vlastni"] / soucet["vyroba"] * 100) if soucet["vyroba"] else 0
            soucet["pokryti_spotreby"] = round(soucet["vlastni"] / soucet["spotreba"] * 100) if soucet["spotreba"] else 0
            soucet["mesice"] = {m: {k: sum(r["mesice"][m][k] for r in res) for k in ("vyroba", "spotreba", "vlastni", "prodej")}
                                for m in range(1, 13)}
            v = {"id": var["id"], "nazev": var["nazev"], "om": res, "soucet": soucet}
            out["varianty"].append(v)
            print(f"{var['id']} {var['nazev']}: {soucet['kwp']} kWp, {soucet['kwh']} kWh, výroba {soucet['vyroba']} kWh, "
                  f"vlastní {soucet['vlastni']} ({soucet['podil_vlastni_z_vyroby']} % výroby, {soucet['pokryti_spotreby']} % spotřeby OM), "
                  f"prodej {soucet['prodej']}, přínos {soucet['prinos_kc']} Kč")
            for r in res:
                print(f"   {r['nazev']}: {r['kwp']} kWp/{r['kwh']} kWh, spotřeba {r['spotreba']}, vlastní {r['vlastni']} "
                      f"({r['podil_vlastni_z_vyroby']} %), z baterie {r['z_baterie']}, cykly {r['cykly']}, prodej {r['prodej']}")
            if len(sys.argv) == 4:
                os.makedirs(sys.argv[3], exist_ok=True)
                open(os.path.join(sys.argv[3], f"mesice_{var['id']}.svg"), "w", encoding="utf-8").write(
                    svg_mesice({"nazev": var["nazev"], "mesice": soucet["mesice"]}))
                open(os.path.join(sys.argv[3], f"den_{var['id']}.svg"), "w", encoding="utf-8").write(
                    svg_den(tot_day, f"Červencový den, {var['nazev']}: výroba, spotřeba, využito"))
        json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
