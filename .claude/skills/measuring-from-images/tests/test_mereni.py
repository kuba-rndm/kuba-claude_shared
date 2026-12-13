"""RUN THIS after any change to the scripts:  python3 tests/test_mereni.py
Checks the A vs B gate of meritko.py (pass, stop, too few references) and the pixel to plan
transform of satelit.py. Offline. Exit 1 on failure."""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SC = os.path.join(HERE, "..", "scripts")
sys.path.insert(0, SC)
import satelit  # noqa: E402

FAIL = []


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)


def meritko(path):
    r = subprocess.run([sys.executable, os.path.join(SC, "meritko.py"), path], capture_output=True, text=True)
    return r.returncode, r.stdout


code, out = meritko(os.path.join(HERE, "priklad_ok.json"))
ok(code == 0 and "použít 15.20" in out, f"priklad_ok: čekám průchod a 15,20 m, mám exit {code}")
code, out = meritko(os.path.join(HERE, "priklad_stop.json"))
ok(code == 2 and "NESEDÍ" in out, f"priklad_stop: čekám zastavení (exit 2), mám {code}")
with tempfile.TemporaryDirectory() as tmp:
    cfg = json.load(open(os.path.join(HERE, "priklad_ok.json"), encoding="utf-8"))
    cfg["reference"] = cfg["reference"][:2]
    p = os.path.join(tmp, "dve.json")
    json.dump(cfg, open(p, "w"))
    code, out = meritko(p)
    ok(code == 2 and "ZASTAVIT" in out, "dvě reference: čekám zastavení")

a = {"kotva_px": [100, 100], "kotva_plan": [0, 0], "rotace_deg": 0, "px_na_m": 10}
ok(satelit.to_plan([200, 100], a) == (10.0, 0.0), "satelit: 100 px vpravo při 10 px/m = 10 m")
a["rotace_deg"] = 90
x, y = satelit.to_plan([200, 100], a)
ok(abs(abs(x) - 0) < 1e-6 and abs(abs(y) - 10) < 1e-6, f"satelit: otočení o 90° přehodí osy, mám {(x, y)}")

if FAIL:
    print("SELHALO:\n  " + "\n  ".join(FAIL))
    sys.exit(1)
print("OK: meritko (průchod, zastavení, málo referencí), satelit (posun, otočení)")
