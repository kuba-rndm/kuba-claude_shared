"""RUN THIS when a K2 Base report (PDF) arrives. It is an optional, usually late input: the skill
works without it (quantities XY, ballast "podle K2 Base"); with it the card gets real numbers.

    python3 k2base.py report.pdf k2base.json [--bloky "1=IV,2=III,3=I"]

--bloky maps K2's "Plocha N" to our block or face names (K2 numbers roofs its own way; check the
outline and dimensions on the overview page of each Plocha against the plan before mapping).
Output per Plocha: system, module, building height used by K2, module count, kWp, utilisation
(tlak, sání), module loads, row pitch and maintenance gap, every module block (modules, ballast kg,
self weight kg, area, load kN/m², min. distance to the roof edge, report page), the parts list, and
the report pages for each Plocha. Plus the total parts list. Compare it with the plan: run
`k2base.py ... --kontrola vysledek_rovna.json potvrzeni.json` to list mismatches (module type,
count per block, building height vs parapet height).
"""
import json
import re
import subprocess
import sys


def strany(pdf):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    return [subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", pdf, "-"], capture_output=True, text=True).stdout
            for i in range(1, n + 1)]


def cislo(t):
    return float(t.replace(" ", "").replace(" ", "").replace(",", "."))


def kusovnik(t):
    out = []
    for m in re.finditer(r"^\s*(\d+)\s+(\d{7})\s+(.+?)\s{2,}(\d+)\s+([\d ,]+)\s*kg", t, re.M):
        out.append({"poz": int(m.group(1)), "cislo": m.group(2), "nazev": m.group(3).strip(), "ks": int(m.group(4)),
                    "kg": cislo(m.group(5))})
    return out


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    mapa = {}
    if "--bloky" in a:
        mapa = dict(kv.split("=") for kv in a[a.index("--bloky") + 1].split(","))
    S = strany(a[0])
    hdr = S[0] + S[2]
    rep = {"zdroj": re.sub(r"\s+\d+/\d+$", "", re.sub(r"\s+", " ", re.search(r"K2 Base Report [^|\n]+\|[^|\n]+\|[^\n]+", "\n".join(S)).group(0)).strip()),
           "projekt": (re.search(r"Adresa\s+(.+)", hdr) or [None, ""])[1].strip(),
           "zpracovatel": (re.search(r"Zpracovatel\s+(.+)", hdr) or [None, ""])[1].strip(),
           "plochy": [], "kusovnik_celkem": []}
    cur = None
    for i, t in enumerate(S, 1):
        head = next((l.strip() for l in t.splitlines() if l.strip() and "Connecting Strength" not in l), "")
        m = re.match(r"Plocha (\d+)$", head)
        if m:
            cur = {"plocha": int(m.group(1)), "blok": mapa.get(m.group(1), m.group(1)), "strany": [i], "bloky": [], "pole": []}
            rep["plochy"].append(cur)
            continue
        if cur is None:
            continue
        if head.startswith(f"Plocha {cur['plocha']}") or head.startswith(f"Výsledky | Plocha {cur['plocha']}"):
            cur["strany"].append(i)
        m = re.match(r"Plocha \d+ \| Modulární pole (\d+)$", head)
        if m:
            ms = re.search(r"Montážní systém\s+(.+)", t)
            if ms:
                cur["system"] = ms.group(1).strip()
            r = re.search(r"Rozestup řad\s+Krok údržby\s+([\d,]+) m\s+([\d,]+) m", t, re.S)
            r1 = re.search(r"Rozestup řad\s+([\d,]+) m", t)
            r2 = re.search(r"Krok údržby\s+([\d,]+) m", t)
            roz = cislo(r.group(1)) if r else (cislo(r1.group(1)) if r1 else None)
            kro = cislo(r.group(2)) if r else (cislo(r2.group(1)) if r2 else None)
            cur["pole"].append({"pole": int(m.group(1)), "strana": i, "rozestup_rad_m": roz, "krok_udrzby_m": kro})
        m = re.match(r"Plocha \d+ \| Modulární pole (\d+) \| Blok s moduly (\d+)", head)
        if m:
            odst = [cislo(x) for x in re.findall(r"\((\d+,\d)\)", t)]
            zat = [cislo(x) for x in re.findall(r"(?<![\d,(])(\d{1,3},\d)(?![\d)])", t.split("Střecha")[0])]
            cur.setdefault("bloky_strany", {})[int(m.group(2))] = {"strana": i, "min_odstup_m": min(odst) if odst else None}
        if head.startswith("Výsledky | Plocha") and "Systém" in t and "Vytížení" in t:
            r = re.search(r"Plocha\s+(\S.+?)\s{2,}(AIKO\S*|\S+-\S+)\s.*?\s([\d,]+)\s+(\d+)\s+([\d.]+) kWp", t, re.S)
            cur["vyska_m"] = cislo(re.search(r"\s([\d]+,\d\d)\s+\d+\s+[\d.]+ kWp", t).group(1))
            cur["pocet"] = int(re.search(r"\s[\d]+,\d\d\s+(\d+)\s+[\d.]+ kWp", t).group(1))
            cur["kwp"] = float(re.search(r"([\d.]+) kWp", t).group(1))
            cur["modul"] = re.search(r"Název\s+(.+)", t).group(1).strip()
            cur["modul_kg"] = cislo(re.search(r"Hmotnost\s+([\d,]+) kg", t).group(1))
            cur["svorky"] = {"stredova": re.search(r"Svorka modulů\s+(.+)", t).group(1).strip(),
                             "koncova": re.search(r"Koncová svorka\s+(.+)", t).group(1).strip()}
            cur["kapacita_zateze_kg"] = {k: cislo(v) for k, v in re.findall(r"(SpeedPorter|Porter)\s+([\d,]+) kg", t)}
            cur["vytizeni_pct"] = {k.lower(): cislo(v) for k, v in re.findall(r"(Tlak|Sání)\s+([\d,]+)%", t)}
            r = re.search(r"únosnost\s+([\d,]+) kPa\s+(-?[\d,]+) kPa.*?použitelnosti\s+([\d,]+) kPa\s+(-?[\d,]+) kPa", t, re.S)
            if r:
                cur["zatizeni_modulu_kpa"] = {"unosnost": [cislo(r.group(1)), cislo(r.group(2))], "pouzitelnost": [cislo(r.group(3)), cislo(r.group(4))]}
        if "Konkrétní zatížení" in t:
            for m2 in re.finditer(r"Blok (\d+)\s+(\d+)\s+([\d ,]+?)\s{2,}([\d ,]+?)\s{2,}([\d ,]+) m²\s+([\d,]+)", t):
                cur["bloky"].append({"blok_k2": int(m2.group(1)), "moduly": int(m2.group(2)), "zatez_kg": cislo(m2.group(3)),
                                     "vlastni_hmotnost_kg": cislo(m2.group(4)), "plocha_m2": cislo(m2.group(5)), "zatizeni_kn_m2": cislo(m2.group(6))})
            r = re.search(r"Součet\s+(\d+)\s+([\d ,]+?)\s{2,}([\d ,]+?)\s{2,}([\d,]+)", t)
            if r:
                cur["soucet"] = {"moduly": int(r.group(1)), "zatez_kg": cislo(r.group(2)), "vlastni_hmotnost_kg": cislo(r.group(3)),
                                 "zatizeni_strechy_kn_m2": cislo(r.group(4))}
        if head.startswith(f"Plocha {cur['plocha']} | Seznam položek"):
            cur["kusovnik"] = kusovnik(t)
        if head == "Seznam položek":
            rep["kusovnik_celkem"] = kusovnik(t)
    for p in rep["plochy"]:
        for b in p["bloky"]:
            b.update(p.get("bloky_strany", {}).get(b["blok_k2"], {}))
        p.pop("bloky_strany", None)
    json.dump(rep, open(a[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for p in rep["plochy"]:
        print(f"Plocha {p['plocha']} = {p['blok']}: {p.get('pocet')} modulů, {p.get('kwp')} kWp, výška {p.get('vyska_m')} m, "
              f"zátěž {p.get('soucet', {}).get('zatez_kg')} kg, bloků {len(p['bloky'])}, strany {p['strany'][0]} až {p['strany'][-1]}")
    print("Celkem:", ", ".join(f"{r['nazev']} {r['ks']}" for r in rep["kusovnik_celkem"]))
    if "--kontrola" in a:
        i = a.index("--kontrola")
        R = json.load(open(a[i + 1], encoding="utf-8"))
        P = json.load(open(a[i + 2], encoding="utf-8"))
        bl = {b["nazev"]: b for b in R["bloky"]}
        for p in rep["plochy"]:
            b = bl.get(p["blok"])
            if not b:
                print(f"POZOR Plocha {p['plocha']}: blok '{p['blok']}' v plánku není (zadej --bloky)")
                continue
            n = P.get("panely", {}).get(p["blok"])
            if n is not None and n != p.get("pocet"):
                print(f"ROZDÍL blok {p['blok']}: plánek {n} panelů, K2 {p.get('pocet')}")
            if b.get("atika_z") and p.get("vyska_m") and abs(b["atika_z"] - p["vyska_m"]) > 0.5:
                print(f"ROZDÍL blok {p['blok']}: K2 počítá výšku {p['vyska_m']} m, atika je {b['atika_z']} m (vítr, zátěž)")
            typ = P.get("panel", {}).get("typ", "")
            if typ and typ.split("-")[1] not in p.get("modul", ""):
                print(f"ROZDÍL blok {p['blok']}: panel v plánku {typ}, v K2 {p.get('modul')}")


if __name__ == "__main__":
    main()
