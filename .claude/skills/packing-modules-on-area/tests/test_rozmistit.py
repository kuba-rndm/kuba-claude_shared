"""RUN THIS after any change to rozmistit.py:  python3 tests/test_rozmistit.py
Checks counts on an empty rectangle (computed by hand), that no module enters a clearance zone,
and that near-miss candidates never count in the headline number. Exit 1 on failure."""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "rozmistit.py")
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
from shapely.geometry import box  # noqa: E402
import rozmistit as R  # noqa: E402

FAIL = []


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)


# 1. Empty 10 x 6 m, edge 0,2 m: usable 9,6 x 5,6 m.
#    Portrait 1,134 x 1,762 + 0,02 gap: 8 per row x 3 rows = 24. Landscape: 5 x 4 = 20.
prazdna = {"plocha": [[0, 0], [10, 0], [10, 6], [0, 6]], "okraj": 0.2,
           "modul": {"d": 1.762, "s": 1.134, "mezera": 0.02}}
ok(R.layout(prazdna, "vysku")["pocet"] == 24, "prázdná plocha na výšku: čekám 24")
ok(R.layout(prazdna, "lezato")["pocet"] == 20, "prázdná plocha naležato: čekám 20")

# 2. The example: modules stay out of every zone, candidates are separate, extras marked.
cfg = json.load(open(os.path.join(HERE, "priklad.json"), encoding="utf-8"))
with tempfile.TemporaryDirectory() as tmp:
    out, pic = os.path.join(tmp, "v.json"), os.path.join(tmp, "n.svg")
    r = subprocess.run([sys.executable, SCRIPT, os.path.join(HERE, "priklad.json"), out, pic],
                       capture_output=True, text=True)
    ok(r.returncode == 0, f"skript skončil chybou: {r.stderr.strip()}")
    res = json.load(open(out, encoding="utf-8"))
    ok(os.path.getsize(pic) > 500, "náhled SVG je prázdný")
area, zs = R.zones(cfg)
for o, v in res["varianty"].items():
    ok(0 < v["pocet"] < (24 if o == "vysku" else 20), f"{o}: překážky musí ubrat moduly, mám {v['pocet']}")
    for m in v["moduly"]:
        b = box(m["u"], m["v"], m["u"] + m["w"], m["v"] + m["h"])
        for name, z in zs:
            ok(b.intersection(z).area < 1e-6, f"{o}: modul {m['id']} zasahuje do zóny {name}")
    ok(sum(1 for m in v["moduly"] if m.get("navic")) == max(0, v["pocet"] - 18), f"{o}: špatně označené navíc")
    ok(all(c["zasah_cm"] <= 15 or c["plocha_m2"] <= 0.05 for c in v["kandidati"]), f"{o}: kandidát mimo toleranci")
ok(res["navrh"] == max(res["varianty"], key=lambda o: (res["varianty"][o]["pocet"], o == "vysku")), "návrh není varianta s víc moduly")

if FAIL:
    print("SELHALO:\n  " + "\n  ".join(FAIL))
    sys.exit(1)
print("OK: rozmistit (prázdná plocha 24/20, zóny, kandidáti, navíc)")
