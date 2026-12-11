"""Shading of panels by chimneys, masts and other vertical obstacles.
Read by vypocet.py.

Sun position: NOAA solar position equations (accuracy about 0.1 degree,
plenty for shading minutes). Times are LOCAL CLOCK time in Czechia
(CET, CEST between the last Sunday of March and the last Sunday of October).

Obstacles are vertical cylinders (r) or boxes approximated by a cylinder of
the same footprint, standing on the roof, top at `vrchol_z` (absolute) or at
roof height + `vyska` at their position.
"""
import math
from datetime import date, datetime, timedelta

START_H, END_H = 9, 15        # window from the brief: 9:00 to 15:00
STEP_MIN = 5                  # time step, minutes
# periods from the brief: representative day 21st of the month; pairs are averaged
PERIODS = [("XII", [12]), ("I, XI", [1, 11]), ("II, X", [2, 10]), ("III, IX", [3, 9])]
SAMPLES = 3                   # sample points per panel side (3 x 3 grid)


def _last_sunday(y, m):
    d = date(y, m + 1, 1) - timedelta(days=1) if m < 12 else date(y, 12, 31)
    return d - timedelta(days=(d.weekday() + 1) % 7)


def utc_offset(d):
    return 2 if _last_sunday(d.year, 3) <= d < _last_sunday(d.year, 10) else 1


def sun(lat, lon, dt_utc):
    """(elevation_deg, azimuth_deg clockwise from north) for a UTC datetime."""
    jd = dt_utc.toordinal() + 1721424.5 + (dt_utc.hour + dt_utc.minute / 60) / 24
    t = (jd - 2451545.0) / 36525
    l0 = (280.46646 + t * (36000.76983 + 0.0003032 * t)) % 360
    m = 357.52911 + t * (35999.05029 - 0.0001537 * t)
    e = 0.016708634 - t * (0.000042037 + 0.0000001267 * t)
    mr = math.radians(m)
    c = (math.sin(mr) * (1.914602 - t * (0.004817 + 0.000014 * t))
         + math.sin(2 * mr) * (0.019993 - 0.000101 * t) + math.sin(3 * mr) * 0.000289)
    true_long = l0 + c
    omega = 125.04 - 1934.136 * t
    lam = true_long - 0.00569 - 0.00478 * math.sin(math.radians(omega))
    eps0 = 23 + (26 + (21.448 - t * (46.815 + t * (0.00059 - t * 0.001813))) / 60) / 60
    eps = eps0 + 0.00256 * math.cos(math.radians(omega))
    decl = math.asin(math.sin(math.radians(eps)) * math.sin(math.radians(lam)))
    y = math.tan(math.radians(eps / 2)) ** 2
    l0r = math.radians(l0)
    eq = 4 * math.degrees(y * math.sin(2 * l0r) - 2 * e * math.sin(mr)
                          + 4 * e * y * math.sin(mr) * math.cos(2 * l0r)
                          - 0.5 * y * y * math.sin(4 * l0r) - 1.25 * e * e * math.sin(2 * mr))
    minutes = dt_utc.hour * 60 + dt_utc.minute + dt_utc.second / 60
    tst = (minutes + eq + 4 * lon) % 1440
    ha = math.radians(tst / 4 - 180)
    latr = math.radians(lat)
    cosz = math.sin(latr) * math.sin(decl) + math.cos(latr) * math.cos(decl) * math.cos(ha)
    zen = math.acos(max(-1, min(1, cosz)))
    elev = 90 - math.degrees(zen)
    az = math.degrees(math.atan2(math.sin(ha),
                                 math.cos(ha) * math.sin(latr) - math.tan(decl) * math.cos(latr)))
    return elev, (az + 180) % 360


def sun_samples(lat, lon, year, month):
    d = date(year, month, 21)
    off = utc_offset(d)
    out = []
    t = datetime(d.year, d.month, d.day, START_H, 0)
    end = datetime(d.year, d.month, d.day, END_H, 0)
    while t < end:
        el, az = sun(lat, lon, t - timedelta(hours=off))
        out.append((el, az))
        t += timedelta(minutes=STEP_MIN)
    return out


def _shaded(pt, sunvec, obst):
    """Does the ray from pt toward the sun pass through the vertical cylinder?"""
    (px, py, pz), (sx, sy, sz) = pt, sunvec
    cx, cy, r, zb, zt = obst
    if sz <= 0:
        return False
    a = sx * sx + sy * sy
    if a < 1e-12:
        return False
    bx, by = px - cx, py - cy
    b = 2 * (bx * sx + by * sy)
    c = bx * bx + by * by - r * r
    disc = b * b - 4 * a * c
    if disc < 0:
        return False
    s0, s1 = (-b - math.sqrt(disc)) / (2 * a), (-b + math.sqrt(disc)) / (2 * a)
    s0, s1 = max(s0, 0.0), s1
    if s1 <= 0:
        return False
    # z along the ray inside the cylinder footprint must cross [zb, zt]
    za, zb2 = pz + s0 * sz, pz + s1 * sz
    return min(za, zb2) <= zt and max(za, zb2) >= zb


def cylinders(roof, obstacles):
    """Roof obstacles that cast shade as (cx, cy, r, z_bottom, z_top) in the plan frame."""
    obs = []
    for o in obstacles:
        if o["typ"] not in ("komin", "stozar", "jimac", "antena") and "vyska" not in o \
                and "vrchol_z" not in o:
            continue
        r = float(o.get("r", max(float(o.get("w", 0.3)), float(o.get("d", 0.3))) / 2))
        zb = roof.z(float(o["x"]), float(o["y"])) or roof.okap_z
        if "vrchol_z" in o:
            zt = float(o["vrchol_z"])
        elif "vyska_nad_okapem" in o:
            zt = roof.okap_z + float(o["vyska_nad_okapem"])
        else:
            zt = zb + float(o.get("vyska", 1.0))
        obs.append((float(o["x"]), float(o["y"]), r, zb - 0.5, zt))
    return obs


def shading_minutes(roof, face, panels, obstacles, lat, lon, year):
    """Minutes of shade per panel per period. A panel counts as shaded while
    any of its sample points is in shade (conservative, matches the pilot)."""
    obs = cylinders(roof, obstacles)
    if not obs:
        return {p["id"]: {name: 0 for name, _ in PERIODS} for p in panels}
    sunsets = {m: sun_samples(lat, lon, year, m) for _, ms in PERIODS for m in ms}
    res = {}
    for p in panels:
        pts = []
        for i in range(SAMPLES):
            for j in range(SAMPLES):
                u = p["u"] + p["w"] * (0.05 + 0.9 * i / (SAMPLES - 1))
                v = p["v"] + p["h"] * (0.05 + 0.9 * j / (SAMPLES - 1))
                x, y = face.from_uv(u, v)
                pts.append((x, y, face.zp(x, y) + 0.1))   # panel sits ~10 cm above tiles
        row = {}
        for name, months in PERIODS:
            tot = 0
            for m in months:
                cnt = 0
                for el, az in sunsets[m]:
                    if el <= 0:
                        continue
                    a = math.radians(az - roof.rot)        # image frame
                    ce = math.cos(math.radians(el))
                    vec = (math.sin(a) * ce, -math.cos(a) * ce, math.sin(math.radians(el)))
                    if any(_shaded(pt, vec, ob) for pt in pts for ob in obs):
                        cnt += 1
                tot += cnt * STEP_MIN
            row[name] = int(round(tot / len(months) / 10.0) * 10)
        res[p["id"]] = row
    return res
