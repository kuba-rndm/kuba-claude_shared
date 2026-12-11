"""RUN THIS: schematic mounting detail for the offer and the card (step 5).

    python3 detail.py k2.json detail.svg

A cut parallel to the eave: roof covering, fixing to the roof, rail, panel and
clamps. Schematic, NOT to scale, labelled as such. Every label comes from k2.json
(the K2 manual or K2 Base report the user gave), nothing from memory:

{"system": "K2 BasicRail FlexAdapter",
 "krytina": "vlnity_plech" | "trapez" | "tasky",
 "popisky": {"kotveni": "BasicClip + CSM adaptér, šroub 6 × 38 mm s těsnicí podložkou",
             "lista": "BasicRail", "svorka": "svorka modulu, 16 Nm",
             "krytina": "vlnitý plech, ocel ≥ 0,4 mm", "odstup": "≥ 50 mm od konce lišty"}}
Colours: building navy, panel blue, mounting in the second navy. No yellow:
yellow is reserved for electrical technology.
"""
import json
import math
import sys

PAPER, NAVY, NAVY2, PANEL, MUTED = "#F6F3EC", "#253A6E", "#4A5E92", "#253A6E", "#5B6788"
W, H = 900, 420


def covering(kind, y0):
    """Profile of the roof covering seen along the eave, as an SVG path."""
    pts = []
    if kind == "vlnity_plech":
        for i in range(0, 801):
            x = 50 + i
            pts.append((x, y0 - 14 * math.sin(i / 800 * 2 * math.pi * 9)))
        crests = [50 + (k + 0.25) * 800 / 9 for k in range(9)]
    elif kind == "trapez":
        step = 800 / 6
        for k in range(6):
            x = 50 + k * step
            pts += [(x, y0), (x + step * 0.2, y0), (x + step * 0.3, y0 - 30),
                    (x + step * 0.6, y0 - 30), (x + step * 0.7, y0)]
        pts.append((850, y0))
        crests = [50 + (k + 0.45) * step for k in range(6)]
    else:  # tasky
        step = 800 / 8
        for k in range(8):
            x = 50 + k * step
            pts += [(x, y0), (x + step * 0.5, y0 - 18), (x + step, y0)]
        crests = [50 + (k + 0.5) * step for k in range(8)]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return d, crests


def build(k2):
    lab = k2.get("popisky", {})
    kind = k2.get("krytina", "tasky")
    y0 = 300
    d, crests = covering(kind, y0)
    top = y0 - (14 if kind == "vlnity_plech" else 30 if kind == "trapez" else 18)
    fix = [crests[1], crests[len(crests) // 2], crests[-2]]
    rail_y = top - 34
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
         f'role="img" aria-label="Detail uchycení panelu: {_e(k2.get("system", "systém XY"))}">',
         f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="3"/>',
         f'<path d="{d} L850,{y0 + 40} L50,{y0 + 40} Z" fill="#E9E4D8" stroke="none"/>',
         f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="3"/>']
    for x in fix:   # clip or hook on the crest, screw into the covering
        s.append(f'<rect x="{x - 16:.1f}" y="{rail_y + 10:.1f}" width="32" height="{top - rail_y - 10:.1f}" '
                 f'fill="{PAPER}" stroke="{NAVY2}" stroke-width="2.5"/>')
        s.append(f'<line x1="{x:.1f}" y1="{rail_y + 14:.1f}" x2="{x:.1f}" y2="{y0 + 10:.1f}" '
                 f'stroke="{NAVY2}" stroke-width="2" stroke-dasharray="5 4"/>')
    s.append(f'<rect x="110" y="{rail_y - 6}" width="680" height="16" fill="{NAVY2}"/>')       # rail
    s.append(f'<rect x="160" y="{rail_y - 40}" width="580" height="34" fill="{PANEL}"/>')      # panel
    for x in (148, 740):   # end clamps
        s.append(f'<path d="M{x} {rail_y - 6} v-40 h12 v6 h-6 v34 z" fill="{NAVY2}"/>')
    s.append(f'<text x="300" y="{rail_y - 18}" fill="#FFFFFF" font-family="IBM Plex Mono, monospace" '
             f'font-size="14" text-anchor="middle">panel</text>')
    callouts = [
        (fix[0], rail_y + 30, 70, 380, lab.get("kotveni", "kotvení XY")),
        (450, rail_y + 2, 420, 120, lab.get("lista", "lišta XY")),
        (744, rail_y - 30, 590, 120, lab.get("svorka", "svorka XY")),
        (fix[-1] + 60, y0 + 6, 560, 380, lab.get("krytina", "krytina XY")),
    ]
    if lab.get("odstup"):
        callouts.append((150, rail_y + 2, 90, 120, lab["odstup"]))
    for x, y, tx, ty, t in callouts:
        s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx - 8:.1f}" y2="{ty - 5:.1f}" stroke="{NAVY}" stroke-width="1.2"/>')
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{NAVY}"/>')
        s.append(f'<text x="{tx:.1f}" y="{ty:.1f}" fill="{NAVY}" font-family="IBM Plex Mono, monospace" '
                 f'font-size="15">{_e(t)}</text>')
    s.append(f'<text x="850" y="{H - 14}" fill="{MUTED}" font-family="IBM Plex Mono, monospace" font-size="13" '
             f'text-anchor="end">{_e(k2.get("system", "systém XY"))} · schéma, bez měřítka</text>')
    s.append("</svg>")
    return "\n".join(s)


def _e(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            k2 = json.load(fh)
        with open(sys.argv[2], "w", encoding="utf-8") as fh:
            fh.write(build(k2))
        print(f"Detail uložen: {sys.argv[2]}")
    except (OSError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
