"""RUN THIS: SVG to PNG at 2x with a TRANSPARENT background, for decks and canvases.

    python3 png.py a.svg [b.svg ...]

Writes a.png next to each SVG. Needs Playwright with Chromium (pre-installed in the
cloud workspace). The drawings carry no background on purpose: the slide or page
gives the paper. Check one PNG by eye before uploading.
"""
import asyncio
import os
import re
import sys


async def _run(files):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, args=["--use-mock-keychain", "--password-store=basic"])  # never the keychain, never a visible window
        for f in files:
            f = os.path.abspath(f)
            svg = open(f, encoding="utf-8").read()
            w, h = (float(x) for x in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
            pg = await b.new_page(viewport={"width": int(w), "height": int(h)}, device_scale_factor=2)
            await pg.goto("file://" + f)
            await pg.screenshot(path=f[:-4] + ".png", omit_background=True)
            await pg.close()
            print("Uloženo:", f[:-4] + ".png")
        await b.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    asyncio.run(_run(sys.argv[1:]))
