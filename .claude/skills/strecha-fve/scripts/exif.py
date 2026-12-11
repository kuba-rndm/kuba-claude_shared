"""RUN THIS: GPS, time, focal length and drone attitude from photos (step 1).

    python3 exif.py foto1.jpg [foto2.jpg ...]

Prints one JSON object per file. DJI drones also store relative altitude and
gimbal pitch in XMP; those are read when present. Missing values are null,
never guessed. Needs Pillow (pip install pillow --break-system-packages).
"""
import json
import re
import sys

try:
    from PIL import Image, ExifTags
except ImportError:
    sys.exit("Chybí Pillow: pip install pillow --break-system-packages")

XMP_KEYS = ("RelativeAltitude", "AbsoluteAltitude", "GimbalPitchDegree",
            "GimbalYawDegree", "FlightYawDegree")


def _deg(v, ref):
    d, m, s = (float(x) for x in v)
    val = d + m / 60 + s / 3600
    return -val if ref in ("S", "W") else val


def read(path):
    out = {"soubor": path}
    with Image.open(path) as im:
        out["rozmer_px"] = list(im.size)
        ex = im.getexif()
        tags = {ExifTags.TAGS.get(k, k): v for k, v in ex.items()}
        sub = ex.get_ifd(0x8769)
        tags.update({ExifTags.TAGS.get(k, k): v for k, v in sub.items()})
        gps = {ExifTags.GPSTAGS.get(k, k): v for k, v in ex.get_ifd(0x8825).items()}
    out["cas"] = tags.get("DateTimeOriginal") or tags.get("DateTime")
    out["fotoaparat"] = " ".join(str(tags.get(k, "")) for k in ("Make", "Model")).strip() or None
    out["ohnisko_mm"] = _f(tags.get("FocalLength"))
    out["ohnisko_35mm"] = _f(tags.get("FocalLengthIn35mmFilm"))
    if "GPSLatitude" in gps and "GPSLongitude" in gps:
        out["lat"] = round(_deg(gps["GPSLatitude"], gps.get("GPSLatitudeRef", "N")), 7)
        out["lon"] = round(_deg(gps["GPSLongitude"], gps.get("GPSLongitudeRef", "E")), 7)
        out["vyska_gps_m"] = _f(gps.get("GPSAltitude"))
    else:
        out["lat"] = out["lon"] = None
    with open(path, "rb") as fh:
        raw = fh.read()
    for k in XMP_KEYS:
        m = re.search(rb'drone-dji:' + k.encode() + rb'="([-+0-9.]+)"', raw)
        out[k] = float(m.group(1)) if m else None
    return out


def _f(v):
    try:
        return round(float(v), 2)
    except (TypeError, ValueError):
        return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        try:
            print(json.dumps(read(p), ensure_ascii=False))
        except (OSError, ValueError) as exc:
            print(json.dumps({"soubor": p, "chyba": str(exc)}, ensure_ascii=False))
