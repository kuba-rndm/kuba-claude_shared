"""RUN THIS: basic layout and typography hygiene of a deck of HTML slides, before Kuba sees it.

    python3 kontrola-slidu.py slides_dir [--povolit-tecku] [--obrazky obrazky.json]
                              [--ignoruj-obrazek REGEX ...] [--render] [--css styl.css]
                              [--rozmer 1920x1080] [--paticka 160]

slides_dir   one HTML file per slide; order from deck.json next to the folder ({"order": [...]})
             or alphabetical (same loading as building-offer-decks/scripts/nahled.py)

Text checks (no browser; visible text only, <script>, <style>, <aside> and .notes are skipped):
  1. one-letter preposition or conjunction (k s v z o u a i) followed by a normal space, not NBSP
  2. number + normal space + unit (%, Kč, kWp, kWh, km, ks, let ...), not NBSP
  3. straight quotes "..." or English quotes “...” instead of Czech „...“
  4. em or en dash anywhere, or " - " used as a dash
  5. middle dot · as a separator (allow with --povolit-tecku for brand systems that use it)
  6. the same image on two slides: same src, or the same file by hash (local paths relative
     to the slide, or /_blob/<id> mapped by --obrazky {"<id>": "/abs/path"} as in nahled.py)
Render checks (--render, needs Playwright with Chromium; skipped with a message when missing):
  7. overflow: an element whose content is bigger than its box, text in the footer zone
     (bottom --paticka px; footer, .footer, .foot, .paticka, [data-paticka] are allowed there),
     content outside the slide
  8. image distortion: rendered aspect ratio differs from the natural one by more than 2 %
     while object-fit is not cover, contain, scale-down or none
  9. grid: sibling images in one row with heights differing by more than 2 px, headings of
     sibling cards in one row wrapping to a different number of lines

Each problem prints `KONTROLA <slide>: <problem> (<snippet>)`; a summary line follows.
Exit 1 when any KONTROLA line was printed, 0 otherwise, 2 on bad usage.
This script does not check slots, XY, local paths or confirmed values: run nahled.py too
(building-offer-decks/scripts/nahled.py slides_dir out_dir --jen-kontrola), or pass --nahled
to call it here in check-only mode.
"""
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
# The sibling skill's renderer; its slide loading is reused when it is there.
NAHLED = os.path.join(HERE, "..", "..", "building-offer-decks", "scripts", "nahled.py")

NBSP = " "
# Characters that HTML collapses into one normal space (NBSP is not one of them).
WS = "[ \t\n\r\f]"
# Default slide size, the same as nahled.py.
ROZMER = "1920x1080"
# Height of the footer zone at the bottom of a 1920x1080 slide, in px.
PATICKA = 160
# Elements allowed in the footer zone (page number, source line, brand line).
PATICKA_SELEKTOR = 'footer,.footer,.foot,.paticka,[data-paticka],[class*="footer"]'
# Overflow below this many px is ignored: tight line-height lets descenders stick out 1 to 3 px.
PRESAH = 3
# Chars of context printed on each side of a match.
OKOLI = 25
# Tags whose text is not visible on the slide.
SKRYTE_TAGY = {"script", "style", "aside", "template", "noscript", "head", "title"}
# Classes of speaker notes, skipped like <aside>.
TRIDY_POZNAMEK = {"notes", "poznamky"}
# Tags that start a new line of text, so "a</p><p>b" is not read as "a b".
BLOKOVE = {"address", "article", "blockquote", "br", "dd", "div", "dl", "dt", "figcaption",
           "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "li",
           "main", "nav", "ol", "p", "pre", "section", "table", "td", "th", "tr", "ul"}
# Void elements, they never get an end tag.
PRAZDNE = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
           "source", "track", "wbr"}
# Attributes whose text is shown or read aloud, checked for dashes and quotes too.
TEXTOVE_ATRIBUTY = ("alt", "title", "aria-label")

# 1. One-letter Czech prepositions and conjunctions that must not end a line.
PREDLOZKY = "kKsSvVzZoOuUaAiI"
RX_PREDLOZKA = re.compile(r"(?<![^ \t\n(„“\"'\[/])([" + PREDLOZKY + r"]) (?=[\w„“(\"'])")
# 2. Units that must stay with their number. Longer alternatives first.
JEDNOTKY = ["Kč/měs", "Kč/rok", "Kč/kWh", "Kč", "EUR", "€", "%", "‰", "MWh", "kWh", "kWp",
            "MWp", "Wp", "kW", "MW", "kVA", "km", "mm", "cm", "m²", "m³", "m2", "m3", "m",
            "ha", "kg", "t", "h", "min", "s", "ks", "let", "roků", "rok", "měsíců", "dní", "dnů",
            "°C", "°", "V", "A", "W"]
RX_JEDNOTKA = re.compile(r"(\d(?:[\d,.]*\d)?) (" + "|".join(re.escape(j) for j in JEDNOTKY)
                         + r")(?![0-9A-Za-zÀ-ž²³])")
# 3. Quotes: any straight double quote, any ”, a “ opening a quote (Czech uses it only closing).
RX_UVOZOVKY = re.compile(r'"|”|(?<![^ \t\n(\[])“(?=\w)')
# 4. Dashes: em, en, figure dash and horizontal bar; a spaced hyphen used as a dash.
RX_POMLCKA = re.compile("[\u2012\u2013\u2014\u2015]")
RX_SPOJOVNIK = re.compile(r"(?<=[^ \t\n]) - (?=[^ \t\n])")
# 5. Middle dot as a separator.
RX_TECKA = re.compile(r"[·⋅]")
# a placeholder left in brackets: [POČET], [CENA], [vlož link] (designové studio deck B, 16. 12. 2026)
RX_ZAVORKA = re.compile(r"\[(?:[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ][A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ0-9 _/-]+|vlož[^\]]*|doplnit[^\]]*)\]")
# 6. Images whose src matches this are recurring brand elements, not duplicates.
RX_LOGO = re.compile(r"logo", re.I)
# A capital letter after these words is a variant label ("varianta A je"), not a conjunction.
RX_OZNACENI = re.compile(r"(varianta|variantu|varianty|variantě|směr|směru|možnost|typ|etapa|"
                         r"etapu|blok|plán|bod|část|skupina|slide|sál)[ \u00a0]*$", re.I)
RX_URL_CSS = re.compile(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)")


class Text(HTMLParser):
    """Collects visible text as lines (one per block), text attributes and image sources."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lines, self.cur, self.attrs, self.images = [], [], [], []
        self.stack = []   # (tag, hidden) of open elements
        self.hidden = 0

    def _break(self):
        t = re.sub(WS + "+", " ", "".join(self.cur)).strip(" ")
        if t:
            self.lines.append(t)
        self.cur = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        hide = tag in SKRYTE_TAGY or bool(TRIDY_POZNAMEK & set((a.get("class") or "").split()))
        if tag in BLOKOVE:
            self._break()
        if not self.hidden and not hide:
            for k in TEXTOVE_ATRIBUTY:
                if a.get(k):
                    self.attrs.append(a[k])
            if tag in ("img", "source") and a.get("src"):
                self.images.append(a["src"].strip())
            self.images += RX_URL_CSS.findall(a.get("style") or "")
        if tag in PRAZDNE:
            return
        self.stack.append((tag, hide))
        self.hidden += hide

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in PRAZDNE:   # <div/> written as self-closing: close it again
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in BLOKOVE:
            self._break()
        if not any(t == tag for t, _ in self.stack):
            return   # stray end tag in bad HTML
        while self.stack:
            t, hide = self.stack.pop()
            self.hidden -= hide
            if t == tag:
                break

    def handle_data(self, data):
        if not self.hidden:
            self.cur.append(data)

    def close(self):
        super().close()
        self._break()


def snippet(line, m):
    s = line[max(0, m.start() - OKOLI):m.end() + OKOLI].replace(NBSP, "⍽")
    return s.strip()


def nacti(src):
    """Slide names in deck order, from nahled.py when it is there, otherwise the same logic."""
    try:
        spec = importlib.util.spec_from_file_location("nahled", NAHLED)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.slides(src)
    except (OSError, AttributeError, ImportError, SyntaxError):
        dj = os.path.join(os.path.dirname(os.path.abspath(src.rstrip("/"))), "deck.json")
        order = json.load(open(dj, encoding="utf-8")).get("order", []) if os.path.exists(dj) else []
        names = [n for n in order if os.path.exists(os.path.join(src, n + ".html"))]
        return names + sorted(f[:-5] for f in os.listdir(src)
                              if f.endswith(".html") and f[:-5] not in names)


def rozeber(html):
    p = Text()
    try:
        p.feed(html)
        p.close()
    except Exception as exc:   # html.parser is lenient; this is only a last resort
        p.lines.append(f"(chyba HTML: {exc})")
    return p


def kontrola_textu(name, p, tecka):
    out = []

    def add(problem, line, m):
        out.append(f"KONTROLA {name}: {problem} ({snippet(line, m)})")

    for line in p.lines:
        for m in RX_PREDLOZKA.finditer(line):
            if m.group(1).isupper() and RX_OZNACENI.search(line[:m.start()]):
                continue
            add(f"za „{m.group(1)}“ obyčejná mezera místo nezlomitelné", line, m)
        for m in RX_JEDNOTKA.finditer(line):
            add(f"mezi číslem a „{m.group(2)}“ obyčejná mezera místo nezlomitelné", line, m)
        for m in RX_ZAVORKA.finditer(line):
            add("nevyplněný zástupný text v hranatých závorkách", line, m)
    for line in p.lines + p.attrs:
        for m in RX_UVOZOVKY.finditer(line):
            add("rovné nebo anglické uvozovky místo „české“", line, m)
        for m in RX_POMLCKA.finditer(line):
            add("pomlčka (dlouhá nebo střední), Kuba je nechce", line, m)
        for m in RX_SPOJOVNIK.finditer(line):
            add("spojovník s mezerami jako pomlčka", line, m)
        if not tecka:
            for m in list(RX_TECKA.finditer(line))[:1]:   # once per line, they come in runs
                add("tečka uprostřed jako oddělovač (--povolit-tecku, když ji brand používá)",
                    line, m)
    return list(dict.fromkeys(out))


def cesta_obrazku(src, slides_dir, mapping):
    """Local file behind an image src, or None (web URL, data URI, unknown blob)."""
    if src.startswith("/_blob/"):
        v = mapping.get(src[len("/_blob/"):].split("?")[0])
        return os.path.abspath(v) if v else None
    if src.startswith("file://"):
        return src[len("file://"):]
    if re.match(r"^[a-z]+:", src) or src.startswith("//"):
        return None
    return os.path.normpath(os.path.join(slides_dir, src.split("?")[0].split("#")[0]))


def kontrola_obrazku(per_slide, slides_dir, mapping, ignore):
    out, by_src, by_hash, hashes = [], {}, {}, {}
    for name, srcs in per_slide:
        for src in dict.fromkeys(srcs):   # once per slide, keep order
            if src.startswith("data:") or RX_LOGO.search(src) or any(r.search(src) for r in ignore):
                continue
            if src in by_src and by_src[src] != name:
                out.append(f"KONTROLA {name}: stejný obrázek jako na slidu {by_src[src]} ({src})")
                continue
            by_src.setdefault(src, name)
            path = cesta_obrazku(src, slides_dir, mapping)
            if not path or not os.path.isfile(path):
                continue
            if path not in hashes:
                with open(path, "rb") as f:
                    hashes[path] = hashlib.sha256(f.read()).hexdigest()
            h = hashes[path]
            if h in by_hash and by_hash[h][0] != name and by_hash[h][1] != src:
                out.append(f"KONTROLA {name}: stejný soubor jako {by_hash[h][1]} na slidu "
                           f"{by_hash[h][0]} ({src})")
            by_hash.setdefault(h, (name, src))
    return out


# Runs in the page; returns [problem, snippet] pairs. Arguments: [W, H, footer px].
JS = r"""
([W, H, FOOT, TOL, FOOTSEL]) => {
  const out = [], sec = document.querySelector('section') || document.body;
  const S = sec.getBoundingClientRect();
  const label = e => {
    const t = (e.innerText || e.getAttribute('src') || '').replace(/\s+/g, ' ').trim();
    return e.tagName.toLowerCase() + (e.className && typeof e.className === 'string'
      ? '.' + e.className.trim().split(/\s+/)[0] : '') + (t ? ' "' + t.slice(0, 40) + '"' : '');
  };
  const visible = e => { const c = getComputedStyle(e);
    return c.display !== 'none' && c.visibility !== 'hidden' && e.getClientRects().length; };
  const all = [...sec.querySelectorAll('*')].filter(e => !e.closest('aside,script,style,.notes') && visible(e));
  for (const e of all) {
    const r = e.getBoundingClientRect(), c = getComputedStyle(e);
    if (c.display !== 'inline' && e.tagName !== 'svg' && !e.closest('svg') &&
        (e.scrollWidth > e.clientWidth + TOL || e.scrollHeight > e.clientHeight + TOL) &&
        e.clientWidth > 0 && e.clientHeight > 0)
      out.push(['obsah přetéká box (' + e.scrollWidth + 'x' + e.scrollHeight + ' v ' +
                e.clientWidth + 'x' + e.clientHeight + ')', label(e)]);
    if (r.width && r.height && (r.left < S.left - 1 || r.top < S.top - 1 ||
        r.right > S.left + W + 1 || r.bottom > S.top + H + 1))
      out.push(['mimo slide', label(e)]);
  }
  const walker = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  while (walker.nextNode()) {
    const n = walker.currentNode, p = n.parentElement;
    if (!n.data.trim() || !p || seen.has(p) || p.closest('aside,script,style,.notes,' + FOOTSEL + '') || !visible(p)) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    const b = Math.max(0, ...[...rg.getClientRects()].map(x => x.bottom));
    if (b > S.top + H - FOOT) { seen.add(p); out.push(['text v zóně patičky', label(p)]); }
  }
  for (const im of sec.querySelectorAll('img')) {
    const r = im.getBoundingClientRect(), fit = getComputedStyle(im).objectFit;
    if (!im.naturalWidth || !r.width || !r.height || ['cover','contain','scale-down','none'].includes(fit)) continue;
    const a = r.width / r.height, n = im.naturalWidth / im.naturalHeight;
    if (Math.abs(a / n - 1) > 0.02)
      out.push(['deformovaný obrázek (poměr ' + a.toFixed(3) + ' místo ' + n.toFixed(3) + ')', label(im)]);
  }
  const rows = (items, key) => { const g = [];
    for (const it of items) { const t = key(it); const row = g.find(x => Math.abs(x.t - t) <= 2);
      row ? row.items.push(it) : g.push({t, items: [it]}); } return g.filter(x => x.items.length > 1); };
  const flagged = new Set();
  for (const par of sec.querySelectorAll('*')) {
    const cards = [...par.children].filter(k => visible(k));
    if (cards.length < 2) continue;
    const imgs = cards.map(k => k.tagName === 'IMG' ? k : k.querySelector('img')).filter(Boolean);
    for (const row of rows(imgs, i => i.getBoundingClientRect().top)) {
      const hs = row.items.map(i => i.getBoundingClientRect().height);
      if (Math.max(...hs) - Math.min(...hs) > 2 && !flagged.has(row.items[0])) {
        row.items.forEach(i => flagged.add(i));
        out.push(['obrázky v řadě mají různou výšku (' + hs.map(Math.round).join(', ') + ' px)', label(row.items[0])]);
      }
    }
  }
  const lines = h => { const c = getComputedStyle(h);
    let lh = parseFloat(c.lineHeight); if (isNaN(lh)) lh = parseFloat(c.fontSize) * 1.2;
    return Math.round(h.getBoundingClientRect().height / lh); };
  for (const par of sec.querySelectorAll('*')) {
    const cards = [...par.children].filter(k => visible(k));
    if (cards.length < 2) continue;
    const hs = cards.map(k => k.querySelector('h1,h2,h3,h4,h5,h6')).filter(Boolean);
    if (hs.length < 2 || hs.some(h => cards.includes(h))) continue;
    for (const row of rows(hs, h => h.getBoundingClientRect().top)) {
      const ls = row.items.map(lines);
      if (new Set(ls).size > 1)
        out.push(['nadpisy karet v řadě mají různý počet řádků (' + ls.join(', ') + ')', label(row.items[0])]);
    }
  }
  return out;
}
"""

BASE_CSS = ("<style>*{margin:0;box-sizing:border-box}section{position:relative;overflow:hidden}"
            "aside{display:none}</style>")


def kontrola_renderu(names, src, mapping, css, w, h, foot):
    """Render checks; returns (lines, message when skipped)."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return [], ("Render kontroly přeskočeny: chybí Playwright "
                    "(pip install playwright && playwright install chromium).")
    out = []
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        b = p.chromium.launch(headless=True, args=["--use-mock-keychain", "--password-store=basic"])  # never the keychain, never a visible window
        pg = b.new_page(viewport={"width": w, "height": h})
        base = "file://" + os.path.abspath(src) + "/"
        for n in names:
            try:
                s = open(os.path.join(src, n + ".html"), encoding="utf-8").read()
            except (OSError, UnicodeDecodeError) as exc:
                out.append(f"KONTROLA {n}: slide nejde načíst ({exc})")
                continue
            for k, v in mapping.items():
                s = s.replace("/_blob/" + k, "file://" + os.path.abspath(v))
            path = os.path.join(tmp, n + ".html")
            open(path, "w", encoding="utf-8").write(
                f"<!doctype html><meta charset=utf-8><base href=\"{base}\">"
                f"<style>section{{width:{w}px;height:{h}px}}</style>{BASE_CSS}{css}{s}")
            pg.goto("file://" + path)
            pg.wait_for_timeout(300)
            for problem, what in pg.evaluate(JS, [w, h, foot, PRESAH, PATICKA_SELEKTOR]):
                out.append(f"KONTROLA {n}: {problem} ({what})")
        b.close()
    return out, None


def main(a):
    def opt(flag, default=None, many=False):
        vals = []
        while flag in a:
            i = a.index(flag)
            if i + 1 >= len(a):
                sys.exit(f"Chybí hodnota u {flag}.\n" + __doc__)
            vals.append(a[i + 1])
            del a[i:i + 2]
        return vals if many else (vals[-1] if vals else default)

    def flag(name):
        if name in a:
            a.remove(name)
            return True
        return False

    tecka, render, nahled = flag("--povolit-tecku"), flag("--render"), flag("--nahled")
    mapa = opt("--obrazky")
    mapping = json.load(open(mapa, encoding="utf-8")) if mapa else {}
    ignore = [re.compile(r) for r in opt("--ignoruj-obrazek", many=True)]
    css_path = opt("--css")
    w, h = map(int, opt("--rozmer", ROZMER).split("x"))
    foot = int(opt("--paticka", PATICKA))
    if len(a) != 1 or a[0].startswith("--"):
        print(__doc__, file=sys.stderr)
        return 2
    src = a[0]
    if not os.path.isdir(src):
        print(f"Chyba: složka {src} neexistuje.", file=sys.stderr)
        return 2
    names = nacti(src)
    if not names:
        print(f"Chyba: ve složce {src} nejsou žádné .html slidy.", file=sys.stderr)
        return 2

    found, images = [], []
    for n in names:
        try:
            s = open(os.path.join(src, n + ".html"), encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as exc:
            found.append(f"KONTROLA {n}: slide nejde načíst ({exc})")
            continue
        p = rozeber(s)
        found += kontrola_textu(n, p, tecka)
        images.append((n, p.images))
    found += kontrola_obrazku(images, src, mapping, ignore)

    skipped = None
    if render:
        if css_path is None:   # the deck's own stylesheet next to the slides folder
            guess = os.path.join(os.path.dirname(os.path.abspath(src.rstrip("/"))), "deck.css")
            css_path = guess if os.path.exists(guess) else None
        css = f"<style>{open(css_path, encoding='utf-8').read()}</style>" if css_path else ""
        r, skipped = kontrola_renderu(names, src, mapping, css, w, h, foot)
        found += r

    for f in found:
        print(f)
    if skipped:
        print(skipped)
    print(f"Slidů: {len(names)}, kontrol: {len(found)}"
          + ("" if render and not skipped else " (jen text; --render pro přetečení a mřížku)"))
    code = 1 if found else 0
    if nahled:
        print("nahled.py --jen-kontrola:")
        with tempfile.TemporaryDirectory() as tmp:
            rc = subprocess.call([sys.executable, NAHLED, src, tmp, "--jen-kontrola"]
                                 + (["--obrazky", mapa] if mapa else []))
        code = code or (1 if rc else 0)
    return code


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, json.JSONDecodeError, re.error) as exc:
        sys.exit(f"Chyba: {exc}")
