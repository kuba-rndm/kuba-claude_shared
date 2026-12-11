"""RUN THIS: black and white A4 PDF of an installation card (montaz.py, montaz_rovna.py).

    python3 tisk.py montaz.html montaz.pdf [--jen kusovnik|navod|harmonogram|checklist]

--jen keeps the header, the facts and the disclaimer plus only sections with that data-part.

Opens every collapsible section, uses the card's print stylesheet (black on white, drawings in
greyscale) and writes A4 with margins. Publish the PDF next to the card:
Artifact publish file_path=montaz.html, files={"montaz.pdf": "<path>"}; the card links to it.
"""
import os
import sys


def main(src, out, jen=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto("file://" + os.path.abspath(src))
        pg.wait_for_timeout(600)
        pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true);document.querySelectorAll('.morebox').forEach(d=>d.hidden=false)")
        if jen:
            pg.evaluate("j=>document.querySelectorAll('[data-part]').forEach(e=>{if(!e.dataset.part.split(' ').includes(j))e.remove()})", jen)
        pg.emulate_media(media="print")
        pg.pdf(path=out, format="A4", print_background=True,
               margin={"top": "14mm", "bottom": "14mm", "left": "12mm", "right": "12mm"})
        b.close()
    print(f"PDF: {out}")


if __name__ == "__main__":
    a = sys.argv[1:]
    jen = None
    if "--jen" in a:
        i = a.index("--jen")
        jen = a[i + 1]
        a = a[:i] + a[i + 2:]
    if len(a) != 2:
        sys.exit(__doc__)
    try:
        main(a[0], a[1], jen)
    except OSError as exc:
        sys.exit(f"Chyba: {exc}")
