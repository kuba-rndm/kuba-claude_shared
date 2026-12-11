"""RUN THIS: working checklist for flat roofs (after the plan confirmation), step 7 of the flat flow.

    python3 montaz_rovna.py vysledek_rovna.json vysledek_bilance.json potvrzeni.json montaz.html [postup.json]
    python3 montaz_rovna.py vysledek_rovna.json - potvrzeni.json montaz.html ...   (no consumption data yet)
    python3 tisk.py montaz.html montaz.pdf          then publish montaz.html with files {"montaz.pdf": ...}

potvrzeni.json = the `potvrzeni/plan` document read back from the plan (varianta, panely per
block, panel, system, postup). Block drawings: g/blok_<X>_navrh.svg next to vysledek_rovna.json
(rovna.py --rozmisteni).

postup.json = a ballast procedure, e.g. assets/k2/d-dome-6-xpress.json (east-west) or s-dome-6-xpress.json (south)
(system, zdroj, pred_vyjezdem [[title, detail]], kusovnik [[poz, cislo, nazev, ks, krok]],
etapy [{t, lead, items, specs, note}]). With "ilustracni": true the card opens with the orange
disclaimer: steps come from a public manual summary, not from the plan for this building. Without
postup.json the card has facts, checks, layout and on-site checks and says the steps are missing.
Never write steps, spacing or torques from memory.

Collapsible sections (kusovník, each step), progress bar, checkboxes remembered per phone
(localStorage, best effort), "Stáhnout PDF" button (publish with capabilities {"downloads": true}; it fetches montaz.pdf
published next to the page and offers it through the downloads capability) and a black and
white print stylesheet.
"""
import html as H
import json
import math
import re
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plan import TEMPLATE  # noqa: E402
import kresby_rovna as K  # noqa: E402

STYLE = TEMPLATE[TEMPLATE.index("<style>"):TEMPLATE.index("</style>") + 8]

PRED = [
    ["Statika", "Únosnost střech pro zátěž podle výpočtu výrobce potvrdil statik."],
    ["Výpočet výrobce", "Montážní plán a plán zátěže pro každý blok vytištěné."],
    ["Přístup", "Klíče, výtah, kontaktní osoba ve výboru SVJ."],
    ["Doprava materiálu", "Jeřáb nebo výtah a zábor domluvené."],
    ["Práce ve výškách", "Kotvicí body a záchytný systém."],
    ["Vlastníci", "Informovaní o termínu a o krátkém vypnutí při připojení."],
    ["Hydroizolace a hromosvod", "Stav nafocený, hromosvod zakreslený."],
]
NA_STRECHE = [
    "Okrajová zóna od atiky podle výpočtu výrobce, ne podle plánku (plánek má 1,0 m orientačně).",
    "Odstup od vzduchotechniky a výdechů podle výpočtu, servisní přístup k VZT volný.",
    "Pod konstrukcí ochranné rohože podle návodu výrobce, nic se nevrtá do hydroizolace.",
    "Zátěž rozmístěná přesně podle plánu zátěže, nic se nepřesouvá od oka.",
    "Kabelová trasa po střeše ve žlabu, průchod do domu podle projektu.",
    "Odstup od hromosvodu podle projektu, pokud na střeše je.",
    "Fotky hotového stavu z rohů střechy pro dokumentaci a SVJ.",
]
EXTRA_CSS = """<style>
.chk{display:grid;gap:2px;list-style:none;padding:0;margin:0}
.chk label{display:flex;gap:12px;align-items:flex-start;min-height:48px;padding:10px 12px;background:var(--surface);cursor:pointer}
.chk input,.tick{width:22px;height:22px;flex:none;margin-top:1px;accent-color:var(--ink)}
.chk input:checked~span{color:var(--muted);text-decoration:line-through}
.chk small{display:block;color:var(--muted);font-size:13px}
.blk figure{background:#FFFFFF}.blk svg{max-width:560px;margin:0 auto}
.orange{background:var(--sun-tint);border:2px solid var(--sun);padding:14px 16px;display:grid;gap:6px}.orange p{margin:0;max-width:80ch}
details{border-top:2px solid var(--ink)}details>summary{cursor:pointer;list-style:none;display:flex;gap:14px;align-items:center;padding:14px 0;min-height:44px}
details>summary::-webkit-details-marker{display:none}
details>summary::after{content:"+";margin-left:auto;font:500 22px var(--f-mono);color:var(--ink-2)}details[open]>summary::after{content:"−"}
summary h2,summary h3{margin:0}summary:focus-visible{outline:2px solid var(--sun);outline-offset:2px}
.stepno{font:500 14px var(--f-mono);background:var(--sun);color:var(--on-sun);min-width:40px;height:40px;display:grid;place-items:center}
details.done .stepno{background:var(--ink);color:var(--paper)}
.stepbody{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:12px;padding-bottom:20px}
@media (max-width:760px){.stepbody{grid-template-columns:1fr}}
.specs{background:var(--surface);border:1px solid var(--line);padding:4px 14px;margin:0}
.specs div{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px solid var(--line)}.specs div:last-child{border-bottom:0}
.specs dt{color:var(--muted);font-size:14px}.specs dd{margin:0;font:500 15px var(--f-mono);text-align:right}
.pnote{background:var(--sun-tint);padding:10px 14px;font-size:14px;border-left:4px solid var(--sun)}
.bar{display:flex;align-items:center;gap:14px;flex-wrap:wrap;position:sticky;top:0;z-index:3;background:var(--paper);padding:10px 0;border-bottom:1px solid var(--line)}
.bar .track{flex:1 1 160px;height:8px;background:var(--line);position:relative}.bar .track i{position:absolute;inset:0 auto 0 0;background:var(--sun);width:0}
.btn{font:500 14px var(--f-mono);border:1px solid var(--ink);background:transparent;color:var(--ink);padding:10px 14px;min-height:44px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
.btn.primary{background:var(--ink);color:var(--paper)}
tr.got td{color:var(--muted)}tr.got td.qty{text-decoration:line-through}
td.qty{font:500 16px var(--f-mono);text-align:right}.steptag{font:12px var(--f-mono);background:var(--grey-fill);padding:2px 6px;white-space:nowrap}
.dlrow{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.sechead{display:flex;gap:14px;align-items:baseline;flex-wrap:wrap}
.morebtn{margin:12px 0}
header.kh{gap:20px;padding-top:32px}.brandrow{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.mark{display:flex;align-items:center;gap:10px;font-weight:900;letter-spacing:.02em}.mark svg{width:30px;height:30px}
header.kh h1{font-size:clamp(34px,6vw,56px);font-weight:900;line-height:1.02;letter-spacing:-.01em}header.kh h1 span{color:var(--ink-2);font-weight:400}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));border:1px solid var(--line);background:var(--surface)}
.facts div{padding:12px 14px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);min-width:0}
.facts b{display:block;font-family:var(--f-mono);font-weight:500;font-size:15px;margin-top:2px;overflow-wrap:anywhere}
.situace .blkfig svg{width:56%;margin:0 auto;display:block}.blkfig svg{width:100%;height:auto;max-height:520px}.blk-sec h3{margin:20px 0 8px}
details.more{border-top:0}details.more>summary{font:500 14px var(--f-mono);color:var(--ink);border:1px solid var(--ink);padding:10px 14px;margin:12px 0;width:fit-content}
details.more>summary::after{margin-left:12px}
.step{border-top:2px solid var(--ink);padding:18px 0;display:grid;gap:14px}.step-h{display:flex;gap:14px;align-items:flex-start}
.step.done .stepno{background:var(--ink);color:var(--paper)}
.figs{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:12px}@media (max-width:760px){.figs{grid-template-columns:1fr}}
.fig{background:#FFFFFF;border:1px solid var(--line);margin:0;padding:0}.fig .cap{display:flex;justify-content:space-between;padding:6px 10px;border-bottom:1px solid var(--line)}
.fig svg{display:block;width:100%;height:auto}
.gantt{display:grid;gap:4px;background:var(--surface);border:1px solid var(--line);padding:12px}
.g-row{display:grid;grid-template-columns:minmax(0,1fr) 64px minmax(0,1fr);gap:10px;align-items:center;font-size:14px}
.g-d{font:500 13px var(--f-mono);text-align:right}.g-c{display:grid;gap:2px}.g-c i{height:18px;background:var(--line)}
.g-c i.on.mont{background:var(--ink)}.g-c i.on.el{background:var(--sun)}
@media (max-width:600px){.g-row{grid-template-columns:1fr 56px}.g-c{grid-column:1/-1}}
@media print{
 :root{--paper:#fff;--surface:#fff;--ink:#000;--ink-2:#000;--muted:#333;--line:#999;--sun:#000;--sun-tint:#fff;--on-sun:#fff;--grey-fill:#eee;color-scheme:light}
 body{background:#fff!important;color:#000!important;padding:0!important;font-size:11pt}
 .bar,.noprint{display:none!important}
 svg{filter:grayscale(1) contrast(1.2)}
 details>summary::after,details[open]>summary::after{content:none!important}
 .orange,.pnote{border:2px solid #000;background:#fff}
 .stepno{background:#fff;color:#000;border:2px solid #000}
 figure,.step,tr,.g-row{break-inside:avoid} .g-c i.on.el{background:#888!important} .g-c i.on.mont{background:#000!important} .g-c i{border:1px solid #999}
 details.more>summary{display:none} div.morebox[hidden]{display:block!important} tbody.morebox[hidden]{display:table-row-group!important} .morebtn{display:none!important}
 .figs{grid-template-columns:1fr 1.4fr!important} .stepbody{grid-template-columns:1.5fr 1fr!important} .faceviews{grid-template-columns:repeat(3,1fr)!important}
 .g-row{grid-template-columns:minmax(0,1fr) 56px minmax(0,1fr)!important} .g-c{grid-column:auto!important} .blk svg{max-width:300px} .faceviews{grid-template-columns:repeat(3,1fr)!important;gap:8px}
 details>summary{padding:6px 0;min-height:0} section{padding:0}
 .chk label{min-height:0;padding:4px 0}
 a{color:#000}
}
</style>"""




def prilozit_navod(post, out_html):
    """Copy the manual PDF next to the card (publish it with the card under the same name)."""
    import shutil
    if not post or not post.get("pdf"):
        return ""
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "navody-pdf", post["pdf"])
    if not os.path.exists(src):
        return ""
    shutil.copy(src, os.path.join(os.path.dirname(os.path.abspath(out_html)), post["pdf"]))
    return f" Návod {post['pdf']} je vedle karty: publikuj ho s kartou pod stejným jménem (files)."

def vic(obsah, text):
    """Hidden block with its button UNDER it: opening pushes the button down to the end of the list."""
    return (f'<div class="morebox" hidden>{obsah}</div>'
            f'<button class="btn morebtn" type="button" data-t="{H.escape(text)}">{H.escape(text)}</button>')


def tab_vic(head, rows, n, text):
    """Table with the first n rows shown; the rest in a hidden tbody of the SAME table (no second header),
    the button under the table."""
    vis, rest = rows[:n], rows[n:]
    t = (f'<div class="tablewrap"><table><thead>{head}</thead><tbody>{"".join(vis)}</tbody>'
         + (f'<tbody class="morebox" hidden>{"".join(rest)}</tbody>' if rest else "") + '</table></div>')
    if rest:
        lab = text.format(n=len(rest))
        t += f'<button class="btn morebtn" type="button" data-t="{H.escape(lab)}">{H.escape(lab)}</button>'
    return t


def s_obecnymi(post):
    """Add K2's general assembly rules (assets/k2/obecne.json) to a K2 procedure's rules."""
    if not post or not str(post.get("system", "")).startswith("K2"):
        return post
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "k2", "obecne.json")
    try:
        ob = json.load(open(f, encoding="utf-8"))
    except (OSError, ValueError):
        return post
    extra = [dict(r, zdroj="K2 obecné, " + r["zdroj"]) for r in ob["pravidla"]]
    return dict(post, pravidla=list(post.get("pravidla", [])) + extra)

def cz(x, n=0):
    return f"{x:,.{n}f}".replace(",", " ").replace(".", ",")


def chk(items, pref):
    out = []
    for i, t in enumerate(items):
        title, sub = (t[0], t[1]) if isinstance(t, (list, tuple)) else (t, "")
        out.append(f'<li><label><input type="checkbox" data-k="{pref}{i}"><span>{H.escape(title)}'
                   f'{f"<small>{H.escape(sub)}</small>" if sub else ""}</span></label></li>')
    return '<ul class="chk">' + "".join(out) + "</ul>"


def harmonogram(R, roz, pan_den=25, n_om=None):
    """Rough schedule: lead items XY, site days estimated from panels per block."""
    pred = [("Statika střech a výpočet K2 Base", "technik klienta, statik", "XY týdnů"),
            ("Souhlas SVJ a podpis smlouvy", "výbor SVJ", "XY"),
            ("Žádost o připojení u distributora", "klient z FVE", "XY týdnů"),
            ("Objednávka a dodání materiálu", "klient z FVE", "XY týdnů")]
    dny = [("Doprava materiálu a zátěže na střechy", 1, "mont")]
    for b in sorted(R["bloky"], key=lambda b: -(b.get("atika_z") or 0)):
        n = roz.get(b["nazev"], b["panely"])
        dny.append((f"Blok {b['nazev']}: konstrukce, zátěž, {n} panelů", max(1, math.ceil(n / pan_den)), "mont"))
    om_txt = f"{n_om} odběrná místa" if n_om else "odběrná místa XY"
    dny += [(f"Elektro: střídače, baterie, rozvaděče ({om_txt})", 3, "el"), ("Revize a uvedení do provozu", 1, "el")]
    return pred, dny


def k2_rozdily(R, P, K2):
    """Mismatches between the confirmed plan and the K2 Base report (shown on top of the card)."""
    out = []
    bl = {b["nazev"]: b for b in R["bloky"]}
    roz = P.get("panely", {})
    for p in K2["plochy"]:
        b = bl.get(p["blok"])
        if b is None:
            out.append(f'K2 Plocha {p["plocha"]} nemá přiřazený blok z plánku.')
            continue
        if roz.get(p["blok"]) is not None and roz[p["blok"]] != p.get("pocet"):
            out.append(f'Blok {p["blok"]}: plánek {roz[p["blok"]]} panelů, K2 report {p.get("pocet")}.')
        if b.get("atika_z") and p.get("vyska_m") and abs(b["atika_z"] - p["vyska_m"]) > 0.5:
            out.append(f'Blok {p["blok"]}: K2 počítá výšku budovy {cz(p["vyska_m"], 1)} m, atika je +{cz(b["atika_z"], 1)} m. '
                       'Vítr a zátěž přepočítat v K2 Base se skutečnou výškou.')
    return out


def k2_kusovnik(postup, K2, R):
    """Parts list from the K2 report (quantities per block), step and position from the procedure."""
    import unicodedata
    proc = [r for r in (postup or {}).get("kusovnik", []) if isinstance(r, dict)]
    def klic(n):
        n = unicodedata.normalize("NFKD", n).lower()
        if "clamp" in n and (" ec" in n or "koncov" in n):
            return "clamp ec"
        if "clamp" in n and (" mc" in n or "stredov" in n):
            return "clamp mc"
        for k in ("base set", "peak", "connector", "speedporter", "clamp ec", "clamp mc", "domeclamp ec", "domeclamp mc", "pv-clip", "porter"):
            if k in n:
                return k.replace("domeclamp ", "clamp ")
        return n
    per = {}
    for p in K2["plochy"]:
        for r in p.get("kusovnik", []):
            per.setdefault(r["cislo"], {"nazev": r["nazev"], "bloky": {}})["bloky"][p["blok"]] = r["ks"]
    rows, used = [], set()
    for c, v in per.items():
        m = next((r for r in proc if str(r.get("cislo")) == c), None) or next(
            (r for r in proc if klic(str(r.get("nazev", ""))) == klic(v["nazev"]) or klic(v["nazev"]) in klic(str(r.get("nazev", "")))), None)
        if m:
            used.add(id(m))
        lok = " · ".join(f"{k} {n}" for k, n in v["bloky"].items())
        rows.append({"ks": sum(v["bloky"].values()), "nazev": v["nazev"], "lokace": lok, "krok": (m or {}).get("krok", ""),
                     "poz": (m or {}).get("poz", ""), "cislo": c})
    zbytek = [dict(r, ks="v K2 není", lokace="") for r in proc if id(r) not in used]
    return rows, zbytek


def build(R, B, P, postup, svgdir, pdfname, K2=None):
    # the confirmed panel wins over the one in rovna.json (Wp is never a default)
    pan = dict(R["panel"], **{k: v for k, v in (P.get("panel") or {}).items() if v and k in ("typ", "wp")})
    var = next((v for v in B["varianty"] if v["id"] == P.get("varianta")), B["varianty"][0]) if B else None
    roz = P.get("panely", {})
    om = {o["nazev"]: o for o in var["om"]} if var else {}
    nazev = R["objekt"]["nazev"].split(",")[0]
    base = os.path.splitext(pdfname)[0]
    o = [f"<title>Montážní karta: {H.escape(nazev)}</title>", '<meta name="claude:viewport-fit-sides" content="cover">',
         '<link rel="preconnect" href="https://fonts.googleapis.com">',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Carlito:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap">',
         STYLE, EXTRA_CSS, '<div class="wrap">']
    npan = sum(roz.values()) if roz else sum(b["panely"] for b in R["bloky"])
    sysname = postup["system"] if postup else "XY podle výrobce"
    dl = [(pdfname, "Celá karta")]
    if postup and postup.get("kusovnik"):
        dl.append((f"{base}-kusovnik.pdf", "Kusovník"))
    if postup and postup.get("etapy"):
        dl.append((f"{base}-navod.pdf", "Návod"))
    dl.append((f"{base}-harmonogram.pdf", "Harmonogram"))
    if postup and postup.get("pdf"):
        dl.append((postup["pdf"], "Návod výrobce"))
    if K2:
        dl.append((K2.get("pdf", "k2base-report.pdf"), "K2 Base report"))
    btns = "".join(f'<button class="btn{" primary" if k == 0 else ""}" type="button" data-pdf="{H.escape(f)}" hidden>{H.escape(t)} (PDF)</button>'
                   for k, (f, t) in enumerate(dl))
    nb = len(R["bloky"])
    typ_pan = P.get("panel", {}).get("typ", pan["typ"])
    rozl = "jih" if (postup or {}).get("rozlozeni") == "jih" else "východ-západ"
    kwh = sum(v.get("kwh", 0) for v in om.values()) if om else 0
    facts = [("Objekt", nazev),
             ("Střechy", f'{nb} {"plochá" if nb == 1 else "ploché"}, ' + ("bloky " if nb > 1 else "blok ") + ", ".join(b["nazev"] for b in R["bloky"])),
             ("Moduly", f'{npan} × {typ_pan.split("-")[0]} {pan["wp"]} Wp, {rozl}'),
             ("Systém", sysname),
             *([("Baterie", f'{cz(kwh, 0)} kWh, varianta {var["id"]}' if kwh else f'varianta {var["id"]}')] if var else []),
             ("Podklad", f'plánek v{P.get("verze_planu", "?")}, {P.get("kdy", "")}; '
                         + (K2["zdroj"].split("|")[1].strip() + ", K2 Base, " + K2.get("zpracovatel", "") if K2 else "K2 Base report XY"))]
    fh = "".join(f'<div><span class="label">{H.escape(a)}</span><b>{H.escape(str(b))}</b></div>' for a, b in facts)
    o.append('<header class="kh"><div class="brandrow"><div class="mark"><svg viewBox="0 0 40 40" aria-hidden="true">'
             '<path d="M8 34 L19 6 h6 L14 34z M20 34 L31 6 h6 L26 34z" fill="#F89D0E"/></svg>klient z FVE</div>'
             f'<span class="label">Montážní karta · plochá střecha · plánek v{H.escape(str(P.get("verze_planu", "?")))} potvrzen</span></div>'
             f'<h1>{H.escape(nazev.split(",")[0])} <span>FVE {cz(npan * pan["wp"] / 1000, 2)} kWp{" na " + str(nb) + " střechách" if nb > 1 else ""}</span></h1>'
             f'<div class="facts">{fh}</div>'
             f'<div class="noprint dlrow"><span class="label">Stáhnout černobíle pro tisk</span>{btns}'
             '<button class="btn" type="button" id="tisk">Tisknout</button></div></header>')
    if postup and postup.get("ilustracni"):
        o.append(f'<div class="orange" role="note"><p><b>{H.escape(postup["disclaimer"])}</b></p>'
                 f'<p>Zdroj: {H.escape(postup.get("zdroj", ""))}</p></div>')
    elif postup:
        o.append(f'<p class="note">Postup podle návodu výrobce: {H.escape(postup.get("zdroj", ""))}. Každý krok má stránku návodu. '
                 'Rozteče, zátěž a počty dílů jsou z K2 Base reportu pro tuto budovu, ne z karty.</p>')
    elif not postup:
        o.append('<div class="orange" role="note"><p><b>Montážní postup od výrobce systému.</b> Kroky, rozteče, zátěž a odstupy '
                 'se berou z návodu a výpočtu výrobce pro tuto budovu. Karta je obsahuje až po nahrání návodu.</p></div>')
    if K2:
        rozd = k2_rozdily(R, P, K2)
        if rozd:
            o.append('<div class="orange" role="note"><p><b>Report K2 Base nesedí s potvrzeným plánkem.</b> Než se objedná materiál, sjednotit:</p><ul>'
                     + "".join(f"<li>{H.escape(x)}</li>" for x in rozd) + "</ul></div>")
    o.append('<div class="bar"><span class="label">Hotovo</span><div class="track" aria-hidden="true"><i id="fill"></i></div>'
             '<span class="label" id="cnt">0 / 0</span><button class="btn" type="button" id="reset">Vymazat odškrtnutí</button></div>')
    rows = ""
    for b in R["bloky"]:
        n = roz.get(b["nazev"], b["panely"])
        x = next((v for k, v in om.items() if k.split(" (")[0] == f"blok {b['nazev']}"), None)
        bat = (f'<td class="num">{x["kwh"]} kWh</td>' if x else '<td class="num">XY</td>') if var else ""
        rows += (f'<tr><td>{b["nazev"]}</td><td class="num">+{cz(b["atika_z"], 2)} m</td><td class="num">{n}</td>'
                 f'<td class="num">{cz(n * pan["wp"] / 1000, 2)}</td>{bat}<td class="wrap">{H.escape(b["popis"])}</td></tr>')
    over = ""
    if len(R["bloky"]) > 1 and not os.path.exists(os.path.join(svgdir, "izo.svg")):
        print("POZOR: chybí g/izo.svg (izometrie_rovna.py ... g/izo.svg --na-miste), Situace ukáže jen první blok.", file=sys.stderr)
    for nm in (["izo.svg"] if len(R["bloky"]) > 1 else []) + [f"blok_{R['bloky'][0]['nazev']}_navrh_sirka.svg"]:
        pth = os.path.join(svgdir, nm)
        if os.path.exists(pth):
            over = f'<figure class="blkfig">{open(pth, encoding="utf-8").read()}<figcaption>Celá situace: kde co je a kolik panelů. Schematicky, výšky zkráceně.</figcaption></figure>'
            break
    bat_th = '<th class="num">Baterie</th>' if var else ""
    o.append(f'<section class="situace"><h2>Situace</h2>{over}<div class="tablewrap"><table><tr><th>Blok</th><th class="num">Atika</th><th class="num">Panelů</th>'
             f'<th class="num">kWp</th>{bat_th}<th>Poznámka</th></tr>{rows}</table></div>'
             f'<p class="note">Panel {round(pan["d"] * 1000)} × {round(pan["s"] * 1000)} mm, {pan["wp"]} Wp. '
             'Střídače a baterie: modely XY, umístění podle prohlídky.</p></section>')
    o.append(f'<section data-part="checklist"><h2>Než vyjedete</h2>{chk(postup.get("pred_vyjezdem", PRED) if postup else PRED, "p")}</section>')
    if postup and postup.get("kusovnik"):
        def krow(i, ks, nazev, lok, krok, poz, cislo):
            return (f'<tr data-row="k{i}"><td><input type="checkbox" class="tick" data-k="k{i}" aria-label="Naloženo: {H.escape(str(nazev))}"></td>'
                    f'<td class="qty">{H.escape(str(ks))}</td><td>{H.escape(str(nazev))}</td><td>{H.escape(lok)}</td>'
                    f'<td><span class="steptag">{H.escape(str(krok))}</span></td><td class="num">{H.escape(str(poz))}</td>'
                    f'<td class="num">{H.escape(str(cislo))}</td></tr>')
        vsechny = ", ".join(b["nazev"] for b in R["bloky"])
        typ = P.get("panel", {}).get("typ", pan["typ"])
        rr = [krow(f"m{b['nazev']}", roz.get(b["nazev"], b["panely"]), f"Modul {typ}, {pan['wp']} Wp", f"blok {b['nazev']}", "9", "M", typ)
              for b in R["bloky"]]
        if K2:
            k2r, zbytek = k2_kusovnik(postup, K2, R)
            src = k2r + zbytek
        else:
            src = [r if isinstance(r, dict) else {"poz": r[0], "cislo": r[1], "nazev": r[2], "ks": r[3], "krok": r[4]} for r in postup["kusovnik"]]
        for i, r in enumerate(src):
            rr.append(krow(i, r.get("ks", "XY"), r.get("nazev", ""), (r.get("lokace") or (vsechny if len(R["bloky"]) > 1 else "")),
                           r.get("krok", ""), r.get("poz", ""), r.get("cislo", "")))
        head = ('<tr><th></th><th class="num">Ks</th><th>Výrobek</th><th>Lokace</th><th>Krok</th>'
                '<th class="num" title="číslo pozice v návodu a v jeho nákresech">Poz.</th><th class="num">Č. výrobku</th></tr>')
        o.append('<section data-part="kusovnik"><div class="sechead"><h2>Kusovník</h2><span class="label">odškrtněte při nakládce</span></div>'
                 + (f'<p class="note">Počty dílů z reportu {H.escape(K2["zdroj"])}, po blocích ve sloupci Lokace. Report počítá s {sum(p.get("pocet", 0) for p in K2["plochy"])} '
                    f'moduly, plánek s {npan}: díly platí pro rozložení z reportu. Položky „v K2 není“ jsou v návodu, ale tento návrh je nepotřebuje.</p>'
                    if K2 else f'<p class="note">{H.escape(postup.get("kusovnik_poznamka", ""))} Lokace = blok, kam díl patří; počty po blocích z K2 Base.</p>')
                 + '<p class="note">'
                 'Krok = kde se díl použije. Poz. = číslo dílu v návodu a jeho nákresech. Č. výrobku pro objednávku.</p>'
                 + tab_vic(head, rr, 8, "Zobrazit dalších {n} položek") + '</section>')
    if postup and postup.get("pravidla"):
        prl = [f'<tr><td style="width:34%">{H.escape(r.get("co", ""))}</td><td>{H.escape(r.get("hodnota", ""))}</td>'
               f'<td style="width:10%;white-space:nowrap">{H.escape(r.get("zdroj", ""))}</td></tr>' for r in postup["pravidla"]]
        phead = '<tr><th>Co</th><th>Hodnota</th><th>Návod</th></tr>'
        prr = tab_vic(phead, prl, 5, "Zobrazit dalších {n} pravidel")
        nar = ("<p class=\"note\"><b>Nářadí:</b> " + H.escape(", ".join(postup["naradi"])) + "</p>") if postup.get("naradi") else ""
        nej = ""
        if postup.get("nejasnosti"):
            nej = vic("<ul>" + "".join(f"<li>{H.escape(str(x))}</li>" for x in postup["nejasnosti"]) + "</ul>",
                      f'Nejasnosti v návodu, ověřit s výrobcem ({len(postup["nejasnosti"])})')
        pravidla_html = ('<section data-part="pravidla"><div class="sechead"><h2>Pravidla systému</h2><span class="label">z návodu, nepřekročit</span></div>'
                 f'{prr}{nar}{nej}</section>')
    else:
        pravidla_html = ""
    pred, dny = harmonogram(R, roz, n_om=len(om) or None)
    tot = sum(d for _, d, _ in dny)
    prow = "".join(f'<tr><td class="wrap">{H.escape(a)}</td><td>{H.escape(b)}</td><td class="num">{H.escape(c)}</td></tr>' for a, b, c in pred)
    gant, day = "", 0
    for t, d, k in dny:
        cells = "".join(f'<i class="{"on " + k if day <= j < day + d else ""}"></i>' for j in range(tot))
        gant += (f'<div class="g-row"><span class="g-t">{H.escape(t)}</span><span class="g-d">{d} {"den" if d == 1 else "dny" if d < 5 else "dní"}</span>'
                 f'<span class="g-c" style="grid-template-columns:repeat({tot},1fr)">{cells}</span></div>')
        day += d
    o.append('<section data-part="harmonogram"><div class="sechead"><h2>Harmonogram</h2><span class="label">odhad</span></div>'
             '<p class="note">Před montáží (běží souběžně, termíny XY):</p>'
             f'<div class="tablewrap"><table><tr><th>Co</th><th>Kdo</th><th class="num">Trvání</th></tr>{prow}</table></div>'
             f'<p class="note">Na stavbě, pracovní dny za sebou, celkem asi {tot} dní:</p><div class="gantt">{gant}</div>'
             '<p class="note">Odhad pro partu 3 až 4 lidí a kolem 25 panelů za den na zátěži včetně nošení zátěže. '
             'Elektro může běžet souběžně s montáží dalšího bloku. Ověří technik klienta podle vytížení a počasí.</p></section>')
    if postup and postup.get("etapy"):
        et = postup["etapy"]
        done = []

        def step(i, e, done):
            specs = "".join(f"<div><dt>{H.escape(a)}</dt><dd>{H.escape(b)}</dd></div>" for a, b in e.get("specs", []))
            note = f'<div class="pnote"><b>Pozor:</b> {H.escape(e["note"])}</div>' if e.get("note") else ""
            st = e.get("kresba", [])
            figs = (f'<div class="figs"><figure class="fig"><figcaption class="cap"><span class="label">Pohled shora</span>'
                    f'<span class="label">schematicky</span></figcaption>{K.pudorys(st, done)}</figure>'
                    f'<figure class="fig"><figcaption class="cap"><span class="label">Řez západ-východ</span><span class="label">schematicky</span>'
                    f'</figcaption>{K.rez(st, done)}</figure></div>') if st else ""
            return (f'<article class="step" data-step="{i}"><div class="step-h"><span class="stepno">{i + 1:02d}</span><div><h3>{H.escape(e["t"])}</h3>'
                    f'<p class="note" style="margin:2px 0 0">{H.escape(e.get("lead", ""))}</p>{zlink(e)}</div></div>{figs}<div class="stepbody">'
                    f'{chk(e.get("items", []), f"e{i}_")}<div style="display:grid;gap:12px;align-content:start">'
                    f'<dl class="specs">{specs}</dl>{note}</div></div></article>')
        pdf = postup.get("pdf", "")

        def zlink(e):
            z = e.get("zdroj", "")
            if not z:
                return ""
            pg = (re.findall(r"\d+", z) or ["1"])[0]
            t = f"Návod, {H.escape(z)}"
            return (f'<p class="note" style="margin:2px 0 0"><a href="{H.escape(pdf)}#page={pg}" target="_blank" rel="noopener">{t}</a></p>'
                    if pdf else f'<p class="note" style="margin:2px 0 0">{t}</p>')
        parts = []
        for i, e in enumerate(et):
            parts.append(step(i, e, list(done)))
            done += e.get("kresba", [])
        half = math.ceil(len(parts) / 2)
        o.append(pravidla_html)
        pravidla_html = ""
        o.append(f'<section data-part="navod"><div class="sechead"><h2>Montáž {"(ilustračně)" if postup.get("ilustracni") else ""}</h2>'
                 '<span class="label">' + ("stejné kroky na každém bloku" if len(R["bloky"]) > 1 else "") + '</span></div>'
                 + (f'<p class="note"><b>Návod výrobce:</b> {H.escape(postup.get("zdroj", ""))}'
                    + (f' · <a href="{H.escape(pdf)}" target="_blank" rel="noopener">otevřít PDF s nákresy</a>' if pdf else "")
                    + (f' · <a href="{H.escape(postup["online"])}" target="_blank" rel="noopener">aktuální verze online</a>' if postup.get("online") else "")
                    + '. U každého kroku je odkaz na stránku s nákresem.</p>')
                 + '<p class="note">Žlutě je to, co se v kroku montuje, navy to, co už stojí. Kresby jsou schematické, rozměry a rozteče '
                 'bere montáž z montážního plánu.</p>' + "".join(parts[:half])
                 + vic("".join(parts[half:]), f"Zobrazit kroky {half + 1} až {len(parts)}") + '</section>')
    o.append(pravidla_html)
    multi = len(R["bloky"]) > 1
    k2pdf = (K2 or {}).get("pdf", "k2base-report.pdf")

    def k2_blok(nazev):
        p = next((x for x in (K2 or {}).get("plochy", []) if x["blok"] == nazev), None)
        if not p:
            return ""
        rows = "".join(f'<tr><td>K2 blok {b["blok_k2"]}</td><td class="num">{b["moduly"]}</td><td class="num">{cz(b["zatez_kg"], 1)}</td>'
                       f'<td class="num">{cz(b["vlastni_hmotnost_kg"], 1)}</td><td class="num">{cz(b["plocha_m2"], 2)}</td>'
                       f'<td class="num">{cz(b["zatizeni_kn_m2"], 2)}</td><td class="num">{cz(b["min_odstup_m"], 1) if b.get("min_odstup_m") is not None else ""}</td>'
                       f'<td><a href="{H.escape(k2pdf)}#page={b.get("strana", 1)}" target="_blank" rel="noopener">str. {b.get("strana", "")}</a></td></tr>'
                       for b in p["bloky"])
        so = p.get("soucet", {})
        pole = next((x for x in p.get("pole", []) if x.get("rozestup_rad_m")), {})
        vy = p.get("vytizeni_pct", {})
        info = [("Výška budovy v K2", f'{cz(p.get("vyska_m", 0), 2)} m'), ("Moduly v K2", f'{p.get("pocet")} ({cz(p.get("kwp", 0), 2)} kWp)'),
                ("Zátěž celkem", f'{cz(so.get("zatez_kg", 0), 1)} kg'), ("Vlastní hmotnost celkem", f'{cz(so.get("vlastni_hmotnost_kg", 0), 1)} kg'),
                ("Vytížení systému", f'tlak {cz(vy.get("tlak", 0), 1)} %, sání {cz(vy.get("sání", 0), 1)} %'),
                ("Rozestup řad / krok údržby", f'{cz(pole.get("rozestup_rad_m", 0), 2)} m / {cz(pole.get("krok_udrzby_m", 0), 2)} m' if pole else "XY"),
                ("Kapacita zátěže", ", ".join(f"{k} {cz(v, 0)} kg" for k, v in p.get("kapacita_zateze_kg", {}).items())),
                ("Svorky", f'{p.get("svorky", {}).get("stredova", "")}, {p.get("svorky", {}).get("koncova", "")}')]
        dl_ = "".join(f"<div><dt>{H.escape(a)}</dt><dd>{H.escape(str(v))}</dd></div>" for a, v in info)
        return (f'<h3>Podle K2 Base (Plocha {p["plocha"]}, <a href="{H.escape(k2pdf)}#page={p["strany"][0]}" target="_blank" rel="noopener">report str. '
                f'{p["strany"][0]} až {p["strany"][-1]}</a>)</h3><div class="stepbody"><div class="tablewrap"><table><thead><tr><th>Blok modulů</th>'
                '<th class="num">Moduly</th><th class="num">Zátěž kg</th><th class="num">Hmotnost kg</th><th class="num">Plocha m²</th>'
                '<th class="num">kN/m²</th><th class="num">Min. od okraje m</th><th>Plán zátěže</th></tr></thead>'
                f'<tbody>{rows}</tbody></table></div><dl class="specs">{dl_}</dl></div>'
                '<p class="note">Zátěž po pozicích (kg) a vzdálenosti od okraje jsou v plánu bloku v reportu: odkaz u každého bloku.</p>')

    for b in R["bloky"]:
        n = roz.get(b["nazev"], b["panely"])
        svg = ""
        for nm in (f"blok_{b['nazev']}_navrh_sirka.svg", f"blok_{b['nazev']}_navrh.svg", f"blok_{b['nazev']}.svg"):
            p = os.path.join(svgdir, nm)
            if os.path.exists(p):
                svg = open(p, encoding="utf-8").read()
                break
        smer = "jih" if b.get("typ") == "jih" else "dvojice východ-západ, hřebeny sever-jih"
        o.append(f'<section data-part="navod bloky" class="blok-sec"><div class="sechead"><h2>{"Blok " + b["nazev"] if multi else "Rozmístění"}</h2>'
                 f'<span class="label">{n} panelů · {cz(n * pan["wp"] / 1000, 2)} kWp · atika +{cz(b["atika_z"], 2)} m</span></div>'
                 f'<figure class="blkfig">{svg}<figcaption>{smer}. Přesné řady, zátěž a dilatace podle montážního plánu K2 Base.</figcaption></figure>'
                 + k2_blok(b["nazev"])
                 + f'<h3>Kontrola na střeše{" bloku " + b["nazev"] if multi else ""}</h3>{chk(NA_STRECHE, "b" + b["nazev"] + "_")}</section>')
    o.append('<section data-part="checklist"><h2>Předání</h2>' + chk(["Revize a protokol pro každé odběrné místo.", "Monitoring nastavený, přístup pro výbor SVJ.",
                                                                  "Dokumentace skutečného provedení a fotky střech předané SVJ."], "z") + "</section>")
    o.append('<footer><span>klient z FVE · interní, neposílat zákazníkovi</span><span>Kroky jen z návodu výrobce, ne z paměti</span></footer></div>')
    o.append("""<script>
const K='montaz-rovna-'+location.pathname;let st={};try{st=JSON.parse(localStorage.getItem(K)||'{}')||{}}catch(e){st={}}
const save=()=>{try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}};
const boxes=[...document.querySelectorAll('input[data-k]')];
function refresh(){const d=boxes.filter(b=>b.checked).length;document.getElementById('cnt').textContent=d+' / '+boxes.length;
 document.getElementById('fill').style.width=(boxes.length?d/boxes.length*100:0)+'%';
 document.querySelectorAll('tr[data-row]').forEach(tr=>tr.classList.toggle('got',tr.querySelector('input').checked));
 document.querySelectorAll('.step').forEach(s=>{const b=[...s.querySelectorAll('input[data-k]')];s.classList.toggle('done',b.length>0&&b.every(x=>x.checked))});}
boxes.forEach(b=>{b.checked=!!st[b.dataset.k];b.addEventListener('change',()=>{st[b.dataset.k]=b.checked;save();refresh()})});refresh();
const rb=document.getElementById('reset');let armed=null;
rb.addEventListener('click',()=>{if(!armed){rb.textContent='Opravdu vymazat?';armed=setTimeout(()=>{armed=null;rb.textContent='Vymazat odškrtnutí'},3000);return}
 clearTimeout(armed);armed=null;st={};save();boxes.forEach(b=>b.checked=false);refresh();rb.textContent='Vymazat odškrtnutí'});
document.querySelectorAll('.morebtn').forEach(b=>b.addEventListener('click',()=>{let box=b.previousElementSibling;if(!box.classList.contains('morebox'))box=box.querySelector('.morebox');box.hidden=!box.hidden;b.textContent=box.hidden?b.dataset.t:'Skrýt'}));
let was=[];addEventListener('beforeprint',()=>{was=[...document.querySelectorAll('details')].map(d=>d.open);document.querySelectorAll('details').forEach(d=>d.open=true)});
addEventListener('afterprint',()=>{document.querySelectorAll('details').forEach((d,i)=>d.open=was[i]??d.open)});
(async()=>{let dl=null;try{dl=window.claude&&window.claude.use?await window.claude.use('downloads'):null}catch(e){}
 if(!dl)return;document.querySelectorAll('button[data-pdf]').forEach(bt=>{bt.hidden=false;bt.addEventListener('click',async()=>{const t=bt.textContent;bt.textContent='Připravuji…';
 try{const r=await fetch(bt.dataset.pdf);if(!r.ok)throw 0;await dl.save({filename:bt.dataset.pdf,data:await r.blob()});bt.textContent=t}
 catch(e){bt.textContent=(e&&e.code==='declined')?t:'Nejde, zkus Tisknout';setTimeout(()=>bt.textContent=t,4000)}})});})();
document.getElementById('tisk').addEventListener('click',()=>{try{window.print()}catch(e){}});
</script>""")
    return "\n".join(o)


if __name__ == "__main__":
    a = sys.argv[1:]
    K2 = None
    if "--k2" in a:
        i = a.index("--k2")
        K2 = json.load(open(a[i + 1], encoding="utf-8"))
        a = a[:i] + a[i + 2:]
    if len(a) not in (4, 5):
        sys.exit(__doc__)
    try:
        R = json.load(open(a[0], encoding="utf-8"))
        B = json.load(open(a[1], encoding="utf-8")) if a[1] != "-" else None      # "-" = no consumption data
        P = json.load(open(a[2], encoding="utf-8"))
        postup = s_obecnymi(json.load(open(a[4], encoding="utf-8"))) if len(a) == 5 else None
        pdf = os.path.splitext(os.path.basename(a[3]))[0] + ".pdf"
        out = build(R, B, P, postup, os.path.join(os.path.dirname(os.path.abspath(a[0])), "g"), pdf, K2)
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
    open(a[3], "w", encoding="utf-8").write(out)
    print(f"Karta uložena: {a[3]} ({len(out) // 1024} kB), PDF: python3 tisk.py {a[3]} {pdf}" + prilozit_navod(postup, a[3]))
