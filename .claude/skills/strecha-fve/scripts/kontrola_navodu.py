"""RUN THIS: check a procedure file against its manual PDF (last step before a card goes out).

    python3 kontrola_navodu.py assets/k2/<system>.json [--stranky out_dir]

For every stage, rule and part it takes the numbers (torques, mm, kg, degrees, K2 article
numbers) and looks for them on the pages it cites ("str. N", also N-1 and N+1 because printed
and PDF page numbers can differ). Prints what was not found. Not found = open the page and look:
the number may be only in a drawing (then it is fine, say so) or the file is wrong (fix it).
--stranky renders every cited page to PNG so you can compare the drawings with the steps.
Numbers you checked by eye go into the file as "kontrola_ok": [{"cislo": "700", "kde": "výkres str. 20"}].
Exit 1 when something was not found, 0 when everything was.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PDFDIR = os.path.join(HERE, "..", "references", "navody-pdf")
NUM = re.compile(r"\d+(?:\.\d+)?")


def norm(t):
    t = t.replace(" ", " ").replace(" ", " ")
    t = re.sub(r"(?<=\d) (?=\d{3}\b)", "", t)          # 1 448 -> 1448
    return t.replace(",", ".")


def cisla(t):
    out = []
    for m in NUM.findall(norm(t)):
        m = m.replace(" ", "")
        if len(m.replace(".", "")) >= 2 and m not in ("10", "2026"):   # skip trivial counts
            out.append(m)
    return out


def stranky(z):
    return [int(x) for x in re.findall(r"\d+", z or "")]


def text_stran(pdf, n, cache={}):
    if (pdf, n) not in cache:
        r = subprocess.run(["pdftotext", "-f", str(n), "-l", str(n), "-layout", pdf, "-"], capture_output=True, text=True)
        cache[(pdf, n)] = norm(r.stdout) if r.returncode == 0 else ""
    return cache[(pdf, n)]


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    d = json.load(open(a[0], encoding="utf-8"))
    pdf = os.path.join(PDFDIR, d.get("pdf", ""))
    if not d.get("pdf") or not os.path.exists(pdf):
        sys.exit(f"Chybí PDF návodu (pole 'pdf' v {a[0]}).")
    kusy = []
    for e in d.get("etapy", []):
        t = " ".join(e.get("items", [])) + " " + " ".join(f"{x[1]}" for x in e.get("specs", []))
        kusy.append((f"krok: {e.get('t')}", t, e.get("zdroj")))
    for r in d.get("pravidla", []):
        kusy.append((f"pravidlo: {r.get('co')}", r.get("hodnota", ""), r.get("zdroj")))
    for r in d.get("kusovnik", []):
        if isinstance(r, dict) and re.fullmatch(r"[\d /]+", str(r.get("cislo", ""))):
            kusy.append((f"díl: {r.get('nazev')}", str(r.get("cislo")), "vse"))
    ok = {str(x["cislo"]) for x in d.get("kontrola_ok", [])}     # checked by eye: only in a drawing or the parts page
    allpages = None
    chyby, celkem, pages_seen = 0, 0, set()
    for nazev, t, z in kusy:
        nums = cisla(t)
        if not nums:
            continue
        if z == "vse":
            if allpages is None:
                allpages = norm(subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout).replace(" ", "")
            hay = allpages
        else:
            ps = stranky(z)
            pages_seen.update(ps)
            hay = "".join(text_stran(pdf, p + k) for p in ps for k in (-1, 0, 1) if p + k > 0).replace(" ", "")
        if allpages is None:
            allpages = norm(subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout).replace(" ", "")
        # article numbers (7 digits) live on the parts page: look in the whole manual
        miss = [n for n in nums if n not in ok and n not in hay and not (len(n) == 7 and n.isdigit() and n in allpages)]
        celkem += len(nums)
        if miss:
            chyby += 1
            print(f"NENALEZENO  {nazev} ({z}): {', '.join(miss)}")
    print(f"\n{d.get('system')}: {celkem} čísel, {chyby} položek s čísly, která na citovaných stránkách nejsou v textu.")
    if "--stranky" in a:
        out = a[a.index("--stranky") + 1]
        os.makedirs(out, exist_ok=True)
        for p in sorted(pages_seen):
            subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", "80", "-png", pdf, os.path.join(out, f"str{p:02d}")])
        print(f"Stránky k vizuální kontrole: {out}")
    sys.exit(1 if chyby else 0)


if __name__ == "__main__":
    main()
