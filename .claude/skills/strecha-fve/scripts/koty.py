"""RUN THIS: dimensioned face drawings for the offer and the installation card.

    python3 koty.py vysledek.json vystup_dir [--etapa N]

One SVG per used face, `plocha_<A>.svg`: the face seen square on, eave at the bottom,
true lengths on the roof. Overall size, rows from the eave, field offsets from the
corners, obstacles with position and size, clearance zones in grey.
--etapa N draws the installation stage N for the card (see STAGES); the element being
mounted in that stage is yellow, earlier ones navy, later ones absent.
Rails, clips and joints are drawn ORIENTAČNĚ (rail at a quarter of the panel length
from each end, clips every CLIP_STEP): exact spacing comes from K2 Base.
"""
import json
import os
import sys

PAPER, NAVY, NAVY2, PANEL, SUN, GREY, MUTED, WARN = (
    "#F6F3EC", "#253A6E", "#4A5E92", "#2F4BB0", "#F89D0E", "#ECE9E1", "#5B6788", "#B3261E")
S = 90              # px per metre
CLIP_STEP = 1.2     # orientačně, m; the real spacing is in the K2 Base report
STAGES = ["vytyceni", "krajni_clipy", "listy", "dalsi_clipy", "panely", "kontrola"]


def cz(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def face_svg(f, stage=None):
    lay = f["varianty"][f["orientace"]]
    us = [c[0] for c in f["uv"]]
    vs = [c[1] for c in f["uv"]]
    u0, u1, v0, v1 = min(us), max(us), min(vs), max(vs)
    m = 1.7 + 0.55 * max(0, len(f.get("prekazky_uv", [])) - 1)
    X = lambda u: (u - u0 + m) * S
    Y = lambda v: (v1 - v + m * 0.8) * S
    W, H = (u1 - u0 + 2 * m) * S, (v1 - v0 + 1.6 * m) * S
    P = lambda r: " ".join(f"{X(u):.1f},{Y(v):.1f}" for u, v in r)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" '
           f'height="{H:.0f}" role="img" aria-label="Plocha {f["nazev"]} s kótami">',
           f'<polygon points="{P(f["uv"])}" fill="#FFFFFF" stroke="{NAVY}" stroke-width="3"/>']
    for z in lay["zony"]:
        for rings in z.get("uv", []):
            d = " ".join("M" + " L".join(f"{X(u):.1f},{Y(v):.1f}" for u, v in r) + "Z" for r in rings)
            out.append(f'<path d="{d}" fill="{GREY}" fill-rule="evenodd" stroke="none"/>')
    for o in f.get("prekazky_uv", []):
        out.append(f'<polygon points="{P(o["uv"])}" fill="{PAPER}" stroke="{NAVY}" stroke-width="2.5"/>')
    k = STAGES.index(stage) if stage in STAGES else 99
    col = lambda i: SUN if i == k else NAVY
    panels = [p for p in lay["panely"] if not p.get("navic")]
    # rails and clips (orientačně), per row of panels
    if k >= 1:
        rows = sorted({round(p["v"], 3) for p in panels})
        for rv in rows:
            rp = [p for p in panels if abs(p["v"] - rv) < 1e-3]
            a, b = min(p["u"] for p in rp), max(p["u"] + p["w"] for p in rp)
            h = rp[0]["h"]
            for rail_v in (rv + h * 0.25, rv + h * 0.75):
                if k >= 2:
                    out.append(f'<line x1="{X(a - .05):.1f}" y1="{Y(rail_v):.1f}" x2="{X(b + .05):.1f}" '
                               f'y2="{Y(rail_v):.1f}" stroke="{col(2)}" stroke-width="7"/>')
                clips = [a + .1, b - .1]
                if k >= 3:
                    n = max(int((b - a - .2) / CLIP_STEP), 1)
                    clips = [a + .1 + (b - a - .2) * i / n for i in range(n + 1)]
                for i, cu in enumerate(clips):
                    c = col(1) if i in (0, len(clips) - 1) else col(3)
                    out.append(f'<rect x="{X(cu) - 7:.1f}" y="{Y(rail_v) - 7:.1f}" width="14" height="14" fill="{c}"/>')
    if k >= 4 or stage is None:
        many = len(lay["panely"]) > 100       # big roofs: number the rows, not every panel
        for p in lay["panely"]:
            fill = (SUN if k == 4 else PANEL) if not p.get("navic") else "none"
            out.append(f'<rect x="{X(p["u"]):.1f}" y="{Y(p["v"] + p["h"]):.1f}" width="{p["w"] * S:.1f}" '
                       f'height="{p["h"] * S:.1f}" fill="{fill}" stroke="#FFFFFF" stroke-width="3"'
                       f'{" opacity=\".85\"" if k < 99 and k != 4 else ""}/>')
            if not many:
                out.append(f'<text x="{X(p["u"] + p["w"] / 2):.1f}" y="{Y(p["v"] + p["h"] / 2) + 6:.1f}" '
                           f'text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="17" '
                           f'fill="{NAVY if k == 4 else "#FFFFFF"}">{p["id"]}</text>')
        if many:
            rows = {}
            for p in lay["panely"]:
                if not p.get("navic"):
                    rows.setdefault(round(p["v"], 2), []).append(p)
            for i, (v, ps) in enumerate(sorted(rows.items())):
                u = min(q["u"] for q in ps)
                out.append(f'<text x="{X(u) - 10:.1f}" y="{Y(v + ps[0]["h"] / 2) + 6:.1f}" text-anchor="end" '
                           f'font-family="IBM Plex Mono, monospace" font-size="17" fill="{NAVY}">řada {i + 1} · {len(ps)}</text>')
    elif k == 0:   # marking out: the outline of every row, dashed yellow
        for p in panels:
            out.append(f'<rect x="{X(p["u"]):.1f}" y="{Y(p["v"] + p["h"]):.1f}" width="{p["w"] * S:.1f}" '
                       f'height="{p["h"] * S:.1f}" fill="none" stroke="{SUN}" stroke-width="2.5" '
                       f'stroke-dasharray="10 7"/>')
    out += dims(f, lay, panels, X, Y, u0, u1, v0, v1)
    out.append("</svg>")
    return "\n".join(out)


def _area(ring):
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(ring, ring[1:] + ring[:1]))) / 2


def dims(f, lay, panels, X, Y, u0, u1, v0, v1):
    o = []

    def h(a, b, v, label, below=True):
        y = Y(v)
        t = y + 26 if below else y - 10
        o.append(f'<line x1="{X(a):.1f}" y1="{y:.1f}" x2="{X(b):.1f}" y2="{y:.1f}" stroke="{NAVY2}" stroke-width="1.5"/>')
        for x in (a, b):
            o.append(f'<line x1="{X(x):.1f}" y1="{y - 8:.1f}" x2="{X(x):.1f}" y2="{y + 8:.1f}" stroke="{NAVY2}" stroke-width="1.5"/>')
        if (b - a) * S > 34:
            o.append(f'<text x="{(X(a) + X(b)) / 2:.1f}" y="{t:.1f}" text-anchor="middle" '
                     f'font-family="IBM Plex Mono, monospace" font-size="18" fill="{NAVY}">{label}</text>')

    def vd(u, a, b, label, left=True):
        x = X(u)
        mid = (Y(a) + Y(b)) / 2
        o.append(f'<line x1="{x:.1f}" y1="{Y(a):.1f}" x2="{x:.1f}" y2="{Y(b):.1f}" stroke="{NAVY2}" stroke-width="1.5"/>')
        for v in (a, b):
            o.append(f'<line x1="{x - 8:.1f}" y1="{Y(v):.1f}" x2="{x + 8:.1f}" y2="{Y(v):.1f}" stroke="{NAVY2}" stroke-width="1.5"/>')
        if abs(b - a) * S > 34:
            tx = x - 10 if left else x + 24
            o.append(f'<text x="{tx:.1f}" y="{mid:.1f}" text-anchor="middle" transform="rotate(-90 {tx:.1f} {mid:.1f})" '
                     f'font-family="IBM Plex Mono, monospace" font-size="18" fill="{NAVY}">{label}</text>')

    h(u0, u1, v0 - 0.55, cz(u1 - u0))
    vd(u0 - 1.3, v0, v1, cz(v1 - v0))
    rows = sorted({round(p["v"], 3) for p in panels})
    if rows:
        ph = panels[0]["h"]
        last = v0
        for rv in rows:
            if rv - last > .01:
                vd(u0 - .7, last, rv, cz(rv - last))
            vd(u0 - .7, rv, rv + ph, cz(ph, 3))
            last = rv + ph
        if v1 - last > .01:
            vd(u0 - .7, last, v1, cz(v1 - last))
        bottom = sorted([p for p in panels if abs(p["v"] - rows[0]) < 1e-3], key=lambda p: p["u"])
        a, b = bottom[0]["u"], bottom[-1]["u"] + bottom[-1]["w"]
        h(u0, a, v0 - 0.22, cz(a - u0))
        h(a, b, v0 - 0.22, cz(b - a))
        h(b, u1, v0 - 0.22, cz(u1 - b))
    obs = sorted(f.get("prekazky_uv", []), key=lambda o: -_area(o["uv"]))
    for i, ob in enumerate(obs):          # largest first, each on its own dimension row
        ou = [c[0] for c in ob["uv"]]
        ov = [c[1] for c in ob["uv"]]
        a, b, c, d = min(ou), max(ou), min(ov), max(ov)
        top, side = v1 + .45 + i * .5, u1 + .5 + i * .55
        h(u0, a, top, cz(a - u0), below=False)
        if b - a > .15:
            h(a, b, top, cz(b - a), below=False)
        vd(side, v0, c, cz(c - v0), left=False)
        if d - c > .15:
            vd(side, c, d, cz(d - c), left=False)
        o.append(f'<text x="{X((a + b) / 2):.1f}" y="{Y((c + d) / 2) + 6:.1f}" text-anchor="middle" '
                 f'font-family="IBM Plex Mono, monospace" font-size="15" fill="{NAVY}" '
                 f'transform="rotate(-90 {X((a + b) / 2):.1f} {Y((c + d) / 2):.1f})">{ob["nazev"]}</text>')
    o.append(f'<text x="{X(u0):.1f}" y="{Y(v0 - 0.55) + 52:.1f}" font-family="IBM Plex Mono, monospace" '
             f'font-size="16" fill="{MUTED}">okap · kóty v metrech po střeše · plocha {f["nazev"]}</text>')
    o.append(f'<text x="{X(u1):.1f}" y="{Y(v1) - 12:.1f}" text-anchor="end" font-family="IBM Plex Mono, monospace" '
             f'font-size="16" fill="{MUTED}">hřeben</text>')
    return o


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    try:
        res = json.load(open(a[0], encoding="utf-8"))
        os.makedirs(a[1], exist_ok=True)
        stage = a[a.index("--etapa") + 1] if "--etapa" in a else None
        if stage is not None and stage.isdigit():
            stage = STAGES[int(stage)]
        for f in res["plochy"]:
            if f.get("varianty") and f["vhodnost"] == "ano":
                name = f"plocha_{f['nazev']}" + (f"_{stage}" if stage else "") + ".svg"
                open(os.path.join(a[1], name), "w", encoding="utf-8").write(face_svg(f, stage))
                print("Uloženo:", name)
    except (OSError, KeyError, ValueError, IndexError) as exc:
        sys.exit(f"Chyba: {exc}")
