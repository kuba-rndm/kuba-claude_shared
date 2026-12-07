"""RUN THIS: plan artifact for flat roofs (rovna.py) with the energy balance (bilance.py).

    python3 plan_rovna.py vysledek_rovna.json vysledek_bilance.json extra.json plan.html [--verze N]
    python3 plan_rovna.py vysledek_rovna.json - extra.json plan.html     (no consumption data: capacity,
            production estimate from kWp × vynos_kwh_kwp in extra.json, benefit XY)

extra.json:
{"nazev": "SVJ ...", "presnost": "výkresy DSP + satelit", "hypoteza": "text of the stop alert or ''",
 "rozmisteni": {"III": 20, "I": 40, "IV": 42},       panels per block in the proposed layout (even = E-W pairs)
 "doporuceni": "v2",                                  id of the recommended variant in bilance
 "vynos_kwh_kwp": 900,                               only without bilance: `bilance.vynos_kwh_kwp` from vynos.py (900 = offline odhad)
 "k_overeni": ["...", "..."]}

Same look and confirmation mechanism as plan.py: publish with capabilities {"db": {}}, the
confirmation lands in `potvrzeni/plan` (panel, system, varianta, panely and rozlozeni per block,
postup, postup_nazev, postup_soubory). Panels per block follow the layout switch: every change of
a block's layout sets its count to that layout's capacity, the user may then edit it by hand; a
live line sums panels and kWp (count x Wp). Montážní postup has three options: `navod` (preselected:
the K2 procedure we have for the chosen layouts, D-Dome for vz, S-Dome for jih, both when mixed;
postup_soubory names the assets/k2 files), `k2` (general K2 rules, obecne.json) and `vlastni`
(postup_nazev = the system the user typed; find its manual or ask for the PDF). `rozmisteni` in
extra.json is no longer used for the confirmation counts. Every block has a switch between its layouts (vz-x, vz-y, jih-x; drawings
g/blok_<X>__<key>.svg from rovna.py), the north rule's pick preselected. After confirmation save the
document as JSON and rerun rovna.py with `--potvrzeni` before any drawing, card, deck or visual.
Block drawings come from rovna.py SVGs (svg_dir next to vysledek_rovna.json, `g/blok_<X>.svg`).
"""
import html as H
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plan import TEMPLATE  # noqa: E402

STYLE = TEMPLATE[TEMPLATE.index("<style>"):TEMPLATE.index("</style>") + 8]


def cz(x, n=0):
    s = f"{x:,.{n}f}".replace(",", " ").replace(".", ",")
    return s


def nazev_rozlozeni(v, sever_znam):
    """Plain Czech label of one layout for the switch."""
    if v["typ"] == "jih":
        return f'jih, panely k jihu (odchylka {v.get("odchylka", "?")}°)'
    if not sever_znam:
        return f'východ-západ, řady podél {v["smer_rad"]} (sever neznámý)'
    if v.get("odchylka", 0) <= 45:
        return "východ-západ, hřebeny sever-jih"
    return "hřebeny východ-západ, panely na sever a jih (nevhodné)"


def build(R, B, X, verze, svgdir):
    pan = R["panel"]
    roz = X.get("rozmisteni", {})
    nav = sum(roz.values()) if roz else sum(b["panely"] for b in R["bloky"])
    kap = sum(b["panely"] for b in R["bloky"])
    var = {v["id"]: v for v in B["varianty"]} if B else {}
    rec = var.get(X.get("doporuceni", ""), B["varianty"][0]) if B else None
    o = [f"<title>Plánek střech FVE</title>", '<meta name="claude:viewport-fit-sides" content="cover">',
         '<link rel="preconnect" href="https://fonts.googleapis.com">',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Carlito:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap">',
         STYLE, '<style>.blok svg{max-width:560px;margin:0 auto}.blok figure{background:#FFFFFF}'
         '.rec td{background:var(--sun-tint)}td{vertical-align:top}.volba{display:grid;gap:6px;font:700 16px var(--f-display);margin-bottom:12px}'
         '.blok figure{align-content:start}.cgrid{align-items:end}.csum{font:400 18px var(--f-display);margin:14px 0 4px}.csum b{font-variant-numeric:tabular-nums}.csum .note{margin-left:10px}.cmax{font-size:12px;text-transform:none;letter-spacing:0}.linkbtn{background:none;border:0;padding:0;color:inherit;text-decoration:underline;cursor:pointer;font:inherit}.cpost input[type=text],.cpost input:not([type]){margin-left:6px;padding:6px 8px;min-width:240px}.volba select{height:auto;font:400 16px var(--f-display);color:var(--ink);background:var(--paper);border:1px solid var(--line);padding:10px;min-height:44px}</style>', '<div class="wrap">']
    o.append(f'<header><span class="eyebrow">Plánek ploché střechy · verze {H.escape(verze)}</span>'
             f'<h1>{H.escape(X["nazev"])}</h1>'
             f'<p class="lede">Panely na zátěži, bez kotvení do střechy. U každé střechy přepni rozložení (východ-západ nebo jih), '
             f'pak potvrď: karta, nabídka a vizuály se vygenerují podle tvé volby.</p>'
             f'<span><span class="badge">{H.escape(X.get("presnost", ""))} · výroba a přínos jsou odhad</span></span></header>')
    if X.get("hypoteza"):
        o.append(f'<div class="alert" role="note"><b>Hypotéza k ověření</b><p>{H.escape(X["hypoteza"])}</p></div>')
    kpis = [(f"{kap}", f"panelů se vejde ({cz(kap * pan['wp'] / 1000, 1)} kWp)"),
            (f"{nav}", f"panelů v návrhu ({cz(nav * pan['wp'] / 1000, 2)} kWp)")]
    if rec:
        s = rec["soucet"]
        kpis += [(f"{cz(s['vyroba'] / 1000, 1)} MWh", "roční výroba, odhad"),
                 (f"{s['podil_vlastni_z_vyroby']} %", "výroby se spotřebuje v domě"),
                 (f"{cz(s['prinos_kc'] / 1000)} tis. Kč", f"přínos za rok, {rec['id']}")]
    else:
        vy = X.get("vynos_kwh_kwp")
        kpis += [((f"{cz(nav * pan['wp'] / 1000 * vy / 1000, 1)} MWh" if vy else "XY MWh"),
                  f"roční výroba, hrubý odhad ({vy} kWh/kWp)" if vy else "roční výroba, chybí odhad výnosu"),
                 ("XY", "přínos: bez dat o spotřebě")]
    o.append('<div class="kpis">' + "".join(f'<div class="kpi"><b>{a}</b><span>{b}</span></div>' for a, b in kpis) + "</div>")
    # blocks
    o.append('<section><h2>Střechy a rozložení panelů</h2><p class="note">Východ-západ: stříška ze dvou panelů 10 až 15°, '
             'jeden k východu, druhý k západu, hřeben sever-jih, hustě a nízko. Jih: jeden panel 10 až 15° k jihu, řady východ-západ '
             's rozestupem proti stínu, méně panelů, víc kWh na panel. Rozhoduje celková orientace domu a proporce střechy.</p>'
             '<div class="faceviews blok">')
    for b in R["bloky"]:
        var = b.get("rozlozeni_varianty") or {b.get("rozlozeni", "vz-" + b["smer_rad"]): b}
        cur = b.get("rozlozeni", next(iter(var)))
        znam = b.get("sever_deg") is not None
        opts, figs = "", ""
        for k, v in var.items():
            p = os.path.join(svgdir, f"blok_{b['nazev']}__{k}.svg")
            if not os.path.exists(p):
                p = os.path.join(svgdir, f"blok_{b['nazev']}.svg")
            svg = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
            tag = " (doporučeno)" if k == b.get("doporuceno") else ""
            opts += f'<option value="{k}" data-n="{v["panely"]}"{" selected" if k == cur else ""}>{H.escape(nazev_rozlozeni(v, znam))}{tag} · {v["panely"]} panelů</option>'
            figs += f'<div class="var" data-b="{b["nazev"]}" data-k="{k}"{"" if k == cur else " hidden"}>{svg}</div>'
        warn = "" if znam else '<p class="note"><b>Sever na výkresu neznámý.</b> Vyber rozložení podle šipky na výkresu nebo satelitu.</p>'
        n = roz.get(b["nazev"], b["panely"])
        o.append(f'<figure><label class="volba">Blok {b["nazev"]}<select id="r-{b["nazev"]}" data-b="{b["nazev"]}">{opts}</select></label>'
                 f'{warn}{figs}<figcaption>Blok {b["nazev"]}: {H.escape(b["popis"])}. Vejde se <b id="n-{b["nazev"]}">{b["panely"]}</b> panelů, '
                 f'v návrhu {n}. Šedě technologie s odstupem, čárkovaně okrajová zóna.</figcaption></figure>')
    o.append("</div></section>")
    rows = "".join(f'<tr><td>{b["nazev"]}</td><td class="wrap">{H.escape(b["popis"])}</td><td class="num">{cz(b["plocha_m2"], 1)}</td>'
                   f'<td class="num">{cz(b["volna_m2"], 1)}</td><td class="num">{b["panely"]}</td><td class="num">{cz(b["kwp"], 2)}</td>'
                   f'<td class="num">{roz.get(b["nazev"], b["panely"])}</td><td class="num">{cz(roz.get(b["nazev"], b["panely"]) * pan["wp"] / 1000, 2)}</td></tr>'
                   for b in R["bloky"])
    o.append('<section><h2>Kapacita a návrh</h2><div class="tablewrap"><table><tr><th>Blok</th><th>Popis</th><th class="num">Střecha m²</th>'
             '<th class="num">Volná m²</th><th class="num">Vejde se</th><th class="num">kWp</th><th class="num">Návrh</th><th class="num">kWp</th></tr>'
             f'{rows}</table></div><p class="note">Panel {H.escape(pan["typ"])}, {pan["wp"]} Wp, {round(pan["d"] * 1000)} × {round(pan["s"] * 1000)} mm. '
             f'{H.escape(R["system"]["nazev"])}: {H.escape(R["system"]["zdroj"])}.</p></section>')
    # variants (only with consumption data)
    vr = ""
    for v in (B["varianty"] if B else []):
        t = v["soucet"]
        cls = ' class="rec"' if v is rec else ""
        vr += (f'<tr{cls}><td>{v["id"]}</td><td class="wrap">{H.escape(v["nazev"])}</td><td class="num">{cz(t["kwp"], 2)}</td>'
               f'<td class="num">{t["kwh"]}</td><td class="num">{cz(t["vyroba"] / 1000, 1)}</td><td class="num">{cz(t["vlastni"] / 1000, 1)}</td>'
               f'<td class="num">{t["podil_vlastni_z_vyroby"]} %</td><td class="num">{cz(t["prodej"] / 1000, 1)}</td>'
               f'<td class="num">{cz(t["prinos_kc"] / 1000)}</td></tr>')
    P = B["predpoklady"] if B else None
    obdobi = (B or {}).get("obdobi")
    if not B:
        o.append('<section><h2>Spotřeba</h2><p class="note">Bez dat o spotřebě: plán ukazuje kapacitu a hrubý odhad výroby. '
                 'Přínos, baterie a podíl vlastní spotřeby doplníme po dodání čtvrthodinových dat (XY).</p></section>')
    else:
        o.append('<section><h2>Varianty a bilance</h2><div class="tablewrap"><table><tr><th>Id</th><th>Varianta</th><th class="num">kWp</th>'
             '<th class="num">Baterie kWh</th><th class="num">Výroba MWh</th><th class="num">V domě MWh</th><th class="num">Z výroby</th>'
             f'<th class="num">Prodej MWh</th><th class="num">Přínos tis. Kč</th></tr>{vr}</table></div>'
             f'<p class="note">Odhad: {P["vynos_kwh_kwp"]} kWh/kWp ročně (bez PVGIS), nákup {cz(P["cena_nakup"], 2)} Kč/kWh ze zadání, '
             f'výkup {cz(P["cena_vykup"], 2)} Kč/kWh odhad. '
             + (f'Spotřeba = naměřené období {obdobi} opakované celý rok. ' if obdobi else 'Spotřeba = naměřené období ze zadání opakované celý rok. ')
             + 'Každé OM používá jen svou výrobu, bez sdílení. Zvýrazněná varianta je doporučená.</p></section>')
    for f, cap in ([] if not rec else [(f"mesice_{rec['id']}.svg", "Po měsících: spotřeba vybraných OM, výroba a co se z ní využije v domě."),
                   (f"den_{rec['id']}.svg", "Červencový den: výroba, spotřeba a využitá elektřina (vč. baterie).")]):
        p = os.path.join(svgdir, f)
        if os.path.exists(p):
            o.append(f'<figure>{open(p, encoding="utf-8").read()}<figcaption>{cap} Varianta {rec["id"]}, odhad.</figcaption></figure>')
    o.append('<section><h2>K ověření</h2><ul>' + "".join(f"<li>{H.escape(k)}</li>" for k in X.get("k_overeni", [])) + "</ul></section>")
    # confirmation
    vopts = "".join(f'<option value="{v["id"]}"{" selected" if v is rec else ""}>{v["id"]}: {H.escape(v["nazev"])}'
                    f'{" (doporučeno)" if v is rec else ""}</option>' for v in (B["varianty"] if B else [])) \
        or '<option value="bez">bez bilance (chybí spotřeba)</option>'
    binp = "".join(f'<label>Blok {b["nazev"]} panelů<span id="m-{b["nazev"]}" hidden>{b["panely"]}</span>'
                   f'<input type="number" min="0" step="2" max="{b["panely"]}" id="c-b-{b["nazev"]}" '
                   f'value="{b["panely"]}"></label>' for b in R["bloky"])
    # mounting procedures we have for flat roofs (assets/k2), picked by the chosen layouts
    k2dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "k2")
    navody = {}
    for key, fn in (("vz", "d-dome-6-xpress"), ("jih", "s-dome-6-xpress")):
        try:
            navody[key] = {"soubor": fn, "nazev": json.load(open(os.path.join(k2dir, fn + ".json"), encoding="utf-8"))["system"]}
        except (OSError, KeyError, ValueError):
            pass
    nav_js = json.dumps(navody, ensure_ascii=False)
    o.append(f'''<section class="confirm" aria-labelledby="ch"><h2 id="ch">Potvrzení plánku</h2>
<p class="note">Rozložení střech se bere z přepínačů nahoře, počty panelů se při každé změně rozložení nastaví na jeho kapacitu (pak je můžeš ručně upravit). Po potvrzení Claude dopočítá kartu, nabídku a vizuály.</p>
<div class="cgrid"><label>Panel<input id="c-typ" value="{H.escape(pan["typ"])}"></label><label>Wp<input id="c-wp" type="number" value="{pan["wp"]}"></label><p class="note" id="c-wp-warn" role="alert" hidden></p>
<label>Varianta<select id="c-var">{vopts}</select></label>{binp}</div>
<p class="csum" role="status"><span>Celkem</span> <b id="c-sum-n">0</b> panelů · <b id="c-sum-kwp">0</b> kWp<span class="note" id="c-sum-max"></span></p>
<fieldset class="cpost"><legend>Montážní postup</legend>
<label><input type="radio" name="post" id="c-post-nav" checked> <span id="c-nav-txt">návod k systému</span></label>
<label><input type="radio" name="post" id="c-post-k2"> K2 obecně (základní zásady K2, bez návodu ke konkrétnímu systému)</label>
<label><input type="radio" name="post" id="c-post-vlastni"> jiný systém: <input id="c-vlastni" placeholder="výrobce a název systému" aria-label="výrobce a název systému"></label>
<p class="note">U jiného systému Claude návod dohledá, nebo ho nahraj do chatu jako PDF.</p></fieldset>
<div class="cactions"><button class="primary" id="c-btn">Potvrdit plánek</button><span class="note" id="c-state" role="status">Nepotvrzeno.</span></div></section>''')
    o.append(f'<footer><span>klient z FVE · interní podklad</span><span>verze {H.escape(verze)}</span></footer></div>')
    bl = json.dumps([b["nazev"] for b in R["bloky"]])
    o.append("""<script>
let DB=null; const BL=%s; const VERZE='%s'; const NAV=__NAV__;
const $=id=>document.getElementById(id);
function fill(c){ if(!c) return; if(c.panel){$('c-typ').value=c.panel.typ||$('c-typ').value;$('c-wp').value=c.panel.wp||$('c-wp').value;wpCheck();}
  if(c.rozlozeni) BL.forEach(b=>{ if(c.rozlozeni[b]){ $('r-'+b).value=c.rozlozeni[b]; show(b);} });
  if(c.varianta) $('c-var').value=c.varianta;
  if(c.panely) BL.forEach(b=>{ if(c.panely[b]!=null) $('c-b-'+b).value=c.panely[b]; });
  if(c.postup){ const p=c.postup; $(p==='k2'?'c-post-k2':p==='vlastni'||p==='vyrobce'?'c-post-vlastni':'c-post-nav').checked=true; if(c.postup_nazev&&(p==='vlastni'||p==='vyrobce')) $('c-vlastni').value=c.postup_nazev; }
  sum(); navTxt();
  if(c.potvrzeno && c.verze_planu===VERZE) $('c-state').textContent='Potvrzeno '+(c.kdy||'')+'. Řekni Claudovi „plánek potvrzen“.';
  else if(c.potvrzeno) $('c-state').textContent='Potvrzená byla verze '+(c.verze_planu||'?')+'. Zkontroluj rozložení a potvrď znovu.'; }
function wpCheck(){ const t=$('c-typ').value, w=Number($('c-wp').value), m=t.match(/(\\d{3})(?!\\d)/), el=$('c-wp-warn');
  const bad=!!(m&&w&&Number(m[1])!==w); el.hidden=!bad;
  if(bad) el.textContent='Typ '+t+' vypadá na '+m[1]+' Wp, zadáno '+w+' Wp. Oprav jedno z nich, jinak nesedí kWp v nabídce.'; }
['c-typ','c-wp'].forEach(i=>$(i).addEventListener('input',wpCheck)); wpCheck();
const cz=(x,d)=>x.toLocaleString('cs-CZ',{minimumFractionDigits:d,maximumFractionDigits:d});
function sum(){ const w=Number($('c-wp').value)||0; let n=0,mx=0;
  BL.forEach(b=>{ n+=Number($('c-b-'+b).value)||0; mx+=Number($('m-'+b).textContent)||0; });
  $('c-sum-n').textContent=n; $('c-sum-kwp').textContent=w?cz(n*w/1000,2):'XY';
  $('c-sum-max').textContent=''; }
function systemy(){ return [...new Set(BL.map(b=>$('r-'+b).value.startsWith('jih')?'jih':'vz'))]; }
function navTxt(){ const s=systemy(), ok=s.every(k=>NAV[k]);
  $('c-nav-txt').textContent= ok ? 'návod, který máme: '+s.map(k=>NAV[k].nazev+(s.length>1?' ('+(k==='vz'?'východ-západ':'jih')+')':'')).join(' + ')
    : 'návod k tomuto systému nemáme, vyber jinou možnost';
  $('c-post-nav').disabled=!ok; if(!ok && $('c-post-nav').checked) $('c-post-k2').checked=true; }
BL.forEach(b=>$('c-b-'+b).addEventListener('input',sum)); $('c-wp').addEventListener('input',sum);
$('c-vlastni').addEventListener('input',()=>{ $('c-post-vlastni').checked=true; });
function show(b){ const k=$('r-'+b).value;
  document.querySelectorAll('.var[data-b="'+b+'"]').forEach(d=>{d.hidden=d.dataset.k!==k;});
  const n=$('r-'+b).selectedOptions[0].dataset.n; $('n-'+b).textContent=n; $('m-'+b).textContent=n;
  const inp=$('c-b-'+b); inp.max=n; inp.value=n; sum(); navTxt(); }
BL.forEach(b=>$('r-'+b).addEventListener('change',()=>show(b))); sum(); navTxt();
$('c-btn').addEventListener('click', async()=>{
  const st=$('c-state'); if(!DB){st.textContent='Uložení tady nejde. Napiš potvrzení Claudovi do chatu.';return;}
  const doc={potvrzeno:true,kdy:new Date().toLocaleString('cs-CZ'),verze_planu:'%s',
    panel:{typ:$('c-typ').value.trim()||'XY',wp:Number($('c-wp').value)||null},varianta:$('c-var').value,
    rozlozeni:Object.fromEntries(BL.map(b=>[b,$('r-'+b).value])),
    system:(t=>t.every(x=>x.startsWith('vz'))?'vz10':t.every(x=>x.startsWith('jih'))?'jih':'kombinace')(BL.map(b=>$('r-'+b).value)),
    panely:Object.fromEntries(BL.map(b=>[b,Number($('c-b-'+b).value)||0])),postup:$('c-post-nav').checked?'navod':$('c-post-vlastni').checked?'vlastni':'k2',
    postup_soubory:$('c-post-nav').checked?systemy().map(k=>NAV[k].soubor):($('c-post-k2').checked?['obecne']:[]),
    postup_nazev:$('c-post-vlastni').checked?($('c-vlastni').value.trim()||'XY'):($('c-post-nav').checked?systemy().map(k=>NAV[k].nazev).join(' + '):'K2 obecně'),
    krytina:'plocha'};
  if(doc.postup==='vlastni'&&doc.postup_nazev==='XY'){st.textContent='Doplň název systému, nebo vyber jinou možnost.';return;}
  try{await DB.doc('potvrzeni/plan').set(doc);st.textContent='Potvrzeno '+doc.kdy+'. Řekni Claudovi „plánek potvrzen“.';}
  catch(e){st.textContent='Uložení selhalo: '+(e&&e.message?e.message:'napiš potvrzení do chatu.');}
});
(async()=>{try{DB=window.claude&&window.claude.use?await window.claude.use('db'):null;
  if(DB){const s=await DB.doc('potvrzeni/plan').get(); if(s.exists) fill(s.data());}}catch(e){DB=null;}})();
</script>""".replace("__NAV__", nav_js) % (bl, H.escape(verze), H.escape(verze)))
    return "\n".join(o)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 4:
        sys.exit(__doc__)
    verze = a[a.index("--verze") + 1] if "--verze" in a else "1"
    try:
        R = json.load(open(a[0], encoding="utf-8"))
        B = json.load(open(a[1], encoding="utf-8")) if a[1] != "-" else None
        X = json.load(open(a[2], encoding="utf-8"))
        svgdir = os.path.join(os.path.dirname(os.path.abspath(a[0])), "g")
        out = build(R, B, X, verze, svgdir)
    except (OSError, KeyError, ValueError) as exc:
        sys.exit(f"Chyba: {exc}")
    open(a[3], "w", encoding="utf-8").write(out)
    print(f"Plán uložen: {a[3]} ({len(out) // 1024} kB)")
