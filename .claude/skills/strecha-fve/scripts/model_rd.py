"""RUN THIS: family-house price estimate, monthly production against consumption, yearly benefit
and payback. All inputs come from one JSON, every one with its source; nothing is built in.

    python3 model_rd.py vstup.json vystup.json [mesice.html]

vstup.json
  vyroba    [{"nazev", "kwp", "mesice": [12 values kWh per kWp]}]: `model_rd.vyroba` from vynos.py
  spotreba  yearly consumption, kWh (the customer's figure)
  nakup     [low, mid, high] Kč per kWh bought, with VAT
  vykup     [low, mid, high] Kč per kWh sold
  dph       VAT rate, e.g. 0.12
  cena      rows [{"nazev", "lo", "hi"}] in Kč bez DPH (references/cenik.md, scaled to the job)
  baterie   {"kwh": [from, to], "kc_za_kwh": rate bez DPH}   optional
  scenare   [{"nazev", "podil_doma": 0..1, "baterie": bool}]  shares of the production used at home;
            they are a CHOSEN example and the slide must say so

mesice.html gets a ready 1664 px wide bar chart (production navy, average consumption yellow
line) to paste into a slide. Warns when a scenario uses more at home than the monthly overlap of
production and consumption allows (the upper bound even with perfect shifting inside a month).
"""
import json
import sys

MES = ["led", "úno", "bře", "dub", "kvě", "čvn", "čvc", "srp", "zář", "říj", "lis", "pro"]


def tis(x):
    return round(x / 1000)


def model(v):
    prod = [sum(p["kwp"] * p["mesice"][m] for p in v["vyroba"]) for m in range(12)]
    rok, cons = sum(prod), v["spotreba"]
    strop = sum(min(p, cons / 12) for p in prod)       # flat months: only a bound, not a profile
    dph = 1 + v["dph"]
    lo, hi = sum(r["lo"] for r in v["cena"]), sum(r["hi"] for r in v["cena"])
    cena = {"bez": [lo, hi], "s": [lo * dph, hi * dph], "stred_s": (lo + hi) / 2 * dph,
            "radky": [dict(r, lo_s=r["lo"] * dph, hi_s=r["hi"] * dph) for r in v["cena"]]}
    bat = None
    if v.get("baterie"):
        k0, k1 = v["baterie"]["kwh"]
        r = v["baterie"]["kc_za_kwh"]
        bat = {"bez": [k0 * r, k1 * r], "s": [k0 * r * dph, k1 * r * dph]}
    out = []
    for s in v["scenare"]:
        doma = min(rok * s["podil_doma"], rok)
        ven = rok - doma
        prinos = [doma * v["nakup"][i] + ven * v["vykup"][i] for i in range(3)]
        invest = list(cena["s"]) + [cena["stred_s"]]
        if s.get("baterie") and bat:
            invest = [invest[0] + bat["s"][0], invest[1] + bat["s"][1], invest[2] + sum(bat["s"]) / 2]
        nav = {"nejkratsi": invest[0] / prinos[2], "stred": invest[2] / prinos[1],
               "nejdelsi": invest[1] / prinos[0] if prinos[0] else None}
        out.append(dict(s, doma_kwh=doma, ven_kwh=ven, prinos=prinos, investice=invest, navratnost=nav,
                        nad_stropem=doma > strop + 1))
    return {"mesice": prod, "rok": rok, "spotreba": cons, "strop_doma_kwh": strop,
            "cena": cena, "baterie": bat, "scenare": out}


def chart(m):
    top = max(max(m["mesice"]), m["spotreba"] / 12)
    H = 430
    avg = m["spotreba"] / 12
    y = H - avg / top * (H - 40)
    bars = "".join(
        f'<div style="display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:8px;height:{H}px">'
        f'<p style="font-size:24px;color:#253A6E;background:#F6F3EC;padding:0 8px">{round(p)}</p>'
        f'<div style="width:84px;height:{round(p / top * (H - 40))}px;background:#253A6E"></div></div>'
        for p in m["mesice"])
    months = "".join(f'<p style="font-size:24px;color:#5B6788;text-align:center">{n}</p>' for n in MES)
    grid = "display:grid;grid-template-columns:repeat(12,1fr);gap:16px;width:1664px"
    return (f'<div style="position:relative;width:1664px;height:{H}px">'
            # the line goes first in the DOM, so the value labels stay readable on top of it
            f'<div style="position:absolute;left:0px;top:{round(y)}px;width:1664px;height:6px;background:#F89D0E"></div>'
            f'<div style="position:absolute;left:0px;top:0px;{grid}">{bars}</div></div>'
            f'<div style="{grid};border-top:2px solid #253A6E;padding:8px 0 0 0">{months}</div>')


def main(src, dst, html=None):
    v = json.load(open(src, encoding="utf-8"))
    m = model(v)
    json.dump(m, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Výroba {round(m['rok'])} kWh/rok, spotřeba {m['spotreba']} kWh; v měsících se kryje nejvýš "
          f"{round(m['strop_doma_kwh'])} kWh")
    print("Měsíce:", " ".join(str(round(x)) for x in m["mesice"]))
    c = m["cena"]
    print(f"Cena bez DPH {tis(c['bez'][0])} až {tis(c['bez'][1])} tis., s DPH {tis(c['s'][0])} až {tis(c['s'][1])} tis.")
    if m["baterie"]:
        print(f"Baterie s DPH {tis(m['baterie']['s'][0])} až {tis(m['baterie']['s'][1])} tis.")
    for s in m["scenare"]:
        n = s["navratnost"]
        print(f"  {s['nazev']}: doma {round(s['doma_kwh'])} kWh, přínos {tis(s['prinos'][0])}/{tis(s['prinos'][1])}/"
              f"{tis(s['prinos'][2])} tis. za rok, návratnost {n['nejkratsi']:.0f} / {n['stred']:.0f} / {n['nejdelsi']:.0f} let"
              + ("  KONTROLA: víc, než se v měsících kryje se spotřebou: platí jen se spotřebou navíc" if s["nad_stropem"] else ""))
    if html:
        open(html, "w", encoding="utf-8").write(chart(m))


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(*sys.argv[1:])
