"""RUN THIS: sun position for a place and time, or the sun path of one day.

    python3 slunce.py LAT LON YYYY-MM-DD [--krok 30] [--utc 1]

Prints local clock time, elevation and azimuth (degrees clockwise from north) from sunrise to
sunset. --utc = standard-time offset of the place in hours (1 = Central Europe); EU summer time
(last Sunday of March to last Sunday of October) is added automatically. Import `sun()` and
`utc_offset()` in other scripts (stin.py does).

Sun position: NOAA solar position equations, accuracy about 0.1 degree, enough for shading.
Offline, no data leaves the machine.
"""
import math
import sys
from datetime import date, datetime, timedelta


def _last_sunday(y, m):
    d = date(y, m + 1, 1) - timedelta(days=1) if m < 12 else date(y, 12, 31)
    return d - timedelta(days=(d.weekday() + 1) % 7)


def utc_offset(d, base=1):
    """Hours to add to UTC for local clock time on day d (EU summer-time rule)."""
    return base + 1 if _last_sunday(d.year, 3) <= d < _last_sunday(d.year, 10) else base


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
    omega = 125.04 - 1934.136 * t
    lam = l0 + c - 0.00569 - 0.00478 * math.sin(math.radians(omega))
    eps0 = 23 + (26 + (21.448 - t * (46.815 + t * (0.00059 - t * 0.001813))) / 60) / 60
    eps = eps0 + 0.00256 * math.cos(math.radians(omega))
    decl = math.asin(math.sin(math.radians(eps)) * math.sin(math.radians(lam)))
    y = math.tan(math.radians(eps / 2)) ** 2
    l0r = math.radians(l0)
    eq = 4 * math.degrees(y * math.sin(2 * l0r) - 2 * e * math.sin(mr)
                          + 4 * e * y * math.sin(mr) * math.cos(2 * l0r)
                          - 0.5 * y * y * math.sin(4 * l0r) - 1.25 * e * e * math.sin(2 * mr))
    minutes = dt_utc.hour * 60 + dt_utc.minute + dt_utc.second / 60
    ha = math.radians(((minutes + eq + 4 * lon) % 1440) / 4 - 180)
    latr = math.radians(lat)
    cosz = math.sin(latr) * math.sin(decl) + math.cos(latr) * math.cos(decl) * math.cos(ha)
    elev = 90 - math.degrees(math.acos(max(-1, min(1, cosz))))
    az = math.degrees(math.atan2(math.sin(ha),
                                 math.cos(ha) * math.sin(latr) - math.tan(decl) * math.cos(latr)))
    return elev, (az + 180) % 360


def day_path(lat, lon, d, step=30, base=1):
    off = utc_offset(d, base)
    t = datetime(d.year, d.month, d.day)
    out = []
    while t.day == d.day:
        el, az = sun(lat, lon, t - timedelta(hours=off))
        if el > 0:
            out.append((t.strftime("%H:%M"), el, az))
        t += timedelta(minutes=step)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3:
        sys.exit(__doc__)
    step = int(a[a.index("--krok") + 1]) if "--krok" in a else 30
    base = float(a[a.index("--utc") + 1]) if "--utc" in a else 1
    try:
        d = date.fromisoformat(a[2])
        rows = day_path(float(a[0]), float(a[1]), d, step, base)
    except ValueError as exc:
        sys.exit(f"Chyba: {exc}")
    print("čas    výška  azimut")
    for hm, el, az in rows:
        print(f"{hm}  {el:5.1f}°  {az:5.1f}°")
    if rows:
        top = max(rows, key=lambda r: r[1])
        print(f"Nejvýš {top[1]:.1f}° v {top[0]}, nad obzorem {rows[0][0]} až {rows[-1][0]} (krok {step} min).")
