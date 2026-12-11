"""RUN THIS: local preview of the offer slides before (and after) publishing (step 10).

    python3 nahled.py slides_dir out_dir obrazky.json [--wp 485]

slides_dir   the deck's project/slides folder (cover.html, kdo.html, ...)
obrazky.json {"<asset id>": "/abs/path/to/local.png", ...}: every /_blob/<id> the slides
             use, mapped to the local file that was uploaded
Writes out_dir/<slide>.png (1920 x 1080) and out_dir/prehled.png (contact sheet).
Look at prehled.png: text running into the footer, images too small to read, a
background box around a drawing, wrapped data lines. Fix, then publish.
It also prints KONTROLA lines: unfilled {{SLOTS}}, and with --wp every "NNN Wp" that differs
from the confirmed panel (the 420 Wp leak of the test D). A KONTROLA line blocks publishing.
"""
import re
import asyncio
import json
import os
import sys

CSS = """<link href="https://fonts.googleapis.com/css2?family=Carlito:wght@400;700&family=IBM+Plex+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>*{margin:0;box-sizing:border-box}section{position:relative;width:1920px;height:1080px;overflow:hidden}
aside{display:none}table{border-collapse:collapse}th,td{text-align:left;padding:14px 0;border-bottom:2px solid #D9DCE4}</style>"""
ORDER = ["cover", "kdo", "navrh", "strecha", "vyroba", "konstrukce", "rozhodnuti", "cena",
         "nabijecka", "prubeh", "servis", "dalsi"]


async def _shots(pages, out):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1920, "height": 1080})
        for name, path in pages:
            await pg.goto("file://" + path)
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out, name + ".png"))
        await b.close()


def main(src, out, mapping):
    os.makedirs(out, exist_ok=True)
    m = json.load(open(mapping, encoding="utf-8"))
    dj = os.path.join(os.path.dirname(os.path.abspath(src.rstrip("/"))), "deck.json")
    order = json.load(open(dj, encoding="utf-8")).get("order", ORDER) if os.path.exists(dj) else ORDER
    names = [n for n in order if os.path.exists(os.path.join(src, n + ".html"))]
    names += sorted(f[:-5] for f in os.listdir(src) if f.endswith(".html") and f[:-5] not in names)
    pages = []
    for n in names:
        s = open(os.path.join(src, n + ".html"), encoding="utf-8").read()
        for slot in sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", s))):
            print(f"KONTROLA {n}: nevyplněný slot {slot}")
        if WP:
            for w in sorted(set(re.findall(r"(\d{3})\s*Wp", s))):
                if int(w) != WP:
                    print(f"KONTROLA {n}: {w} Wp, potvrzený panel má {WP} Wp")
        for k, v in m.items():
            s = s.replace("/_blob/" + k, "file://" + os.path.abspath(v))
        p = os.path.abspath(os.path.join(out, n + ".html"))
        open(p, "w", encoding="utf-8").write("<!doctype html><meta charset=utf-8>" + CSS + s)
        pages.append((n, p))
    asyncio.run(_shots(pages, out))
    from PIL import Image
    ims = [Image.open(os.path.join(out, n + ".png")).resize((640, 360)) for n in names]
    rows = (len(ims) + 2) // 3
    sheet = Image.new("RGB", (3 * 660, rows * 380), "white")
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % 3) * 660, (i // 3) * 380))
    sheet.save(os.path.join(out, "prehled.png"))
    print("Náhled:", os.path.join(out, "prehled.png"))


WP = None

if __name__ == "__main__":
    if "--wp" in sys.argv:
        i = sys.argv.index("--wp")
        WP = int(sys.argv[i + 1])
        sys.argv = sys.argv[:i] + sys.argv[i + 2:]
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    try:
        main(*sys.argv[1:])
    except (OSError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
