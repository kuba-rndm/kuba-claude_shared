"""Step drawings for the flat-roof installation card (used by montaz_rovna.py, no CLI).

For the konstrukce slide: `python3 kresby_rovna.py rez out.svg` writes the section with every layer
mounted (panels navy, nothing yellow), one east-west pair, xmlns and a pixel size, about 2,6 : 1.
Two schematic drawings per step, both in mm: `pudorys(stage, done)` is a piece of the field
(3 east-west pairs x 2 rows) from above, `rez(stage, done)` the east-west section through one row.
`stage` = layers mounted in this step (yellow), `done` = layers from earlier steps (navy), the
rest is not drawn or ghosted. Layers: pole, mat, rail, pravouhlost, roztec, sd_peak, zatez,
porter, modul, kabel. Everything is SCHEMATIC: no real spacing, the card says so.
"""
import math

NAVY, NAVY2, YEL, GREY, GFILL, LINE, MUTED = "#253A6E", "#4A5E92", "#F89D0E", "#8A90A0", "#D9D6CC", "#C9CDD8", "#5B6788"
D, S, T = 1762, 1134, math.radians(10)
PW = 2 * S * math.cos(T) + 100          # one east-west pair across x
RW = D + 40                             # one row along y
NP, NR = 3, 2


def _c(layer, stage, done):
    return YEL if layer in stage else (NAVY if layer in done else None)


def pudorys(stage, done):
    vis = set(stage) | set(done)
    W, H = NP * PW, NR * RW
    m = 900
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-m} {-m} {W + 2 * m} {H + 2 * m}" role="img" aria-label="Pole shora, schematicky">',
         f'<rect x="{-m + 100}" y="{-m + 100}" width="{W + 2 * m - 200}" height="{H + 2 * m - 200}" fill="#F7F6F2" stroke="{NAVY}" stroke-width="40"/>']
    c = _c("pole", stage, done)
    if c or "pole" in vis:
        o.append(f'<rect x="-120" y="-120" width="{W + 240}" height="{H + 240}" fill="none" stroke="{c or NAVY}" stroke-width="30" stroke-dasharray="160 110"/>')
        o.append(f'<text x="{-m + 160}" y="{-m + 330}" font-family="IBM Plex Mono, monospace" font-size="170" fill="{MUTED}">atika</text>')
    else:
        o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="{LINE}" stroke-width="20" stroke-dasharray="80 80"/>')
    sup_x = [i * PW + f for i in range(NP) for f in (60, PW / 2, PW - 60)]
    rails_y = [r * RW + f for r in range(NR) for f in (120, RW - 120)]
    c = _c("rail", stage, done)
    if c:
        for y in rails_y:
            o.append(f'<rect x="0" y="{y - 35}" width="{W}" height="70" fill="{c}"/>')
    c = _c("mat", stage, done)
    if c:
        for x in sup_x:
            for y in rails_y:
                o.append(f'<rect x="{x - 110}" y="{y - 110}" width="220" height="220" fill="{c}" opacity=".85"/>')
    c = _c("sd_peak", stage, done)
    if c:
        for i in range(NP):
            for y in rails_y:
                for f in (60, PW - 60):
                    o.append(f'<rect x="{i * PW + f - 60}" y="{y - 60}" width="120" height="120" fill="{c}"/>')
                xm = i * PW + PW / 2
                o.append(f'<path d="M{xm - 90} {y + 70} L{xm} {y - 90} L{xm + 90} {y + 70}z" fill="{c}"/>')
    c = _c("porter", stage, done)
    if c:
        for i in range(NP):
            for r in range(NR):
                for f in (330, PW - 330 - 380):
                    o.append(f'<rect x="{i * PW + f}" y="{r * RW + 300}" width="380" height="{RW - 600}" fill="none" stroke="{c}" stroke-width="40"/>')
    c = _c("zatez", stage, done)
    if c:
        for i in range(NP):
            for r in range(NR):
                for f in (350, PW - 350 - 340):
                    for k in range(3 if "porter" in vis else 1):
                        o.append(f'<rect x="{i * PW + f}" y="{r * RW + 380 + k * 360}" width="340" height="300" fill="{GFILL if c == NAVY else c}" stroke="{GREY}" stroke-width="15"/>')
    c = _c("modul", stage, done)
    if c:
        for i in range(NP):
            for r in range(NR):
                for half in (0, 1):
                    x = i * PW + 50 + half * (PW / 2)
                    fill = c if c == YEL else (NAVY if half else NAVY2)
                    o.append(f'<rect x="{x}" y="{r * RW + 20}" width="{PW / 2 - 60}" height="{RW - 40}" fill="{fill}" stroke="#FFFFFF" stroke-width="30"/>')
    c = _c("kabel", stage, done)
    if c:
        o.append(f'<path d="M-400 {H + 400} H{W + 400}" stroke="{c}" stroke-width="90" fill="none"/>')
        o.append(f'<path d="M{W} {H - 100} V{H + 400}" stroke="{c}" stroke-width="40" fill="none" stroke-dasharray="80 60"/>')
    c = YEL if "pravouhlost" in stage else None      # helper layers show only in their own step
    if c:
        o.append(f'<path d="M0 0 L1800 0 L0 2400 z" fill="none" stroke="{c}" stroke-width="50"/>')
        o.append(f'<text x="350" y="900" font-family="IBM Plex Mono, monospace" font-size="230" fill="{c}">3-4-5</text>')
    c = YEL if "roztec" in stage else None
    if c:
        y0, y1 = rails_y[0], rails_y[1]
        o.append(f'<path d="M{W + 300} {y0} V{y1} M{W + 180} {y0} H{W + 420} M{W + 180} {y1} H{W + 420}" stroke="{c}" stroke-width="40" fill="none"/>')
        o.append(f'<text x="{W + 400}" y="{(y0 + y1) / 2}" font-family="IBM Plex Mono, monospace" font-size="200" fill="{c}" transform="rotate(90 {W + 400} {(y0 + y1) / 2})" text-anchor="middle">Lm</text>')
    o.append("</svg>")
    return "".join(o)


VSE = ["pole", "mat", "rail", "pravouhlost", "roztec", "sd_peak", "zatez", "porter", "modul", "kabel"]


def rez(stage, done, par=2, slide=False):
    vis = set(stage) | set(done)
    W = par * PW
    hp = 100 + S * math.sin(T)
    vb = (-300, -700, W + 600, 1150) if slide else (-300, -560, W + 600, 820)
    size = f' width="1600" height="{1600 * vb[3] / vb[2]:.0f}"' if slide else ""
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}"{size} role="img" aria-label="Řez východ-západ, schematicky">',
         f'<rect x="-300" y="0" width="{W + 600}" height="160" fill="#ECE9E1"/>',
         f'<line x1="-300" y1="0" x2="{W + 300}" y2="0" stroke="{NAVY}" stroke-width="16"/>']
    for x in range(-300, int(W) + 300, 120):
        o.append(f'<line x1="{x}" y1="160" x2="{x + 100}" y2="40" stroke="{GREY}" stroke-width="6"/>')
    o.append(f'<text x="-260" y="250" font-family="IBM Plex Mono, monospace" font-size="80" fill="{MUTED}">hydroizolace</text>')
    o.append(f'<text x="-260" y="-470" font-family="IBM Plex Mono, monospace" font-size="80" fill="{MUTED}">západ</text>')
    o.append(f'<text x="{W + 260}" y="-470" text-anchor="end" font-family="IBM Plex Mono, monospace" font-size="80" fill="{MUTED}">východ</text>')
    pts = [i * PW + f for i in range(par) for f in (60, PW / 2, PW - 60)]
    c = _c("mat", stage, done)
    if c:
        for x in pts:
            o.append(f'<rect x="{x - 130}" y="-40" width="260" height="40" fill="{c}"/>')
    c = _c("rail", stage, done)
    if c:
        o.append(f'<rect x="0" y="-90" width="{W}" height="50" fill="{c}"/>')
    c = _c("sd_peak", stage, done)
    if c:
        for i in range(par):
            for f in (60, PW - 60):
                o.append(f'<rect x="{i * PW + f - 25}" y="-170" width="50" height="100" fill="{c}"/>')
            xm = i * PW + PW / 2
            o.append(f'<path d="M{xm - 70} -70 L{xm - 15} {-70 - hp} H{xm + 15} L{xm + 70} -70z" fill="{c}"/>')
    c = _c("porter", stage, done)
    if c:
        for i in range(par):
            for f in (PW / 2 - 110 - 420, PW / 2 + 110):  # porters near the ridge (Kuba 20. 11.)
                o.append(f'<path d="M{i * PW + f} -70 v-60 h420 v60" fill="none" stroke="{c}" stroke-width="22"/>')
    c = _c("zatez", stage, done)
    if c:
        for i in range(par):
            for f in (PW / 2 - 90 - 380, PW / 2 + 90):  # ballast under the high part, never touching a panel
                n = 2 if "porter" in vis else 1
                for k in range(n):
                    o.append(f'<rect x="{i * PW + f}" y="{-130 - (k + 1) * 50}" width="380" height="46" fill="{GFILL if c == NAVY else c}" stroke="{GREY}" stroke-width="6"/>')
    c = _c("modul", stage, done)
    if c:
        for i in range(par):
            x0, xm, x1 = i * PW + 60, i * PW + PW / 2, i * PW + PW - 60
            for a, b, col in ((x0, xm - 10, NAVY2), (xm + 10, x1, NAVY)):
                ya, yb = (-170, -70 - hp) if a == x0 else (-70 - hp, -170)
                fill = c if c == YEL else col
                o.append(f'<path d="M{a} {ya - 10} L{b} {yb - 10} L{b} {yb - 45} L{a} {ya - 45}z" fill="{fill}"/>')
            for x, y in ((x0, -215), (xm, -115 - hp), (x1, -215)):
                o.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{YEL if "modul" in stage else NAVY}"/>')
    c = _c("kabel", stage, done)
    if c:
        o.append(f'<rect x="{PW - 160}" y="-150" width="320" height="60" fill="none" stroke="{c}" stroke-width="20"/>')
    for lay, lab in (("pole", "odstup od atiky"), ("pravouhlost", "kontrola rohů"), ("roztec", "rozteč podle délky modulu")):
        if lay in stage:
            o.append(f'<text x="{W / 2}" y="-330" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="110" fill="{YEL}">{lab}: viz pohled shora</text>')
    o.append("</svg>")
    return "".join(o)


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3 or sys.argv[1] != "rez":
        sys.exit(__doc__)
    open(sys.argv[2], "w", encoding="utf-8").write(rez([], VSE, par=1, slide=True))
    print("Uloženo:", sys.argv[2])


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3 or sys.argv[1] != "rez":
        sys.exit(__doc__)
    open(sys.argv[2], "w", encoding="utf-8").write(rez([], VSE, par=1, slide=True))
    print("Uloženo:", sys.argv[2])
