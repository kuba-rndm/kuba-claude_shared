#!/usr/bin/env python3
"""Generate the hub map ("rozcestník") of the whole workspace as markdown notes with [[links]].

Center: kuba-claude/_mapa/Kuba × Claude.md, linking to one hub per project (clients on one side, Kuba's own
on the other). Each hub links to topic hubs (AI, značka, nabídky, rozhodnutí, schůzky...), and topics with
sub-units (zakázky, projekty, knowledge folders) get their own hubs. Every entry has a one-line description,
so a Claude session reads one hub instead of listing folders, and Obsidian's graph draws a tree.
Generated, never edit by hand: files live in <place>/_mapa/ and are rewritten on every run.
Summary node: kuba-claude/_mapa/Skilly.md links every skill hub, Kuba's and clients' (a client skill hangs on its
client and on Skilly). Every repo gets a cluster: repos not listed below get a hub in kuba-claude/_mapa
(public repos never get files written inside them).
Partial workspace (a cloud session without the client repos, osobni or prace): only the hubs of repos
that are really cloned (have .git) are rewritten, nothing is created in a missing repo, and the cross-repo nodes in
kuba-claude/_mapa (center, groups, summaries, client skills) are kept as they were, so absent repos never fall
out of the map. The full rebuild runs wherever the whole workspace is cloned (Kuba's Mac, evening steward).
Usage: python3 kuba-claude/scripts/mapa.py
"""
import os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIP = {".git", ".obsidian", ".claude", "node_modules", "_mapa", "public", "src", "tests", "lab", "Kuba von Git"}
NOTE = "> Generováno skriptem `kuba-claude/scripts/mapa.py` (obnovuje se na konci každé session). Needitovat ručně."

# Topic rules: (topic, regex on path relative to the place). First match wins. Groups named `unit` make sub-hubs.
CLIENT_TOPICS = [
    ("Nabídky a zakázky", r"^docs/zakazky/(?P<unit>[^/]+)/|^docs/zakazky/|^docs/nabidky/|^nabidky\.md$|^vystupy/"),
    ("Značka a brand manuál", r"^(brief|brand-context|design|copy|facts|content-inventory)\.md$|^brandkit/|^manual/|^design/|prezentace"),
    ("Web", r"^web-v\d+/"),
    ("AI, skill a automatizace", r"^skills/(?P<unit>[^/]+)/|^skills/|automatizace|workflows\.md$"),
    ("Rozhodnutí", r"^docs/decisions/"),
    ("Schůzky", r"^docs/schuzky/"),
    ("Podklady", r"^podklady/"),
    ("Stav a řízení", r"^(CLAUDE|README|AGENTS|LINKS|open-questions|LOG)\.md$|^docs/stav\.md$|^docs/"),
]
PRACE_TOPICS = [
    ("Stav a log", r"^(README|LOG|LINKS|CLAUDE)\.md$"),
    ("Ceny, smlouvy a hodiny", r"^docs/ceny|^smlouvy/|hodiny|cas"),
    ("Schůzky a přípravy", r"^docs/schuzky/|priprav"),
    ("Podklady", r"^podklady"),
    ("Varianty a výstupy", r"^varianty/|^pdf/|^microsite/"),
    ("Původní verze", r"^puvodni/"),
]
CLAUDE_TOPICS = [
    ("Pravidla a paměť", r"^(CLAUDE|README|LOG)\.md$|^memory/"),
    ("Know-how", r"^knowledge/(?P<unit>[^/]+)/|^knowledge/"),
    ("Standardy", r"^standards/"),
    ("Postupy", r"^workflows/"),
    ("Skilly a agenti", r"^\.claude/(skills|agents)/(?P<unit>[^/]+)/|^\.claude/"),
    ("Rutiny", r"^routines/"),
    ("Šablony a prompty", r"^templates/"),
]
OSOBNI_TOPICS = [
    ("Projekty", r"^50 Projekty/(?P<unit>[^/]+)/|^50 Projekty/"),
    ("Úkoly a log", r"^0[24] "),
    ("Deník, týden, inbox", r"^0[013] "),
    ("Život, lidé, zdraví, zájmy", r"^1[012] |^60 |^70 "),
    ("Systém a archiv", r"^9\d |^(CLAUDE|README)\.md$"),
]

OWN_TOPICS = [
    ("Stav a log", r"^(README|LOG|CLAUDE|AGENTS|ROADMAP|PRUBEH)\.md$"),
    ("Design", r"^design/"),
    ("Dokumentace", r"^docs/"),
]
# Repos outside the client and kuba-* layers: hub name and parent ("center" or a hub name). Unknown repos are added
# automatically with a prettified name under the center, so every repo has a cluster.
OWN_REPOS = {}  # your own repos: {"folder": ("Name", "center")}
CORE = {"kuba-claude", "osobni", "prace"}
GENERATED = {"kuba-claude-sdilene"}  # built by export-sdileni.py, not a project of its own
SKILL_HUBS = []  # (hub path, label, owner) filled by build(), written into Skilly.md
SKILLY = os.path.join("kuba-claude", "_mapa", "Skilly")
# Summary nodes: the same kind of information across repos. Topic name -> (summary node, one-line purpose).
# Every topic hub of that name links to its summary node and the node links back to all of them.
# Add a line here whenever a new cross-repo kind appears (Kuba, 1. 12. 2026: "bude dost takových uzlů").
SUMMARIES = {
    "Rozhodnutí": ("Rozhodnutí", "rozhodnutí všech projektů vedle sebe"),
    "Schůzky": ("Schůzky", "zápisy a přípravy schůzek napříč klienty"),
    "Schůzky a přípravy": ("Schůzky", "zápisy a přípravy schůzek napříč klienty"),
    "Značka a brand manuál": ("Značky a manuály", "briefy, kontext značky, manuály a brandkity všech klientů"),
    "Nabídky a zakázky": ("Nabídky a zakázky", "nabídky a zakázky napříč klienty"),
    "Ceny, smlouvy a hodiny": ("Nabídky a zakázky", "nabídky a zakázky napříč klienty"),
    "Web": ("Weby", "verze webů napříč projekty"),
    "Podklady": ("Podklady", "doslovné snímky podkladů napříč projekty"),
    "Stav a řízení": ("Stav a logy", "stav, CLAUDE.md a LOG.md každého projektu"),
    "Stav a log": ("Stav a logy", "stav, CLAUDE.md a LOG.md každého projektu"),
    "Design": ("Design a vizuály", "design složky vlastních projektů"),
}
SUMMARY_LINKS = {}  # summary node name -> [(topic hub path, label)]

# Hubs: (name, side, place, topics, parent hub, extra links)
CLIENTS = []  # (name, client repo folder, folder in the private work repo), e.g. ("Klient A", "client-a", "klient-a")
PRACE_ONLY = []  # clients without a repo: (name, folder in the private work repo)


def desc(path):
    try:
        t = open(path, encoding="utf-8").read(4000)
    except Exception:
        return ""
    m = re.search(r"^(?:tema|description|name):\s*(.+)$", t, re.M)
    if m and not m.group(1).startswith("<"):
        d = m.group(1)
    else:
        m = re.search(r"^#\s+(.+)$", t, re.M)
        d = m.group(1) if m else ""
        if not d:
            m = re.search(r"^##\s*(?:Decision|Rozhodnutí)\s*\n+(.+?)(?:\n\n|$)", t, re.M | re.S)
            if m: d = re.sub(r"\s+", " ", m.group(1))
    d = re.sub(r"[`*_\[\]]", "", d).strip()
    return (d[:110] + "…") if len(d) > 110 else d


def files(base):
    out = []
    for r, ds, fs in os.walk(base):
        ds[:] = sorted(d for d in ds if d not in SKIP and not d.startswith(".") or d == ".claude" and r == base and "kuba-claude" in base)
        ds[:] = [d for d in ds if not (d == ".claude" and "kuba-claude" not in base)]
        for f in sorted(fs):
            if f.endswith(".md"):
                out.append(os.path.relpath(os.path.join(r, f), base))
    return out


def link(path, label=None):
    p = path[:-3] if path.endswith(".md") else path
    return f"[[{p}|{label or os.path.basename(p)}]]"


FOLDER_LABELS = {"prace": "Práce", "uceni": "Učení", "nastroje": "Nástroje", "zivot": "Život"}  # folder names without diacritics


def pretty(unit):
    if unit in FOLDER_LABELS: return FOLDER_LABELS[unit]
    u = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", unit).replace("-", " ").replace("_", " ")
    return u[:1].upper() + u[1:]


def build(name, place, rules, parent=None, extra=(), clean=True, outplace=None):
    """Write <outplace or place>/_mapa/<name>.md and topic hubs. Return path of the main hub (vault-relative, no .md)."""
    base = os.path.join(ROOT, place)
    out = outplace or place
    outdir = os.path.join(ROOT, out, "_mapa")
    if clean: shutil.rmtree(outdir, ignore_errors=True)
    os.makedirs(outdir, exist_ok=True)
    topics = {}
    for rel in files(base):
        for topic, rx in rules:
            m = re.search(rx, rel)
            if m:
                unit = m.groupdict().get("unit") if m.groupdict() else None
                topics.setdefault(topic, {}).setdefault(unit, []).append(rel)
                break
        else:
            topics.setdefault("Ostatní", {}).setdefault(None, []).append(rel)
    hub = os.path.join(out, "_mapa", name)
    lines = [f"# {name}", "", NOTE, ""]
    if parent:
        lines += [f"Patří pod: {link(parent, os.path.basename(parent))}", ""]
    st = os.path.join(base, "docs", "stav.md")
    if os.path.exists(st):
        lines.append(f"- Stav projektu: {link(os.path.join(place, 'docs/stav.md'), 'docs/stav.md')}: {desc(st)}")
    for wd in sorted(d for d in os.listdir(base) if re.match(r"web-v\d+$", d) and os.path.isdir(os.path.join(base, d))):
        if os.path.exists(os.path.join(base, wd, "index.html")):
            lines.append(f"- Web {wd}: `{place}/{wd}/index.html`")
    cm = os.path.join(base, "CLAUDE.md")
    if os.path.exists(cm):
        for l in open(cm, encoding="utf-8"):
            if re.match(r"- (Client|Scope|Current phase|Next step):", l):
                lines.append(l.rstrip())
        lines.append("")
    for e in extra:
        lines.append(f"- {e}")
    if extra:
        lines.append("")
    order = [t for t, _ in rules] + ["Ostatní"]
    for topic in order:
        if topic not in topics:
            continue
        units = topics[topic]
        # specific part first, the shared parent after it (Kuba, 1. 12. 2026): "Rozhodnutí (studio interiérů)", not "studio interiérů, rozhodnutí"
        short = "systém" if name == "Systém a know-how" else name
        tname = f"{topic} ({short})"
        tpath = os.path.join(out, "_mapa", tname)
        n = sum(len(v) for v in units.values())
        lines.append(f"- {link(tpath, topic)} ({n})")
        tl = [f"# {tname}", "", NOTE, "", f"Patří pod: {link(hub, name)}", ""]
        if topic in ("Skilly a agenti", "AI, skill a automatizace"):
            tl += [f"Všechny skilly: {link(SKILLY, 'Skilly')}", ""]
        if topic in SUMMARIES:
            sname = SUMMARIES[topic][0]
            SUMMARY_LINKS.setdefault(sname, []).append((tpath, name))
            tl += [f"Souhrn napříč repy: {link(os.path.join('kuba-claude', '_mapa', sname), sname)}", ""]
        for unit in [None] + sorted(u for u in units if u):
            if unit is None:
                for rel in units.get(None, []):
                    tl.append(f"- {link(os.path.join(place, rel), rel)}: {desc(os.path.join(base, rel))}")
                continue
            is_skill = any(r.startswith((".claude/skills/", "skills/")) for r in units[unit])
            ulabel = unit if is_skill else pretty(unit)
            ureadme = next((r for r in units[unit] if r.lower().endswith("readme.md")), None)
            if ureadme:
                h = desc(os.path.join(base, ureadme))
                if h and not is_skill: ulabel = re.sub(r" +", " ", re.sub(r"[/\\]", " ", h.split(":")[0]))[:60].strip()
            uname = f"{ulabel} (skill)" if is_skill and short == "systém" else f"{ulabel} (skill {short})" if is_skill else f"{ulabel} ({short})"
            upath = os.path.join(out, "_mapa", uname)
            tl.append(f"- {link(upath, ulabel)} ({len(units[unit])})")
            ul = [f"# {uname}", "", NOTE, "", f"Patří pod: {link(tpath, topic)}", ""]
            if is_skill:
                SKILL_HUBS.append((upath, unit, name))
                ul += [f"Všechny skilly: {link(SKILLY, 'Skilly')}", ""]
            for rel in units[unit]:
                ul.append(f"- {link(os.path.join(place, rel), rel)}: {desc(os.path.join(base, rel))}")
            open(os.path.join(ROOT, upath + ".md"), "w", encoding="utf-8").write("\n".join(ul) + "\n")
        open(os.path.join(ROOT, tpath + ".md"), "w", encoding="utf-8").write("\n".join(tl) + "\n")
    open(os.path.join(ROOT, hub + ".md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return hub


def client_line(hub):
    repo = os.path.join(ROOT, hub.split("/_mapa/")[0])
    cm = os.path.join(repo, "CLAUDE.md")
    if not os.path.exists(cm):
        return ""
    t = open(cm, encoding="utf-8").read()
    m = re.search(r"^- (?:Client|Klient):\s*(.+)$", t, re.M)
    return (": " + re.sub(r"\[[^\]]*\]", "", m.group(1)).strip()[:90]) if m else ""


def group_of(repo):
    """Repos sharing a name prefix (client-*, kuba-*, game-*) hang under one group node."""
    return re.split(r"[-_]", repo, 1)[0]


GROUP_NAMES = {"client": "Klienti", "kuba": "Kuba"}  # prefix -> group node name; others: "<Prefix> repa"


def present(repo):
    return os.path.isdir(os.path.join(ROOT, repo, ".git"))


def main():
    expected = sorted(CORE | {r for _, r, _ in CLIENTS})
    missing = [r for r in expected if not present(r)]
    # lines "- Repo: ..." that the full run appends to a parent hub; a partial run rebuilds the hub without them
    kept = {}
    if missing:
        for r, _, fs in os.walk(ROOT):
            if r.endswith("_mapa"):
                for f in fs:
                    fp = os.path.join(r, f)
                    rl = [l for l in open(fp, encoding="utf-8").read().splitlines() if l.startswith("- Repo: ")]
                    if rl: kept[fp] = rl
    center = os.path.join("kuba-claude", "_mapa", "Kuba × Claude")
    gpath = lambda g: os.path.join("kuba-claude", "_mapa", GROUP_NAMES.get(g, g.capitalize() + " repa"))
    klienti, kuba = gpath("client"), gpath("kuba")
    groups = {}  # group node path -> [hub paths]
    client_hubs, own_hubs = [], []
    for name, repo, prace in CLIENTS:
        if present(repo):
            h = build(name, repo, CLIENT_TOPICS, parent=klienti)
            client_hubs.append(h)
            if present("prace") and os.path.isdir(os.path.join(ROOT, "prace", prace)):
                build(f"{name} interní", os.path.join("prace", prace), PRACE_TOPICS, parent=h)
    for name, prace in PRACE_ONLY:
        if present("prace") and os.path.isdir(os.path.join(ROOT, "prace", prace)):
            client_hubs.append(build(name, os.path.join("prace", prace), PRACE_TOPICS, parent=klienti))
    if present("osobni"):
        own_hubs.append(build("Kuba osobní", "osobni", OSOBNI_TOPICS, parent=kuba))
    if missing:
        for fp, rl in kept.items():
            if os.path.exists(fp):
                t = open(fp, encoding="utf-8").read()
                add = [l for l in rl if l not in t]
                if add: open(fp, "a", encoding="utf-8").write("\n".join(add) + "\n")
        return partial(missing)
    # prace root: only its own top-level files, client folders have their hubs
    pr = os.path.join("prace", "_mapa")
    shutil.rmtree(os.path.join(ROOT, pr), ignore_errors=True); os.makedirs(os.path.join(ROOT, pr))
    pl = ["# Kuba práce", "", NOTE, "", f"Patří pod: {link(kuba, 'Kuba')}", "",
          "Interní zákulisí ke klientům (klient ho nevidí). Složky klientů mají vlastní rozcestníky „<klient> interní“.", ""]
    for name, repo, prace in CLIENTS:
        ih = os.path.join("prace", prace, "_mapa", f"{name} interní")
        if os.path.exists(os.path.join(ROOT, ih + ".md")):
            pl.append(f"- {link(ih, name + ' interní')}")
    pl.append("")
    for f in sorted(os.listdir(os.path.join(ROOT, "prace"))):
        if f.endswith(".md"):
            pl.append(f"- {link(os.path.join('prace', f), f)}: {desc(os.path.join(ROOT, 'prace', f))}")
    open(os.path.join(ROOT, pr, "Kuba práce.md"), "w", encoding="utf-8").write("\n".join(pl) + "\n")
    own_hubs.append(os.path.join(pr, "Kuba práce"))
    # center = kuba-claude hub with the two sides
    shutil.rmtree(os.path.join(ROOT, "kuba-claude", "_mapa"), ignore_errors=True)
    sysh = build("Systém a know-how", "kuba-claude", CLAUDE_TOPICS, parent=kuba, clean=False)
    os.makedirs(os.path.join(ROOT, "kuba-claude", "_mapa"), exist_ok=True)
    groups[klienti] = [(h, "") for h in client_hubs]  # no client descriptions here: kuba-claude is shared (NDA clients)
    groups[kuba] = [(sysh, ": pravidla, know-how, skilly, postupy, šablony, rutiny")] + [(h, "") for h in own_hubs]
    cl = ["# Kuba × Claude", "", NOTE, "", "Střed celého gitu. Repa se stejným začátkem názvu visí pod jedním uzlem (client-* pod Klienty, kuba-* pod Kubou).", ""]
    # every other repo gets a cluster, hubs written into kuba-claude/_mapa (public repos stay untouched)
    by_name = {os.path.basename(h): h for h in client_hubs + own_hubs}
    repo_hubs = []
    known = CORE | GENERATED | {r for _, r, _ in CLIENTS}
    for d in sorted(os.listdir(ROOT)):
        if d in known or not os.path.isdir(os.path.join(ROOT, d, ".git")):
            continue
        rname, par = OWN_REPOS.get(d, (pretty(d), "center"))
        same = [x for x in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT, x, ".git")) and x not in known and group_of(x) == group_of(d)]
        gp = gpath(group_of(d)) if len(same) > 1 else center
        ph = by_name.get(par, gp)
        h = build(rname, d, OWN_TOPICS, parent=ph, clean=False, outplace="kuba-claude",
                  extra=[f"Repo `<github-ucet>/{d}`, složka `{d}/`"])
        if ph == center:
            repo_hubs.append(h)
        elif ph == gp:
            groups.setdefault(gp, []).append((h, ""))
        else:
            with open(os.path.join(ROOT, ph + ".md"), "a", encoding="utf-8") as f:
                f.write(f"- Repo: {link(h, rname)}\n")
    # summary node: all skills, Kuba's and clients'
    sl = ["# Skilly", "", NOTE, "", f"Patří pod: {link(center, 'Kuba × Claude')}", "",
          "Souhrnný uzel: každý skill, Kubův i klientský. Klientský skill visí zároveň na svém klientovi.", "", "## Kubovy (kuba-claude)"]
    sl += [f"- {link(h, u)}" for h, u, o in sorted(SKILL_HUBS) if o == "Systém a know-how"]
    sl += ["", "## Klientské"] + [f"- {link(h, u)}: {o}" for h, u, o in sorted(SKILL_HUBS) if o != "Systém a know-how"]
    open(os.path.join(ROOT, SKILLY + ".md"), "w", encoding="utf-8").write("\n".join(sl) + "\n")
    # group nodes: one per shared name prefix, linked from the center
    cl.append("## Skupiny rep")
    for gp_, members in groups.items():
        gname = os.path.basename(gp_)
        body = ["# " + gname, "", NOTE, "", f"Patří pod: {link(center, 'Kuba × Claude')}", ""] + [f"- {link(h, os.path.basename(h))}{d}" for h, d in members]
        open(os.path.join(ROOT, gp_ + ".md"), "w", encoding="utf-8").write("\n".join(body) + "\n")
        cl.append(f"- {link(gp_, gname)} ({len(members)})")
    cl += ["", "## Samostatná repa"] + [f"- {link(h, os.path.basename(h))}" for h in repo_hubs]
    cl += ["", "## Souhrny", f"- {link(SKILLY, 'Skilly')}: všechny skilly na jednom místě, Kubovy i klientské"]
    purpose = {v[0]: v[1] for v in SUMMARIES.values()}
    for sname in sorted(SUMMARY_LINKS):
        if len(SUMMARY_LINKS[sname]) < 2:  # a summary of one repo is just a duplicate edge: drop its back-link
            for h, _ in SUMMARY_LINKS[sname]:
                fp = os.path.join(ROOT, h + ".md")
                t = open(fp, encoding="utf-8").read().replace(f"Souhrn napříč repy: {link(os.path.join('kuba-claude', '_mapa', sname), sname)}\n\n", "")
                open(fp, "w", encoding="utf-8").write(t)
            continue
        spath = os.path.join("kuba-claude", "_mapa", sname)
        body = ["# " + sname, "", NOTE, "", f"Patří pod: {link(center, 'Kuba × Claude')}", "",
                f"Souhrnný uzel: {purpose[sname]}.", ""] + [f"- {link(h, lab)}" for h, lab in sorted(SUMMARY_LINKS[sname], key=lambda x: x[1])]
        open(os.path.join(ROOT, spath + ".md"), "w", encoding="utf-8").write("\n".join(body) + "\n")
        cl.append(f"- {link(spath, sname)}: {purpose[sname]}")
    open(os.path.join(ROOT, center + ".md"), "w", encoding="utf-8").write("\n".join(cl) + "\n")
    n = sum(len([f for f in fs if f.endswith(".md")]) for r, _, fs in os.walk(ROOT) if r.endswith("_mapa"))
    print(f"rozcestníky: {n} souborů, střed {center}.md")


def partial(missing):
    """Rewrite only kuba-claude's own hubs; keep center, groups, summaries and client skills as they are."""
    mdir = os.path.join(ROOT, "kuba-claude", "_mapa")
    os.makedirs(mdir, exist_ok=True)
    for f in os.listdir(mdir):
        if f.startswith("Systém a know-how"):
            os.remove(os.path.join(mdir, f))
    build("Systém a know-how", "kuba-claude", CLAUDE_TOPICS, parent=os.path.join("kuba-claude", "_mapa", "Kuba"), clean=False)
    sk = os.path.join(ROOT, SKILLY + ".md")
    old = open(sk, encoding="utf-8").read() if os.path.exists(sk) else ""
    klientske = old.split("## Klientské", 1)[1].strip("\n").splitlines() if "## Klientské" in old else []
    sl = ["# Skilly", "", NOTE, "", f"Patří pod: {link(os.path.join('kuba-claude', '_mapa', 'Kuba × Claude'), 'Kuba × Claude')}", "",
          "Souhrnný uzel: každý skill, Kubův i klientský. Klientský skill visí zároveň na svém klientovi.", "", "## Kubovy (kuba-claude)"]
    sl += [f"- {link(h, u)}" for h, u, o in sorted(SKILL_HUBS) if o == "Systém a know-how"]
    sl += ["", "## Klientské"] + klientske
    open(sk, "w", encoding="utf-8").write("\n".join(sl) + "\n")
    print(f"rozcestníky: neúplný workspace (chybí {', '.join(missing)}), přepsány jen huby naklonovaných rep; střed, skupiny a souhrny beze změny")


main()
