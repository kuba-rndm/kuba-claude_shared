/* Questionnaire engine: one card per screen, options as rows with a preview of what is chosen.
   Data: window.DOTAZNIK = {id, nazev, uvod, karty: [...], konec?, dalsi?: {url, label}}.
   Card types: volba (one, picks and moves on), vice (several), poradi (click in order),
   hodnoceni (rate every sample × ♥ 🤷), text. Option: {label, popis, ukazka (html), velka (html), kod}.
   Answers go straight to Claude: as an artifact with the db capability to
   data/users/<id>/onboarding-<DOTAZNIK.id> (a doc in the viewer's private collection); always also to #odpovedi (JSON) and localStorage,
   so Claude can read them in a browser pane. Nothing to copy. */
{
  const D = window.DOTAZNIK, K = D.karty;
  const $ = s => document.querySelector(s);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const RATE = [["ne", "×", "nelíbí"], ["ano", "♥", "líbí"], ["nevim", "🤷", "nevím"]];
  const KEY = "dotaznik-" + D.id, LOCAL = "v tomhle okně";
  let A = {}, cur = 0, lb = null, state = "card";
  try { const s = JSON.parse(localStorage.getItem(KEY) || "null"); if (s) { A = s.A || {}; cur = Math.min(s.cur || 0, K.length); } } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify({ A, cur })); } catch (e) {} };
  const ans = k => A[k.id] || (A[k.id] = {});
  const isSel = (k, a, i) => Array.isArray(a.v) ? a.v.includes(i) : a.v === i;
  const ready = k => { const a = A[k.id] || {}; return k.typ === "vice" || k.typ === "poradi" ? Array.isArray(a.v) && a.v.length > 0 : true; };

  document.title = D.nazev;
  $("#app").innerHTML = `<header class="top"><strong>${esc(D.nazev)}</strong><span>${esc(D.uvod || "")}</span><span class="n" id="num"></span></header>
    <div class="bar"><i id="bar"></i></div><main id="main"></main>
    <footer class="foot"><span>Kdykoli se vrátíš a změníš. Cokoli dalšího napiš Claudovi normálně v chatu.</span></footer><div id="lb"></div>`;

  function head() {
    const n = K.length;
    $("#bar").style.width = Math.min(cur, n) / n * 100 + "%";
    $("#num").innerHTML = cur < n ? `<b>${cur + 1}</b> / ${n}` : `<b>hotovo</b>`;
  }

  function optionsHtml(k, a) {
    if (k.typ === "hodnoceni") return `<div class="rate">${k.moznosti.map((o, i) => {
      const r = a.v && a.v[i];
      return `<figure class="${r ? "rated" : ""}"><div class="s" data-zoom="${i}">${o.ukazka}</div>
        <figcaption>${esc(o.label)}${o.popis ? `<small>${esc(o.popis)}</small>` : ""}</figcaption>
        <div class="rb">${RATE.map(x => `<button data-rate="${i}" data-r="${x[0]}" title="${x[2]}" aria-pressed="${r === x[0]}">${x[1]}</button>`).join("")}</div></figure>`;
    }).join("")}</div>`;
    if (k.typ === "text") return "";
    const cls = { vice: "multi", poradi: "rank" }[k.typ] || "";
    return `<ul class="acts ${cls} ${k.dlazdice ? "tiles" : ""}">${k.moznosti.map((o, i) => {
      const rk = k.typ === "poradi" && Array.isArray(a.v) ? a.v.indexOf(i) + 1 : 0;
      return `<li><button class="o" data-o="${i}" aria-pressed="${isSel(k, a, i)}"><span class="rank">${rk || ""}</span>
        <span class="lab">${esc(o.label)}${o.popis ? `<small>${esc(o.popis)}</small>` : ""}</span>
        ${k.tip === i ? `<span class="tip">můj tip</span>` : ""}<kbd>${i < 9 ? i + 1 : ""}</kbd></button>
        ${o.ukazka ? `<div class="ukaz"><div ${k.dlazdice ? `data-zoom="${i}"` : ""}>${o.ukazka}</div></div>` : ""}</li>`;
    }).join("")}</ul>`;
  }

  function render() {
    head(); save();
    if (cur >= K.length) return renderEnd();
    state = "card";
    const k = K[cur], a = A[k.id] || {};
    const hint = { vice: "Vyber všechno, co sedí.", poradi: "Klikej v pořadí, první je nejdůležitější. Další klik pořadí zruší.", hodnoceni: "Ohodnoť každou ukázku: × nelíbí, ♥ líbí, 🤷 nevím. Klik na obrázek ji zvětší." }[k.typ];
    const showNext = k.typ !== "volba" || a.v !== undefined;
    $("#main").innerHTML = `<section class="card">${k.kind ? `<div class="kind">${esc(k.kind)}</div>` : ""}
      <h1>${esc(k.nadpis)}</h1>${k.co || hint ? `<p class="co">${esc(k.co || "")}${k.co && hint ? " " : ""}${hint || ""}</p>` : ""}
      ${optionsHtml(k, a)}${k.rozdil ? `<p class="rozdil">${k.rozdil}</p>` : ""}
      <div class="note"><label for="note">${k.typ === "text" ? "Tvoje odpověď" : "Poznámka, nepovinná"}</label>
        <textarea id="note" rows="${k.typ === "text" ? 3 : 1}" placeholder="${esc(k.placeholder || "")}">${esc(a.note || "")}</textarea></div>
      <div class="nav">${cur > 0 ? `<button class="lnk" data-act="back">← Předchozí<kbd>B</kbd></button>` : ""}
        <button class="lnk" data-act="skip">Přeskočit</button>
        ${showNext ? `<button class="btn pri sp" data-act="next" ${ready(k) ? "" : "disabled"}>Dál</button>` : ""}</div></section>`;
    $("#note").addEventListener("input", e => { ans(k).note = e.target.value; save(); });
  }

  function summary() {
    return K.map(k => {
      const a = A[k.id] || {}, lab = i => k.moznosti[i].label + (k.moznosti[i].kod ? ` [${k.moznosti[i].kod}]` : "");
      let v = "přeskočeno";
      if (k.typ === "text") v = (a.note || "").trim() || "nic";
      else if (k.typ === "hodnoceni") {
        const g = { ano: [], ne: [], nevim: [] };
        Object.entries(a.v || {}).forEach(([i, r]) => g[r].push(lab(+i)));
        v = `líbí: ${g.ano.join(", ") || "nic"}; nelíbí: ${g.ne.join(", ") || "nic"}; nevím: ${g.nevim.join(", ") || "nic"}`;
      } else if (Array.isArray(a.v) && a.v.length) v = a.v.map((i, j) => (k.typ === "poradi" ? `${j + 1}. ` : "") + lab(i)).join(k.typ === "poradi" ? ", " : "; ");
      else if (typeof a.v === "number") v = lab(a.v);
      const note = k.typ !== "text" && (a.note || "").trim() ? ` (poznámka: ${a.note.trim()})` : "";
      return `- ${k.kratce || k.nadpis}: ${v}${note}`;
    }).join("\n");
  }

  function renderEnd(sentTo) {
    state = "end"; head();
    const rows = K.map((k, i) => {
      const line = summary().split("\n")[i].replace(/^- [^:]+: /, "");
      return `<li><span>${esc(k.kratce || k.nadpis)}<small>${esc(line)}</small></span><button data-go="${i}">Změnit</button></li>`;
    }).join("");
    $("#main").innerHTML = sentTo ? `<section class="card"><h1>Odesláno<span class="dot"></span></h1>
        <p class="ok">${sentTo === "probuzený" ? "Claude to dostal a hned navazuje. Odpověď přijde do chatu, kde s ním pracuješ, a do komentáře u stránky." : `Claude má odpovědi ${esc(sentTo)} a podle nich se zařídí. Napiš mu v chatu „hotovo“, ať naváže.`}</p>
        ${sentTo === LOCAL ? `<p class="co">Otevřené mimo Clauda? <button class="lnk" data-act="copy" style="background:none;border:0;padding:0;text-decoration:underline">Zkopíruj odpovědi</button> a vlož je do chatu.</p>` : ""}
        ${D.dalsi ? `<p class="ok"><a href="${esc(D.dalsi.url)}">${esc(D.dalsi.label)} →</a></p>` : ""}
        <ul class="list">${rows}</ul><div class="nav"><button class="lnk" data-act="reset">Začít znovu</button></div></section>`
      : `<section class="card"><h1>${esc(D.konec || "Přehled odpovědí")}</h1>
        <p class="co">Zkontroluj a pošli. Claude si odpovědi přečte sám, nic nekopíruješ.</p>
        <ul class="list">${rows}</ul>
        <div class="nav"><button class="lnk" data-act="back">← Předchozí</button><button class="btn pri sp" data-act="send">Odeslat Claudovi</button></div></section>`;
  }

  async function send() {
    const payload = { dotaznik: D.id, odeslano: new Date().toISOString(), souhrn: summary(), odpovedi: A };
    $("#odpovedi").textContent = JSON.stringify(payload).replace(/</g, "\\u003c");
    document.body.dataset.odeslano = "1";
    save();
    const btn = document.querySelector('[data-act="send"]');
    if (btn) { btn.disabled = true; btn.textContent = "Odesílám…"; }
    let where = LOCAL;
    try {
      if (window.claude && claude.use) {
        const [db, user] = await Promise.all([claude.use("db"), claude.use("user")]);
        if (db && user) { const id = await user.id(); await db.collection(`data/users/${id}`).doc(`onboarding-${D.id}`).set(payload); where = "uložené u sebe"; }
        // Wake Claude right away: a comment sent to Claude reaches the session watching this page.
        const cm = await claude.use("comments");
        if (cm && btn && (await cm.canSendToClaude()) === "available") {
          const anchor = await cm.anchorFor(btn);
          const text = `Odeslal(a) jsem dotazník „${D.nazev}“. Odpovědi:\n${summary()}\n\n${D.pokyn || "Navaž podle ONBOARDING.md."}`;
          await cm.sendToClaude({ anchor, text: text.slice(0, 3900) });
          where = "probuzený";
        }
      }
    } catch (e) {}
    renderEnd(where);
  }

  function go(i) { cur = Math.max(0, Math.min(K.length, i)); lb = null; $("#lb").innerHTML = ""; render(); scrollTo(0, 0); }

  function pick(i) {
    const k = K[cur], a = ans(k);
    if (k.typ === "volba") { a.v = i; render(); setTimeout(() => { if (K[cur] === k) go(cur + 1); }, 260); return; }
    if (!Array.isArray(a.v)) a.v = [];
    const p = a.v.indexOf(i);
    if (p >= 0) a.v.splice(p, 1); else a.v.push(i);
    render();
  }

  function rate(i, r) {
    const k = K[cur], a = ans(k);
    a.v = a.v && !Array.isArray(a.v) ? a.v : {};
    if (a.v[i] === r) delete a.v[i]; else a.v[i] = r;
    render();
    if (lb) { if (lb.i < k.moznosti.length - 1) lb.i++; drawLb(); }
  }

  function drawLb() {
    const k = K[cur], o = k.moznosti[lb.i], a = A[k.id] || {};
    const ctl = k.typ === "hodnoceni"
      ? `<div class="rb">${RATE.map(x => `<button data-rate="${lb.i}" data-r="${x[0]}" aria-pressed="${!!(a.v && a.v[lb.i] === x[0])}">${x[1]}</button>`).join("")}</div>`
      : `<button class="btn pri" data-o="${lb.i}" style="padding:7px 14px">Vybrat</button>`;
    $("#lb").innerHTML = `<div class="lb" role="dialog" aria-label="${esc(o.label)}"><div class="lbtop"><button data-lb="-1">←</button>
      <b>${esc(o.label)}</b><span>${lb.i + 1} / ${k.moznosti.length}</span><button data-lb="1">→</button>
      <span class="sp">${ctl}<button data-lb="x">Zavřít</button></span></div><div class="lbbody">${o.velka || o.ukazka}</div></div>`;
  }

  document.addEventListener("click", e => {
    const t = e.target.closest("[data-zoom],[data-o],[data-rate],[data-act],[data-go],[data-lb]");
    if (!t) return;
    if (t.dataset.lb) { const d = t.dataset.lb; if (d === "x") { lb = null; $("#lb").innerHTML = ""; } else { const n = K[cur].moznosti.length; lb.i = (lb.i + +d + n) % n; drawLb(); } return; }
    if (t.dataset.zoom !== undefined) { lb = { i: +t.dataset.zoom }; drawLb(); return; }
    if (t.dataset.o !== undefined) { const i = +t.dataset.o; if (lb) { lb = null; $("#lb").innerHTML = ""; } pick(i); return; }
    if (t.dataset.rate !== undefined) { rate(+t.dataset.rate, t.dataset.r); return; }
    if (t.dataset.go !== undefined) { go(+t.dataset.go); return; }
    const act = t.dataset.act;
    if (act === "next" && !t.disabled) go(cur + 1);
    if (act === "skip") go(cur + 1);
    if (act === "back") go(cur - 1);
    if (act === "send") send();
    if (act === "copy") navigator.clipboard.writeText(summary()).then(() => { t.textContent = "Zkopírováno"; }, () => {});
    if (act === "reset") { A = {}; go(0); }
  });

  document.addEventListener("keydown", e => {
    if (e.target.closest("textarea,input") || e.metaKey || e.ctrlKey || e.altKey) return;
    const k = K[cur];
    if (lb) {
      if (e.key === "Escape") { lb = null; $("#lb").innerHTML = ""; }
      else if (e.key === "ArrowRight" || e.key === "ArrowLeft") { const n = k.moznosti.length; lb.i = (lb.i + (e.key === "ArrowRight" ? 1 : -1) + n) % n; drawLb(); }
      else if (k.typ === "hodnoceni" && "123".includes(e.key)) rate(lb.i, RATE[+e.key - 1][0]);
      else if (k.typ !== "hodnoceni" && e.key === "Enter") { const i = lb.i; lb = null; $("#lb").innerHTML = ""; pick(i); }
      return;
    }
    if (state !== "card") return;
    if (e.key === "b" || e.key === "B") go(cur - 1);
    else if (/^[1-9]$/.test(e.key) && k.moznosti && k.typ !== "hodnoceni" && +e.key <= k.moznosti.length) pick(+e.key - 1);
    else if (e.key === "Enter") {
      const a = A[k.id] || {};
      if (k.typ === "volba" && a.v === undefined && typeof k.tip === "number") pick(k.tip);
      else if (ready(k)) go(cur + 1);
    }
  });

  render();
}
