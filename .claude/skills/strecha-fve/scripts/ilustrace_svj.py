"""RUN THIS: generic isometric add-on illustrations for an apartment building (module M2/M5).

    python3 ilustrace_svj.py out_dir [--patra 3] [--sirka 26] [--hloubka 11]

Writes out_dir/svj_sdileni.svg (sharing within one building: panels, inverter, house box, flats with
their own meters, optional battery and charger, grid), svj_prebytky.svg (01 battery, 02 hot water in
the boiler room, 03 car charging) and svj_nabijecka.svg (inverse colours for a dark slide: a charger on
a reserved space fed from the flat's meter). Schematic, one building stands for all; never presented as
the customer's house. Render with png.py, upload, and save the SVGs to the design system (Ilustrace).
Labels are Czech; edit the label texts below when the job differs (e.g. no boiler room).
"""
import math, sys, os
CFG = {"W": 26, "D": 11, "patra": 3}
C30 = math.cos(math.radians(30)); S30 = 0.5

class Pal:
    def __init__(self, dark=False):
        if dark:
            self.line = "#E6EAF3"; self.top = "#3A4F86"; self.left = "#2E4377"; self.right = "#33487D"
            self.win = "#253A6E"; self.panel = "#0F1F47"; self.panel_line = "#8FA0C8"; self.ground = "#2C4176"
            self.tech_f = "#F89D0E"; self.tech_s = "#FDE6C2"; self.text = "#FFFFFF"; self.grid = "#8FA0C8"
            self.car = "#4A5E92"; self.flow = "#F89D0E"; self.mute = "#C9D1E3"
        else:
            self.line = "#253A6E"; self.top = "#F7F6F2"; self.left = "#E9EAF0"; self.right = "#D8DCE7"
            self.win = "#FFFFFF"; self.panel = "#253A6E"; self.panel_line = "#FFFFFF"; self.ground = "#ECEAE3"
            self.tech_f = "#FDE6C2"; self.tech_s = "#F89D0E"; self.text = "#253A6E"; self.grid = "#253A6E"
            self.car = "#C9D1E3"; self.flow = "#F89D0E"; self.mute = "#5B6788"

class Iso:
    def __init__(self, s=18, dark=False):
        self.s = s; self.items = []; self.top = []; self.p = Pal(dark); self.bb=[1e9,1e9,-1e9,-1e9]
    def P(self, x, y, z=0):
        a, b = ((x - y) * C30 * self.s, (x + y) * S30 * self.s - z * self.s)
        bb = self.bb; bb[0] = min(bb[0], a); bb[1] = min(bb[1], b); bb[2] = max(bb[2], a); bb[3] = max(bb[3], b)
        return a, b
    def pts(self, ps):
        return " ".join(f"{a:.1f},{b:.1f}" for a, b in ps)
    def poly(self, ps3, fill, stroke=None, sw=2.5, dash=None, layer=None):
        ps = [self.P(*p) for p in ps3]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        el = f'<polygon points="{self.pts(ps)}" fill="{fill}" stroke="{stroke or self.p.line}" stroke-width="{sw}" stroke-linejoin="round"{d}/>'
        (layer if layer is not None else self.items).append(el)
    def line(self, ps3, stroke=None, sw=2.5, dash=None, layer=None):
        ps = [self.P(*p) for p in ps3]
        d = f' stroke-dasharray="{dash}"' if dash else ""
        el = f'<polyline points="{self.pts(ps)}" fill="none" stroke="{stroke or self.p.line}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{d}/>'
        (layer if layer is not None else self.items).append(el)
    def box(self, x, y, z, w, d, h, top=None, left=None, right=None, stroke=None, sw=2.5, dash=None):
        p = self.p
        # visible: top, face y+d (left on screen), face x+w (right on screen)
        self.poly([(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)], left or p.left, stroke, sw, dash)
        self.poly([(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)], right or p.right, stroke, sw, dash)
        self.poly([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], top or p.top, stroke, sw, dash)
    def windows_left(self, x, y, z, w, h, floors, per, ww=1.2, wh=1.3, sw=1.6):
        # windows on face y = y (constant), spanning x..x+w
        fh = h / floors
        for f in range(floors):
            for i in range(per):
                cx = x + (i + 0.5) * w / per
                z0 = z + f * fh + fh * 0.35
                self.poly([(cx - ww / 2, y, z0), (cx + ww / 2, y, z0), (cx + ww / 2, y, z0 + wh), (cx - ww / 2, y, z0 + wh)], self.p.win, sw=sw)
    def windows_right(self, x, y, z, d, h, floors, per, ww=1.2, wh=1.3, sw=1.6):
        fh = h / floors
        for f in range(floors):
            for i in range(per):
                cy = y + (i + 0.5) * d / per
                z0 = z + f * fh + fh * 0.35
                self.poly([(x, cy - ww / 2, z0), (x, cy + ww / 2, z0), (x, cy + ww / 2, z0 + wh), (x, cy - ww / 2, z0 + wh)], self.p.win, sw=sw)
    def panels(self, x0, y0, z, w, d, rows, pairs, gap=0.35):
        # east-west pairs: ridge along y, each pair = two tilted quads
        pw = (w - gap * (pairs + 1)) / pairs; pd = (d - gap * (rows + 1)) / rows
        for r in range(rows):
            for c in range(pairs):
                x = x0 + gap + c * (pw + gap); y = y0 + gap + r * (pd + gap)
                hz = 0.45
                self.poly([(x, y, z + 0.1), (x + pw / 2, y, z + hz), (x + pw / 2, y + pd, z + hz), (x, y + pd, z + 0.1)], self.p.panel, self.p.panel_line, 1.4)
                self.poly([(x + pw / 2, y, z + hz), (x + pw, y, z + 0.1), (x + pw, y + pd, z + 0.1), (x + pw / 2, y + pd, z + hz)], self.p.panel, self.p.panel_line, 1.4)
    def tech(self, x, y, z, w, d, h, dash=None):
        p = self.p
        self.box(x, y, z, w, d, h, top=p.tech_f, left=p.tech_f, right=p.tech_f, stroke=p.tech_s, sw=2.5, dash=dash)
    def car(self, x, y, z=0, l=4.4, wdt=1.9):
        p = self.p
        self.box(x, y, z + 0.3, l, wdt, 0.7, top=p.car, left=p.car, right=p.car)
        self.box(x + 1.1, y + 0.15, z + 1.0, l * 0.5, wdt - 0.3, 0.55, top=p.car, left=p.win, right=p.win, sw=2)
    def car_y(self, x, y, z=0, l=4.4, wdt=1.9):
        p = self.p
        self.box(x, y, z + 0.3, wdt, l, 0.7, top=p.car, left=p.car, right=p.car)
        self.box(x + 0.15, y + 1.1, z + 1.0, wdt - 0.3, l * 0.5, 0.55, top=p.car, left=p.win, right=p.win, sw=2)
    def label(self, x, y, z, dx, dy, text, anchor="start", size=36):
        ax, ay = self.P(x, y, z); bx, by = ax + dx, ay + dy
        self.top.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{self.p.mute}" stroke-width="1.6"/>')
        self.top.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="4" fill="{self.p.mute}"/>')
        tx = bx + (8 if anchor == "start" else -8)
        tw = len(text) * size * 0.6
        ex = tx + tw if anchor == "start" else tx - tw
        bb = self.bb; bb[0] = min(bb[0], ex, bx); bb[2] = max(bb[2], ex, bx); bb[1] = min(bb[1], by - size); bb[3] = max(bb[3], by + 12)
        self.top.append(f'<text x="{tx:.1f}" y="{by + 8:.1f}" font-family="IBM Plex Mono, Courier New, monospace" font-size="{size}" fill="{self.p.text}" text-anchor="{anchor}">{text}</text>')
    def lab(self, x, y, z, bx, by, text, anchor="end", size=36):
        ax, ay = self.P(x, y, z)
        self.label(x, y, z, bx - ax, by - ay, text, anchor, size)
    def num(self, x, y, z, n):
        ax, ay = self.P(x, y, z)
        self.top.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="22" fill="#F89D0E"/>')
        self.top.append(f'<text x="{ax:.1f}" y="{ay + 9:.1f}" font-family="IBM Plex Mono, Courier New, monospace" font-size="24" font-weight="600" fill="#253A6E" text-anchor="middle">{n}</text>')
    def svg(self, label, pad=(40, 40, 40, 40)):
        l, t, r, b = pad
        x = self.bb[0] - l; y = self.bb[1] - t; w = self.bb[2] - self.bb[0] + l + r; h = self.bb[3] - self.bb[1] + t + b
        x, y, w, h = round(x), round(y), round(w), round(h)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">\n'
                + "\n".join(self.items + self.top) + "\n</svg>\n")

O='#F89D0E'

def ground(g, x0,y0,x1,y1):
    g.poly([(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)], g.p.ground, stroke='none', sw=0)

def building(g, W=None, D=None, H=None, floors=None, per_front=8, per_side=3):
    W = W or CFG['W']; D = D or CFG['D']; floors = floors or CFG['patra']; H = H or floors * 3.2 + 0.4
    g.box(0,0,0,W,D,H)
    g.windows_left(0,D,0,W,H,floors,per_front)
    g.windows_right(W,0,0,D,H,floors,per_side)
    g.panels(1.0,1.0,H,W-2,D-2,3,7)

def parking(g, x0, y0, n, w=2.6, d=5.0):
    for i in range(n+1):
        x=x0+i*w
        g.line([(x,y0,0),(x,y0+d,0)], stroke=g.p.mute, sw=2)

def s1():
    Wd=CFG['W']; Hd=CFG['patra']*3.2+0.4
    g=Iso(18)
    ground(g,-3,-3,34,22)
    building(g)
    D=11
    # tech on front facade
    g.tech(2.0,D,0.6,1.4,0.35,1.8)          # inverter
    g.tech(4.2,D,0.4,1.2,0.35,2.2)          # HDS (house box) -> navy outline style
    g.tech(6.2,D,0.2,1.3,0.6,1.6,dash="8 6")  # battery optional
    # flows: roof -> down corner -> inverter -> HDS
    g.line([(1.0,D,Hd),(1.0,D,1.6),(2.0,D,1.6)], stroke=O, sw=3.5, dash="10 8")
    g.line([(3.4,D,1.4),(4.2,D,1.4)], stroke=O, sw=3.5, dash="10 8")
    g.line([(5.4,D,2.2),(5.4,D,7.5),(14,D,7.5)], stroke=O, sw=3.5, dash="10 8")
    # parking + car + charger
    parking(g,14,14,4)
    g.car_y(14.35,14.4)
    g.tech(16.4,13.4,0,0.5,0.4,1.5,dash="8 6")   # charger
    g.line([(5.4,D,0.2),(5.4,13.6,0),(16.4,13.6,0)], stroke=O, sw=3.5, dash="10 8")
    # grid
    g.line([(Wd,11,0.05),(Wd+8,11,0.05)], stroke=g.p.grid, sw=3)
    L=-300
    g.lab(12,5,10.5,L,-215,"panely na střeše")
    g.lab(9,D,6.2,L,-95,"byty: vlastní elektroměry")
    g.lab(4.8,D,2.6,L,5,"hlavní domovní skříň")
    g.lab(2.7,D,2.4,L,75,"střídač")
    g.lab(6.8,D+0.6,1.8,L,150,"baterie (volitelně)")
    g.lab(16.6,13.6,1.2,L,280,"nabíječka na stání (volitelně)")
    g.lab(Wd+8,11,0.05,500,330,"síť: jen přebytek","start")
    return g.svg("Izometrie bytového domu: panely na střeše vedou do střídače a hlavní domovní skříně, odtud elektřina do bytů s vlastními elektroměry, volitelně baterie a nabíječka na parkovacím stání, přebytek do sítě")

def s2():
    Wd=CFG['W']; Hd=CFG['patra']*3.2+0.4
    g=Iso(18)
    ground(g,-3,-3,34,22)
    building(g)
    D=11
    g.tech(2.0,D,0.6,1.4,0.35,1.8)          # inverter
    g.tech(3.8,D,0.2,1.6,0.7,1.8)           # battery
    # boiler room cutaway on side face x=26
    g.poly([(Wd,2,0.3),(Wd,7,0.3),(Wd,7,3.0),(Wd,2,3.0)], 'none', stroke=O, sw=2.5, dash="10 8")
    g.tech(Wd+0.05,3.2,0.3,0.05,1.2,2.3)     # tank flat on wall
    g.line([(Wd,8.5,Hd),(Wd,8.5,2.0),(Wd,4.4,2.0)], stroke=O, sw=3.5, dash="10 8")
    g.line([(1.0,D,Hd),(1.0,D,1.6),(2.0,D,1.6)], stroke=O, sw=3.5, dash="10 8")
    g.line([(3.4,D,1.2),(3.8,D,1.2)], stroke=O, sw=3.5, dash="10 8")
    parking(g,14,14,4)
    g.car_y(14.35,14.4)
    g.tech(16.4,13.4,0,0.5,0.4,1.5)
    g.line([(5.4,D,0.2),(5.4,13.6,0),(16.4,13.6,0)], stroke=O, sw=3.5, dash="10 8")
    g.num(4.6,D+0.7,2.6,"01"); g.num(Wd,3.8,3.6,"02"); g.num(16.6,13.6,2.4,"03")
    L=-300
    g.lab(4.6,D+0.7,1.0,L,110,"baterie")
    g.lab(Wd+0.05,3.8,1.5,470,-60,"ohřev vody v kotelně","start")
    g.lab(16.6,13.8,1.0,L,240,"nabíjení auta")
    return g.svg("Izometrie bytového domu s panely: 01 baterie u střídače, 02 elektrický ohřev vody v kotelně, 03 nabíjení auta na parkovacím stání")

def s3():
    g=Iso(30, dark=True)
    ground(g,-2,-2,16,14)
    g.box(0,0,0,10,5,7)
    g.windows_left(0,5,0,10,7,2,3)
    g.windows_right(10,0,0,5,7,2,1)
    g.tech(2.0,5,0.6,1.0,0.25,1.3)     # meter
    parking(g,1.7,7,3)
    g.car_y(4.35,7.4)
    g.tech(6.85,6.6,0,0.45,0.35,1.6)     # wallbox post
    g.line([(2.5,5,0.6),(2.5,6.8,0),(6.85,6.8,0)], stroke=O, sw=4, dash="12 9")
    g.lab(2.5,5.25,1.9,-300,-40,"elektroměr bytu")
    g.lab(7.07,6.77,1.6,330,370,"nabíječka 11 kW","start")
    g.lab(4.9,10.5,0,150,470,"vyhrazené stání","start")
    return g.svg("Izometrie: nabíječka na vyhrazeném parkovacím stání u bytového domu, kabel vede od elektroměru bytu")


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(1)
    out = a[0]; os.makedirs(out, exist_ok=True)
    for k, key in (("--patra", "patra"), ("--sirka", "W"), ("--hloubka", "D")):
        if k in a:
            CFG[key] = float(a[a.index(k) + 1]) if key != "patra" else int(a[a.index(k) + 1])
    for n, f in (("svj_sdileni", s1), ("svj_prebytky", s2), ("svj_nabijecka", s3)):
        open(os.path.join(out, n + ".svg"), "w").write(f())
        print("Uloženo:", os.path.join(out, n + ".svg"))

if __name__ == "__main__":
    main()
