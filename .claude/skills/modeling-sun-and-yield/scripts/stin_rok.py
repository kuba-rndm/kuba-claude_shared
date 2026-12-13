"""Year-round shading of panels (or any tilted surface) by obstacles: per month, the share of the
BEAM light on the surface that the obstacles take. Read by vynos.py, which turns it into kWh with
the beam share from PVGIS.

Frame: x east, y SOUTH (plan drawn north up, y down), z up, metres, all from one ground level.
If your plan is rotated, pass rot = the compass azimuth of the plan's "up" direction to sun_table.

Sun: slunce.sun (NOAA), every 15 minutes on the 6th, 15th and 24th of each month, sunrise to
sunset. Each sun position is weighted by clear-sky beam light on the surface plane (Meinel
attenuation x cosine of incidence), so a shaded winter morning counts less than a shaded noon.

Obstacles are vertical prisms {"obrys": [[x, y], ...], "z": top}: chimneys, vents, roof boxes,
neighbouring houses and tree crowns; a cylinder becomes a 16-gon (`cylinder()`). A parapet is the
roof outline with the parapet top: a panel inside it is shaded when the ray leaves the outline
below that top. Test: the first crossing of the ray (from a panel point toward the sun) with the
footprint outline; shaded when the ray is still below the top there.

Not modelled, say so wherever the number is shown: diffuse light taken by near obstacles (PVGIS
handles distant hills), rows of panels shading each other, the electrical effect of a partly
shaded panel in a string (bypass diodes, optimizers). The result is a geometric estimate.
"""
import math
import os
import sys
from datetime import date, datetime, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from slunce import sun, utc_offset  # noqa: E402

DAYS = (6, 15, 24)
STEP_MIN = 15
GRID = 3                      # 3 x 3 sample points per panel


def cylinder(x, y, r, zt, n=16):
    return {"obrys": [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n))
                      for k in range(n)], "z": zt}


def sun_table(lat, lon, year, rot):
    """Per month: arrays of horizontal direction in the drawing frame (dx, dy), tan(elevation),
    and the 3-vector toward the sun in compass terms (for the incidence weight).
    rot: compass azimuth of the plan's up direction (0 = north up)."""
    out = []
    for m in range(1, 13):
        rows = []
        for d in DAYS:
            day = date(year, m, d)
            off = utc_offset(day)
            t = datetime(year, m, d, 0, 0)
            while t.day == d:
                el, az = sun(lat, lon, t - timedelta(hours=off))
                if el > 1:
                    rows.append((el, az))
                t += timedelta(minutes=STEP_MIN)
        el = np.radians([r[0] for r in rows])
        az = np.array([r[1] for r in rows])
        a = np.radians(az - rot)
        out.append({"dx": np.sin(a), "dy": -np.cos(a), "tan": np.tan(el), "el": el,
                    "az": np.radians(az)})
    return out


def weights(st, tilt, azimuth):
    """Clear-sky beam on a plane for each sun sample (relative)."""
    z = np.pi / 2 - st["el"]
    am = 1 / np.maximum(np.cos(z), 0.05)
    beam = 0.7 ** (am ** 0.678)
    t, s = math.radians(tilt), math.radians(azimuth)
    cosi = np.cos(z) * math.cos(t) + np.sin(z) * math.sin(t) * np.cos(st["az"] - s)
    return beam * np.maximum(cosi, 0)


def _shaded(px, py, pz, st, obst):
    """Boolean per sun sample: is the point shaded by the prism?"""
    dx, dy = st["dx"], st["dy"]
    smin = np.full(dx.shape, np.inf)
    pts = obst["obrys"]
    for i in range(len(pts)):
        ax, ay = pts[i]
        bx, by = pts[(i + 1) % len(pts)]
        ex, ey = bx - ax, by - ay
        den = dx * ey - dy * ex
        wx, wy = ax - px, ay - py
        with np.errstate(divide="ignore", invalid="ignore"):
            s = (wx * ey - wy * ex) / den
            u = (wx * dy - wy * dx) / den
        ok = (np.abs(den) > 1e-12) & (s > 1e-6) & (u >= 0) & (u <= 1)
        smin = np.where(ok & (s < smin), s, smin)
    return np.isfinite(smin) & (pz + smin * st["tan"] <= obst["z"])


def _near(px, py, pz, obst, st):
    """Skip prisms that can never reach the point: top below it, or too far for the highest sun."""
    if obst["z"] <= pz:
        return False
    xs = [p[0] for p in obst["obrys"]]
    ys = [p[1] for p in obst["obrys"]]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    rad = max(math.hypot(x - cx, y - cy) for x, y in obst["obrys"])
    reach = (obst["z"] - pz) / max(float(st["tan"].min()), 1e-3)
    return math.hypot(px - cx, py - cy) - rad <= reach


def sample_points(corners):
    """3 x 3 points inside a panel given its 4 corners [(x, y, z)] in order."""
    c = np.array(corners, dtype=float)
    out = []
    for i in range(GRID):
        for j in range(GRID):
            a = 0.05 + 0.9 * i / (GRID - 1)
            b = 0.05 + 0.9 * j / (GRID - 1)
            p = (1 - a) * (1 - b) * c[0] + a * (1 - b) * c[1] + a * b * c[2] + (1 - a) * b * c[3]
            out.append(p)
    return out


def panel_loss(corners, tilt, azimuth, obstacles, suns):
    """12 monthly shares (0..1) of clear-sky beam on the panel taken by the obstacles."""
    pts = sample_points(corners)
    res = []
    for st in suns:
        w = weights(st, tilt, azimuth)
        tot = w.sum()
        if tot <= 0:
            res.append(0.0)
            continue
        lost = 0.0
        for px, py, pz in pts:
            sh = np.zeros(w.shape, dtype=bool)
            for o in obstacles:
                if _near(px, py, pz, o, st):
                    sh |= _shaded(px, py, pz, st, o)
            lost += (w * sh).sum()
        res.append(round(float(lost / tot / len(pts)), 4))
    return res
