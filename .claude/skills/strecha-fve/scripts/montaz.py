"""RUN THIS after the plan is confirmed: installation card (montazni karta), step 8.

    python3 montaz.py vysledek.json montaz.html postup.json [detail.svg]

postup.json = the mounting procedure. Default: assets/k2/<system>.json in this skill
(K2 BasicRail FlexAdapter for corrugated sheet). Another manufacturer's manual: write
the same structure from it. Keys: system, zdroj, pred_vyjezdem, etapy, kusovnik.

The confirmation in vysledek.json (`potvrzeni`) decides what the card says:
  postup "k2"        K2 steps; if the panel is not from the K2 catalogue and the user
                     agreed (`k2_pro_rozmer`), an orange disclaimer on top
  postup "vyrobce"   no steps, an orange block: take the manual from the manufacturer
Each stage gets the whole face drawn at that stage (yellow = what is mounted now,
navy = done), the mounting detail where the stage says so, checks, specs and a note.
Layout follows the approved card "Montaz K2 vzor". Internal document.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koty import face_svg, STAGES

ORI = {"vysku": "na výšku", "lezato": "naležato"}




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

def cz(x, d=2):
    return "XY" if x is None else f"{x:.{d}f}".replace(".", ",")


def panelu(n):
    return f"{n} panel" if n == 1 else (f"{n} panely" if 2 <= n <= 4 else f"{n} panelů")


def build(res, post, detail_svg):
    pot = res.get("potvrzeni") or {}
    used = sorted([f for f in res["plochy"] if f.get("varianty") and f["vhodnost"] == "ano"],
                  key=lambda f: f["nazev"])
    panel = res["panel"]
    n = sum(len([p for p in f["varianty"][f["orientace"]]["panely"] if not p.get("navic")]) for f in used)
    obj = res.get("objekt", {})
    facts = [
        ("Objekt", obj.get("nazev", "XY")),
        ("Panely", f"{n} × {panel.get('typ', 'XY')}, {round(panel['d'] * 1000)} × {round(panel['s'] * 1000)} mm"),
        ("Výkon", f"{cz(n * panel['wp'] / 1000)} kWp při {panel['wp']} Wp" if panel.get("wp") else "XY"),
        ("Plochy", ", ".join(f"{f['nazev']} {len(f['varianty'][f['orientace']]['panely'])} {ORI[f['orientace']]}" for f in used)),
        ("Systém", post.get("system", "XY")),
        ("Plánek", f"verze {pot.get('verze_planu', 'XY')}, potvrzen {pot.get('kdy', 'XY')}"),
    ]
    banner = None
    steps_on = True
    KRYT = {"tasky": "taška", "plech": "plech", "vlnity_plech": "vlnitý plech", "trapez": "trapézový plech",
            "plocha": "plochá střecha", "atyp": "atyp"}
    kr_pot, kr_post = pot.get("krytina"), post.get("krytina")
    if kr_pot and kr_post and kr_pot not in [kr_post] + list(post.get("krytiny", [])):
        # the confirmed covering does not match the procedure: never print steps for another roof
        steps_on = False
        facts[4] = ("Systém", f"XY, krytina {KRYT.get(kr_pot, kr_pot)}")
        banner = (f"Postup je pro {KRYT.get(kr_post, kr_post)}, střecha je {KRYT.get(kr_pot, kr_pot)}",
                  f"Potvrzená krytina ({KRYT.get(kr_pot, kr_pot)}) neodpovídá montážnímu postupu "
                  f"{post.get('system', '')}. Kroky, rozteče a momenty doplnit z návodu výrobce konstrukce pro tuto "
                  "krytinu (nahrát do skillu jako nový postup). Rozmístění panelů a odstupy z plánku platí.")
    elif pot.get("postup") == "vyrobce":
        steps_on = False
        banner = ("Montážní návod vzít od výrobce konstrukce", "Plánek nepotvrdil postup K2. Kroky, rozteče a momenty "
                  "převzít z oficiálního návodu výrobce. Rozmístění panelů a odstupy z plánku platí.")
    elif pot.get("k2_pro_rozmer"):
        banner = ("Jiný rozměr panelu než v katalogu K2",
                  f"Postup K2 je použitý pro panel {round(panel['d'] * 1000)} × {round(panel['s'] * 1000)} mm bez "
                  f"katalogového typu (souhlas při potvrzení plánku {pot.get('kdy', '')}). Upínací rozsah, polohu lišt, "
                  "rozteč úchytů a zatížení zohlednit podle datasheetu panelu a K2 Base. Některé věci nemusí sedět.")
    prep = [("Plánek a K2 Base report s sebou", "Plánek je podklad pro rozmístění, rozteče a počty dílů jsou v K2 Base."),
            ("Dva lidé a ochranné pomůcky", "Přilba, pracovní obuv, rukavice."),
            ("Zajištění proti pádu podle BOZP",
             f"Okap cca {cz(res['strecha'].get('okap_z'), 1)} m nad terénem podle modelu, ověřit na místě."),
            ("Hromosvod", "Panely drží 0,5 m od hromosvodu. Při pochybnosti nevrtat a volat revizního technika.")]
    if steps_on:     # procedure-specific checks only when the procedure applies to this roof
        prep += [tuple(x) for x in post.get("pred_vyjezdem", [])]
    steps = []
    for f in used:
        lay = f["varianty"][f["orientace"]]
        rows = [f"Řada {i + 1}: {panelu(r['pocet'])}, spodní hrana {cz(r['v'])} m nad okapem, první panel "
                f"{cz(r['od_rohu'])} m od levého rohu (při pohledu ze země)" for i, r in enumerate(lay["rady"])]
        zones = sorted({z["popis"] for z in lay["zony"]})
        # panels naležato need what the system JSON says for them (K2 SingleRail: a second rail layer)
        land = any(q["w"] > q["h"] for q in lay["panely"])
        rule = (post.get("orientace_pravidla") or {}).get("lezato") or {}
        two = steps_on and land and rule.get("vrstvy") == 2
        var = next((v for v in post.get("varianty", []) if str(v.get("nazev", "")).startswith("Na šířku")), None)
        for e in (post.get("etapy") if steps_on else []) or []:
            items = list(e["items"])
            note, lead = e.get("note"), e.get("lead", "")
            if two:
                warn = (f"Plocha {f['nazev']} má panely naležato: {rule['text']} ({rule['zdroj']}). "
                        "Kroky a výkres této etapy jsou z postupu pro panely na výšku a spodní vrstvu neukazují.")
                note = warn + (" " + note if note else "")
                if e["etapa"] == "listy" and var:
                    items += [f"Naležato, {var['zdroj']}: {x}" for x in var["rozdily"]]
            if e["etapa"] == "vytyceni":
                items += rows
            if e["etapa"] == "kontrola":
                items.append("Odstupy na ploše " + f["nazev"] + ": " + "; ".join(zones))
            steps.append({"t": f"{e['t']}" + (f" · plocha {f['nazev']}" if len(used) > 1 else ""),
                          "lead": lead, "items": items, "specs": e.get("specs", []),
                          "note": note, "zdroj": e.get("zdroj", ""), "fig": face_svg(f, e["etapa"] if e["etapa"] in STAGES else None),
                          "detail": detail_svg if e.get("detail") and detail_svg else ""})
        if not steps_on:
            steps.append({"t": f"Rozmístění · plocha {f['nazev']}", "lead": "Z plánku. Montáž podle návodu výrobce.",
                          "items": rows + ["Odstupy: " + "; ".join(zones)], "specs": [], "note": None,
                          "fig": face_svg(f, None), "detail": ""})
    opened = []
    for r in res.get("srovnani", []):
        if r.get("stav") == "nesedí":
            opened.append(("Technik", f"{r.get('popis') or r['hrana']}: {r.get('hypoteza', 'přeměřit')}"))
    for x in res.get("k_overeni", []):
        opened.append(("K ověření", x))
    opened.append(("technik klienta", "Kusovník, rozteče úchytů a vyložení lišt z K2 Base reportu."))
    data = {"facts": facts, "prep": prep, "bom": post.get("kusovnik", []) if steps_on else [], "steps": steps,
            "open": opened, "banner": banner, "name": obj.get("nazev", "objekt"),
            "zdroj": post.get("zdroj", ""), "pdf": post.get("pdf", "") if steps_on else "",
            "lokace": ", ".join(f["nazev"] for f in used) if len(used) > 1 else "", "online": post.get("online", ""),
            "pravidla": post.get("pravidla", []) if steps_on else [], "naradi": post.get("naradi", []) if steps_on else []}
    return TEMPLATE.replace("%%DATA%%", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))


TEMPLATE = r"""<title>Montážní karta FVE</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Carlito:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>
/* Montážní karta podle „Montáž K2 vzor“: etapa = celá plocha ve stavu etapy + detail + body + specifikace. */
:root{--paper:#F6F3EC;--surface:#FFFFFF;--ink:#253A6E;--ink-2:#4A5E92;--muted:#5B6788;--line:#DCD8CC;--wall:#ECE7DA;
  --sun:#F89D0E;--on-sun:#253A6E;--warn-bg:#FCEFD9;--banner:#F89D0E;
  --f-display:'Carlito','Lato','Helvetica Neue',Arial,sans-serif;--f-mono:'IBM Plex Mono',ui-monospace,Menlo,monospace}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--paper:#121A30;--surface:#1A2440;--ink:#E4E8F3;--ink-2:#AAB5D6;--muted:#8E98B5;--line:#2C3858;--wall:#1F2A48;--sun:#F89D0E;--on-sun:#1B2650;--warn-bg:#3A2E17;color-scheme:dark}}
:root[data-theme="dark"]{--paper:#121A30;--surface:#1A2440;--ink:#E4E8F3;--ink-2:#AAB5D6;--muted:#8E98B5;--line:#2C3858;--wall:#1F2A48;--sun:#F89D0E;--on-sun:#1B2650;--warn-bg:#3A2E17;color-scheme:dark}
*{box-sizing:border-box}[hidden]{display:none!important}
body{margin:0;background:var(--paper);color:var(--ink);font:400 16px/1.5 var(--f-display);padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:0 64px}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--paper)}
.wrap{max-width:1080px;margin:0 auto}.wrap>*{min-width:0}
h1,h2,h3{margin:0;text-wrap:balance}
.label{font:500 12px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
header{padding:40px 0 24px;display:grid;gap:18px;border-bottom:2px solid var(--ink)}
.brandrow{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.mark{display:flex;align-items:center;gap:10px;font-weight:700;letter-spacing:.02em}.mark svg{width:30px;height:30px}
h1{font-size:clamp(32px,6vw,54px);font-weight:700;line-height:1.02}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));border:1px solid var(--line);background:var(--surface)}
.facts div{padding:10px 14px;border-right:1px solid var(--line);border-bottom:1px solid var(--line);min-width:0}
.facts b{display:block;font:500 15px var(--f-mono);overflow-wrap:anywhere}
.banner{background:var(--banner);color:var(--on-sun);padding:16px 18px;display:grid;gap:6px;margin-top:20px}
.banner b{font-size:20px}
.progress{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--paper);padding:12px 0;border-bottom:1px solid var(--line);display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.bar{flex:1 1 200px;height:8px;background:var(--line);position:relative}.bar i{position:absolute;inset:0 auto 0 0;background:var(--sun);width:0}
.btn{font:13px var(--f-mono);border:1px solid var(--ink);background:transparent;color:var(--ink);padding:8px 12px;min-height:40px;cursor:pointer}
section{padding-top:34px}h2{font-size:26px;margin-bottom:14px}
.intro{max-width:65ch;color:var(--ink-2);margin:0 0 16px}
.checks{list-style:none;margin:0;padding:0;display:grid;gap:2px}
.check{display:flex;gap:12px;align-items:flex-start;padding:10px 12px;background:var(--surface);cursor:pointer;min-height:48px}
.check input{width:24px;height:24px;flex:0 0 24px;accent-color:var(--ink);margin:1px 0 0}
.check input:checked~span{color:var(--muted);text-decoration:line-through}
.check small{display:block;color:var(--muted);font-size:13px}
.step{border-top:2px solid var(--ink);padding:22px 0 28px;display:grid;gap:16px}
.sh{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start}
.no{font:500 14px var(--f-mono);background:var(--sun);color:var(--on-sun);width:44px;height:44px;display:grid;place-items:center}
.step.done .no{background:var(--ink);color:var(--paper)}
.sh h3{font-size:24px;line-height:1.15}.sh p{margin:4px 0 0;color:var(--ink-2);max-width:65ch}
.figs{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:12px}
.figs.one{grid-template-columns:minmax(0,1fr)}
.figs.one .fig svg{max-width:760px;margin:0 auto}
.fig{background:var(--surface);border:1px solid var(--line);min-width:0;display:grid;grid-template-rows:auto 1fr}
.fig .cap{display:flex;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid var(--line)}
.fig svg{display:block;width:100%;height:auto;max-height:520px}
.body{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:12px;align-items:start}
.specs{background:var(--surface);border:1px solid var(--line);padding:4px 14px;margin:0}
.specs div{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px solid var(--line)}
.specs div:last-child{border-bottom:0}.specs dt{color:var(--muted);font-size:14px}
.specs dd{margin:0;font-family:var(--f-mono);font-weight:500;text-align:right}
.note{background:var(--warn-bg);padding:10px 14px;font-size:14px;border-left:4px solid var(--sun)}
.tablewrap{overflow-x:auto;background:var(--surface);border:1px solid var(--line)}
table{border-collapse:collapse;width:100%;min-width:600px;font-size:14px}
th,td{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line)}
th{font:500 11px var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.open{list-style:none;margin:0;padding:0;display:grid;gap:2px}
.open li{background:var(--surface);padding:12px 14px;display:grid;grid-template-columns:auto 1fr;gap:12px}
.who{font:12px var(--f-mono);background:var(--wall);padding:2px 6px;height:fit-content;white-space:nowrap}
footer{margin-top:40px;padding-top:16px;border-top:1px solid var(--line);color:var(--muted);font-size:13px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
@media (max-width:760px){.figs,.body{grid-template-columns:1fr}}
</style>
<div class="wrap">
<header>
  <div class="brandrow">
    <div class="mark"><svg viewBox="0 0 40 40" aria-hidden="true"><path d="M8 34 L19 6 h6 L14 34z M20 34 L31 6 h6 L26 34z" fill="#F89D0E"/></svg>klient z FVE</div>
    <span class="label">Montážní karta · střecha · interní</span>
  </div>
  <h1 id="title">Montážní karta FVE</h1>
  <div class="facts" id="facts"></div>
  <div class="banner" id="banner" hidden></div>
</header>
<div class="progress"><span class="label">Hotovo</span><div class="bar" aria-hidden="true"><i id="bar"></i></div><span id="count" class="label">0 / 0</span><button class="btn" id="reset" type="button">Vymazat odškrtnutí</button></div>
<section><h2>Než vyjedete</h2><ul class="checks" id="prep"></ul></section>
<section><h2>Kusovník</h2><p class="intro">Díly podle návodu, počty z K2 Base reportu. Sloupec Krok říká, kde se díl použije.</p><div id="bom"></div>
<div id="pravidla"></div></section>
<section><h2>Montáž</h2><p class="intro" id="navodlink"></p><p class="intro">Výkres ukazuje plochu kolmo, okap dole, kóty po střeše. Žlutě to, co se v etapě montuje, navy hotové. Lišty a úchyty jsou ve výkresu orientačně, přesně podle K2 Base.</p><div id="steps"></div></section>
<section><h2>Otevřené body</h2><ul class="open" id="open"></ul></section>
<footer><span id="src"></span><span>Interní, neposílat zákazníkovi.</span></footer>
</div>
<script>
const D = %%DATA%%;
const KEY = 'fve-klient-montaz-' + D.name;
let st = {}; try { st = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { st = {}; }
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} };
const esc = s => String(s).replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const li = (id, t, sub) => `<li><label class="check"><input type="checkbox" data-k="${id}"><span>${esc(t)}${sub ? `<small>${esc(sub)}</small>` : ''}</span></label></li>`;
document.getElementById('title').textContent = 'Montážní karta: ' + D.name;
document.getElementById('facts').innerHTML = D.facts.map(f => `<div><span class="label">${esc(f[0])}</span><b>${esc(f[1])}</b></div>`).join('');
if (D.banner) { const b = document.getElementById('banner'); b.hidden = false; b.innerHTML = `<b>${esc(D.banner[0])}</b><span>${esc(D.banner[1])}</span>`; }
document.getElementById('prep').innerHTML = D.prep.map((p, i) => li('p' + i, p[0], p[1])).join('');
document.getElementById('pravidla').innerHTML = D.pravidla.length
  ? `<h3>Pravidla systému z návodu</h3><div class="tablewrap"><table><thead><tr><th>Co</th><th>Hodnota</th><th>Návod</th></tr></thead><tbody>${D.pravidla.map(r => `<tr><td>${esc(r.co)}</td><td>${esc(r.hodnota)}</td><td>${esc(r.zdroj)}</td></tr>`).join('')}</tbody></table></div>${D.naradi.length ? `<p class="note"><b>Nářadí:</b> ${esc(D.naradi.join(', '))}</p>` : ''}`
  : '';
document.getElementById('bom').innerHTML = D.bom.length
  ? `<div class="tablewrap"><table><thead><tr><th></th><th>Ks</th><th>Výrobek</th><th>Lokace</th><th>Krok</th><th title="číslo pozice v návodu a v jeho nákresech">Poz.</th><th>Č. výrobku</th></tr></thead><tbody>${D.bom.map((b, i) => `<tr><td><input type="checkbox" data-k="b${i}" aria-label="Naloženo: ${esc(b.nazev)}"></td><td>${esc(b.ks)}</td><td>${esc(b.nazev)}</td><td>${esc(b.lokace ?? D.lokace ?? '')}</td><td>${esc(b.krok ?? '')}</td><td>${esc(b.poz ?? '')}</td><td>${esc(b.cislo ?? '')}</td></tr>`).join('')}</tbody></table></div>`
  : '<p class="note">Kusovník XY: doplnit z K2 Base.</p>';
document.getElementById('steps').innerHTML = D.steps.map((s, n) => `<article class="step" data-step="${n}">
 <div class="sh"><div class="no">${String(n + 1).padStart(2, '0')}</div><div><h3>${esc(s.t)}</h3><p>${esc(s.lead)}</p>${s.zdroj ? `<p class="src">${D.pdf ? `<a href="${esc(D.pdf)}#page=${(s.zdroj.match(/\d+/) || [1])[0]}" target="_blank" rel="noopener">Návod, ${esc(s.zdroj)}</a>` : 'Návod, ' + esc(s.zdroj)}</p>` : ''}</div></div>
 <div class="figs${s.detail ? '' : ' one'}"><div class="fig"><div class="cap"><span class="label">Celá plocha</span><span class="label">kóty v m po střeše</span></div>${s.fig}</div>${s.detail ? `<div class="fig"><div class="cap"><span class="label">Detail</span><span class="label">schéma, bez měřítka</span></div>${s.detail}</div>` : ''}</div>
 <div class="body"><ul class="checks">${s.items.map((t, i) => li(`s${n}-${i}`, t)).join('')}</ul>
 <div style="display:grid;gap:12px">${s.specs.length ? `<dl class="specs">${s.specs.map(x => `<div><dt>${esc(x[0])}</dt><dd>${esc(x[1])}</dd></div>`).join('')}</dl>` : ''}${s.note ? `<div class="note"><b>Pozor:</b> ${esc(s.note)}</div>` : ''}</div></div>
</article>`).join('');
document.getElementById('open').innerHTML = D.open.map(o => `<li><span class="who">${esc(o[0])}</span><span>${esc(o[1])}</span></li>`).join('');
document.getElementById('src').textContent = D.zdroj ? 'Postup: ' + D.zdroj : '';
document.getElementById('navodlink').innerHTML = D.zdroj ? `<b>Návod výrobce:</b> ${esc(D.zdroj)}${D.pdf ? ` · <a href="${esc(D.pdf)}" target="_blank" rel="noopener">otevřít PDF s nákresy</a>` : ''}${D.online ? ` · <a href="${esc(D.online)}" target="_blank" rel="noopener">aktuální verze online</a>` : ''}. U každého kroku je odkaz na stránku s nákresem.` : '';
const boxes = [...document.querySelectorAll('input[data-k]')];
function refresh() {
  const d = boxes.filter(b => b.checked).length;
  document.getElementById('count').textContent = `${d} / ${boxes.length}`;
  document.getElementById('bar').style.width = (boxes.length ? d / boxes.length * 100 : 0) + '%';
  document.querySelectorAll('.step').forEach(s => { const b = [...s.querySelectorAll('input')]; s.classList.toggle('done', b.length > 0 && b.every(x => x.checked)); });
}
boxes.forEach(b => { b.checked = !!st[b.dataset.k]; b.addEventListener('change', () => { st[b.dataset.k] = b.checked; save(); refresh(); }); });
let armed = null; const rb = document.getElementById('reset');
rb.addEventListener('click', () => {
  if (!armed) { rb.textContent = 'Opravdu vymazat?'; armed = setTimeout(() => { armed = null; rb.textContent = 'Vymazat odškrtnutí'; }, 3000); return; }
  clearTimeout(armed); armed = null; st = {}; save(); boxes.forEach(b => b.checked = false); refresh(); rb.textContent = 'Vymazat odškrtnutí';
});
refresh();
</script>
"""


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3:
        sys.exit(__doc__)
    try:
        res = json.load(open(a[0], encoding="utf-8"))
        post = s_obecnymi(json.load(open(a[2], encoding="utf-8")))
        det = ""
        if len(a) > 3:
            det = open(a[3], encoding="utf-8").read()
            det = det[det.index("<svg"):]
        html = build(res, post, det)
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
    open(a[1], "w", encoding="utf-8").write(html)
    print(f"Montážní karta uložena: {a[1]}" + prilozit_navod(post, a[1]))
