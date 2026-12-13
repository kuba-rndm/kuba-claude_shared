"""RUN THIS after any change to the scripts:  python3 tests/test_slunce_vynos.py
Offline: uses the cached PVGIS answers in tests/pvgis (Prague centre, 35°, south).
Checks the sun position against geometry, the shade model on a box, and vynos.py end to end.
Exit 1 on failure."""
import json
import os
import subprocess
import sys
import tempfile
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(HERE, "..", "scripts")
sys.path.insert(0, SC)
import slunce  # noqa: E402
import stin_rok  # noqa: E402

FAIL = []


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)


# 1. Noon height at the solstices: 90 - lat ± 23,44 (within 0,3°), noon azimuth about 180°.
lat, lon = 50.087, 14.421
for d, exp in ((date(2025, 6, 21), 90 - lat + 23.44), (date(2025, 12, 21), 90 - lat - 23.44)):
    path = slunce.day_path(lat, lon, d, step=1)
    top = max(path, key=lambda r: r[1])
    ok(abs(top[1] - exp) < 0.3, f"{d}: nejvyšší slunce {top[1]:.2f}°, čekám {exp:.2f}°")
    ok(abs(top[2] - 180) < 2, f"{d}: azimut v poledne {top[2]:.1f}°, čekám asi 180°")
ok(slunce.utc_offset(date(2025, 7, 1)) == 2 and slunce.utc_offset(date(2025, 1, 1)) == 1, "letní čas")

# 2. A 20 m wall right south of a panel takes almost all beam light in December; a wall to the north
#    takes nothing in December (the sun stays south) but some in June (sunrise and sunset in the north).
suns = stin_rok.sun_table(lat, lon, 2025, 0)
panel = [[0, 0, 0.1], [1, 0, 0.1], [1, -1, 0.1], [0, -1, 0.1]]
zed_jih = {"obrys": [(-20, 2), (20, 2), (20, 3), (-20, 3)], "z": 20}
zed_sever = {"obrys": [(-20, -4), (20, -4), (20, -3), (-20, -3)], "z": 20}
lj = stin_rok.panel_loss(panel, 0, 180, [zed_jih], suns)
ls = stin_rok.panel_loss(panel, 0, 180, [zed_sever], suns)
ok(lj[11] > 0.95, f"zeď na jihu v prosinci bere {lj[11]:.2f}, čekám skoro 1")
ok(ls[11] < 0.001, f"zeď na severu v prosinci bere {ls[11]:.3f}, čekám 0")
ok(0 < ls[5] < 0.2, f"zeď na severu v červnu bere {ls[5]:.2f}, čekám malý podíl ráno a večer")

# 3. vynos.py offline on the example.
env = dict(os.environ, PVGIS_OFFLINE="1")
with tempfile.TemporaryDirectory() as tmp:
    out = os.path.join(tmp, "v.json")
    r = subprocess.run([sys.executable, os.path.join(SC, "vynos.py"), os.path.join(HERE, "priklad.json"), out,
                        "--cache", os.path.join(HERE, "pvgis")], capture_output=True, text=True, env=env)
    ok(r.returncode == 0, f"vynos.py skončil chybou: {r.stderr.strip()[-300:]}")
    if r.returncode == 0:
        v = json.load(open(out, encoding="utf-8"))
        c = v["celkem"]
        ok(900 < c["rok"] / 2.91 < 1150, f"výnos {c['rok'] / 2.91:.0f} kWh/kWp mimo rozumný rozsah pro Prahu")
        ok(0 < c["ztrata_stin_pct"] < 20, f"ztráta stínem {c['ztrata_stin_pct']} %")
        ok(abs(sum(c["mesice"]) - c["rok"]) <= 12, "měsíce nesčítají na rok")
        ok(any("strom" in k for k in v["k_overeni"]), "odhad výšky stromu chybí v k_overeni")

if FAIL:
    print("SELHALO:\n  " + "\n  ".join(FAIL))
    sys.exit(1)
print("OK: slunce (slunovraty, letní čas), stín (zeď jih a sever), vynos offline")
