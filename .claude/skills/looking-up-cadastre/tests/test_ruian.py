"""RUN THIS after any change to ruian.py:  python3 tests/test_ruian.py
Offline: ruian_priklad.json is a saved RÚIAN reply for a public building on Old Town Square in
Prague (50.08700, 14.42075, box ±6 m). Checks the URL, both parse paths and the outline.
Exit 1 on failure."""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "ruian.py")
FAIL = []


def run(*a):
    return subprocess.run([sys.executable, SCRIPT, *a], capture_output=True, text=True)


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)


u = run("url", "50.087", "14.42075", "6").stdout
ok(u.startswith("https://ags.cuzk.cz/") and "geometry=14.42" in u, "url: špatná adresa dotazu")
ok("kod%3D21642028" in run("kod", "21642028").stdout, "kod: špatná adresa dotazu")

r = run("parse", os.path.join(HERE, "ruian_priklad.json"), "50.08700", "14.42075")
ok(r.returncode == 0, f"parse skončil chybou: {r.stderr.strip()}")
ok(">> kód 21642028" in r.stdout and "bod uvnitř" in r.stdout, "parse: nevybral budovu, ve které bod leží")
last = json.loads(r.stdout.strip().splitlines()[-1])
ok(len(last["body"]) > 4, "parse: obrys má málo vrcholů")

data = json.load(open(os.path.join(HERE, "ruian_priklad.json"), encoding="utf-8"))
ring = next(f for f in data["features"] if f["attributes"]["kod"] == 21642028)["geometry"]["rings"][0]
with tempfile.TemporaryDirectory() as tmp:
    p = os.path.join(tmp, "vrcholy.txt")
    open(p, "w").write("\n".join(f"{x},{y}" for x, y in ring))
    r2 = run("radky", p, "50.08700", "14.42075")
    ok(r2.returncode == 0 and "bod uvnitř" in r2.stdout, "radky: záložní cesta přes vrcholy nefunguje")
    a = sorted(round(v, 1) for v in sum(last["body"], []))
    b = sorted(round(v, 1) for v in sum(json.loads(r2.stdout.strip().splitlines()[-1])["body"], []))
    ok(a == b, "radky: jiný obrys než parse")

if FAIL:
    print("SELHALO:\n  " + "\n  ".join(FAIL))
    sys.exit(1)
print("OK: ruian (url, kod, parse, radky)")
