"""RUN THIS: building footprint from RÚIAN (ČÚZK).

NETWORK: the URL carries the coordinates to ags.cuzk.cz (public state service, no key). The
footprint is public data; the address you are looking up may not be, keep it out of shared files.

Two steps, so it also works where the shell has no internet (fetch the URL with WebFetch or curl):

    python3 ruian.py url LAT LON [HALF_SIZE_M]   # prints the query URL
    -> fetch it with WebFetch (prompt: "Return the response verbatim as raw
       JSON"), save the JSON with Write to ruian.json
    python3 ruian.py parse ruian.json LAT LON     # footprint in metres

When WebFetch summarises instead of returning the JSON (big buildings, many objects: it refuses
to quote long replies), go by the building code:
    python3 ruian.py kod KOD                      # URL for ONE object, simplified geometry
    -> WebFetch with the prompt "Vypiš vrcholy geometrie jako lon,lat, jeden na řádek, nic jiného"
       and save the lines to vrcholy.txt
    python3 ruian.py radky vrcholy.txt LAT LON    # the same output as parse
The code comes from the first (url) query's list of `kod` values, or from the address in
vdp.cuzk.cz (stavební objekt).

The footprint is the OUTER WALLS (cadastre), not the roof: the roof outline
is the walls plus the overhang. Output frame: x east, y SOUTH (image frame
with north up), metres from the given point. Edge azimuths are true north.
"""
import json
import math
import sys

BASE = ("https://ags.cuzk.cz/arcgis/rest/services/RUIAN/MapServer/3/query"
        "?geometry={x0},{y0},{x1},{y1}&geometryType=esriGeometryEnvelope&inSR=4326"
        "&outSR=4326&spatialRel=esriSpatialRelIntersects&outFields=kod"
        "&returnGeometry=true&f=json")
HALF = 8.0   # default half size of the search box, m (small keeps the reply short)


def m_per_deg(lat):
    p = math.radians(lat)
    return (111412.84 * math.cos(p) - 93.5 * math.cos(3 * p),
            111132.92 - 559.82 * math.cos(2 * p) + 1.175 * math.cos(4 * p))


def url(lat, lon, half=HALF):
    mx, my = m_per_deg(lat)
    dx, dy = half / mx, half / my
    return BASE.format(x0=round(lon - dx, 6), y0=round(lat - dy, 6),
                       x1=round(lon + dx, 6), y1=round(lat + dy, 6))


KOD = ("https://ags.cuzk.cz/arcgis/rest/services/RUIAN/MapServer/3/query?where=kod%3D{kod}"
       "&outFields=kod&returnGeometry=true&outSR=4326&maxAllowableOffset=0.00008&f=json")


def radky(path, lat, lon):
    """Vertices as 'lon,lat' lines (the WebFetch fallback) to the same output as parse()."""
    pts = []
    for ln in open(path, encoding="utf-8"):
        p = [q for q in ln.replace(";", ",").replace(" ", "").split(",") if q]
        if len(p) >= 2:
            try:
                pts.append([float(p[0]), float(p[1])])
            except ValueError:
                pass
    if len(pts) < 3:
        sys.exit("Málo vrcholů: v souboru čekám řádky lon,lat.")
    tmp = path + ".json"
    json.dump({"features": [{"attributes": {"kod": "?"}, "geometry": {"rings": [pts]}}]}, open(tmp, "w"))
    return parse(tmp, lat, lon)


def parse(path, lat, lon):
    with open(path, encoding="utf-8") as fh:
        txt = fh.read()
    txt = txt[txt.index("{"): txt.rindex("}") + 1]
    data = json.loads(txt)
    if "error" in data:
        sys.exit(f"RÚIAN vrátil chybu: {data['error']}")
    mx, my = m_per_deg(lat)
    out = []
    for f in data.get("features", []):
        for ring in f["geometry"]["rings"]:
            pts = [((x - lon) * mx, -(y - lat) * my) for x, y in ring]
            out.append({"kod": f["attributes"].get("kod"), "body": pts})
    if not out:
        print("Žádný stavební objekt v okolí. Zvětšit HALF_SIZE_M nebo zkontrolovat souřadnice.")
        return 2
    for b in out:
        b["plocha"] = abs(_area(b["body"]))
        b["obsahuje_bod"] = _inside(0.0, 0.0, b["body"])
        b["vzdalenost"] = min(math.hypot(x, y) for x, y in b["body"])
    out.sort(key=lambda b: (not b["obsahuje_bod"], b["vzdalenost"]))
    for i, b in enumerate(out):
        where = "bod uvnitř" if b["obsahuje_bod"] else f"{b['vzdalenost']:.1f} m od bodu"
        print(f"{'>>' if i == 0 else '  '} kód {b['kod']}: {b['plocha']:.1f} m², {where}")
    b = out[0]
    pts = b["body"]
    print("\nHrany vybraného objektu (vnější zdi):")
    longest = None
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        ln = math.hypot(x1 - x0, y1 - y0)
        az = math.degrees(math.atan2(x1 - x0, -(y1 - y0))) % 360
        if longest is None or ln > longest[0]:
            longest = (ln, az)
        print(f"  {i + 1}: {ln:.2f} m, azimut {az:.1f}°")
    axis = longest[1] % 90
    print(f"\nHlavní osa budovy: {longest[1]:.1f}° (nejdelší hrana {longest[0]:.2f} m).")
    print(f"Pro obdélníky srovnané s budovou nastav rotace_deg tak, aby osy obrázku "
          f"ležely na osách budovy (kandidáti {axis:.1f}°, {axis + 90:.1f}°, "
          f"{axis + 180:.1f}°, {axis + 270:.1f}°: vyber ten, který odpovídá natočení dronu).")
    print(json.dumps({"kod": b["kod"], "body": [[round(x, 3), round(y, 3)] for x, y in pts]}))
    return 0


def _area(p):
    return 0.5 * sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))


def _inside(x, y, p):
    c = False
    for i in range(len(p)):
        (x0, y0), (x1, y1) = p[i - 1], p[i]
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            c = not c
    return c


if __name__ == "__main__":
    a = sys.argv[1:]
    try:
        if len(a) >= 3 and a[0] == "url":
            print(url(float(a[1]), float(a[2]), float(a[3]) if len(a) > 3 else HALF))
        elif len(a) == 2 and a[0] == "kod":
            print(KOD.format(kod=int(a[1])))
        elif len(a) == 4 and a[0] == "radky":
            sys.exit(radky(a[1], float(a[2]), float(a[3])))
        elif len(a) == 4 and a[0] == "parse":
            sys.exit(parse(a[1], float(a[2]), float(a[3])))
        else:
            sys.exit(__doc__)
    except (ValueError, KeyError) as exc:
        sys.exit(f"Chyba: {exc}")
