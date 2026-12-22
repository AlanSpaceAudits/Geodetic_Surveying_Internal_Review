"""Builds Survey_Measurements_and_Corrections.html: for every transcribed survey, what was measured, each step from the
instrument readings to the printed angle, the assumptions, the stated precision, how the excess was computed, and the
radius the angles give at each stage. Source: theorema-egregium raw_excess/data.js (steps, assumptions, errors, fits,
each with its quote and page shot). Usage: python3 build/build_corrections.py"""
import html, json, re, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
RAWD = pathlib.Path.home() / "claude/theorema-egregium/raw_excess"
IMG = R / "sim/img"
REPL = [(r"\bangles_observed_deg\b", "the observed angles"), (r"\bangles_printed\b", "the printed angles"),
        (r"\bsum_minus_180_arcsec\b", "the angle sum minus 180°"), (r"\bclosure_arcsec\b", "the closing error"),
        (r"\bexcess_printed_arcsec\b", "the printed excess"), (r"\bsides_m\b", "the side lengths"),
        (r"\bcurvature_fit_output\b", "the fit"), (r"\brho_m\b", "ρm"), (r"\brho_n\b", "ρn"),
        (r"\s*\(CALC[^)]*\)", ""), (r"\bCALC check\b", "check"), (r"\bCALC:\s*", ""), (r";?\s*\bCALC\b", ""),
        (r"\s*\{[A-Z0-9]+\}", "")]
def clean(t):
    for a, b in REPL:
        t = re.sub(a, b, t)
    return t
E = lambda t: html.escape(clean(str(t)))
DATA = json.loads(subprocess.run(
    ["node", "-e", f"global.window={{}};eval(require('fs').readFileSync('{RAWD}/data.js','utf8'));process.stdout.write(JSON.stringify(window.DATA))"],
    capture_output=True, text=True, check=True).stdout)

cites, refs, jobs = {}, [], []

def asset(rel, sid):
    if not rel:
        return None
    src = RAWD / rel
    if not src.exists():
        return None
    dst = IMG / sid / (src.stem + ".webp")
    if not dst.exists():
        jobs.append((src, dst))
    return f"sim/img/{sid}/{dst.name}"

def ref_no(apa):
    if apa not in refs:
        refs.append(apa)
    return refs.index(apa) + 1

def cite(sid, item, why):
    """citation bracket for one item with a page shot"""
    img = asset(item.get("img"), sid)
    if not img:
        return f" ({E(item['source'])})" if item.get("source") else ""
    cid = f"c{len(cites)}"
    n = ref_no(item.get("apa") or item.get("source") or sid)
    label = re.sub(r"^.*?\(\d{4}[a-z]?\),?\s*", "", item.get("source") or "") or "page"
    cites[cid] = dict(src=n, label=label, pages=[dict(page=label, scan="", img=img, boxes=[item["box"]] if item.get("box") else [], why=why)])
    return f' [<a class="ct" data-c="{cid}">{n}, {E(label)}</a>]'

def para(x):
    return x.get("text") if isinstance(x, dict) else x

ARCS = pathlib.Path.home() / "claude/gauss_egregium/project_sources/arcs_parallel"

def pe_val(t):
    m = re.search(r"[±+]/?-?\s*([0-9]*\.?[0-9]+)", (t or "").replace("\"", "").replace("″", ""))
    try:
        return float(m.group(1)) if m else None
    except ValueError:
        return None

def stations_html(sid):
    f = ARCS / sid / "observations.json"
    if not f.exists():
        return ""
    st = json.load(open(f)).get("stations") or []
    if not st:
        return ""
    rows, pes = [], []
    for x in st:
        dirs = x.get("directions") or []
        tg = sorted({str(d.get("to") or " / ".join(str(y) for y in d.get("between") or [] if y)) for d in dirs} - {"", "None"})
        ser = [d.get("series") for d in dirs if isinstance(d.get("series"), (int, float))]
        rd = next((d.get("readings") for d in dirs if d.get("readings")), "")
        pe = x.get("probable_error") or next((d.get("probable_error") for d in dirs if d.get("probable_error")), "")
        v = pe_val(pe)
        if v is not None and v < 20:
            pes.append((x["name"], v))
        rows.append(f"<tr><td>{E(x['name'])}</td><td>{E(x.get('occupied') or '')}</td><td>{E(x.get('observers') or '')}</td>"
                    f"<td>{E(x.get('instrument') or '')}</td><td>{len(tg)}<div class='sub'>{E(', '.join(tg))}</div></td>"
                    f"<td>{sum(ser) if ser else ''}</td><td>{E(rd[:140] + ('…' if len(rd) > 140 else ''))}</td><td>{E(pe)}</td></tr>")
    out = ["<h3>Stations</h3><div class='tw'><table class='t stage st'><tr><th>Station</th><th>Occupied</th><th>Observers</th><th>Instrument</th>"
           "<th>Stations sighted</th><th>Series</th><th>Readings</th><th>Probable error</th></tr>" + "".join(rows) + "</table></div>"]
    if len(pes) > 1:
        W, rh, L = 860, 18, 230
        H = 30 + rh * len(pes); mx = max(v for _, v in pes) or 1
        X = lambda v: v / mx * (W - L - 60)
        g = [f'<svg viewBox="0 0 {W} {H}" class="ch" role="img" aria-label="probable error per station">',
             f'<text x="{L}" y="14" class="ax">probable error of one observation at each station, ″ (as printed)</text>']
        for i, (n, v) in enumerate(pes):
            y = 22 + i * rh
            g.append(f'<text x="{L-8}" y="{y+11}" class="lb" text-anchor="end">{E(n[:32])}</text><g><title>{E(n)}: ±{v}″</title>'
                     f'<rect x="{L}" y="{y}" width="{max(X(v),1):.1f}" height="13" rx="2" fill="{BLUE}"/></g>'
                     f'<text x="{L+max(X(v),1)+5:.1f}" y="{y+11}" class="ax">±{v:g}″</text>')
        g.append("</svg>")
        out.append("".join(g))
    return "".join(out)

def fitrow(name, f, note):
    if not f:
        return ""
    return (f"<tr><td>{name}</td><td>{f['R']:,.0f} ± {f['sR']:,.0f} km</td><td>{f['rms']:.3f}″</td><td>{note}</td></tr>")

BLUE, ORANGE, AQUA, GREY, INK = "#257de0", "#f47230", "#00b894", "#9aa3ad", "#5b6573"

def fitk(pts):
    a = [p[0] for p in pts]; e = [p[1] for p in pts]
    saa = sum(x * x for x in a)
    if len(pts) < 2 or not saa:
        return None
    k = sum(x * y for x, y in zip(a, e)) / saa
    res = [y - k * x for x, y in zip(a, e)]
    sk = (sum(r * r for r in res) / (len(pts) - 1) / saa) ** .5
    Rk = (206264.806 / k) ** .5 if k > 0 else float("nan")
    return dict(k=k, R=Rk, sR=Rk * sk / (2 * k) if k > 0 else float("nan"), rms=(sum(r * r for r in res) / len(res)) ** .5, n=len(pts))

def scatter(rows, f, title):
    """observed (blue) and computed (orange) excess against area, fit line, R = 6,371 km reference"""
    W, H, L, B = 760, 300, 56, 42
    mx = max(r["area"] for r in rows) / 1e6 or 1
    ys = [r["raw"] for r in rows] + [r["se"] for r in rows if r.get("se") is not None]
    lo, hi = min(0, min(ys)), max(ys) or 1
    X = lambda a: L + a / mx * (W - L - 14); Y = lambda v: H - B - (v - lo) / (hi - lo) * (H - B - 14)
    g = [f'<svg viewBox="0 0 {W} {H}" class="ch" role="img" aria-label="{E(title)}">',
         f'<line x1="{L}" y1="{Y(0):.1f}" x2="{W-14}" y2="{Y(0):.1f}" stroke="#d9dee5"/><line x1="{L}" y1="14" x2="{L}" y2="{H-B}" stroke="#d9dee5"/>',
         f'<text x="{(W+L)/2}" y="{H-8}" class="ax" text-anchor="middle">triangle area, km² (0 to {mx:,.0f})</text>',
         f'<text x="14" y="{(H-B)/2}" class="ax" text-anchor="middle" transform="rotate(-90 14 {(H-B)/2})">excess, ″</text>']
    for v in (lo, (lo + hi) / 2, hi):
        g.append(f'<text x="{L-6}" y="{Y(v)+4:.1f}" class="ax" text-anchor="end">{v:.1f}</text>')
    kr = 206264.806 / 6371 ** 2
    g.append(f'<line x1="{X(0)}" y1="{Y(0):.1f}" x2="{X(mx):.1f}" y2="{Y(kr*mx):.1f}" stroke="{GREY}" stroke-width="2" stroke-dasharray="5 4"/>')
    if f:
        g.append(f'<line x1="{X(0)}" y1="{Y(0):.1f}" x2="{X(mx):.1f}" y2="{Y(f["k"]*mx):.1f}" stroke="{BLUE}" stroke-width="2"/>')
    for r in rows:
        a = r["area"] / 1e6; nm = E(", ".join(r["v"]))
        if r.get("se") is not None:
            g.append(f'<circle cx="{X(a):.1f}" cy="{Y(r["se"]):.1f}" r="3" fill="{ORANGE}" stroke="#fff" stroke-width="1"><title>{nm}: computed {r["se"]:.3f}″, area {a:,.0f} km²</title></circle>')
    for r in rows:
        a = r["area"] / 1e6; nm = E(", ".join(r["v"]))
        g.append(f'<circle cx="{X(a):.1f}" cy="{Y(r["raw"]):.1f}" r="4" fill="{BLUE}" stroke="#fff" stroke-width="1.5"><title>{nm}: observed {r["raw"]:.3f}″, computed {r["se"] if r.get("se") is not None else "–"}″, area {a:,.0f} km²</title></circle>')
    g.append("</svg>")
    return "".join(g)

def tribars(rows):
    rows = sorted(rows, key=lambda r: r["area"])
    W, H, L, B = 760, 240, 56, 30
    n = len(rows); bw = (W - L - 14) / n
    ys = [r["raw"] for r in rows] + [r["se"] for r in rows if r.get("se") is not None]
    lo, hi = min(0, min(ys)), max(ys) or 1
    Y = lambda v: H - B - (v - lo) / (hi - lo) * (H - B - 12)
    g = [f'<svg viewBox="0 0 {W} {H}" class="ch" role="img" aria-label="observed excess per triangle">',
         f'<line x1="{L}" y1="{Y(0):.1f}" x2="{W-14}" y2="{Y(0):.1f}" stroke="#9aa3ad"/>',
         f'<text x="{(W+L)/2}" y="{H-8}" class="ax" text-anchor="middle">triangles, by area ({rows[0]["area"]/1e6:,.0f} to {rows[-1]["area"]/1e6:,.0f} km²)</text>',
         f'<text x="{L-6}" y="{Y(hi)+4:.1f}" class="ax" text-anchor="end">{hi:.1f}″</text><text x="{L-6}" y="{Y(0)+4:.1f}" class="ax" text-anchor="end">0</text>']
    gap = 1 if bw > 3 else 0
    for i, r in enumerate(rows):
        x = L + i * bw; y0, y1 = sorted((Y(0), Y(r["raw"])))
        tip = f'{E(", ".join(r["v"]))}: observed {r["raw"]:.3f}″, computed {"–" if r.get("se") is None else format(r["se"], ".3f")}″, area {r["area"]/1e6:,.0f} km²'
        g.append(f'<g><title>{tip}</title><rect x="{x:.2f}" y="{y0:.1f}" width="{max(bw-gap, .6):.2f}" height="{max(y1-y0, .8):.1f}" rx="{min(2, bw/3):.1f}" fill="{BLUE}"/>')
        if r.get("se") is not None:
            g.append(f'<rect x="{x:.2f}" y="{Y(r["se"])-1:.1f}" width="{max(bw-gap, .6):.2f}" height="2" fill="{ORANGE}"/>')
        g.append("</g>")
    g.append("</svg>")
    return "".join(g)

def groupbars(S):
    """per survey: mean observed excess, mean |figure adjustment|, mean |sea-level reduction|"""
    S = [x for x in S if x["nu"]]
    W, rh, L, bh = 860, 40, 380, 10
    H = 52 + rh * len(S)
    mx = max(x["mex"] for x in S) or 1
    X = lambda v: (v / mx) * (W - L - 70)
    g = [f'<svg viewBox="0 0 {W} {H}" class="ch" role="img" aria-label="mean excess and mean corrections per survey">']
    for k, (c, t) in enumerate(((BLUE, "mean observed excess"), (ORANGE, "mean size of the figure adjustment"), (AQUA, "mean sea-level reduction"))):
        g.append(f'<rect x="{20 + k*250}" y="10" width="12" height="10" rx="2" fill="{c}"/><text x="{38 + k*250}" y="19" class="ax">{t}</text>')
    for i, x in enumerate(S):
        y = 38 + i * rh
        g.append(f'<text x="{L-10}" y="{y+14}" class="lb" text-anchor="end">{E(short(x["title"]))}</text>')
        bars = [(x["mex"], BLUE, "mean observed excess"), (x["mfa"] if x["hasfa"] else None, ORANGE, "mean size of the figure adjustment")]
        if x["msl"]:
            bars.append((x["msl"], AQUA, "mean sea-level reduction"))
        for j, (v, c, nm) in enumerate(bars):
            yy = y + j * (bh + 1)
            if v is None:
                g.append(f'<text x="{L+4}" y="{yy+bh-1}" class="ax">no computed excess printed</text>'); continue
            g.append(f'<g><title>{E(x["title"])}: {nm} {v:.3f}″</title><rect x="{L}" y="{yy}" width="{max(X(v), 1):.1f}" height="{bh}" rx="2" fill="{c}"/></g>'
                     f'<text x="{L + max(X(v), 1) + 5:.1f}" y="{yy+bh-1}" class="ax">{v:.2f}″</text>')
    g.append("</svg>")
    return "".join(g)

def countbars(S):
    W, rh, L = 860, 22, 380
    H = 40 + rh * len(S)
    mx = max(x["nu"] + x["nn"] for x in S) or 1
    X = lambda v: v / mx * (W - L - 70)
    g = [f'<svg viewBox="0 0 {W} {H}" class="ch" role="img" aria-label="triangles used and not used">',
         f'<rect x="{L}" y="8" width="12" height="10" rx="2" fill="{BLUE}"/><text x="{L+18}" y="17" class="ax">used: observed sum, three measured angles</text>',
         f'<rect x="{L+280}" y="8" width="12" height="10" rx="2" fill="{GREY}"/><text x="{L+298}" y="17" class="ax">not used</text>']
    for i, x in enumerate(S):
        y = 30 + i * rh
        g.append(f'<text x="{L-10}" y="{y+11}" class="lb" text-anchor="end">{E(short(x["title"]))}</text>')
        g.append(f'<g><title>{E(x["title"])}: {x["nu"]} used</title><rect x="{L}" y="{y}" width="{max(X(x["nu"]),1):.1f}" height="14" rx="2" fill="{BLUE}"/></g>')
        if x["nn"]:
            g.append(f'<g><title>{E(x["title"])}: {x["nn"]} not used</title><rect x="{L + X(x["nu"]) + 2:.1f}" y="{y}" width="{X(x["nn"]):.1f}" height="14" rx="2" fill="{GREY}"/></g>')
        g.append(f'<text x="{L + X(x["nu"]+x["nn"]) + 8:.1f}" y="{y+11}" class="ax">{x["nu"]} / {x["nu"]+x["nn"]}</text>')
    g.append("</svg>")
    return "".join(g)

def residuals(rows):
    W, H, L, B = 760, 200, 56, 36
    rs = [(r["area"] / 1e6, r["raw"] - r["se"], r) for r in rows if r.get("se") is not None]
    if not rs:
        return ""
    mx = max(x for x, _, _ in rs) or 1; m = max(abs(y) for _, y, _ in rs) or 1
    X = lambda a: L + a / mx * (W - L - 14); Y = lambda v: (H - B) / 2 + 7 - v / m * ((H - B) / 2 - 7)
    g = [f'<svg viewBox="0 0 {W} {H}" class="ch" role="img" aria-label="observed minus computed excess">',
         f'<line x1="{L}" y1="{Y(0):.1f}" x2="{W-14}" y2="{Y(0):.1f}" stroke="{GREY}" stroke-width="1.5"/>',
         f'<text x="{(W+L)/2}" y="{H-8}" class="ax" text-anchor="middle">triangle area, km²</text>',
         f'<text x="14" y="{(H-B)/2}" class="ax" text-anchor="middle" transform="rotate(-90 14 {(H-B)/2})">observed − computed, ″</text>',
         f'<text x="{L-6}" y="{Y(m)+4:.1f}" class="ax" text-anchor="end">+{m:.1f}</text><text x="{L-6}" y="{Y(-m)+4:.1f}" class="ax" text-anchor="end">−{m:.1f}</text>']
    for a, y, r in rs:
        g.append(f'<circle cx="{X(a):.1f}" cy="{Y(y):.1f}" r="4" fill="{BLUE}" stroke="#fff" stroke-width="1.5"><title>{E(", ".join(r["v"]))}: {y:+.3f}″</title></circle>')
    g.append("</svg>")
    return "".join(g)

SUMMARY = []
secs, toc = [], []
for d in DATA:
    sid = d["id"]
    if sid == "us39n_colorado_raw":
        continue
    toc.append(f'<li><a href="#{sid}">{E(d["title"])}</a></li>')
    b = [f'<section id="{sid}"><h2>{E(d["title"])}</h2><div class="sub">{E(d.get("years") or "")} · {E(d.get("region") or "")}</div>',
         ]
    rows = d.get("rows") or []
    used = [r for r in rows if r.get("use") and r.get("raw") is not None and r.get("area")]
    fo = fitk([(r["area"] / 1e6, r["raw"]) for r in used])
    fc = fitk([(r["area"] / 1e6, r["se"]) for r in used if r.get("se") is not None])
    sides = sorted(x / 1000 for r in rows for x in (r.get("sides") or []) if isinstance(x, (int, float)))
    diffs = [r["raw"] - r["se"] for r in used if r.get("se") is not None]
    slv = [abs(r["obs"] - r["raw"]) for r in used if r.get("obs") is not None and abs(r["obs"] - r["raw"]) > 1e-9]
    fav = [abs(r["se"] - (r["obs"] if slv and r.get("obs") is not None else r["raw"])) for r in used if r.get("se") is not None]
    SUMMARY.append(dict(mex=sum(r["raw"] for r in used) / len(used) if used else 0, mfa=sum(fav) / len(fav) if fav else 0,
                        msl=sum(slv) / len(slv) if slv else 0, hasfa=bool(fav), nu=len(used), nn=len(rows) - len(used),
                        sid=sid, title=d["title"], years=d.get("years") or "", n=len(used), N=len(rows), fo=fo, fc=fc,
                        rms=fo and fo["rms"], dm=sum(diffs) / len(diffs) if diffs else None,
                        ex=(min(r["raw"] for r in used), max(r["raw"] for r in used)) if used else None))
    if used:
        b.append("<h3>Excess against area</h3><p class='sub'>Blue: observed (measured angles − 180°). Orange: computed. Blue line: fit. Grey dashed: R = 6,371 km.</p>")
        b.append(scatter(used, fo, d["title"]))
        b.append(f"<p class='sub'>Observed: {fo['R']:,.0f} ± {fo['sR']:,.0f} km, rms {fo['rms']:.2f}″, {fo['n']} triangles."
                 + (f" Computed: {fc['R']:,.0f} km." if fc else "") + "</p>" if fo else "")
        b.append("<h3>Each triangle, by area</h3><p class='sub'>Bar: observed excess. Orange tick: computed excess.</p>" + tribars(used))
        b.append("<h3>Observed − computed</h3>" + residuals(used))
        sl = any(r.get("obs") is not None and r.get("raw") is not None and abs(r["obs"] - r["raw"]) > 1e-9 for r in rows)
        def stage(r):
            ang = r.get("ang") or []
            angs = "<br>".join(f"{E(v)}: <span class='nw'>{E(a_)}</span>" for v, a_ in zip(r["v"], ang)) if ang else ", ".join(E(v) for v in r["v"])
            raw, obs, se = r.get("raw"), r.get("obs"), r.get("se")
            after = obs if (sl and obs is not None) else raw
            f3 = lambda x: "" if x is None else format(x, ".3f")
            fs = lambda x: "–" if x is None or abs(x) < 5e-4 else format(x, "+.3f")
            cells = [E(r.get("id") or ""), angs, f"{(r.get('area') or 0)/1e6:,.0f}", f3(raw)]
            if sl:
                cells.append(fs(None if obs is None or raw is None else obs - raw))
            cells += [fs(None if se is None or after is None else se - after), f3(se),
                      "" if r.get("use") else E(r.get("why") or "not used"), E(r.get("page") or "")]
            return "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
        head = ("<tr><th>No.</th><th>Measured angles, as printed</th><th>Area km²</th>"
                + ("<th>Station results only</th><th>Sea-level reduction</th>" if sl else "<th>Observed sum − 180°</th>")
                + "<th>Figure adjustment</th><th>Final = computed excess</th><th>Not used because</th><th>Page</th></tr>")
        b.append("<h3>Every triangle, stage by stage</h3><p class='sub'>Triangle sum − 180° at each stage, seconds of arc.</p><div class='tw'><table class='t stage'>" + head + "".join(stage(r) for r in rows) + "</table></div>")
    b.append(stations_html(sid))
    b.append("</section>")
    secs.append("\n".join(b))

# stage-by-stage numbers worked through in this project (sources and pages in review.html)
rows = []
for l in open(R / "analysis/sp4_colorado_utah_raw_closures.txt"):
    m = re.match(r"(\d+) \| (.+?) \| ([\d,]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|", l)
    if m:
        rows.append(m.groups())
co = "".join(f"<tr><td>{a}</td><td>{E(b.replace(' - ', ', '))}</td><td>{c}</td><td>{float(d_):.3f}</td><td>{float(e)-float(d_):+.3f}</td>"
             f"<td>{float(f)-float(e):+.3f}</td><td>{float(f):.3f}</td></tr>" for a, b, c, d_, e, f in rows)
toc.append('<li><a href="#stages">Two surveys, stage by stage</a></li>')
secs.append(f"""<section id="stages"><h2>Two surveys, stage by stage</h2>
<h3>U.S. 39th parallel, Colorado and Utah (Schott, 1900)</h3>
<p>Raw readings: each direction is the mean of many series, each series two pointings (telescope direct and reversed) read at
three microscopes. The report prints the readings of 2 of the 152 series at Mount Helena as an example; the rest are in the
field records. Each station's directions come from a least-squares adjustment of all its series with equal weight. From there,
each triangle sum minus 180° at each stage, in seconds of arc:</p>
<table class="t"><tr><th>No.</th><th>Triangle</th><th>Area km²</th><th>Station results only</th><th>Sea-level reduction</th>
<th>Figure adjustment</th><th>Final = computed excess</th></tr>{co}</table>
<p>The station results alone give R = 6,372 ± 22 km; after the sea-level reduction, 6,371 ± 23 km. The figure adjustment then
makes each sum equal the computed excess. Sources and pages: <a href="review.html#effects">review, section 11</a>.</p>
<h3>Spain-Algeria junction, 1879 (Ibáñez and Perrier, 1886)</h3>
<p>Raw readings: every series at every station is printed with date, hour, circle position and the reading on each light;
each direction is eight micrometer pointings, made at night on electric projectors. Each triangle sum minus 180°:</p>
<table class="t"><tr><th>Triangle</th><th>Station directions, before reduction to centre</th><th>After reduction to centre</th>
<th>After the quadrilateral adjustment</th></tr>
<tr><td>Filhaoussen, Tetica, Mulhacén</td><td>64.275</td><td>54.426</td><td>54.165</td></tr>
<tr><td>M'Sabiha, Mulhacén, Filhaoussen</td><td>87.124</td><td>70.030</td><td>70.744</td></tr>
<tr><td>M'Sabiha, Tetica, Mulhacén</td><td>47.413</td><td>45.424</td><td>43.497</td></tr>
<tr><td>Filhaoussen, M'Sabiha, Tetica</td><td>70.262</td><td>61.028</td><td>60.076</td></tr>
<tr><td>Quadrilateral, four corners</td><td>134.537</td><td>115.454</td><td>114.241</td></tr></table>
<p>The reduction to centre corrects for the projectors standing 4 to 11 m from the station marks: r sin ω ÷ (D′ sin 1″), with r
and ω measured on the ground. Recomputed from the printed offsets, it matches the printed reductions within 0.002″ in 7 of 8
checks. Sources and pages: <a href="review.html#spain">review, section 8</a>.</p></section>""")

for s_, d_ in jobs:
    d_.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["nice", "magick", str(s_), "-resize", "1100x>", "-quality", "80", str(d_)], check=True)

def short(t):
    t = re.split(r"[(:]", t)[0].strip().rstrip(",")
    return t if len(t) <= 52 else t[:50].rsplit(" ", 1)[0] + "…"

def forest(S):
    S = [x for x in S if x["fo"] and x["fo"]["R"] == x["fo"]["R"]]
    W, rowh, L = 860, 26, 380
    H = 40 + rowh * len(S)
    lo = min(min(x["fo"]["R"] - x["fo"]["sR"] for x in S), 5800); hi = max(max(x["fo"]["R"] + x["fo"]["sR"] for x in S), 7000)
    hi = min(hi, 8000); lo = max(lo, 5000)
    X = lambda v: L + (min(max(v, lo), hi) - lo) / (hi - lo) * (W - L - 20)
    g = [f'<svg viewBox="0 0 {W} {H}" class="ch" role="img" aria-label="R from each survey">',
         f'<line x1="{X(6371):.1f}" y1="10" x2="{X(6371):.1f}" y2="{H-24}" stroke="{GREY}" stroke-width="2" stroke-dasharray="5 4"/>',
         f'<text x="{X(6371):.1f}" y="{H-8}" class="ax" text-anchor="middle">6,371 km</text>']
    for v in range(int(lo // 500 * 500 + 500), int(hi) + 1, 500):
        if abs(v - 6371) > 120:
            g.append(f'<text x="{X(v):.1f}" y="{H-8}" class="ax" text-anchor="middle">{v:,}</text>')
    for i, x in enumerate(S):
        y = 24 + i * rowh; f = x["fo"]
        g.append(f'<text x="{L-10}" y="{y+4}" class="lb" text-anchor="end">{E(short(x["title"]))}</text>')
        g.append(f'<line x1="{X(f["R"]-f["sR"]):.1f}" y1="{y}" x2="{X(f["R"]+f["sR"]):.1f}" y2="{y}" stroke="{BLUE}" stroke-width="2"/>')
        g.append(f'<circle cx="{X(f["R"]):.1f}" cy="{y}" r="5" fill="{BLUE}" stroke="#fff" stroke-width="1.5"><title>{E(x["title"])}: {f["R"]:,.0f} ± {f["sR"]:,.0f} km, {f["n"]} triangles</title></circle>')
    g.append("</svg>")
    return "".join(g)

ov = "".join(f"<tr><td><a href='#{x['sid']}'>{E(x['title'])}</a></td><td>{E(x['years'])}</td><td>{x['n']} / {x['N']}</td>"
             f"<td>{'' if not x['fo'] else format(x['fo']['R'], ',.0f') + ' ± ' + format(x['fo']['sR'], ',.0f')}</td>"
             f"<td>{'' if not x['fc'] else format(x['fc']['R'], ',.0f')}</td><td>{'' if x['rms'] is None else format(x['rms'], '.2f')}</td>"
             f"<td>{'' if x['dm'] is None else format(x['dm'], '+.2f')}</td><td>{'' if not x['ex'] else format(x['ex'][0], '.2f') + ' to ' + format(x['ex'][1], '.2f')}</td></tr>"
             for x in SUMMARY)
secs.insert(0, f"""<section id="overview"><h2>All surveys side by side</h2>
<p>R from each survey's observed angle sums, before any figure adjustment, fitted against area through the origin, with its
1σ range. Grey dashed: 6,371 km. Values beyond 5,000 to 8,000 km sit at the edge. Hover a dot for the numbers.</p>{forest(SUMMARY)}
<h3>How big the corrections are against the excess</h3><p>For each survey, the mean observed excess of its used triangles
next to the mean size of the figure adjustment that closes each triangle on its computed excess, and for the U.S. arcs the
mean sea-level reduction. Hover a bar for the value.</p>{groupbars(SUMMARY)}
<h3>Triangles used in each survey</h3>{countbars(SUMMARY)}
<table class="t"><tr><th>Survey</th><th>Years</th><th>Triangles used / printed</th><th>R from observed sums, km</th>
<th>R from computed excess, km</th><th>rms ″</th><th>Observed − computed, mean ″</th><th>Observed excess range ″</th></tr>{ov}</table></section>""")
toc.insert(0, '<li><a href="#overview">All surveys side by side</a></li>')

intro = ("<p>For each survey: what the instruments read, every step that turns the readings into the printed angles, what the "
         "computation takes as given, the precision the survey states, how the computed excess was found, and the radius the "
         "angles give at each stage. Every step is quoted from the survey's own report; click a citation to open the page.</p>")
doc = (R / "build/template.html").read_text()
doc = (doc.replace("%TITLE%", "What the Surveys Measured and How They Corrected It").replace("%INTRO%", intro)
       .replace("%TOC%", "".join(toc)).replace("%BODY%", "\n".join(secs))
       .replace("%REFS%", "".join(f'<li id="ref{i + 1}">{E(r)}</li>' for i, r in enumerate(refs)))
       .replace("%CITES%", json.dumps(cites)))
doc = doc.replace("</style>", ".ch{width:100%;height:auto;margin:8px 0;background:#fff;border:1px solid #d9dee5;border-radius:6px}.ax{font:10.5px system-ui;fill:#5b6573}.lb{font:12px system-ui;fill:#1d232b}details{margin:10px 0}.tw{max-height:70vh;overflow:auto;border:1px solid #d9dee5;border-radius:6px}.stage td{font-size:12.5px;white-space:normal}.stage td:nth-child(2){min-width:290px}.nw{white-space:nowrap}.st td,.st th{text-align:left!important}.st td:nth-child(5){min-width:220px}.stage th{position:sticky;top:0}summary{cursor:pointer;font:600 14px system-ui;color:#1f5f9a}ol.steps li{margin:10px 0}.tag{font:12px system-ui;background:#eef1f5;border-radius:4px;padding:1px 6px;color:#5b6573}.sub{color:#5b6573;font-size:14px}</style>")
(R / "Survey_Measurements_and_Corrections.html").write_text(doc)
print(len(secs), "surveys,", len(cites), "citations,", len(refs), "references,", len(jobs), "new images")
