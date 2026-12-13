"""RUN THIS after any change to nahled.py:  python3 tests/test_nahled.py
The sample deck passes; a copy with an unfilled slot, a wrong kWp, a wrong Wp, XY and a local
path is stopped with one KONTROLA line each. Checks only (no Playwright). Exit 1 on failure."""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "nahled.py")
RULES = ["--hodnota", r"(\d+(?:,\d+)?)\s*kWp=9,7", "--hodnota", r"(\d{3})\s*Wp=485"]
FAIL = []


def run(src, out):
    return subprocess.run([sys.executable, SCRIPT, src, out, "--jen-kontrola", *RULES], capture_output=True, text=True)


def ok(cond, msg):
    if not cond:
        FAIL.append(msg)


with tempfile.TemporaryDirectory() as tmp:
    r = run(os.path.join(HERE, "ukazka", "slides"), os.path.join(tmp, "a"))
    ok(r.returncode == 0 and "kontrol: 0" in r.stdout, f"ukázka má projít, mám: {r.stdout.strip()}")
    bad = os.path.join(tmp, "spatne")
    shutil.copytree(os.path.join(HERE, "ukazka"), bad)
    p = os.path.join(bad, "slides", "navrh.html")
    s = open(p, encoding="utf-8").read()
    s = s.replace("9,7</b>", "9,2</b>").replace("485 Wp", "420 Wp").replace("Dvacet", "{{N_SLOVY}}")
    s += '<img src="/home/nekdo/obr.png"><p>cena XY Kč</p>'
    open(p, "w", encoding="utf-8").write(s)
    r = run(os.path.join(bad, "slides"), os.path.join(tmp, "b"))
    ok(r.returncode == 1, "chybný deck musí skončit kódem 1")
    for needle in ("{{N_SLOVY}}", "9,2 místo potvrzeného 9,7", "420 místo potvrzeného 485", "zbylo XY", "lokální cesta"):
        ok(needle in r.stdout, f"chybí kontrola: {needle}")

if FAIL:
    print("SELHALO:\n  " + "\n  ".join(FAIL))
    sys.exit(1)
print("OK: nahled (ukázka projde; slot, kWp, Wp, XY a lokální cesta zastaví)")
