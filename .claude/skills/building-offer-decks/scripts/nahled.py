"""RUN THIS: check and preview a deck of HTML slides before (and after) publishing.

    python3 nahled.py slides_dir out_dir [--obrazky obrazky.json] [--css styl.css]
                      [--hodnota 'REGEX=VALUE' ...] [--rozmer 1920x1080] [--jen-kontrola]

slides_dir   one HTML file per slide (cover.html, ...); order from deck.json next to the folder
             ({"order": [...]}) or alphabetical
--obrazky    {"<asset id>": "/abs/path/local.png"}: every /_blob/<id> the slides use, mapped to the
             local file that was uploaded, so the preview shows the real images
--css        extra CSS for the preview (fonts, the deck's base styles); a minimal reset is built in
--hodnota    a number that must be the same everywhere, e.g. '(\\d+(?:[,.]\\d+)?)\\s*kWp=9,7' or
             '(\\d{3})\\s*Wp=485': every match of the regex's first group must equal VALUE
--jen-kontrola  checks only, no screenshots (no Playwright needed)

Prints KONTROLA lines, each one blocks publishing:
  - an unfilled {{SLOT}}
  - a --hodnota match that differs from the confirmed value
  - XY left in a slide (allowed only in an internal draft: say so when handing over)
  - a local path or file:// URL inside a slide
Then writes out_dir/<slide>.png and out_dir/prehled.png (contact sheet). Look at the sheet: text
running into the footer, images too small to read, a box around a transparent drawing, wrapped
data lines, the same number written two ways. Exit 1 when any KONTROLA line was printed.
Needs Pillow and Playwright with Chromium for the screenshots. Offline; fonts from the web load
only if the CSS asks for them.
"""
import asyncio
import json
import os
import re
import sys

BASE_CSS = ("<style>*{margin:0;box-sizing:border-box}section{position:relative;overflow:hidden}"
            "aside{display:none}</style>")


def slides(src):
    dj = os.path.join(os.path.dirname(os.path.abspath(src.rstrip("/"))), "deck.json")
    order = json.load(open(dj, encoding="utf-8")).get("order", []) if os.path.exists(dj) else []
    names = [n for n in order if os.path.exists(os.path.join(src, n + ".html"))]
    names += sorted(f[:-5] for f in os.listdir(src) if f.endswith(".html") and f[:-5] not in names)
    return names


def check(name, s, rules):
    out = []
    for slot in sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", s))):
        out.append(f"KONTROLA {name}: nevyplněný slot {slot}")
    text = re.sub(r"<[^>]+>", " ", s)          # "9,7</b><br>kWp" reads as "9,7 kWp"
    for rx, val in rules:
        for m in sorted(set(re.findall(rx, text))):
            got = m if isinstance(m, str) else m[0]
            if got.replace(" ", "").replace("\u00a0", "") != val:
                out.append(f"KONTROLA {name}: {got} místo potvrzeného {val} (vzor {rx})")
    if re.search(r"\bXY\b", s):
        out.append(f"KONTROLA {name}: zbylo XY (jen interní návrh)")
    if re.search(r"file://|/Users/|/home/|C:\\\\", s):
        out.append(f"KONTROLA {name}: lokální cesta ve slidu")
    return out


async def shots(pages, out, w, h):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, args=["--use-mock-keychain", "--password-store=basic"])  # never the keychain, never a visible window
        pg = await b.new_page(viewport={"width": w, "height": h})
        for name, path in pages:
            await pg.goto("file://" + path)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(out, name + ".png"))
        await b.close()


def main(a):
    def opt(flag, default=None, many=False):
        vals = []
        while flag in a:
            i = a.index(flag)
            vals.append(a[i + 1])
            del a[i:i + 2]
        return vals if many else (vals[-1] if vals else default)

    only = "--jen-kontrola" in a
    if only:
        a.remove("--jen-kontrola")
    mapping = json.load(open(opt("--obrazky"), encoding="utf-8")) if "--obrazky" in a else {}
    css_path = opt("--css")
    rules = [tuple(r.rsplit("=", 1)) for r in opt("--hodnota", many=True)]
    w, h = map(int, opt("--rozmer", "1920x1080").split("x"))
    if len(a) != 2:
        sys.exit(__doc__)
    src, out = a
    names = slides(src)
    if not names:
        sys.exit(f"Ve složce {src} nejsou žádné .html slidy.")
    css = BASE_CSS + (f"<style>{open(css_path, encoding='utf-8').read()}</style>" if css_path else "")
    found, pages = [], []
    os.makedirs(out, exist_ok=True)
    for n in names:
        s = open(os.path.join(src, n + ".html"), encoding="utf-8").read()
        found += check(n, s, rules)
        for k, v in mapping.items():
            s = s.replace("/_blob/" + k, "file://" + os.path.abspath(v))
        p = os.path.abspath(os.path.join(out, n + ".html"))
        open(p, "w", encoding="utf-8").write(
            f"<!doctype html><meta charset=utf-8><style>section{{width:{w}px;height:{h}px}}</style>{css}{s}")
        pages.append((n, p))
    for f in found:
        print(f)
    print(f"Slidů: {len(names)}, kontrol: {len(found)}")
    if not only:
        asyncio.run(shots(pages, out, w, h))
        from PIL import Image
        tw, th = 640, round(640 * h / w)
        ims = [Image.open(os.path.join(out, n + ".png")).resize((tw, th)) for n in names]
        sheet = Image.new("RGB", (3 * (tw + 20), ((len(ims) + 2) // 3) * (th + 20)), "white")
        for i, im in enumerate(ims):
            sheet.paste(im, ((i % 3) * (tw + 20), (i // 3) * (th + 20)))
        sheet.save(os.path.join(out, "prehled.png"))
        print("Náhled:", os.path.join(out, "prehled.png"))
    return 1 if found else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        sys.exit(f"Chyba: {exc}")
