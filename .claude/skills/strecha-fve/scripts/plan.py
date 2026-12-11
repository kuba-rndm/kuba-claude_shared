"""RUN THIS: plan artifact (one self-contained HTML page) from vysledek.json.

    python3 plan.py vysledek.json plan.html [--verze 1]

Layout follows the approved pilot plan (version 6): header, discrepancy
alert, KPIs, top-down drawing with an orientation switch per face, overlay on
the drone image, tables (faces, candidates, comparison, shading), obstacles,
K overeni. Colours are klient z FVE tokens: panels always blue, yellow only for
the active switch. Internal document, never for the customer.
"""
import base64
import io
import json
import math
import os
import sys
from datetime import date

DIRS = ["S", "SSV", "SV", "VSV", "V", "VJV", "JV", "JJV",
        "J", "JJZ", "JZ", "ZJZ", "Z", "ZSZ", "SZ", "SSZ"]
MAX_IMG_PX = 1600   # drone image is resized to this longest side before embedding


def compass(az):
    return DIRS[int((az % 360) / 22.5 + 0.5) % 16]


def cz(x, d=1):
    return f"{x:.{d}f}".replace(".", ",")


def overlay(res):
    """Embed the drone image and the plan->pixel homography, if given."""
    dr = res.get("dron")
    if not dr or not dr.get("soubor") or len(dr.get("body", [])) < 4:
        return None
    try:
        import numpy as np
        from PIL import Image
    except ImportError:
        return None
    try:
        im = Image.open(dr["soubor"]).convert("RGB")
    except OSError:
        return None
    k = min(1.0, MAX_IMG_PX / max(im.size))
    im = im.resize((int(im.size[0] * k), int(im.size[1] * k)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82)
    A = []
    for b in dr["body"]:
        (x, y), (u, v) = b["plan"], (b["px"][0] * k, b["px"][1] * k)
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y, -u])
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y, -v])
    _, _, vt = np.linalg.svd(np.array(A, float))
    H = (vt[-1] / vt[-1][-1]).reshape(3, 3).tolist()
    return {"img": "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(),
            "w": im.size[0], "h": im.size[1], "H": H}


def postupy():
    """Coverings that have a mounting procedure in assets/ (the card can print steps for them)."""
    import glob
    out = {}
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "*", "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if d.get("krytina") and d.get("etapy") and not d.get("ilustracni"):
            for k in [d["krytina"]] + list(d.get("krytiny", [])):
                names = out.setdefault(k, [])
                if d.get("system", os.path.basename(f)) not in names:
                    names.append(d.get("system", os.path.basename(f)))
    return {k: " nebo ".join(v) for k, v in out.items()}


def pravidla_orientace():
    """Per covering: what each panel orientation means by the mounting manual (assets key
    `orientace_pravidla`). Only what a manual states; no entry = the plan says it does not know."""
    import glob
    out = {}
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "*", "*.json")):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if d.get("orientace_pravidla"):
            for k in [d.get("krytina")] + list(d.get("krytiny", [])):
                if k:
                    out[k] = dict(d["orientace_pravidla"], system=d.get("system", ""),
                                  soubor=os.path.basename(f)[:-5])
    return out


def build(res, verze):
    faces = res["plochy"]
    for f in faces:
        f["smer"] = compass(f["azimut"])
    data = {"res": res, "overlay": overlay(res), "postupy": postupy(),
            "pravidla": pravidla_orientace(), "verze": str(verze)}
    obj = res.get("objekt", {})
    name = obj.get("nazev", "objekt")
    st = res["strecha"]
    pan = res["panel"]
    nonflat = [f for f in faces if f["vhodnost"] != "ne"]
    n = len(faces)
    word = "plocha" if n == 1 else ("plochy" if 2 <= n <= 4 else "ploch")
    shape = f"{n} {word}, sklon {cz(st['sklon_deg'], 0)}°"
    lede = (f"{shape}. Panely {pan.get('typ', 'XY')} {_mm(pan['d'])} × {_mm(pan['s'])} mm, "
            f"{cz(pan['wp'], 0)} Wp. Pravidla: základní zóna 0,2 m od všech hran, 0,5 m od "
            "hromosvodu a jímací tyče, 0,3 m od komínů a odvětrání. Panely, které by se vešly "
            "jen s malým zásahem do zóny, jsou vyznačené k ručnímu posouzení. Variantu rozložení "
            "vybereš nad výkresem, orientaci pod ním, panely jdou upravit ručně v pohledech na plochy.")
    html = TEMPLATE
    rep = {
        "%%EYEBROW%%": f"klient z FVE · podklad pro návrh FVE · {_esc(name)} · verze {verze}",
        "%%LEDE%%": _esc(lede),
        "%%PRESNOST%%": _esc(res.get("presnost", "XY")),
        "%%DATUM%%": date.today().strftime("%-d. %-m. %Y"),
        "%%DATA%%": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"),
        "%%NAME%%": _esc(name),
        "%%VERZE%%": _esc(verze),
    }
    for k, v in rep.items():
        html = html.replace(k, v)
    return html


def _mm(m):
    return f"{round(float(m) * 1000):,}".replace(",", " ")


def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


TEMPLATE = r"""<title>Plánek střechy FVE</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Carlito:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Technický list: výkres nahoře, tabulky pod ním. Tokeny klient z FVE: navy linka, papír, panely modře, žlutá jen aktivní volba. */
:root{
  --paper:#F6F3EC; --surface:#FFFFFF; --ink:#253A6E; --ink-2:#4A5E92; --muted:#5B6788; --line:#D9DCE4;
  --panel:#2F4BB0; --panel-stroke:#FFFFFF; --sun:#F89D0E; --sun-tint:#FDE6C2; --on-sun:#253A6E;
  --grey:#8A90A0; --grey-fill:#ECE9E1; --warn:#B3261E; --warn-bg:#FBE9E7; --shade:rgba(179,38,30,.16);
  --f-display:'Carlito','Lato','Helvetica Neue',Arial,sans-serif;
  --f-mono:'IBM Plex Mono',ui-monospace,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --paper:#121A30; --surface:#1A2440; --ink:#E4E8F3; --ink-2:#AAB5D6; --muted:#9AA6C4; --line:#2C3858;
  --panel:#5A76DA; --panel-stroke:#1A2440; --sun:#F89D0E; --sun-tint:#3C3420; --on-sun:#1B2650;
  --grey:#7C8398; --grey-fill:#222C48; --warn:#FF8A80; --warn-bg:#3A1F22; --shade:rgba(255,138,128,.18); color-scheme:dark}}
:root[data-theme="dark"]{
  --paper:#121A30; --surface:#1A2440; --ink:#E4E8F3; --ink-2:#AAB5D6; --muted:#9AA6C4; --line:#2C3858;
  --panel:#5A76DA; --panel-stroke:#1A2440; --sun:#F89D0E; --sun-tint:#3C3420; --on-sun:#1B2650;
  --grey:#7C8398; --grey-fill:#222C48; --warn:#FF8A80; --warn-bg:#3A1F22; --shade:rgba(255,138,128,.18); color-scheme:dark}
*{box-sizing:border-box}
[hidden]{display:none!important}
body{margin:0;background:var(--paper);color:var(--ink);font:400 16px/1.5 var(--f-display);
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:0 56px}
.wrap{max-width:1120px;margin:0 auto;padding-top:32px;display:grid;gap:28px}
.wrap>*,.grid>*{min-width:0}
h1,h2,h3{margin:0;text-wrap:balance}
h1{font-size:clamp(32px,5vw,48px);font-weight:700;line-height:1.05}
h2{font-size:24px;font-weight:700;margin-bottom:12px}
.eyebrow,.label{font:500 12px/1.3 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.lede{max-width:72ch;color:var(--ink-2);margin:0}
header{display:grid;gap:10px;border-bottom:2px solid var(--ink);padding-bottom:20px}
.badge{display:inline-block;font:500 13px/1 var(--f-mono);background:var(--sun-tint);color:var(--ink);padding:6px 10px;border:1px solid var(--sun)}
.alert{border:1.5px solid var(--warn);background:var(--warn-bg);padding:14px 16px;display:grid;gap:8px}
.alert b{color:var(--warn)}
.alert p{margin:0;max-width:80ch}
.kpis{display:flex;flex-wrap:wrap;gap:12px 32px;border-bottom:1px solid var(--line);padding-bottom:16px}
.kpi{display:grid;gap:2px}
.kpi b{font:500 26px/1.1 var(--f-mono);font-variant-numeric:tabular-nums}
.kpi span{font-size:14px;color:var(--muted)}
.grid{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:20px;align-items:start}
@media (max-width:860px){.grid{grid-template-columns:1fr}}
figure{margin:0;background:var(--surface);border:1px solid var(--line);padding:14px;display:grid;gap:10px;min-width:0}
figcaption{font-size:14px;color:var(--muted)}
svg{display:block;width:100%;height:auto}
#plan svg{max-width:820px;margin:0 auto}
.switches{display:grid;gap:8px}
.sw{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.sw .fname{font:700 16px var(--f-display);min-width:24px}
.seg{display:inline-flex;border:1px solid var(--ink)}
.seg button{font:500 13px var(--f-mono);background:transparent;color:var(--ink);border:0;padding:8px 12px;min-height:40px;cursor:pointer}
.seg button+button{border-left:1px solid var(--ink)}
.seg button[aria-pressed="true"]{background:var(--sun);color:var(--on-sun)}
.seg button:focus-visible{outline:2px solid var(--sun);outline-offset:2px}
.sw small{font:400 13px var(--f-mono);color:var(--muted)}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;color:var(--muted)}
.legend i{display:inline-block;width:14px;height:14px;vertical-align:-2px;margin-right:6px;border:1px solid var(--line)}
.tablewrap{overflow-x:auto;background:var(--surface);border:1px solid var(--line)}
table{border-collapse:collapse;width:100%;min-width:640px;font-size:14px}
th,td{padding:9px 12px;text-align:left;border-bottom:1px solid var(--line);white-space:nowrap}
th{font:500 11px/1.2 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
td.num,th.num{text-align:right;font-family:var(--f-mono);font-variant-numeric:tabular-nums}
tr:last-child td{border-bottom:0}
td.bad{color:var(--warn);font-weight:700}
td.wrap{white-space:normal;min-width:260px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:24px}
ul{margin:0;padding-left:20px;display:grid;gap:8px}
li{max-width:72ch}
.note{font-size:14px;color:var(--muted);max-width:80ch;margin:8px 0 0}
.faceviews{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:20px}
.faceviews figure svg{max-width:720px;margin:0 auto}
.fv-face{fill:var(--surface);stroke:var(--ink);stroke-width:.04}
.fv-zone{fill:var(--grey-fill);stroke:none;opacity:.8}
.fv-dim{stroke:var(--ink-2);stroke-width:.015}
.fv-t{font:500 .2px var(--f-mono);fill:var(--ink);text-anchor:middle;paint-order:stroke;stroke:var(--surface);stroke-width:.06}
.confirm{background:var(--surface);border:1.5px solid var(--ink);padding:20px;display:grid;gap:14px}
.confirm h2{margin:0}
.cgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:12px}
.cgrid label{display:grid;gap:4px;font:500 12px var(--f-mono);letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.cgrid input,.cgrid select{font:400 16px var(--f-display);color:var(--ink);background:var(--paper);border:1px solid var(--line);padding:10px;min-height:44px;min-width:0}
.cpost{border:1px solid var(--line);padding:12px;display:grid;gap:8px;margin:0}
.cpost legend{font:500 12px var(--f-mono);text-transform:uppercase;color:var(--muted)}
.cpost label{display:flex;gap:10px;align-items:flex-start;min-height:32px}
.cwarn{background:var(--sun-tint);padding:8px}
.cactions{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
button.primary{font:700 16px var(--f-display);background:var(--sun);color:var(--on-sun);border:0;padding:12px 20px;min-height:44px;cursor:pointer}
button.primary:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
button.primary[disabled]{opacity:.5;cursor:default}
footer{border-top:1px solid var(--line);padding-top:14px;color:var(--muted);font-size:13px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
/* výkres (jednotky v metrech) */
.f-ano{fill:var(--surface)}.f-rezerva{fill:var(--grey-fill)}.f-ne{fill:url(#hatch)}
.face{stroke:var(--line);stroke-width:.02}
.wall{fill:none;stroke:var(--grey);stroke-width:.04;stroke-dasharray:.25 .18}
.e-okap{stroke:var(--ink);stroke-width:.09}.e-int{stroke:var(--ink);stroke-width:.04}.e-stit{stroke:var(--ink);stroke-width:.06}
.wire{fill:none;stroke:var(--grey);stroke-width:.12;stroke-linecap:round;opacity:.9}
.zone{fill:none;stroke:var(--ink-2);stroke-width:.025;stroke-dasharray:.1 .08;opacity:.55}
.obst{fill:var(--surface);stroke:var(--warn);stroke-width:.06}
.olab{font:500 .4px var(--f-mono);fill:var(--warn)}
.mod{fill:var(--panel);stroke:var(--panel-stroke);stroke-width:.035}
.mod.navic{fill:none;stroke:var(--panel);stroke-width:.06}
.mod.shaded{stroke:var(--warn);stroke-width:.08}
.cand{fill:none;stroke:var(--ink-2);stroke-width:.05;stroke-dasharray:.15 .1}
.mnum{font:500 .34px var(--f-mono);fill:var(--panel-stroke);text-anchor:middle;dominant-baseline:middle}
.mnum.dark{fill:var(--ink)}
.flab{font:700 1px var(--f-display);fill:var(--ink);text-anchor:middle;dominant-baseline:middle;paint-order:stroke;stroke:var(--surface);stroke-width:.16}
.dtxt{font:500 .42px var(--f-mono);fill:var(--muted);text-anchor:middle}
.north{fill:var(--ink)}
/* varianty a ruční editor */
.vbox{background:var(--surface);border:1.5px solid var(--ink);padding:16px;display:grid;gap:10px}
.vbox label{display:grid;gap:6px;font:700 18px var(--f-display)}
.vbox select{width:100%;min-width:0;font:400 16px var(--f-display);color:var(--ink);background:var(--paper);border:1px solid var(--line);padding:10px;min-height:44px}
.vbox p{margin:0;max-width:90ch}
.vtable td,.vtable th{white-space:normal}
.vtable tr.on td{background:var(--sun-tint)}
.editbar{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.editbar button{font:700 14px var(--f-display);color:var(--ink);padding:8px 12px;border:1px solid var(--line);background:var(--paper);cursor:pointer;min-height:40px;min-width:40px}
.editbar button[aria-pressed="true"]{background:var(--sun);color:var(--on-sun);border-color:var(--sun)}
.editbar button:disabled{opacity:.45;cursor:default}
.editbar button:focus-visible{outline:2px solid var(--sun);outline-offset:2px}
figure.edit{grid-column:1/-1;border:1.5px solid var(--sun)}
figure.edit svg{touch-action:none;max-height:72vh}
figure.edit .pm{cursor:grab}
figure.edit .pc{cursor:pointer}
figure.edit.vlozit svg{cursor:crosshair}
.mod.bad{fill:var(--warn);stroke:var(--warn)}
.mod.sel{stroke:var(--sun);stroke-width:.07}
.faceviews .mnum,.faceviews .fv-zone{pointer-events:none}
.faceviews .cand{pointer-events:all;fill:transparent}
.kolize{color:var(--warn);font-weight:700;margin:0;font-size:14px}
</style>
<div class="wrap">
<header>
  <div class="eyebrow">%%EYEBROW%%</div>
  <h1>Plánek střechy pro FVE</h1>
  <p class="lede">%%LEDE%%</p>
  <div><span class="badge">Přesnost vstupů: %%PRESNOST%%</span></div>
</header>

<div id="alerts"></div>

<section class="vbox" id="vbox" hidden>
  <label for="v-sel">Varianta rozložení<select id="v-sel"></select></label>
  <p id="v-popis"></p>
  <div class="tablewrap"><table class="vtable" id="t-var"></table></div>
</section>

<div class="kpis" id="kpis"></div>

<div class="grid">
  <figure>
    <div id="plan"></div>
    <div class="switches" id="switches" aria-label="Orientace panelů po plochách"></div>
    <div class="legend">
      <span><i style="background:var(--panel)"></i>panel</span>
      <span><i style="border:1.5px solid var(--panel)"></i>+ navíc, v pravidlech</span>
      <span><i style="border:1.5px dashed var(--ink-2)"></i>? k posouzení</span>
      <span><i style="background:var(--grey)"></i>hromosvod</span>
      <span><i style="border:2px solid var(--warn);border-radius:50%"></i>překážka</span>
      <span><i style="border:2px solid var(--warn)"></i>panel ve stínu</span>
      <span><i style="background:var(--grey-fill)"></i>rezerva</span>
    </div>
    <figcaption id="cap"></figcaption>
  </figure>
  <figure>
    <div id="overlay"></div>
    <figcaption id="ocap"></figcaption>
  </figure>
</div>

<section><h2>Plochy s kótami</h2><p class="note">Pohled kolmo na plochu, okap dole. Kóty v metrech po střeše: tak se měří na místě. „Upravit ručně“: panel přetáhni myší nebo prstem (krok 1 cm), vybraný posuneš šipkami po 5 cm a odebereš tlačítkem. Nový panel vložíš tlačítkem a klikem do plochy, klik na čárkovaný rámeček ho přidá. Červený panel zasahuje do zóny, přesahuje plochu nebo je moc blízko jiného.</p><p class="note" id="n-orient"></p><div class="faceviews" id="faceviews"></div></section>

<section class="confirm" id="confirm"><h2>Potvrzení plánku</h2>
  <p class="note">Potvrzuje se varianta, orientace a ruční úpravy tak, jak jsou teď vidět. Po potvrzení vznikne montážní karta a úvodní nabídka.</p>
  <div class="cgrid">
    <label for="c-typ">Typ panelu<input id="c-typ" type="text"></label>
    <label for="c-wp">Výkon (Wp)<input id="c-wp" type="number" min="100" max="1000" step="5"></label>
    <p class="note" id="c-wp-warn" role="alert" hidden></p>
    <label for="c-rozmer">Rozměr (mm)<input id="c-rozmer" type="text" readonly></label>
  </div>
  <div class="cgrid">
    <label for="c-krytina">Krytina<select id="c-krytina">
      <option value="tasky">taška</option><option value="plech">plech (hladký, falcovaný)</option>
      <option value="vlnity_plech">vlnitý plech</option><option value="trapez">trapézový plech</option>
      <option value="plocha">plochá střecha</option><option value="atyp">atyp (jiná, popsat)</option>
    </select></label>
    <p class="note" id="c-krytina-odhad"></p>
  </div>
  <fieldset class="cpost"><legend>Montážní postup</legend>
    <label><input type="radio" name="c-post" id="c-post-k2" value="k2" checked> K2 (výchozí, podle přiloženého nebo standardního návodu K2)</label>
    <label><input type="radio" name="c-post" id="c-post-vyr" value="vyrobce"> Návod výrobce konstrukce (do karty jen upozornění)</label>
    <label class="cwarn" id="c-k2-dim-wrap"><input type="checkbox" id="c-k2-dim"> Panel není z katalogu K2: souhlasím s použitím postupu K2 i pro tento rozměr (karta ponese upozornění)</label>
  </fieldset>
  <div class="cactions"><button type="button" id="c-btn" class="primary">Potvrdit plánek</button><span id="c-state" class="note" role="status"></span></div>
</section>

<section><h2>Plochy a panely</h2><div class="tablewrap"><table id="t-faces"></table></div></section>
<section><h2>K ručnímu posouzení</h2><div class="tablewrap"><table id="t-cand"></table></div><p class="note" id="n-cand"></p></section>
<section><h2>Srovnání s měřením</h2><div class="tablewrap"><table id="t-cmp"></table></div><p class="note">Model se kvůli jedné hraně nepřeškáluje. Hrana, která nesedí s ostatními, jde k přeměření.</p></section>
<section><h2>Stín překážek</h2><div class="tablewrap"><table id="t-shade"></table></div><p class="note" id="n-shade"></p></section>
<div class="cols">
  <section><h2>Překážky na střeše</h2><ul id="l-obst"></ul></section>
  <section><h2>K ověření</h2><ul id="l-check"></ul></section>
</div>
<footer><span>Interní podklad klient z FVE, neposílat zákazníkovi. %%NAME%%</span><span>Vygenerováno %%DATUM%%</span></footer>
</div>

<script>
const D = %%DATA%%;
const R = D.res;
const faces = R.plochy;
const state = {};
faces.forEach(f => { if (f.varianty) state[f.nazev] = f.orientace; });
const cz = (x, d = 1) => (x == null ? 'XY' : Number(x).toFixed(d).replace('.', ','));
const pts = p => p.map(c => c[0].toFixed(3) + ',' + c[1].toFixed(3)).join(' ');
const esc = s => String(s).replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const ORI = {vysku: 'na výšku', lezato: 'naležato'};
const PER = ['XII', 'I, XI', 'II, X', 'III, IX'];
const SHADE_MIN = 60;   // panel counts as shaded in the drawing above this many minutes in XII
const VARS = R.varianty_rozlozeni || [];
let VID = VARS.length ? (VARS.find(v => v.doporuceno) || VARS[0]).id : 'zaklad';
const edits = {};       // edits[variant][face] = [{u,v,w,h}] : hand-edited layout of one face
let ED = null;          // {face, insert: null|'vysku'|'lezato', sel: index|null}
const BASE_SVODY = R.svody, BASE_CHECK = R.k_overeni;
const variant = () => VARS.find(v => v.id === VID);

function edited(name) { return edits[VID] && edits[VID][name]; }

// face plane (u, v) -> plan, derived from any computed panel of the face
function toPlanFn(f) {
  for (const L of Object.values(f.varianty)) {
    const p = L.panely[0] || L.kandidati[0];
    if (!p) continue;
    const [a, b, , d] = p.plan;
    const tu = [(b[0] - a[0]) / p.w, (b[1] - a[1]) / p.w], tv = [(d[0] - a[0]) / p.h, (d[1] - a[1]) / p.h];
    return (u, v) => [a[0] + tu[0] * (u - p.u) + tv[0] * (v - p.v), a[1] + tu[1] * (u - p.u) + tv[1] * (v - p.v)];
  }
  return null;
}

function inRing(pt, ring) {
  let c = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [xi, yi] = ring[i], [xj, yj] = ring[j];
    if ((yi > pt[1]) !== (yj > pt[1]) && pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi) + xi) c = !c;
  }
  return c;
}

// what is wrong with a panel: outside the face, in a clearance zone, too close to another one
function problems(f, p, list, zones) {
  const out = [], e = .006, n = 14, samples = [];
  for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++)
    samples.push([p.u + e + (p.w - 2 * e) * i / n, p.v + e + (p.h - 2 * e) * j / n]);
  if (samples.some(s => !inRing(s, f.uv))) out.push('přesahuje plochu');
  zones.forEach(z => {
    if ((z.uv || []).some(rings => samples.some(s => rings.reduce((c, r) => inRing(s, r) ? !c : c, false)))) out.push(z.popis);
  });
  const gap = Number(R.panel.mezera == null ? .02 : R.panel.mezera) - .002;
  if (list.some(q => q !== p && p.u < q.u + q.w + gap && q.u < p.u + p.w + gap && p.v < q.v + q.h + gap && q.v < p.v + p.h + gap))
    out.push('překrývá se nebo je pod mezerou 20 mm');
  return [...new Set(out)];
}

function lay(f) {
  const base = f.varianty[state[f.nazev]], list = edited(f.nazev);
  if (!list) return base;
  const to = toPlanFn(f);
  const sorted = [...list].sort((a, b) => a.v - b.v || a.u - b.u);
  const panely = sorted.map((p, i) => {
    const o = Object.assign({}, p, {id: f.nazev + (i + 1), src: p});
    o.plan = [[p.u, p.v], [p.u + p.w, p.v], [p.u + p.w, p.v + p.h], [p.u, p.v + p.h]].map(c => to(c[0], c[1]));
    o.chyby = problems(f, p, list, base.zony);
    return o;
  });
  const rady = [];
  panely.forEach(p => { if (!rady.some(r => Math.abs(r.v - p.v) < .005)) rady.push({v: p.v, h: p.h}); });
  return Object.assign({}, base, {panely, pocet: panely.length, kandidati: [], rady, upraveno: true});
}

const isLand = p => p.w > p.h;
function used() { return faces.filter(f => f.varianty && f.vhodnost === 'ano'); }
function allBad() { return faces.filter(f => f.varianty).flatMap(f => lay(f).panely.filter(p => p.chyby && p.chyby.length)); }

function applyVariant(id, keepState) {
  const V = VARS.find(v => v.id === id);
  if (!V) return;
  VID = id; ED = null;
  faces.forEach(f => {
    const x = V.plochy[f.nazev];
    if (!x) return;
    f.varianty = x.varianty; f.navrh_orientace = x.navrh_orientace;
    if (!keepState) state[f.nazev] = x.orientace;
  });
  R.svody = V.svody || BASE_SVODY;
  R.k_overeni = V.k_overeni || BASE_CHECK;
}

function drawVariants() {
  const box = document.getElementById('vbox');
  box.hidden = !VARS.length;
  if (!VARS.length) return;
  const sel = document.getElementById('v-sel');
  const hand = id => Object.keys(edits[id] || {}).length > 0;
  sel.innerHTML = VARS.map(v => `<option value="${v.id}">${esc(v.nazev)} · ${v.panelu} panelů, ${cz(v.kwp, 1)} kWp${v.doporuceno ? ' (doporučeno)' : ''}${hand(v.id) ? ' · ručně upraveno' : ''}</option>`).join('');
  sel.value = VID;
  const V = variant();
  document.getElementById('v-popis').innerHTML = (V.podminka ? `<b class="kolize">Platí jen když: ${esc(V.podminka)}</b><br>` : '') + esc(V.popis || '') + (V.doporuceno && V.duvod ? ` <b>Proč doporučeno:</b> ${esc(V.duvod)}` : '');
  document.getElementById('t-var').innerHTML = '<thead><tr><th>Varianta</th><th class="num">Panely</th><th class="num">kWp</th><th class="num">Z toho naležato</th><th>Platí</th></tr></thead><tbody>' +
    VARS.map(v => `<tr class="${v.id === VID ? 'on' : ''}"><td>${esc(v.nazev)}${v.doporuceno ? ' <b>(doporučeno)</b>' : ''}</td><td class="num">${v.panelu}</td><td class="num">${cz(v.kwp, 1)}</td><td class="num">${v.nalezato}</td><td>${v.podminka ? esc(v.podminka) : 'dnešní stav'}</td></tr>`).join('') + '</tbody>';
}

function drawOrientNote() {
  const k = document.getElementById('c-krytina').value, P = (D.pravidla || {})[k];
  const ps = used().flatMap(f => lay(f).panely), land = ps.filter(isLand).length;
  document.getElementById('n-orient').textContent = P
    ? `Podle návodu (${P.system}): na výšku ${ps.length - land} ks: ${P.vysku.text} (${P.vysku.zdroj}). Naležato ${land} ks: ${P.lezato.text} (${P.lezato.zdroj}). ${P.pozn || ''}`
    : 'Pro tuto krytinu skill nemá z návodu pravidlo o orientaci panelů.';
}

function bounds() {
  let xs = [], ys = [];
  R.strecha.obrys.forEach(r => r.forEach(c => { xs.push(c[0]); ys.push(c[1]); }));
  return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
}

function drawPlan() {
  const [x0, y0, x1, y1] = bounds();
  const m = 2.6;
  let s = `<svg viewBox="${x0 - m} ${y0 - m} ${x1 - x0 + 2 * m} ${y1 - y0 + 2 * m}" role="img" aria-label="Půdorys střechy s panely, hromosvodem a překážkami">`;
  s += `<defs><pattern id="hatch" width=".35" height=".35" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width=".35" height=".35" style="fill:var(--grey-fill)"/><line x1="0" y1="0" x2="0" y2=".35" style="stroke:var(--grey);stroke-width:.03"/></pattern></defs>`;
  faces.forEach(f => f.plan.forEach(r => s += `<polygon class="face f-${f.vhodnost}" points="${pts(r)}"/>`));
  if (R.strecha.steny) s += `<polygon class="wall" points="${pts(R.strecha.steny)}"/>`;
  R.hrany.forEach(e => {
    const c = e.druh === 'okap' ? 'e-okap' : (e.druh === 'štít' ? 'e-stit' : 'e-int');
    s += `<line class="${c}" x1="${e.plan[0][0]}" y1="${e.plan[0][1]}" x2="${e.plan[1][0]}" y2="${e.plan[1][1]}"/>`;
    if (e.hromosvod) s += `<line class="wire" x1="${e.plan[0][0]}" y1="${e.plan[0][1]}" x2="${e.plan[1][0]}" y2="${e.plan[1][1]}"/>`;
    if (e.druh === 'okap') {
      const mx = (e.plan[0][0] + e.plan[1][0]) / 2, my = (e.plan[0][1] + e.plan[1][1]) / 2;
      const [cx, cy] = [(x0 + x1) / 2, (y0 + y1) / 2];
      const dx = mx - cx, dy = my - cy, n = Math.hypot(dx, dy) || 1;
      s += `<text class="dtxt" x="${mx + dx / n * .7}" y="${my + dy / n * .7 + .15}">${cz(e.skutecna, 2)}</text>`;
    }
  });
  (R.svody || []).forEach(v => s += `<polyline class="wire" points="${pts(v.body)}"/>`);
  faces.forEach(f => {
    if (!f.varianty) return;
    const L = lay(f);
    L.zony.forEach(z => z.plan.forEach(r => s += `<polygon class="zone" points="${pts(r)}"/>`));
  });
  const labelled = [];
  let olabels = '';
  (R.prekazky || []).forEach(o => {
    const r = o.r || Math.max(o.w || .3, o.d || .3) / 2;
    const nm = o.nazev || o.typ;
    s += o.r ? `<circle class="obst" cx="${o.x}" cy="${o.y}" r="${Math.max(r, .1)}"><title>${esc(nm)}</title></circle>`
      : `<rect class="obst" x="${o.x - (o.w || .3) / 2}" y="${o.y - (o.d || o.w || .3) / 2}" width="${o.w || .3}" height="${o.d || o.w || .3}"><title>${esc(nm)}</title></rect>`;
    // one label per cluster of same-named obstacles keeps the drawing readable
    if (!labelled.some(l => l.n === nm && Math.hypot(l.x - o.x, l.y - o.y) < 2.5)) {
      const lx = o.x - (o.w || 0) / 2;
      let ly = o.y + (o.d || o.w || .3) / 2 + .45;
      // a label close to an earlier one moves down a line so the two never overprint
      while (labelled.some(l => Math.abs(l.ly - ly) < .45 && Math.abs(l.lx - lx) < .27 * Math.max(l.len, nm.length))) ly += .5;
      olabels += `<text class="olab" x="${lx}" y="${ly}" style="paint-order:stroke;stroke:var(--surface);stroke-width:.12">${esc(nm)}</text>`;
      labelled.push({n: nm, x: o.x, y: o.y, lx, ly, len: nm.length});
    }
  });
  faces.forEach(f => {
    if (!f.varianty) return;
    const L = lay(f);
    L.panely.forEach(p => {
      const sh = p.stin && p.stin.XII > SHADE_MIN;
      const cls = 'mod' + (p.navic ? ' navic' : '') + (sh ? ' shaded' : '') + (p.chyby && p.chyby.length ? ' bad' : '');
      const cx = p.plan.reduce((a, c) => a + c[0], 0) / 4, cy = p.plan.reduce((a, c) => a + c[1], 0) / 4;
      s += `<polygon class="${cls}" points="${pts(p.plan)}"><title>${p.id}</title></polygon>`;
      s += `<text class="mnum${p.navic ? ' dark' : ''}" x="${cx}" y="${cy}">${p.navic ? '+' : ''}${p.id}</text>`;
    });
    L.kandidati.forEach(p => {
      const cx = p.plan.reduce((a, c) => a + c[0], 0) / 4, cy = p.plan.reduce((a, c) => a + c[1], 0) / 4;
      s += `<polygon class="cand" points="${pts(p.plan)}"><title>${p.id}: ${esc(p.duvod)}</title></polygon>`;
      s += `<text class="mnum dark" x="${cx}" y="${cy}">${p.id}</text>`;
    });
  });
  s += olabels;
  faces.forEach(f => {
    let cx, cy;
    if (f.varianty) [cx, cy] = lay(f).stitek;
    else {
      const r = f.plan[0]; cx = 0; cy = 0;
      r.slice(0, -1).forEach(c => { cx += c[0]; cy += c[1]; });
      cx /= r.length - 1; cy /= r.length - 1;
    }
    s += `<text class="flab" x="${cx}" y="${cy}">${f.nazev}</text>`;
  });
  // north arrow: rotace_deg = azimuth of the image up direction
  const a = -R.strecha.rotace_deg * Math.PI / 180, nx = x1 + m - 1.5, ny = y0 - m + 1.5;
  const tip = [nx + Math.sin(a) * .9, ny - Math.cos(a) * .9];
  const l = [nx + Math.sin(a + 2.6) * .45, ny - Math.cos(a + 2.6) * .45];
  const rr = [nx + Math.sin(a - 2.6) * .45, ny - Math.cos(a - 2.6) * .45];
  s += `<polygon class="north" points="${tip} ${l} ${nx},${ny} ${rr}"/><text class="dtxt" x="${nx - Math.sin(a) * .9}" y="${ny + Math.cos(a) * .9 + .15}">sever</text>`;
  s += '</svg>';
  document.getElementById('plan').innerHTML = s;
  const side = faces.filter(f => f.varianty && f.bok && state[f.nazev] === 'vysku').map(f => f.nazev);
  document.getElementById('cap').textContent =
    (D.overlay ? 'Pohled shora ve stejném natočení jako snímek z dronu. ' : 'Pohled shora, sever podle šipky. ') + 'Kóty okapů v metrech. Na výšku = delší strana panelu po spádu. Panely jsou číslované zespodu a zleva při pohledu ze země na plochu.' +
    (side.length ? ` Plochy ${side.join(', ')} padají do strany, takže panely na výšku na nich shora vypadají naležato.` : '') +
    ` Červeně orámované panely mají v prosinci stín přes ${SHADE_MIN} minut denně.`;
}

function drawOverlay() {
  const O = D.overlay, el = document.getElementById('overlay');
  if (!O) {
    // no drone image: the plan takes the full width, the missing check is said under it
    el.closest('figure').hidden = true;
    document.querySelector('.grid').style.gridTemplateColumns = '1fr';
    document.getElementById('cap').textContent += ' Bez snímku z dronu a kontrolních bodů: zpětná kontrola na snímek chybí, plánek je orientační.';
    return;
  }
  const H = O.H, P = c => {
    const w = H[2][0] * c[0] + H[2][1] * c[1] + H[2][2];
    return [(H[0][0] * c[0] + H[0][1] * c[1] + H[0][2]) / w, (H[1][0] * c[0] + H[1][1] * c[1] + H[1][2]) / w];
  };
  const pp = r => r.map(P).map(c => c[0].toFixed(1) + ',' + c[1].toFixed(1)).join(' ');
  let s = `<svg viewBox="0 0 ${O.w} ${O.h}" role="img" aria-label="Plochy a panely promítnuté do snímku z dronu"><image href="${O.img}" width="${O.w}" height="${O.h}"/>`;
  faces.forEach(f => f.plan.forEach(r => s += `<polygon points="${pp(r)}" style="fill:none;stroke:#F6F3EC;stroke-width:2"/>`));
  R.hrany.filter(e => e.hromosvod).forEach(e => s += `<polyline points="${pp(e.plan)}" style="fill:none;stroke:#F89D0E;stroke-width:4;stroke-dasharray:10 6"/>`);
  faces.forEach(f => { if (f.varianty) lay(f).panely.forEach(p => s += `<polygon points="${pp(p.plan)}" style="fill:rgba(47,75,176,.45);stroke:#FFFFFF;stroke-width:1.5"/>`); });
  s += '</svg>';
  el.innerHTML = s;
  document.getElementById('ocap').textContent = 'Kontrola: plochy (bíle), panely (modře) a hromosvod (žlutě čárkovaně) promítnuté zpět do snímku z dronu. Rohy okapů musí lícovat, hřeben se na šikmém snímku může mírně posunout.';
}

function drawSwitches() {
  const el = document.getElementById('switches');
  el.innerHTML = faces.filter(f => f.varianty).map(f => {
    const v = f.varianty;
    const b = o => `<button type="button" data-f="${f.nazev}" data-o="${o}" aria-pressed="${state[f.nazev] === o}">${ORI[o]} ${v[o].pocet}</button>`;
    return `<div class="sw"><span class="fname">${f.nazev}</span><span class="seg" role="group" aria-label="Orientace na ploše ${f.nazev}">${b('vysku')}${b('lezato')}</span><small>${edited(f.nazev) ? 'ručně upraveno, přepnutí úpravy zahodí · ' : ''}návrh: ${ORI[f.navrh_orientace]}${f.vhodnost === 'rezerva' ? ' · rezerva, nepočítá se' : ''}</small></div>`;
  }).join('');
  el.querySelectorAll('button').forEach(btn => btn.addEventListener('click', () => {
    state[btn.dataset.f] = btn.dataset.o; if (edits[VID]) delete edits[VID][btn.dataset.f]; ED = null; render();
  }));
}

function drawKpis() {
  const used = faces.filter(f => f.varianty && f.vhodnost === 'ano');
  const navic = used.reduce((a, f) => a + lay(f).panely.filter(p => p.navic).length, 0);
  const n = used.reduce((a, f) => a + lay(f).pocet, 0) - navic;   // "+ navíc" is shown apart
  const cand = used.reduce((a, f) => a + lay(f).kandidati.length, 0);
  const kwp = n * R.panel.wp / 1000;
  const per = used.map(f => `${f.nazev} ${lay(f).panely.filter(p => !p.navic).length}`).join(' + ');
  const [x0, y0, x1, y1] = bounds();
  const hand = used.some(f => lay(f).upraveno), bad = allBad().length;
  const shaded = R.stin_spocitan && !hand ? used.flatMap(f => lay(f).panely).filter(p => p.stin && p.stin.XII > SHADE_MIN).length : 'XY';
  document.getElementById('kpis').innerHTML =
    `<div class="kpi"><b>${n} panelů</b><span>${per}, ≈ ${cz(kwp, 1)} kWp při ${R.panel.wp} Wp</span></div>` +
    `<div class="kpi"><b>${cz(x1 - x0)} × ${cz(y1 - y0)} m</b><span>střecha vč. přesahu, půdorys</span></div>` +
    `<div class="kpi"><b>+${navic} / ?${cand}</b><span>navíc v pravidlech / k posouzení</span></div>` +
    `<div class="kpi"><b>${shaded}</b><span>${hand ? 'stín ručně upraveného rozložení se přepočítá po potvrzení' : (R.stin_spocitan ? `panelů se stínem přes ${SHADE_MIN} min v prosinci` : 'stín nepočítán, chybí souřadnice')}</span></div>` +
    (hand ? `<div class="kpi"><b class="${bad ? 'kolize' : ''}">${bad}</b><span>panelů s kolizí po ruční úpravě</span></div>` : '');
}

function drawTables() {
  const T = (id, head, rows) => document.getElementById(id).innerHTML =
    '<thead><tr>' + head.map(h => `<th class="${h[1] || ''}">${h[0]}</th>`).join('') + '</tr></thead><tbody>' + rows.join('') + '</tbody>';
  T('t-faces', [['Plocha'], ['Orientace'], ['Odklon od jihu', 'num'], ['Půdorys m²', 'num'], ['Ve sklonu m²', 'num'], ['Po odstupech m²', 'num'], ['Panely', 'num'], ['Orientace panelů'], ['Poznámka']],
    faces.map(f => {
      const L = f.varianty ? lay(f) : null;
      const ab = Math.abs(f.odklon);
      const od = ab < 1 ? 'jih' : (ab > 179 ? 'sever' : ab + '° ' + (f.odklon > 0 ? 'na západ' : 'na východ'));
      const note = f.vhodnost === 'ne' ? 'nevhodná' : (f.vhodnost === 'rezerva' ? 'rezerva' : (L.kandidati.length ? `+ ${L.kandidati.length} k posouzení` : ''));
      return `<tr><td><b>${f.nazev}</b></td><td>${f.smer} ${f.azimut}°</td><td class="num">${od}</td><td class="num">${cz(f.pudorys_m2)}</td><td class="num">${cz(f.ve_sklonu_m2)}</td><td class="num">${L ? cz(L.volna_m2) : 'ne'}</td><td class="num">${L ? L.pocet : 'ne'}</td><td>${L ? ORI[state[f.nazev]] + (f.bok && state[f.nazev] === 'vysku' ? ' (shora naležato)' : '') : ''}</td><td>${note}</td></tr>`;
    }));
  const cands = faces.filter(f => f.varianty).flatMap(f => lay(f).kandidati.map(c => [f, c]));
  T('t-cand', [['Panel'], ['Plocha'], ['Co brání'], ['Zásah', 'num'], ['Plocha zásahu', 'num']],
    cands.length ? cands.map(([f, c]) => `<tr><td>${c.id}</td><td>${f.nazev}</td><td>${esc(c.duvod)}</td><td class="num">${c.zasah_cm} cm</td><td class="num">${cz(c.plocha_m2, 2)} m²</td></tr>`)
      : ['<tr><td colspan="5">Žádný panel do 15 cm zásahu nebo 0,05 m² rohem.</td></tr>']);
  document.getElementById('n-cand').textContent = 'Kandidáti navazují na řady a zasahují do ochranné zóny nejvýš 15 cm, nebo jen rohem (do 0,05 m²). Probrat s revizním technikem.';
  T('t-cmp', [['Hrana'], ['Měřeno', 'num'], ['Zdroj'], ['Plánek', 'num'], ['Odchylka', 'num'], ['Stav']],
    (R.srovnani || []).length ? R.srovnani.map(r => `<tr><td>${esc(r.popis || r.hrana)}</td><td class="num">${cz(r.mereno, 2)}</td><td>${esc(r.zdroj)}</td><td class="num">${cz(r.model, 2)}${r.pudorys ? ' (' + cz(r.pudorys, 2) + ' půdorys)' : ''}</td><td class="num ${r.stav === 'nesedí' ? 'bad' : ''}">${r.odchylka == null ? '' : cz(r.odchylka) + ' %'}</td><td class="${r.stav === 'nesedí' ? 'bad' : ''}">${r.stav}</td></tr>`)
      : ['<tr><td colspan="6">Bez nezávislého měření (K2, pásmo). Plánek stojí jen na vstupních rozměrech.</td></tr>']);
  const sh = faces.filter(f => f.varianty).flatMap(f => lay(f).panely.filter(p => p.stin && Object.values(p.stin).some(v => v > 0)).map(p => [f, p]));
  T('t-shade', [['Panel'], ['Plocha']].concat(PER.map(p => [p, 'num'])),
    sh.length ? sh.map(([f, p]) => `<tr><td>${p.id}</td><td>${f.nazev}</td>${PER.map(k => `<td class="num">${p.stin[k] || 0}</td>`).join('')}</tr>`)
      : ['<tr><td colspan="6">Žádný panel ve stínu mezi 9. a 15. hodinou, nebo chybí souřadnice a výšky překážek.</td></tr>']);
  document.getElementById('n-shade').textContent = 'Minuty stínu za den mezi 9. a 15. hodinou (21. den měsíce, dvojice měsíců zprůměrované). Komín a stožár jako svislé válce, výšky podle vstupu.';
}

function drawLists() {
  const ob = [];
  const lit = R.hrany.filter(e => e.hromosvod).map(e => `${e.druh} ${e.id.replace('|', ' a ')}`);
  ob.push(`Hromosvod: ${lit.length ? lit.join(', ') : 'žádný na hranách'}.`);
  (R.svody || []).forEach(v => ob.push(`${esc(v.popis || 'Svod')} přes plochu.`));
  const grp = {};
  (R.prekazky || []).forEach(o => {
    const t = `${esc(o.nazev || o.typ)}${o.vyska_nad_okapem ? `, vršek ${cz(o.vyska_nad_okapem)} m nad okapem` : ''}${o.vyska ? `, ${cz(o.vyska)} m nad střechou` : ''}`;
    grp[t] = (grp[t] || 0) + 1;
  });
  Object.entries(grp).forEach(([t, n]) => ob.push(`${t}${n > 1 ? ` (${n}×)` : ''}.`));
  document.getElementById('l-obst').innerHTML = ob.map(x => `<li>${x}</li>`).join('');
  const ch = [];
  (R.srovnani || []).filter(r => r.stav === 'nesedí').forEach(r => ch.push(`${esc(r.popis || r.hrana)}: ${esc(r.hypoteza || 'přeměřit')}`));
  (R.k_overeni || []).forEach(x => ch.push(esc(x)));
  const cands = faces.filter(f => f.varianty).flatMap(f => lay(f).kandidati.map(c => c.id));
  if (cands.length) ch.push(`Panely ${cands.join(', ')} a odstupy od hromosvodu probrat s revizním technikem.`);
  document.getElementById('l-check').innerHTML = ch.map(x => `<li>${x}</li>`).join('') || '<li>Nic otevřeného.</li>';
  const al = [];
  if (R.zastavit) al.push(`<div class="alert"><b>Zastaveno: ${esc(R.zastavit)}</b>` +
    (R.srovnani || []).filter(r => r.stav === 'nesedí').map(r => `<p><b>${esc(r.popis || r.hrana)}:</b> plánek ${cz(r.model, 2)} m, změřeno ${cz(r.mereno, 2)} m. ${esc(r.hypoteza || '')}</p>`).join('') + '</div>');
  document.getElementById('alerts').innerHTML = al.join('');
}

function dimH(x0, x1, y, label, below) {
  // horizontal chain dimension at height y (face coords, v up => svg y = -v)
  const t = below ? y + .32 : y - .1;
  return `<line class="fv-dim" x1="${x0}" y1="${y}" x2="${x1}" y2="${y}"/>` +
    `<line class="fv-dim" x1="${x0}" y1="${y - .1}" x2="${x0}" y2="${y + .1}"/><line class="fv-dim" x1="${x1}" y1="${y - .1}" x2="${x1}" y2="${y + .1}"/>` +
    (x1 - x0 > .25 ? `<text class="fv-t" x="${(x0 + x1) / 2}" y="${t}">${label}</text>` : '');
}
function dimV(x, y0, y1, label) {
  const m = (y0 + y1) / 2;
  return `<line class="fv-dim" x1="${x}" y1="${y0}" x2="${x}" y2="${y1}"/>` +
    `<line class="fv-dim" x1="${x - .1}" y1="${y0}" x2="${x + .1}" y2="${y0}"/><line class="fv-dim" x1="${x - .1}" y1="${y1}" x2="${x + .1}" y2="${y1}"/>` +
    (Math.abs(y1 - y0) > .25 ? `<text class="fv-t" x="${x}" y="${m}" transform="rotate(-90 ${x} ${m})" dy="-.08">${label}</text>` : '');
}
function drawFaceViews() {
  const el = document.getElementById('faceviews');
  el.innerHTML = faces.filter(f => f.varianty && f.vhodnost !== 'ne').map(f => {
    const L = lay(f);
    const us = f.uv.map(c => c[0]), vs = f.uv.map(c => c[1]);
    const u0 = Math.min(...us), u1 = Math.max(...us), v0 = Math.min(...vs), v1 = Math.max(...vs);
    const P = r => r.map(c => `${c[0].toFixed(3)},${(-c[1]).toFixed(3)}`).join(' ');
    const nOb = Math.max(0, (f.prekazky_uv || []).length - 1);
    let s = `<svg viewBox="${u0 - 1.6} ${-v1 - 1.2 - nOb * .5} ${u1 - u0 + 2.6 + nOb * .55} ${v1 - v0 + 2.6 + nOb * .5}" role="img" aria-label="Plocha ${f.nazev} kolmo, s kótami">`;
    s += `<polygon class="fv-face" points="${P(f.uv)}"/>`;
    L.zony.forEach(z => (z.uv || []).forEach(rings => s += `<path class="fv-zone" fill-rule="evenodd" d="${rings.map(r => 'M' + r.map(c => `${c[0].toFixed(3)},${(-c[1]).toFixed(3)}`).join(' L') + 'Z').join(' ')}"/>`));
    (f.prekazky_uv || []).forEach(o => s += `<polygon class="obst" points="${P(o.uv)}"/>`);
    const E = ED && ED.face === f.nazev ? ED : null;
    L.panely.forEach((p, i) => {
      const cls = (p.chyby && p.chyby.length ? ' bad' : '') + (E && E.sel != null && L.upraveno && p.src === E.sel ? ' sel' : '');
      s += `<rect class="mod pm${p.navic ? ' navic' : ''}${cls}" data-i="${i}" x="${p.u}" y="${-(p.v + p.h)}" width="${p.w}" height="${p.h}"><title>${p.id}${p.chyby && p.chyby.length ? ': ' + esc(p.chyby.join(', ')) : ''}</title></rect>`;
      s += `<text class="mnum${p.navic ? ' dark' : ''}" x="${p.u + p.w / 2}" y="${-(p.v + p.h / 2)}" style="font-size:.26px">${p.id}</text>`;
    });
    L.kandidati.forEach((p, i) => s += `<rect class="cand pc" data-c="${i}" x="${p.u}" y="${-(p.v + p.h)}" width="${p.w}" height="${p.h}"/>`);
    // overall
    s += dimH(u0, u1, .55, cz(u1 - u0, 2), true);
    s += dimV(u0 - 1.25, -v0, -v1, cz(v1 - v0, 2));
    // rows: chain from the eave at the left
    const rows = [...L.rady].sort((a, b) => a.v - b.v);
    let last = v0;
    const ph0 = L.panely.length ? L.panely[0].h : 0;
    (L.upraveno ? [] : rows).forEach(r => {
      const ph = ph0;
      if (r.v - last > .01) s += dimV(u0 - .7, -last, -r.v, cz(r.v - last, 2));
      s += dimV(u0 - .7, -r.v, -(r.v + ph), cz(ph, 3));
      last = r.v + ph;
    });
    if (!L.upraveno && v1 - last > .01) s += dimV(u0 - .7, -last, -v1, cz(v1 - last, 2));
    // bottom row: offsets along the eave (computed layout only)
    if (rows.length && !L.upraveno) {
      const pr = L.panely.filter(p => Math.abs(p.v - rows[0].v) < .01).sort((a, b) => a.u - b.u);
      const a = pr[0].u, b = pr[pr.length - 1].u + pr[pr.length - 1].w;
      s += dimH(u0, a, .2, cz(a - u0, 2), true) + dimH(a, b, .2, cz(b - a, 2), true) + dimH(b, u1, .2, cz(u1 - b, 2), true);
    }
    // obstacles: position from the left edge and the eave, size
    // largest first, each obstacle on its own dimension row so labels never collide
    const area = r => Math.abs(r.reduce((t, c, i) => { const n = r[(i + 1) % r.length]; return t + c[0] * n[1] - n[0] * c[1]; }, 0)) / 2;
    [...(f.prekazky_uv || [])].sort((x, y) => area(y.uv) - area(x.uv)).forEach((o, i) => {
      const ou = o.uv.map(c => c[0]), ov = o.uv.map(c => c[1]);
      const a = Math.min(...ou), b = Math.max(...ou), c = Math.min(...ov), d = Math.max(...ov);
      const top = -v1 - .55 - i * .5, side = u1 + .45 + i * .55;
      s += dimH(u0, a, top, cz(a - u0, 2)) + (b - a > .15 ? dimH(a, b, top, cz(b - a, 2)) : '');
      s += dimV(side, -v0, -c, cz(c - v0, 2)) + (d - c > .15 ? dimV(side, -c, -d, cz(d - c, 2)) : '');
    });
    s += '</svg>';
    const side = f.bok ? ' Plocha padá v půdorysu do strany.' : '';
    const btn = (a, t, extra = '') => `<button type="button" data-a="${a}" data-f="${f.nazev}" ${extra}>${t}</button>`;
    const noSel = E && E.sel == null ? 'disabled' : '';
    const bar = !toPlanFn(f) ? '' : `<div class="editbar">${btn('edit', E ? 'Hotovo' : 'Upravit ručně', `aria-pressed="${!!E}"`)}` + (E ?
      btn('ins-vysku', '+ na výšku', `aria-pressed="${E.insert === 'vysku'}"`) + btn('ins-lezato', '+ naležato', `aria-pressed="${E.insert === 'lezato'}"`) +
      btn('left', '←', noSel + ' aria-label="posunout doleva"') + btn('right', '→', noSel + ' aria-label="posunout doprava"') + btn('up', '↑', noSel + ' aria-label="posunout nahoru"') + btn('down', '↓', noSel + ' aria-label="posunout dolů"') +
      btn('del', 'Odebrat vybraný', noSel) : '') + (L.upraveno ? btn('reset', 'Vrátit návrh') : '') + '</div>';
    const bad = L.panely.filter(p => p.chyby && p.chyby.length);
    const warn = bad.length ? `<p class="kolize">${bad.map(p => `${p.id}: ${esc(p.chyby.join(', '))}`).join('<br>')}</p>` : '';
    const land = L.panely.filter(isLand).length;
    const what = L.upraveno ? `ručně upraveno (na výšku ${L.pocet - land}, naležato ${land}); kóty po úpravě vzniknou ve výkresu` : ORI[state[f.nazev]];
    return `<figure data-face="${f.nazev}" class="${E ? 'edit' : ''}${E && E.insert ? ' vlozit' : ''}">${bar}${s}${warn}<figcaption>Plocha ${f.nazev}, ${f.smer} ${f.azimut}°: ${L.pocet} panelů, ${what}, ${cz(f.vyska_ve_sklonu, 2)} m po spádu.${side} Šedě zóny bez panelů.</figcaption></figure>`;
  }).join('');
}

// ---- manual editor ----
function ownList(f) {                       // switch the face to a hand-edited copy of what is shown
  edits[VID] = edits[VID] || {};
  if (!edits[VID][f.nazev]) edits[VID][f.nazev] = lay(f).panely.map(p => ({u: p.u, v: p.v, w: p.w, h: p.h}));
  return edits[VID][f.nazev];
}
const mm = x => Math.round(x * 1000) / 1000;
function uvAt(svg, ev) {
  const pt = svg.createSVGPoint(); pt.x = ev.clientX; pt.y = ev.clientY;
  const q = pt.matrixTransform(svg.getScreenCTM().inverse());
  return [q.x, -q.y];
}
function editorAction(a, f) {
  if (a === 'edit') ED = ED && ED.face === f.nazev ? null : {face: f.nazev, insert: null, sel: null};
  else if (a === 'reset') { delete edits[VID][f.nazev]; if (!Object.keys(edits[VID]).length) delete edits[VID]; if (ED) ED.sel = null; }
  else if (a.startsWith('ins-')) { const o = a.slice(4); ED.insert = ED.insert === o ? null : o; ED.sel = null; }
  else if (ED && ED.sel) {
    const list = ownList(f);
    if (a === 'del') { list.splice(list.indexOf(ED.sel), 1); ED.sel = null; }
    else { const d = {left: [-.05, 0], right: [.05, 0], up: [0, .05], down: [0, -.05]}[a]; ED.sel.u = mm(ED.sel.u + d[0]); ED.sel.v = mm(ED.sel.v + d[1]); }
  }
  render();
}
const FV = document.getElementById('faceviews');
FV.addEventListener('click', ev => {
  const b = ev.target.closest('button[data-a]');
  if (b) editorAction(b.dataset.a, faces.find(f => f.nazev === b.dataset.f));
});
let DRAG = null;
FV.addEventListener('pointerdown', ev => {
  const svg = ev.target.closest('svg'), fig = ev.target.closest('figure');
  if (!svg || !ED || fig.dataset.face !== ED.face) return;
  const f = faces.find(x => x.nazev === ED.face), at = uvAt(svg, ev);
  if (ED.insert) {
    const [w, h] = ED.insert === 'vysku' ? [R.panel.s, R.panel.d] : [R.panel.d, R.panel.s];
    const p = {u: mm(Math.round((at[0] - w / 2) * 100) / 100), v: mm(Math.round((at[1] - h / 2) * 100) / 100), w, h};
    ownList(f).push(p); ED.insert = null; ED.sel = p; render(); return;
  }
  const c = ev.target.closest('.pc');
  if (c) { const k = lay(f).kandidati[Number(c.dataset.c)]; const p = {u: k.u, v: k.v, w: k.w, h: k.h}; ownList(f).push(p); ED.sel = p; render(); return; }
  const r = ev.target.closest('.pm');
  if (!r) { ED.sel = null; render(); return; }
  const shown = lay(f).panely[Number(r.dataset.i)];
  DRAG = {f, svg, rect: r, i: Number(r.dataset.i), start: at, u: shown.u, v: shown.v, moved: false, id: ev.pointerId};
  try { svg.setPointerCapture(ev.pointerId); } catch (e) {}
  ev.preventDefault();
});
FV.addEventListener('pointermove', ev => {
  if (!DRAG || ev.pointerId !== DRAG.id) return;
  const at = uvAt(DRAG.svg, ev), du = at[0] - DRAG.start[0], dv = at[1] - DRAG.start[1];
  if (!DRAG.moved && Math.hypot(du, dv) < .03) return;
  DRAG.moved = true; DRAG.nu = mm(DRAG.u + Math.round(du * 100) / 100); DRAG.nv = mm(DRAG.v + Math.round(dv * 100) / 100);
  DRAG.rect.setAttribute('x', DRAG.nu); DRAG.rect.setAttribute('y', -(DRAG.nv + Number(DRAG.rect.getAttribute('height'))));
});
function endDrag(ev) {
  if (!DRAG || ev.pointerId !== DRAG.id) return;
  const g = DRAG; DRAG = null;
  const before = lay(g.f).panely[g.i];
  if (g.moved) { ownList(g.f); const p = before.src || lay(g.f).panely[g.i].src; p.u = g.nu; p.v = g.nv; ED.sel = p; }
  else { ownList(g.f); ED.sel = lay(g.f).panely[g.i].src; }
  render();
}
FV.addEventListener('pointerup', endDrag);
FV.addEventListener('pointercancel', endDrag);
document.addEventListener('keydown', ev => {
  if (!ED || !ED.sel || /INPUT|SELECT|TEXTAREA/.test(ev.target.tagName)) return;
  const a = {ArrowLeft: 'left', ArrowRight: 'right', ArrowUp: 'up', ArrowDown: 'down', Delete: 'del', Backspace: 'del'}[ev.key];
  if (a) { ev.preventDefault(); editorAction(a, faces.find(f => f.nazev === ED.face)); }
});

// ---- confirmation: stored in the artifact's db so Claude can read it back ----
let DB = null;
const P0 = R.panel;
const katalog = /AIKO|Jinko|LONGi|Trina|JA Solar|Canadian/i.test(P0.typ || '');
function fillConfirm(saved) {
  // a confirmation of an older plan version is shown, never applied
  const old = saved && String(saved.verze) !== D.verze ? saved : null;
  const c = old ? {} : (saved || {});
  document.getElementById('c-typ').value = (c.panel && c.panel.typ) || (P0.typ && !/XY/.test(P0.typ) ? P0.typ : '');
  // Wp always from the job's panel (vysledek.json), never a remembered default; the user may overwrite
  document.getElementById('c-wp').value = (c.panel && c.panel.wp) || P0.wp || '';
  document.getElementById('c-rozmer').value = `${Math.round(P0.d * 1000)} × ${Math.round(P0.s * 1000)}`;
  if (c.postup) document.getElementById(c.postup === 'vyrobce' ? 'c-post-vyr' : 'c-post-k2').checked = true;
  document.getElementById('c-k2-dim').checked = !!c.k2_pro_rozmer;
  const K0 = R.strecha.krytina || {};
  const kSel = document.getElementById('c-krytina');
  if (K0.odhad) {
    const o = kSel.querySelector(`option[value="${K0.odhad}"]`);
    if (o) o.textContent += ' (doporučeno)';
  }
  kSel.value = c.krytina || K0.odhad || 'tasky';
  document.getElementById('c-krytina-odhad').textContent = K0.odhad
    ? `Odhad: ${kSel.querySelector(`option[value="${K0.odhad}"]`).textContent.replace(' (doporučeno)', '')}, ${K0.zdroj || 'zdroj neuveden'}. Krytina určuje uchycení a postup.`
    : 'Krytinu neznáme: vyber podle fotky, nebo atyp a doplň do K ověření.';
  kSel.addEventListener('change', () => { updKrytina(); render(); });
  updKrytina();
  if (c.varianta && VARS.some(v => v.id === c.varianta)) applyVariant(c.varianta);
  if (c.orientace) Object.entries(c.orientace).forEach(([k, v]) => { if (state[k]) state[k] = v; });
  if (c.rozmisteni) {
    Object.entries(c.rozmisteni).forEach(([k, list]) => {
      edits[VID] = edits[VID] || {}; edits[VID][k] = list.map(a => ({u: a[0], v: a[1], w: a[2], h: a[3]}));
    });
  }
  updConfirm();
  if (c.potvrzeno) document.getElementById('c-state').textContent = `Potvrzeno ${c.kdy || ''}. Řekni Claudovi „plánek potvrzen“, vygeneruje kartu a nabídku.`;
  if (old && old.potvrzeno) document.getElementById('c-state').textContent = `Potvrzená byla verze ${old.verze} (${old.kdy || ''}). Zkontroluj rozložení a potvrď znovu.`;
}
function updKrytina() {
  const k = document.getElementById('c-krytina').value, sys = (D.postupy || {})[k];
  let el = document.getElementById('c-krytina-postup');
  if (!el) { el = document.createElement('p'); el.id = 'c-krytina-postup'; el.className = 'note'; document.getElementById('c-krytina-odhad').after(el); }
  el.textContent = sys ? `Montážní postup pro tuto krytinu je ve skillu: ${sys}.`
    : 'Pro tuto krytinu skill nemá montážní návod. Nahraj ho Claudovi (PDF výrobce konstrukce), jinak bude montážní karta bez kroků, jen s rozmístěním a odstupy.';
}
function wpCheck() {
  const t = document.getElementById('c-typ').value, w = Number(document.getElementById('c-wp').value);
  const m = t.match(/(\d{3})(?!\d)/), el = document.getElementById('c-wp-warn');
  const bad = !!(m && w && Number(m[1]) !== w);
  el.hidden = !bad;
  if (bad) el.textContent = `Typ ${t} vypadá na ${m[1]} Wp, zadáno ${w} Wp. Oprav jedno z nich, jinak nesedí kWp v nabídce.`;
}
function updConfirm() {
  wpCheck();
  const k2 = document.getElementById('c-post-k2').checked;
  const typ = document.getElementById('c-typ').value.trim();
  const needDim = k2 && !(katalog || /AIKO|Jinko|LONGi|Trina|JA Solar|Canadian/i.test(typ));
  document.getElementById('c-k2-dim-wrap').hidden = !needDim;
  document.getElementById('c-btn').disabled = needDim && !document.getElementById('c-k2-dim').checked;
}
['c-typ', 'c-wp', 'c-post-k2', 'c-post-vyr', 'c-k2-dim'].forEach(id => document.getElementById(id).addEventListener('input', updConfirm));
['c-post-k2', 'c-post-vyr', 'c-k2-dim'].forEach(id => document.getElementById(id).addEventListener('change', updConfirm));
document.getElementById('c-btn').addEventListener('click', async () => {
  const st = document.getElementById('c-state');
  if (!DB) { st.textContent = 'Uložení tady nejde. Napiš Claudovi orientaci a panel do chatu.'; return; }
  const k2 = document.getElementById('c-post-k2').checked;
  const doc = {
    potvrzeno: true, kdy: new Date().toLocaleString('cs-CZ'), verze: '%%VERZE%%',
    orientace: Object.fromEntries(Object.entries(state)),
    panel: {typ: document.getElementById('c-typ').value.trim() || 'XY', wp: Number(document.getElementById('c-wp').value) || null, d: P0.d, s: P0.s},
    postup: k2 ? 'k2' : 'vyrobce', k2_pro_rozmer: document.getElementById('c-k2-dim').checked,
    krytina: document.getElementById('c-krytina').value,
    varianta: VID,
    rozmisteni: Object.fromEntries(Object.entries(edits[VID] || {}).map(([k, l]) => [k, l.map(p => [p.u, p.v, p.w, p.h])])),
    kolize: allBad().map(p => `${p.id}: ${p.chyby.join(', ')}`),
    panelu: faces.filter(f => f.varianty && f.vhodnost === 'ano').reduce((a, f) => a + lay(f).panely.filter(p => !p.navic).length, 0)
  };
  try { await DB.doc('potvrzeni/plan').set(doc); st.textContent = `Potvrzeno ${doc.kdy}. Řekni Claudovi „plánek potvrzen“, vygeneruje kartu a nabídku.`; }
  catch (e) { st.textContent = 'Uložení selhalo: ' + (e && e.message ? e.message : 'zkus to znovu nebo napiš potvrzení do chatu.'); }
});
fillConfirm(null);
(async () => {
  try {
    DB = window.claude && window.claude.use ? await window.claude.use('db') : null;
    if (DB) { const snap = await DB.doc('potvrzeni/plan').get(); if (snap.exists) { fillConfirm(snap.data()); render(); } }
  } catch (e) { DB = null; }
})();

function render() { drawVariants(); drawSwitches(); drawKpis(); drawPlan(); drawOverlay(); drawFaceViews(); drawOrientNote(); drawTables(); drawLists(); }
faces.sort((a, b) => a.nazev.localeCompare(b.nazev, 'cs'));
if (VARS.length) applyVariant(VID);
document.getElementById('v-sel').addEventListener('change', ev => { applyVariant(ev.target.value); render(); });
render();
</script>
"""


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    verze = a[a.index("--verze") + 1] if "--verze" in a else "1"
    try:
        with open(a[0], encoding="utf-8") as fh:
            res = json.load(fh)
        html = build(res, verze)
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
    with open(a[1], "w", encoding="utf-8") as fh:
        fh.write(html)
    print(f"Plán uložen: {a[1]} ({len(html) // 1024} kB)")
